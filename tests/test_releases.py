"""Unit tests for Renovate-compatible CNCF release tracking pipeline."""

from __future__ import annotations

import fnmatch
import json
import re
from pathlib import Path

import pytest
import yaml

from src.config import clear_config_cache
from src.pipeline.releases import (
    ReleaseChange,
    classify_version_bump,
    detect_release_changes,
    enqueue_release_updates,
    parse_github_repo,
    should_enqueue_refresh,
    sync_releases,
    validate_releases_dir,
)
from src.pipeline.tool_pages import _get_releases_cache, generate_tool_page_content


def test_parse_github_repo():
    assert parse_github_repo("https://github.com/argoproj/argo-cd") == "argoproj/argo-cd"
    assert parse_github_repo("https://github.com/argoproj/argo-cd/") == "argoproj/argo-cd"
    assert parse_github_repo("https://github.com/argoproj/argo-cd.git") == "argoproj/argo-cd"
    assert parse_github_repo("https://www.github.com/kubernetes/kubernetes") == "kubernetes/kubernetes"
    # Org-only, subpath, and non-GitHub hosts are rejected
    assert parse_github_repo("https://github.com/tensorflow") is None
    assert parse_github_repo("https://github.com/org/repo/tree/main/pkg") is None
    assert parse_github_repo("https://gitlab.haskell.org/ghc/ghc") is None
    assert parse_github_repo("https://gitcode.com/cann/ops") is None
    assert parse_github_repo(None) is None


def test_sync_releases_preserves_renovate_versions_and_applies_overrides(tmp_path: Path):
    data_dir = tmp_path / "data"
    releases_dir = data_dir / "releases"
    releases_dir.mkdir(parents=True)

    # Pre-existing Renovate-managed manifest for 00-A
    (releases_dir / "00-A.yaml").write_text(
        yaml.safe_dump(
            [
                {
                    "name": "Argo CD",
                    "slug": "argo_cd",
                    "cncf_status": "graduated",
                    "datasource": "github-releases",
                    "repo": "argoproj/argo-cd",
                    "versioning": "semver",
                    "latest_release": "v2.14.2",
                },
                {
                    "name": "Archived Tool",
                    "slug": "archived_tool",
                    "cncf_status": "sandbox",
                    "datasource": "github-releases",
                    "repo": "cncf/archived",
                    "versioning": "semver",
                    "latest_release": "v0.1.0",
                },
            ],
            sort_keys=False,
        ),
        encoding="utf-8",
    )

    # Overrides: opt-in a non-CNCF repo with extractVersion, exclude a sandbox repo
    (releases_dir / "overrides.yaml").write_text(
        yaml.safe_dump(
            {
                "Custom Tool": {
                    "include": True,
                    "datasource": "github-tags",
                    "extractVersion": "^tool-(?<version>.*)$",
                },
                "Excluded Sandbox": {
                    "exclude": True,
                },
            }
        ),
        encoding="utf-8",
    )

    landscape_by_letter = {
        "A": {
            "partial": {
                "cat_1": [
                    {
                        "name": "Argo CD",
                        "repo_url": "https://github.com/argoproj/argo-cd",
                        "project": "graduated",
                    },
                    {
                        "name": "Agones",
                        "repo_url": "https://github.com/agones-dev/agones",
                        "project": "sandbox",
                    },
                    {
                        "name": "Non CNCF Ignored",
                        "repo_url": "https://github.com/acme/ignored",
                        "project": None,
                    },
                ]
            },
            "tasks": [],
        },
        "C": {
            "partial": {
                "cat_1": [
                    {
                        "name": "Custom Tool",
                        "repo_url": "https://github.com/acme/custom-tool",
                        "project": None,
                    }
                ]
            },
            "tasks": [],
        },
        "E": {
            "partial": {
                "cat_1": [
                    {
                        "name": "Excluded Sandbox",
                        "repo_url": "https://github.com/acme/excluded",
                        "project": "sandbox",
                    }
                ]
            },
            "tasks": [],
        },
    }

    stats = sync_releases(
        landscape_by_letter=landscape_by_letter,
        output_dir=str(data_dir),
        seed_missing=False,
    )

    assert stats["tracked"] == 3
    assert stats["preserved"] == 1
    assert stats["pending_seed"] == 2

    week_a = yaml.safe_load((releases_dir / "00-A.yaml").read_text(encoding="utf-8"))
    by_slug = {e["slug"]: e for e in week_a}
    # Archived Tool was pruned; Non CNCF Ignored was excluded; Argo CD preserved v2.14.2
    assert set(by_slug.keys()) == {"argo_cd", "agones"}
    assert by_slug["argo_cd"]["latest_release"] == "v2.14.2"
    assert by_slug["agones"]["latest_release_pending"] is True
    assert "latest_release" not in by_slug["agones"]

    week_c = yaml.safe_load((releases_dir / "02-C.yaml").read_text(encoding="utf-8"))
    assert len(week_c) == 1
    assert week_c[0]["datasource"] == "github-tags"
    assert week_c[0]["extractVersion"] == "^tool-(?<version>.*)$"

    assert not (releases_dir / "04-E.yaml").exists()
    assert validate_releases_dir(releases_dir) == []


