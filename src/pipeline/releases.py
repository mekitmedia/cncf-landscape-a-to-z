"""Release tracking manifest sync, seeding, validation, and ad-hoc refresh enqueueing.

Maintains Renovate-compatible YAML manifests under ``data/releases/`` for tracked
CNCF projects while preserving strict write-zone separation from the weekly ETL:

- ETL / ``sync_releases`` adds newly discovered Tier-1 CNCF GitHub projects,
  updates non-version metadata, and prunes removed/archived projects without
  clobbering Renovate-managed ``latest_release`` values.
- Renovate updates ``latest_release`` via its custom regex manager.
- Post-merge automation inspects diffs on ``data/releases/`` and enqueues
  significant releases (major bumps, or minor bumps for graduated/incubating
  projects) into ``data/adhoc_tasks.yaml`` for grounded agentic re-research.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple
from urllib.parse import urlparse

import requests
import yaml

from src.config import load_config, resolve_data_dirs, week_id
from src.logger import get_logger
from src.pipeline.tool_pages import sanitize_for_filename

logger = get_logger(__name__)

TIER1_CNCF_STATUSES = frozenset({"graduated", "incubating", "sandbox"})
VALID_DATASOURCES = frozenset({"github-releases", "github-tags"})
VALID_VERSIONINGS = frozenset({"semver", "loose", "calver", "pep440", "docker"})
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
WEEK_FILE_RE = re.compile(r"^\d{2}-[A-Z]\.yaml$")
PRERELEASE_HINT_RE = re.compile(r"(?:alpha|beta|rc|dev|preview|nightly|canary|snapshot)", re.IGNORECASE)
SEMVER_RE = re.compile(r"(?:^|[^0-9])v?(\d+)\.(\d+)(?:\.(\d+))?")

MANIFEST_HEADER = (
    "# Managed by ETL (add/remove) & Renovate (latest_release updates).\n"
    "# Per-repo overrides belong in data/releases/overrides.yaml.\n"
)

ADHOC_HEADER = (
    "# Ad-hoc Priority Tasks Queue\n"
    "# Tasks placed here take precedence over the weighted roulette selection.\n"
    "#\n"
    "# Schema:\n"
    "# - project_name: \"Name of CNCF project\"\n"
    "#   reason: \"Why this task is prioritized (e.g. new major release, community request)\"\n"
    "#   status: pending  # pending | in_progress | completed\n"
    "#   priority: high   # urgent | high | medium\n\n"
)

OVERRIDES_TEMPLATE = (
    "# Per-project release tracking overrides (keyed by project name or slug).\n"
    "# Supported fields per entry:\n"
    "#   repo: \"owner/repo\"           # Override GitHub repo slug (useful for org-only URLs)\n"
    "#   datasource: github-tags      # github-releases | github-tags\n"
    "#   versioning: semver           # semver | loose | calver | regex:...\n"
    "#   extractVersion: \"^v?(?<version>.*)$\"\n"
    "#   exclude: true                # Exclude from release tracking\n"
    "#   include: true                # Opt-in a non-CNCF project into tracking\n"
    "{}\n"
)


class _ReleaseYamlDumper(yaml.SafeDumper):
    """YAML dumper that preserves insertion order and avoids aliases."""

    def ignore_aliases(self, data: Any) -> bool:
        return True


def parse_github_repo(repo_url: Optional[str]) -> Optional[str]:
    """Extract canonical ``owner/repo`` from a GitHub repository URL.

    Returns ``None`` for non-GitHub hosts, org-only URLs, or subpath URLs.
    """
    if not repo_url or not isinstance(repo_url, str):
        return None
    parsed = urlparse(repo_url.strip())
    if parsed.netloc.lower() not in ("github.com", "www.github.com"):
        return None
    parts = [p for p in parsed.path.strip("/").split("/") if p]
    if len(parts) != 2:
        return None
    owner, repo = parts[0], parts[1]
    if repo.endswith(".git"):
        repo = repo[:-4]
    slug = f"{owner}/{repo}"
    if not REPO_SLUG_RE.match(slug):
        return None
    return slug


def release_url_for(repo: str, version: str, datasource: str = "github-releases") -> str:
    """Construct a deterministic GitHub release or tag URL."""
    if datasource == "github-tags":
        return f"https://github.com/{repo}/releases/tag/{version}"
    return f"https://github.com/{repo}/releases/tag/{version}"


def load_overrides(releases_dir: Path) -> Dict[str, Dict[str, Any]]:
    """Load optional ``overrides.yaml`` from the releases directory."""
    overrides_file = releases_dir / "overrides.yaml"
    if not overrides_file.exists():
        return {}
    try:
        raw = yaml.safe_load(overrides_file.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            return {str(k): v for k, v in raw.items() if isinstance(v, dict)}
    except Exception as exc:
        logger.warning(f"Failed to parse {overrides_file}: {exc}")
    return {}


def _lookup_override(
    overrides: Dict[str, Dict[str, Any]],
    name: str,
    slug: str,
) -> Dict[str, Any]:
    if name in overrides:
        return overrides[name]
    if slug in overrides:
        return overrides[slug]
    lower_name = name.lower()
    for key, value in overrides.items():
        if key.lower() in (lower_name, slug):
            return value
    return {}


def load_release_manifest(path: Path) -> List[Dict[str, Any]]:
    """Load entries from a single release manifest YAML file."""
    if not path.exists():
        return []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return [entry for entry in data if isinstance(entry, dict)]
    except Exception as exc:
        logger.warning(f"Failed to read release manifest {path}: {exc}")
    return []


def load_all_releases(releases_dir: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    """Load all tracked releases indexed by both project name and sanitized slug."""
    if releases_dir is None:
        releases_dir = load_config().releases_dir
    index: Dict[str, Dict[str, Any]] = {}
    if not releases_dir.exists():
        return index
    for manifest in sorted(releases_dir.glob("*-*.yaml")):
        if not WEEK_FILE_RE.match(manifest.name):
            continue
        for entry in load_release_manifest(manifest):
            name = entry.get("name")
            slug = entry.get("slug") or (sanitize_for_filename(name) if name else None)
            if name:
                index[name] = entry
            if slug:
                index[slug] = entry
    return index


def _format_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
    """Return an entry dict in the canonical field order expected by Renovate."""
    ordered: Dict[str, Any] = {
        "name": str(entry["name"]),
        "slug": str(entry["slug"]),
        "cncf_status": str(entry["cncf_status"]),
        "datasource": str(entry["datasource"]),
        "repo": str(entry["repo"]),
        "versioning": str(entry["versioning"]),
    }
    if entry.get("extractVersion"):
        ordered["extractVersion"] = str(entry["extractVersion"])
    latest = entry.get("latest_release")
    if latest is not None and str(latest).strip() != "":
        ordered["latest_release"] = str(latest).strip()
    else:
        ordered["latest_release_pending"] = True
    return ordered


def write_release_manifest(path: Path, entries: List[Dict[str, Any]]) -> None:
    """Write a release manifest in Renovate-compatible canonical YAML format."""
    path.parent.mkdir(parents=True, exist_ok=True)
    formatted = [_format_entry(e) for e in sorted(entries, key=lambda x: str(x["name"]).lower())]
    body = yaml.dump(
        formatted,
        Dumper=_ReleaseYamlDumper,
        default_flow_style=False,
        sort_keys=False,
        allow_unicode=True,
    )
    content = MANIFEST_HEADER + body
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8")


def _collect_tracked_projects_from_landscape(
    landscape_by_letter: Dict[str, Dict[str, Any]],
    overrides: Dict[str, Dict[str, Any]],
    allowed_statuses: frozenset[str] = TIER1_CNCF_STATUSES,
) -> Dict[str, List[Dict[str, Any]]]:
    """Collect deduplicated tracked projects per week_id from ETL landscape output."""
    by_week: Dict[str, List[Dict[str, Any]]] = {}

    for letter_code in range(ord("A"), ord("Z") + 1):
        letter = chr(letter_code)
        wk = week_id(letter)
        letter_data = landscape_by_letter.get(letter, {})
        partial = letter_data.get("partial", {})

        seen_slugs: set[str] = set()
        week_items: List[Dict[str, Any]] = []

        for items_list in partial.values():
            if not items_list:
                continue
            for item in items_list:
                name = item.get("name")
                if not name:
                    continue
                slug = sanitize_for_filename(name)
                if slug in seen_slugs:
                    continue

                override = _lookup_override(overrides, name, slug)
                if override.get("exclude"):
                    continue

                raw_status = item.get("project")
                cncf_status = (
                    str(raw_status).strip().lower()
                    if raw_status and str(raw_status).strip().lower() not in ("null", "none", "")
                    else "non-cncf"
                )
                if cncf_status not in allowed_statuses and not override.get("include"):
                    continue

                repo = override.get("repo") or parse_github_repo(item.get("repo_url"))
                if not repo or not REPO_SLUG_RE.match(repo):
                    continue

                seen_slugs.add(slug)
                week_items.append(
                    {
                        "name": name,
                        "slug": slug,
                        "cncf_status": cncf_status,
                        "repo": repo,
                        "override": override,
                    }
                )

        if week_items:
            by_week[wk] = week_items

    return by_week


def collect_landscape_from_disk(weeks_dir: Path) -> Dict[str, Dict[str, Any]]:
    """Reconstruct ``landscape_by_letter`` from existing ``data/weeks/*/categories/*.yaml``."""
    landscape_by_letter: Dict[str, Dict[str, Any]] = {}
    if not weeks_dir.exists():
        return landscape_by_letter
    for wk_dir in sorted(weeks_dir.glob("*-*")):
        cats_dir = wk_dir / "categories"
        if not cats_dir.exists():
            continue
        letter = wk_dir.name.split("-")[-1].upper()
        partial: Dict[str, List[Dict[str, Any]]] = {}
        for cat_file in sorted(cats_dir.glob("*.yaml")):
            try:
                items = yaml.safe_load(cat_file.read_text(encoding="utf-8"))
                if isinstance(items, list):
                    partial[cat_file.stem] = items
            except Exception:
                continue
        landscape_by_letter[letter] = {"partial": partial, "tasks": []}
    return landscape_by_letter


def _execute_github_graphql(query: str, token: Optional[str] = None) -> Dict[str, Any]:
    """Execute a GitHub GraphQL query via HTTP token or ``gh api graphql``."""
    auth_token = token or os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if auth_token:
        resp = requests.post(
            "https://api.github.com/graphql",
            json={"query": query},
            headers={
                "Authorization": f"Bearer {auth_token}",
                "Accept": "application/vnd.github+json",
            },
            timeout=30,
        )
        resp.raise_for_status()
        payload = resp.json()
        if "data" not in payload:
            raise RuntimeError(f"Unexpected GraphQL response: {payload}")
        return payload["data"]

    if shutil.which("gh"):
        result = subprocess.run(
            ["gh", "api", "graphql", "-f", f"query={query}"],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(result.stdout)
        if "data" not in payload:
            raise RuntimeError(f"Unexpected gh GraphQL response: {payload}")
        return payload["data"]

    raise RuntimeError(
        "Cannot seed releases: neither GITHUB_TOKEN/GH_TOKEN nor the `gh` CLI is available."
    )


def _select_release_from_graphql_node(node: Optional[Dict[str, Any]]) -> Optional[Tuple[str, str]]:
    """Choose ``(datasource, tag)`` from a GitHub GraphQL repository response node."""
    if not isinstance(node, dict):
        return None

    latest = node.get("latestRelease")
    if (
        isinstance(latest, dict)
        and latest.get("tagName")
        and not latest.get("isDraft")
        and not latest.get("isPrerelease")
    ):
        return ("github-releases", str(latest["tagName"]))

    releases = (node.get("releases") or {}).get("nodes") or []
    for rel in releases:
        if (
            isinstance(rel, dict)
            and rel.get("tagName")
            and not rel.get("isDraft")
            and not rel.get("isPrerelease")
        ):
            return ("github-releases", str(rel["tagName"]))

    tags = (node.get("refs") or {}).get("nodes") or []
    for tag in tags:
        name = tag.get("name") if isinstance(tag, dict) else None
        if name and not PRERELEASE_HINT_RE.search(name):
            return ("github-tags", str(name))
    if tags and isinstance(tags[0], dict) and tags[0].get("name"):
        return ("github-tags", str(tags[0]["name"]))

    return None


def fetch_latest_releases_batch(
    repos: Iterable[str],
    batch_size: int = 35,
    graphql_runner: Optional[Callable[[str], Dict[str, Any]]] = None,
) -> Dict[str, Tuple[str, str]]:
    """Fetch latest release/tag for GitHub ``owner/repo`` slugs via batched GraphQL."""
    unique_repos = sorted(set(r for r in repos if REPO_SLUG_RE.match(r)))
    if not unique_repos:
        return {}

    runner = graphql_runner or _execute_github_graphql
    results: Dict[str, Tuple[str, str]] = {}

    for start in range(0, len(unique_repos), batch_size):
        chunk = unique_repos[start : start + batch_size]
        fragments = []
        alias_map: Dict[str, str] = {}
        for idx, repo_slug in enumerate(chunk):
            owner, name = repo_slug.split("/", 1)
            alias = f"r{idx}"
            alias_map[alias] = repo_slug
            fragments.append(
                f'{alias}: repository(owner: "{owner}", name: "{name}") {{\n'
                f"  latestRelease {{ tagName isDraft isPrerelease }}\n"
                f"  releases(first: 10, orderBy: {{field: CREATED_AT, direction: DESC}}) {{\n"
                f"    nodes {{ tagName isDraft isPrerelease }}\n"
                f"  }}\n"
                f'  refs(refPrefix: "refs/tags/", first: 10, orderBy: {{field: TAG_COMMIT_DATE, direction: DESC}}) {{\n'
                f"    nodes {{ name }}\n"
                f"  }}\n"
                f"}}"
            )
        query = "query {\n" + "\n".join(fragments) + "\n}"
        try:
            data = runner(query)
        except Exception as exc:
            logger.warning(f"GraphQL batch failed for repos {chunk[0]}..{chunk[-1]}: {exc}")
            continue

        if not isinstance(data, dict):
            continue
        for alias, repo_slug in alias_map.items():
            chosen = _select_release_from_graphql_node(data.get(alias))
            if chosen:
                results[repo_slug] = chosen

    return results


def sync_releases(
    landscape_by_letter: Optional[Dict[str, Dict[str, Any]]] = None,
    output_dir: Optional[str] = None,
    seed_missing: bool = False,
    graphql_runner: Optional[Callable[[str], Dict[str, Any]]] = None,
) -> Dict[str, int]:
    """Synchronize ``data/releases/<week_id>.yaml`` manifests with ETL landscape data.

    Preserves existing Renovate-managed ``latest_release`` values (and auto-detected
    ``datasource`` unless overridden). When ``seed_missing=True``, queries GitHub
    GraphQL to populate initial versions for unseeded repositories.
    """
    dirs = resolve_data_dirs(output_dir)
    releases_dir = dirs["releases"]
    releases_dir.mkdir(parents=True, exist_ok=True)

    overrides_file = releases_dir / "overrides.yaml"
    if not overrides_file.exists():
        overrides_file.write_text(OVERRIDES_TEMPLATE, encoding="utf-8")

    overrides = load_overrides(releases_dir)

    if landscape_by_letter is None:
        landscape_by_letter = collect_landscape_from_disk(dirs["weeks"])

    desired_by_week = _collect_tracked_projects_from_landscape(landscape_by_letter, overrides)

    # Load existing entries keyed by slug (across files so renames/moves keep versions)
    existing_by_slug: Dict[str, Dict[str, Any]] = {}
    existing_files: set[str] = set()
    for manifest in sorted(releases_dir.glob("*-*.yaml")):
        if not WEEK_FILE_RE.match(manifest.name):
            continue
        existing_files.add(manifest.name)
        for entry in load_release_manifest(manifest):
            slug = entry.get("slug") or (
                sanitize_for_filename(entry["name"]) if entry.get("name") else None
            )
            if slug:
                existing_by_slug[slug] = entry

    # Identify repos needing initial seeding
    repos_to_seed: List[str] = []
    if seed_missing:
        for items in desired_by_week.values():
            for item in items:
                prev = existing_by_slug.get(item["slug"])
                same_repo = prev is not None and prev.get("repo") == item["repo"]
                has_version = same_repo and bool(prev.get("latest_release"))
                if not has_version:
                    repos_to_seed.append(item["repo"])

    seeded_map: Dict[str, Tuple[str, str]] = {}
    if repos_to_seed:
        seeded_map = fetch_latest_releases_batch(repos_to_seed, graphql_runner=graphql_runner)

    stats = {
        "tracked": 0,
        "preserved": 0,
        "seeded": 0,
        "pending_seed": 0,
        "files_written": 0,
        "files_removed": 0,
    }

    active_files: set[str] = set()
    for wk, items in sorted(desired_by_week.items()):
        filename = f"{wk}.yaml"
        active_files.add(filename)
        entries: List[Dict[str, Any]] = []

        for item in items:
            slug = item["slug"]
            repo = item["repo"]
            override = item["override"]
            prev = existing_by_slug.get(slug)
            same_repo = prev is not None and prev.get("repo") == repo

            latest_release: Optional[str] = None
            detected_datasource: Optional[str] = None

            if same_repo and prev.get("latest_release"):
                latest_release = str(prev["latest_release"])
                detected_datasource = prev.get("datasource")
                stats["preserved"] += 1
            elif repo in seeded_map:
                detected_datasource, latest_release = seeded_map[repo]
                stats["seeded"] += 1
            else:
                stats["pending_seed"] += 1

            datasource = (
                override.get("datasource")
                or detected_datasource
                or "github-releases"
            )
            versioning = override.get("versioning") or (
                prev.get("versioning") if same_repo and prev.get("versioning") else "semver"
            )

            entry: Dict[str, Any] = {
                "name": item["name"],
                "slug": slug,
                "cncf_status": item["cncf_status"],
                "datasource": datasource,
                "repo": repo,
                "versioning": versioning,
                "latest_release": latest_release,
            }
            if override.get("extractVersion"):
                entry["extractVersion"] = override["extractVersion"]

            entries.append(entry)
            stats["tracked"] += 1

        write_release_manifest(releases_dir / filename, entries)
        stats["files_written"] += 1

    # Remove stale week manifests that no longer have tracked projects
    for stale_file in sorted(existing_files - active_files):
        (releases_dir / stale_file).unlink(missing_ok=True)
        stats["files_removed"] += 1

    logger.info(
        "Synced release manifests: "
        f"{stats['tracked']} tracked ({stats['preserved']} preserved, "
        f"{stats['seeded']} seeded, {stats['pending_seed']} pending seed)"
    )
    return stats


def validate_releases_dir(releases_dir: Optional[Path] = None) -> List[str]:
    """Validate all release manifest YAML files under ``data/releases/``."""
    if releases_dir is None:
        releases_dir = load_config().releases_dir
    errors: List[str] = []
    if not releases_dir.exists():
        return [f"Releases directory does not exist: {releases_dir}"]

    manifests = sorted(
        p for p in releases_dir.glob("*-*.yaml") if WEEK_FILE_RE.match(p.name)
    )
    if not manifests:
        return [f"No release manifest files found in {releases_dir}"]

    global_slugs: set[str] = set()
    for manifest in manifests:
        try:
            data = yaml.safe_load(manifest.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{manifest.name}: invalid YAML ({exc})")
            continue

        if not isinstance(data, list):
            errors.append(f"{manifest.name}: root must be a YAML list")
            continue

        for idx, entry in enumerate(data):
            prefix = f"{manifest.name}[{idx}]"
            if not isinstance(entry, dict):
                errors.append(f"{prefix}: entry must be a mapping")
                continue

            for req in ("name", "slug", "cncf_status", "datasource", "repo", "versioning"):
                if not entry.get(req) or not isinstance(entry.get(req), str):
                    errors.append(f"{prefix}: missing or non-string '{req}'")

            slug = entry.get("slug")
            if isinstance(slug, str):
                if slug in global_slugs:
                    errors.append(f"{prefix}: duplicate slug '{slug}'")
                global_slugs.add(slug)

            datasource = entry.get("datasource")
            if datasource not in VALID_DATASOURCES:
                errors.append(f"{prefix}: invalid datasource '{datasource}'")

            repo = entry.get("repo")
            if not isinstance(repo, str) or not REPO_SLUG_RE.match(repo):
                errors.append(f"{prefix}: invalid GitHub repo slug '{repo}'")

            versioning = entry.get("versioning")
            if isinstance(versioning, str) and not (
                versioning in VALID_VERSIONINGS or versioning.startswith("regex:")
            ):
                errors.append(f"{prefix}: unsupported versioning '{versioning}'")

            has_release = "latest_release" in entry and entry["latest_release"] is not None
            has_pending = bool(entry.get("latest_release_pending"))
            if has_release and has_pending:
                errors.append(
                    f"{prefix}: cannot set both 'latest_release' and 'latest_release_pending'"
                )
            elif not has_release and not has_pending:
                errors.append(
                    f"{prefix}: must set either 'latest_release' or 'latest_release_pending: true'"
                )
            elif has_release:
                rel = str(entry["latest_release"]).strip()
                if not rel or rel.lower() == "null":
                    errors.append(f"{prefix}: invalid 'latest_release' value '{rel}'")

    return errors


def _extract_semver_tuple(version: str) -> Optional[Tuple[int, int, int]]:
    match = SEMVER_RE.search(version.strip())
    if not match:
        return None
    major = int(match.group(1))
    minor = int(match.group(2))
    patch = int(match.group(3)) if match.group(3) is not None else 0
    return (major, minor, patch)


def classify_version_bump(old_version: Optional[str], new_version: Optional[str]) -> str:
    """Classify a version change as ``major``, ``minor``, ``patch``, ``unchanged``, or ``other``."""
    if not old_version or not new_version:
        return "other"
    old_clean = str(old_version).strip()
    new_clean = str(new_version).strip()
    if old_clean == new_clean:
        return "unchanged"

    old_t = _extract_semver_tuple(old_clean)
    new_t = _extract_semver_tuple(new_clean)
    if old_t is None or new_t is None:
        return "other"

    if new_t[0] > old_t[0]:
        return "major"
    if new_t[0] == old_t[0] and new_t[1] > old_t[1]:
        return "minor"
    if new_t[0] == old_t[0] and new_t[1] == old_t[1] and new_t[2] > old_t[2]:
        return "patch"
    return "other"


def should_enqueue_refresh(cncf_status: str, bump_type: str) -> Tuple[bool, Optional[str]]:
    """Decide whether a release bump warrants an ad-hoc research refresh task."""
    status = (cncf_status or "").strip().lower()
    if bump_type == "major":
        return (True, "high")
    if bump_type == "minor" and status in ("graduated", "incubating"):
        return (True, "medium")
    return (False, None)


@dataclass(frozen=True)
class ReleaseChange:
    name: str
    slug: str
    cncf_status: str
    repo: str
    datasource: str
    old_version: str
    new_version: str
    bump_type: str
    priority: str


def detect_release_changes(
    old_entries: Dict[str, Dict[str, Any]],
    new_entries: Dict[str, Dict[str, Any]],
) -> List[ReleaseChange]:
    """Compare old and new release maps (keyed by slug) and return enqueueable changes."""
    changes: List[ReleaseChange] = []
    for slug, new_entry in sorted(new_entries.items()):
        old_entry = old_entries.get(slug)
        if not old_entry:
            continue
        old_ver = old_entry.get("latest_release")
        new_ver = new_entry.get("latest_release")
        if not old_ver or not new_ver:
            continue
        bump = classify_version_bump(str(old_ver), str(new_ver))
        enqueue, priority = should_enqueue_refresh(
            str(new_entry.get("cncf_status", "")), bump
        )
        if enqueue and priority:
            changes.append(
                ReleaseChange(
                    name=str(new_entry["name"]),
                    slug=slug,
                    cncf_status=str(new_entry.get("cncf_status", "")),
                    repo=str(new_entry["repo"]),
                    datasource=str(new_entry.get("datasource", "github-releases")),
                    old_version=str(old_ver),
                    new_version=str(new_ver),
                    bump_type=bump,
                    priority=priority,
                )
            )
    return changes


def _load_releases_at_git_ref(
    base_ref: str,
    rel_paths: Iterable[str],
    repo_root: Path,
) -> Dict[str, Dict[str, Any]]:
    entries: Dict[str, Dict[str, Any]] = {}
    for rel_path in rel_paths:
        res = subprocess.run(
            ["git", "show", f"{base_ref}:{rel_path}"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            continue
        try:
            loaded = yaml.safe_load(res.stdout)
            if isinstance(loaded, list):
                for entry in loaded:
                    if isinstance(entry, dict) and entry.get("slug"):
                        entries[str(entry["slug"])] = entry
        except Exception:
            continue
    return entries


def enqueue_release_updates(
    base_ref: str = "HEAD~1",
    repo_root: Optional[Path] = None,
    adhoc_file: Optional[Path] = None,
    changes_override: Optional[List[ReleaseChange]] = None,
) -> List[ReleaseChange]:
    """Diff ``data/releases/*.yaml`` against ``base_ref`` and enqueue refreshes into ``data/adhoc_tasks.yaml``."""
    cfg = load_config()
    root = repo_root or cfg.repo_root
    target_adhoc = adhoc_file or (cfg.data_dir / "adhoc_tasks.yaml")

    if changes_override is not None:
        changes = list(changes_override)
    else:
        diff_res = subprocess.run(
            ["git", "diff", "--name-only", base_ref, "--", "data/releases"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        changed_rel_paths = [
            line.strip()
            for line in diff_res.stdout.splitlines()
            if line.strip() and WEEK_FILE_RE.match(Path(line.strip()).name)
        ]
        if not changed_rel_paths:
            return []

        old_entries = _load_releases_at_git_ref(base_ref, changed_rel_paths, root)
        new_entries: Dict[str, Dict[str, Any]] = {}
        for rel_path in changed_rel_paths:
            full_path = root / rel_path
            for entry in load_release_manifest(full_path):
                if entry.get("slug"):
                    new_entries[str(entry["slug"])] = entry

        changes = detect_release_changes(old_entries, new_entries)

    if not changes:
        return []

    existing_tasks: List[Dict[str, Any]] = []
    if target_adhoc.exists():
        loaded = yaml.safe_load(target_adhoc.read_text(encoding="utf-8"))
        if isinstance(loaded, dict) and isinstance(loaded.get("tasks"), list):
            existing_tasks = [t for t in loaded["tasks"] if isinstance(t, dict)]

    active_projects = {
        str(t.get("project_name", "")).strip().lower()
        for t in existing_tasks
        if t.get("status", "pending") in ("pending", "in_progress")
    }

    added: List[ReleaseChange] = []
    for change in changes:
        if change.name.strip().lower() in active_projects:
            continue
        url = release_url_for(change.repo, change.new_version, change.datasource)
        existing_tasks.append(
            {
                "project_name": change.name,
                "reason": (
                    f"New {change.bump_type} release {change.new_version} "
                    f"(was {change.old_version}) — {url}"
                ),
                "status": "pending",
                "priority": change.priority,
            }
        )
        active_projects.add(change.name.strip().lower())
        added.append(change)

    if added:
        target_adhoc.parent.mkdir(parents=True, exist_ok=True)
        body = yaml.dump(
            {"tasks": existing_tasks},
            Dumper=_ReleaseYamlDumper,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
        )
        target_adhoc.write_text(ADHOC_HEADER + body, encoding="utf-8")

    return added


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="CNCF release tracking CLI.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    sync_parser = subparsers.add_parser("sync", help="Sync data/releases manifests from ETL data.")
    sync_parser.add_argument("--seed", action="store_true", help="Seed missing versions via GitHub GraphQL.")
    sync_parser.add_argument("--output-dir", default=None, help="Override data directory.")

    val_parser = subparsers.add_parser("validate", help="Validate data/releases YAML schemas.")
    val_parser.add_argument("--dir", default=None, help="Override releases directory.")

    enq_parser = subparsers.add_parser("enqueue", help="Enqueue significant release bumps into adhoc_tasks.yaml.")
    enq_parser.add_argument("--base-ref", default="HEAD~1", help="Git ref to diff data/releases against.")

    args = parser.parse_args(argv)

    if args.command == "sync":
        stats = sync_releases(output_dir=args.output_dir, seed_missing=args.seed)
        print(json.dumps(stats, indent=2))
        return 0

    if args.command == "validate":
        target = Path(args.dir) if args.dir else None
        errors = validate_releases_dir(target)
        if errors:
            for err in errors:
                print(f"❌ {err}", file=sys.stderr)
            return 1
        print("✅ Release manifests passed schema validation.")
        return 0

    if args.command == "enqueue":
        added = enqueue_release_updates(base_ref=args.base_ref)
        if added:
            print(f"Enqueued {len(added)} release refresh task(s):")
            for item in added:
                print(f"  - {item.name}: {item.old_version} -> {item.new_version} ({item.bump_type}, {item.priority})")
        else:
            print("No significant release updates to enqueue.")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