def test_sync_releases_seeds_via_graphql_with_tag_fallback(tmp_path: Path):
    data_dir = tmp_path / "data"

    landscape_by_letter = {
        "A": {
            "partial": {
                "cat_1": [
                    {
                        "name": "Alpha Release",
                        "repo_url": "https://github.com/org/alpha",
                        "project": "graduated",
                    },
                    {
                        "name": "Tag Only",
                        "repo_url": "https://github.com/org/tagonly",
                        "project": "sandbox",
                    },
                    {
                        "name": "No Releases",
                        "repo_url": "https://github.com/org/empty",
                        "project": "incubating",
                    },
                ]
            },
            "tasks": [],
        }
    }

    def fake_graphql(query: str):
        # Sorted unique repos: org/alpha (r0), org/empty (r1), org/tagonly (r2)
        return {
            "r0": {
                "latestRelease": {"tagName": "v2.5.0", "isDraft": False, "isPrerelease": False},
                "releases": {"nodes": []},
                "refs": {"nodes": []},
            },
            "r1": {
                "latestRelease": None,
                "releases": {"nodes": []},
                "refs": {"nodes": []},
            },
            "r2": {
                "latestRelease": None,
                "releases": {
                    "nodes": [
                        {"tagName": "v1.0.0-rc1", "isDraft": False, "isPrerelease": True}
                    ]
                },
                "refs": {
                    "nodes": [
                        {"name": "v1.0.0-beta.1"},
                        {"name": "v0.9.4"},
                    ]
                },
            },
        }

    stats = sync_releases(
        landscape_by_letter=landscape_by_letter,
        output_dir=str(data_dir),
        seed_missing=True,
        graphql_runner=fake_graphql,
    )

    assert stats["seeded"] == 2
    assert stats["pending_seed"] == 1

    entries = yaml.safe_load((data_dir / "releases" / "00-A.yaml").read_text(encoding="utf-8"))
    by_slug = {e["slug"]: e for e in entries}

    assert by_slug["alpha_release"]["datasource"] == "github-releases"
    assert by_slug["alpha_release"]["latest_release"] == "v2.5.0"

    assert by_slug["tag_only"]["datasource"] == "github-tags"
    assert by_slug["tag_only"]["latest_release"] == "v0.9.4"

    assert by_slug["no_releases"]["latest_release_pending"] is True
    assert validate_releases_dir(data_dir / "releases") == []


def test_renovate_config_regex_is_re2_safe_and_matches_generated_manifests(tmp_path: Path):
    repo_root = Path(__file__).resolve().parents[1]
    renovate_cfg = json.loads((repo_root / "renovate.json").read_text(encoding="utf-8"))

    managers = renovate_cfg["customManagers"]
    assert len(managers) == 1
    pattern = managers[0]["matchStrings"][0]

    # RE2 does not support lookarounds
    for forbidden in ("(?!", "(?=", "(?<!", "(?<="):
        assert forbidden not in pattern, f"Renovate RE2 regex must not use {forbidden}"

    # Convert JS named groups (?<name>...) to Python (?P<name>...)
    py_pattern = re.sub(r"\(\?<([A-Za-z_][A-Za-z0-9_]*)>", r"(?P<\1>", pattern)
    compiled = re.compile(py_pattern)

    data_dir = tmp_path / "data"
    releases_dir = data_dir / "releases"
    releases_dir.mkdir(parents=True)
    (releases_dir / "overrides.yaml").write_text(
        yaml.safe_dump({"Mono Project": {"extractVersion": "^pkg/(?<version>.*)$"}}),
        encoding="utf-8",
    )

    landscape = {
        "A": {
            "partial": {
                "cat": [
                    {"name": "Argo CD", "repo_url": "https://github.com/argoproj/argo-cd", "project": "graduated"},
                    {"name": "Mono Project", "repo_url": "https://github.com/org/mono", "project": "sandbox"},
                    {"name": "Pending Project", "repo_url": "https://github.com/org/pending", "project": "sandbox"},
                ]
            },
            "tasks": [],
        }
    }

    def fake_graphql(_query: str):
        # Sorted: argoproj/argo-cd (r0), org/mono (r1), org/pending (r2)
        return {
            "r0": {"latestRelease": {"tagName": "v2.14.2", "isDraft": False, "isPrerelease": False}},
            "r1": {"latestRelease": {"tagName": "pkg/1.3.0", "isDraft": False, "isPrerelease": False}},
            "r2": {"latestRelease": None, "releases": {"nodes": []}, "refs": {"nodes": []}},
        }

    sync_releases(landscape_by_letter=landscape, output_dir=str(data_dir), seed_missing=True, graphql_runner=fake_graphql)
    manifest_text = (releases_dir / "00-A.yaml").read_text(encoding="utf-8")

    matches = [m.groupdict() for m in compiled.finditer(manifest_text)]
    assert len(matches) == 2

    by_repo = {m["depName"]: m for m in matches}
    assert by_repo["argoproj/argo-cd"] == {
        "datasource": "github-releases",
        "depName": "argoproj/argo-cd",
        "versioning": "semver",
        "extractVersion": None,
        "currentValue": "v2.14.2",
    }
    assert by_repo["org/mono"] == {
        "datasource": "github-releases",
        "depName": "org/mono",
        "versioning": "semver",
        "extractVersion": "^pkg/(?<version>.*)$",
        "currentValue": "pkg/1.3.0",
    }
    assert "org/pending" not in by_repo


def test_validate_releases_dir_catches_errors(tmp_path: Path):
    releases_dir = tmp_path / "releases"
    releases_dir.mkdir()
    (releases_dir / "00-A.yaml").write_text(
        yaml.safe_dump(
            [
                {
                    "name": "Bad Repo",
                    "slug": "bad_repo",
                    "cncf_status": "sandbox",
                    "datasource": "invalid-ds",
                    "repo": "not-a-slug",
                    "versioning": "semver",
                },
                {
                    "name": "Duplicate Slug",
                    "slug": "bad_repo",
                    "cncf_status": "graduated",
                    "datasource": "github-releases",
                    "repo": "org/repo",
                    "versioning": "semver",
                    "latest_release": "v1.0.0",
                    "latest_release_pending": True,
                },
            ]
        ),
        encoding="utf-8",
    )

    errors = validate_releases_dir(releases_dir)
    joined = "\n".join(errors)
    assert "invalid datasource" in joined
    assert "invalid GitHub repo slug" in joined
    assert "duplicate slug" in joined
    assert "cannot set both" in joined


def test_classify_version_bump_and_refresh_policy():
    assert classify_version_bump("v1.2.3", "v2.0.0") == "major"
    assert classify_version_bump("v1.2.3", "v1.3.0") == "minor"
    assert classify_version_bump("v1.2.3", "v1.2.4") == "patch"
    assert classify_version_bump("v1.2.3", "v1.2.3") == "unchanged"
    assert classify_version_bump("release-1.4", "release-2.0") == "major"
    assert classify_version_bump("v2.0.0", "v1.9.0") == "other"

    assert should_enqueue_refresh("sandbox", "major") == (True, "high")
    assert should_enqueue_refresh("graduated", "minor") == (True, "medium")
    assert should_enqueue_refresh("incubating", "minor") == (True, "medium")
    assert should_enqueue_refresh("sandbox", "minor") == (False, None)
    assert should_enqueue_refresh("graduated", "patch") == (False, None)


def test_detect_and_enqueue_release_updates_deduplicates(tmp_path: Path):
    old_entries = {
        "argo_cd": {"name": "Argo CD", "slug": "argo_cd", "cncf_status": "graduated", "repo": "argoproj/argo-cd", "datasource": "github-releases", "latest_release": "v2.14.2"},
        "agones": {"name": "Agones", "slug": "agones", "cncf_status": "sandbox", "repo": "agones-dev/agones", "datasource": "github-releases", "latest_release": "v1.45.0"},
        "cilium": {"name": "Cilium", "slug": "cilium", "cncf_status": "graduated", "repo": "cilium/cilium", "datasource": "github-releases", "latest_release": "v1.16.0"},
    }
    new_entries = {
        "argo_cd": {**old_entries["argo_cd"], "latest_release": "v3.0.0"},  # major -> high
        "agones": {**old_entries["agones"], "latest_release": "v1.46.0"},  # sandbox minor -> skip
        "cilium": {**old_entries["cilium"], "latest_release": "v1.17.0"},  # graduated minor -> medium
    }

    changes = detect_release_changes(old_entries, new_entries)
    assert [(c.slug, c.bump_type, c.priority) for c in changes] == [
        ("argo_cd", "major", "high"),
        ("cilium", "minor", "medium"),
    ]

    adhoc_file = tmp_path / "adhoc_tasks.yaml"
    adhoc_file.write_text(
        yaml.safe_dump(
            {
                "tasks": [
                    {
                        "project_name": "Cilium",
                        "reason": "Already queued",
                        "status": "pending",
                        "priority": "high",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    added = enqueue_release_updates(
        adhoc_file=adhoc_file,
        changes_override=changes,
    )
    assert [c.slug for c in added] == ["argo_cd"]

    written = yaml.safe_load(adhoc_file.read_text(encoding="utf-8"))
    assert len(written["tasks"]) == 2
    argo_task = written["tasks"][1]
    assert argo_task["project_name"] == "Argo CD"
    assert argo_task["priority"] == "high"
    assert "v3.0.0" in argo_task["reason"]
    assert "https://github.com/argoproj/argo-cd/releases/tag/v3.0.0" in argo_task["reason"]


def test_tool_page_frontmatter_includes_latest_release(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("TEST_DATA_DIR", str(tmp_path))
    clear_config_cache()
    _get_releases_cache.cache_clear()

    releases_dir = tmp_path / "data" / "releases"
    releases_dir.mkdir(parents=True)
    (releases_dir / "00-A.yaml").write_text(
        yaml.safe_dump(
            [
                {
                    "name": "Argo CD",
                    "slug": "argo_cd",
                    "cncf_status": "graduated",
                    "datasource": "github-releases",
                    "repo": "argoproj/argo-cd",
                    "versioning": "semver",
                    "latest_release": "v2.14.2",
                }
            ],
            sort_keys=False,
        ),
        encoding="utf-8",
    )

    content = generate_tool_page_content(
        project_name="Argo CD",
        item={
            "name": "Argo CD",
            "repo_url": "https://github.com/argoproj/argo-cd",
            "homepage_url": "https://argo-cd.readthedocs.io",
            "project": "graduated",
        },
        week_id_value="00-A",
        existing_date="2026-01-01T00:00:00",
    )
    assert content is not None
    fm = yaml.safe_load(content.split("---", 2)[1])
    assert fm["latest_release"] == "v2.14.2"
    assert fm["release_url"] == "https://github.com/argoproj/argo-cd/releases/tag/v2.14.2"

    # Untracked tool has no latest_release field
    other = generate_tool_page_content(
        project_name="Untracked Tool",
        item={"name": "Untracked Tool", "repo_url": "https://github.com/org/untracked"},
        week_id_value="20-U",
        existing_date="2026-01-01T00:00:00",
    )
    assert other is not None
    other_fm = yaml.safe_load(other.split("---", 2)[1])
    assert "latest_release" not in other_fm

    clear_config_cache()
    _get_releases_cache.cache_clear()


def test_renovate_workflow_shards_partition_all_weeks():
    repo_root = Path(__file__).resolve().parents[1]
    workflow = yaml.safe_load(
        (repo_root / ".github" / "workflows" / "renovate.yml").read_text(encoding="utf-8")
    )
    renovate_cfg = json.loads((repo_root / "renovate.json").read_text(encoding="utf-8"))

    # Shard env vars must not be shadowed by hardcoded strings in renovate.json
    assert "branchPrefix" not in renovate_cfg
    assert "commitMessageSuffix" not in renovate_cfg
    assert "dependencyDashboardTitle" not in renovate_cfg
    dashboard_cfg = renovate_cfg["dependencyDashboard"]
    assert isinstance(dashboard_cfg, dict)
    assert dashboard_cfg.get("enabled") is True
    assert "title" not in dashboard_cfg

    # Option A: single minor/patch rollup PR with changelogs off, individual majors with release notes
    rules = renovate_cfg["packageRules"]
    minor_patch_rule = next(
        r for r in rules if r.get("matchUpdateTypes") == ["minor", "patch"]
    )
    assert minor_patch_rule["groupName"] == "CNCF minor & patch releases"
    assert minor_patch_rule["groupSlug"] == "cncf-minor-patch-releases"
    assert "{{packageFile}}" not in minor_patch_rule["groupName"]
    assert "{{packageFile}}" not in minor_patch_rule["groupSlug"]
    assert minor_patch_rule["fetchChangeLogs"] == "off"

    major_rule = next(r for r in rules if r.get("matchUpdateTypes") == ["major"])
    assert "groupName" not in major_rule
    assert "groupSlug" not in major_rule
    assert major_rule.get("fetchChangeLogs") != "off"

    # Staggered cron shards run in separate scheduled workflow runs, never a parallel matrix
    renovate_job = workflow["jobs"]["renovate"]
    assert "strategy" not in renovate_job

    steps = renovate_job["steps"]
    shard_step = next(s for s in steps if s.get("id") == "shard")
    script = shard_step["run"]

    # Cron-to-shard mapping must stagger the 4 letter-range shards and default to 'all'
    expected_cron_map = {
        "0 2 * * 1,4": "a-g",
        "0 6 * * 1,4": "h-m",
        "0 10 * * 1,4": "n-s",
        "0 14 * * 1,4": "t-z",
    }
    for cron_expr, expected_shard in expected_cron_map.items():
        assert re.search(
            rf"'{re.escape(cron_expr)}'\)\s*SHARD='{re.escape(expected_shard)}'\s*;;",
            script,
        ), f"Missing cron mapping {cron_expr} -> {expected_shard}"
    assert re.search(r"\*\)\s*SHARD='all'\s*;;", script)

    # Cache restore must fix ownership for container UID 12021 before running Renovate
    restore_idx = next(
        i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("actions/cache/restore@")
    )
    renovate_idx = next(
        i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("renovatebot/github-action@")
    )
    chown_steps = [
        s
        for s in steps[restore_idx + 1 : renovate_idx]
        if "12021:0" in s.get("run", "") and "/tmp/renovate/" in s.get("run", "")
    ]
    assert chown_steps, "Missing cache ownership fix step (12021:0 /tmp/renovate/) between restore and Renovate"

    renovate_env = steps[renovate_idx]["env"]
    assert "RENOVATE_DEPENDENCY_DASHBOARD" in renovate_env
    assert "RENOVATE_DEPENDENCY_DASHBOARD_TITLE" not in renovate_env
    assert "RENOVATE_COMMIT_MESSAGE_SUFFIX" in renovate_env

    # Extract each shard's include_paths JSON globs, branch_prefix, commit_message_suffix, and dependency_dashboard JSON
    shard_patterns = {}
    branch_prefixes = set()
    dashboard_titles = set()
    shard_suffixes = set()
    for shard_name in ("all", "a-g", "h-m", "n-s", "t-z"):
        block_match = re.search(
            rf"{re.escape(shard_name)}\)(.*?);;", script, re.DOTALL
        )
        assert block_match, f"Missing shard block '{shard_name}'"
        block = block_match.group(1)

        inc_match = re.search(r"include_paths=(\[.*?\])'", block)
        assert inc_match, f"Missing include_paths for '{shard_name}'"
        patterns = json.loads(inc_match.group(1))
        assert patterns, f"Empty include_paths for '{shard_name}'"
        for pattern in patterns:
            assert not (pattern.startswith("/") and pattern.endswith("/")), (
                f"Renovate includePaths must use globs, not regex: {pattern}"
            )
        shard_patterns[shard_name] = patterns

        bp_match = re.search(r"branch_prefix=([^']+)'", block)
        cms_match = re.search(r"commit_message_suffix=([^']*)'", block)
        dd_match = re.search(r"dependency_dashboard=(\{.*?\})'", block)
        assert bp_match and cms_match and dd_match
        branch_prefixes.add(bp_match.group(1))

        suffix = cms_match.group(1)
        if shard_name == "all":
            assert suffix == ""
        else:
            assert suffix.strip()
            shard_suffixes.add(suffix)

        dd_cfg = json.loads(dd_match.group(1))
        title = dd_cfg.get("title")
        assert isinstance(title, str) and title.strip()
        dashboard_titles.add(title)

    assert len(branch_prefixes) == 5
    assert len(dashboard_titles) == 5
    assert len(shard_suffixes) == 4

    # Every week file 00-A..25-Z matches 'all' and exactly one letter-range shard
    for idx in range(26):
        letter = chr(ord("A") + idx)
        path = f"data/releases/{idx:02d}-{letter}.yaml"
        assert any(fnmatch.fnmatchcase(path, p) for p in shard_patterns["all"]), f"'all' missed {path}"
        matched_shards = [
            name
            for name in ("a-g", "h-m", "n-s", "t-z")
            if any(fnmatch.fnmatchcase(path, p) for p in shard_patterns[name])
        ]
        assert len(matched_shards) == 1, f"{path} matched shards {matched_shards}"

    # Non-manifest files like overrides.yaml must match zero shards
    overrides_path = "data/releases/overrides.yaml"
    for shard_name, patterns in shard_patterns.items():
        assert not any(fnmatch.fnmatchcase(overrides_path, p) for p in patterns), (
            f"Shard '{shard_name}' should not match {overrides_path}"
        )

