#!/usr/bin/env python3
"""
Generate individual tool pages from research YAML files and category project items.
"""

from __future__ import annotations

import copy
import glob
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Optional

import yaml
import jinja2

from src.config import load_config, letter_from_week_id
from src.tracker.lifecycle import LifecycleStage, determine_lifecycle_stage, parse_frontmatter


def sanitize_for_filename(name: str) -> str:
    """Convert project name to sanitized filename format."""
    return (
        name.lower()
        .replace(" ", "_")
        .replace("&", "and")
        .replace("/", "_")
        .replace(".", "_")
        .replace(",", "")
    )


def _get_week_dirs(cfg) -> list[Path]:
    return [Path(p) for p in glob.glob(str(cfg.weeks_dir / "*-*"))]


@lru_cache(maxsize=1)
def _get_project_data_cache() -> dict:
    cfg = load_config()
    cache = {}
    for week_dir in _get_week_dirs(cfg):
        categories_dir = week_dir / "categories"
        if not categories_dir.exists():
            continue
        for yaml_file in categories_dir.glob("*.yaml"):
            try:
                with yaml_file.open("r", encoding="utf-8") as f:
                    items = yaml.safe_load(f)
                    if items and isinstance(items, list):
                        for item in items:
                            name = item.get("name")
                            if name:
                                cache[name] = {
                                    "item": item,
                                    "week_id": week_dir.name,
                                }
            except Exception:
                continue
    return cache


def get_cncf_status_from_etl(project_name: str) -> str:
    """Try to find CNCF status from ETL output files."""
    cache = _get_project_data_cache()
    if project_name in cache:
        item = cache[project_name]["item"]
        status = item.get("project")
        if status and status not in ("null", "None", ""):
            return status
    return "non-cncf"


def _get_project_urls(project_name: str) -> dict:
    cache = _get_project_data_cache()
    urls = {}
    if project_name in cache:
        item = cache[project_name]["item"]
        if item.get("repo_url"):
            urls["repo_url"] = item["repo_url"]
        if item.get("homepage_url"):
            urls["homepage_url"] = item["homepage_url"]
    return urls



def _determine_lifecycle_stage(
    item_tracker: Optional[dict],
    research_data: Optional[dict],
    tool_frontmatter: Optional[dict] = None,
) -> str:
    """
    Determine the lifecycle stage for a tool page:
    1. 'approved': editorial_lock is True in research YAML or frontmatter.
    2. 'tech_writing': content task is completed in tracker.
    3. 'first_pass': research task is completed or research YAML file exists with data.
    4. 'initial': default initial seed state.
    """
    return determine_lifecycle_stage(
        item_tracker=item_tracker,
        research_data=research_data,
        tool_frontmatter=tool_frontmatter,
    ).value


@lru_cache(maxsize=None)
def _get_tracker_data(week_id_value: str, weeks_dir: str) -> dict:
    tracker_file = Path(weeks_dir) / week_id_value / "tracker.yaml"
    if not tracker_file.exists():
        return {}
    try:
        with tracker_file.open("r", encoding="utf-8") as f:
            raw_tracker_data = yaml.safe_load(f) or {}
        return copy.deepcopy(raw_tracker_data)
    except Exception:
        return {}


def _get_item_tracker(week_id_value: str, project_name: str, item_name: Optional[str] = None) -> Optional[dict]:
    cfg = load_config()
    items = _get_tracker_data(week_id_value, str(cfg.weeks_dir)).get("items", {})
    if project_name in items:
        return copy.deepcopy(items[project_name])
    if item_name and item_name in items:
        return copy.deepcopy(items[item_name])
    sanitized = sanitize_for_filename(project_name)
    sanitized_item = sanitize_for_filename(item_name) if item_name else None
    for k, v in items.items():
        k_san = sanitize_for_filename(k)
        if k_san in (sanitized, sanitized_item):
            return copy.deepcopy(v)
    return None
@lru_cache(maxsize=4)
def _get_releases_cache(releases_dir: str) -> dict:
    from src.pipeline.releases import load_all_releases

    return load_all_releases(Path(releases_dir))


def _extract_existing_date(file_path: Path) -> Optional[str]:
    """Extract existing date from tool page frontmatter if present."""
    if not file_path.exists():
        return None
    try:
        content = file_path.read_text(encoding="utf-8")
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                fm = yaml.safe_load(parts[1]) or {}
                if isinstance(fm, dict) and "date" in fm:
                    return str(fm["date"])
    except Exception:
        pass
    return None


def _is_protected_tool_page(file_path: Path) -> bool:
    """Return True if an existing tool page is marked custom_content or editorial_lock."""
    if not file_path.exists():
        return False
    try:
        content = file_path.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)
        if isinstance(fm, dict):
            return bool(fm.get("custom_content") or fm.get("editorial_lock"))
    except Exception:
        pass
    return False


def generate_tool_page_content(
    project_name: str,
    item: dict,
    week_id_value: str,
    research_file: Optional[Path] = None,
    existing_date: Optional[str] = None,
) -> Optional[str]:
    """Generate Markdown tool page content using Jinja2 template."""
    cfg = load_config()
    letter = letter_from_week_id(week_id_value)
    cncf_status = item.get("project")
    if not cncf_status or str(cncf_status).lower() in ("null", "none", ""):
        cncf_status = "non-cncf"

    front_matter = {
        "title": project_name,
        "project_name": project_name,
        "letter": letter,
        "cncf_status": cncf_status,
        "layout": "single",
        "date": existing_date or datetime.now().isoformat(),
    }

    if item.get("repo_url"):
        front_matter["repo_url"] = item["repo_url"]
    if item.get("homepage_url"):
        front_matter["homepage_url"] = item["homepage_url"]
    if item.get("description"):
        front_matter["description"] = item["description"]

    releases_cache = _get_releases_cache(str(cfg.releases_dir))
    release_entry = releases_cache.get(project_name) or releases_cache.get(
        sanitize_for_filename(project_name)
    )
    if release_entry and release_entry.get("latest_release"):
        latest_rel = str(release_entry["latest_release"])
        front_matter["latest_release"] = latest_rel
        if release_entry.get("repo"):
            from src.pipeline.releases import release_url_for

            front_matter["release_url"] = release_url_for(
                str(release_entry["repo"]),
                latest_rel,
                str(release_entry.get("datasource", "github-releases")),
            )

    item_tracker = _get_item_tracker(week_id_value, project_name, item.get("name"))
    research_data = None

    if research_file and research_file.exists():
        try:
            with research_file.open("r", encoding="utf-8") as f:
                research_data = yaml.safe_load(f)
        except Exception as exc:
            print(f"Error loading research file {research_file}: {exc}")

    stage = _determine_lifecycle_stage(
        item_tracker=item_tracker,
        research_data=research_data,
    )
    front_matter["lifecycle_stage"] = stage
    status_val = "completed" if stage in ("first_pass", "tech_writing", "approved") else "in_progress"
    front_matter["status"] = status_val

    summary = None
    key_features = []
    recent_updates = None
    use_cases = None
    interesting_facts = None
    get_started = None
    related_tools = []

    if research_data:
        summary = research_data.get("summary")
        key_features = research_data.get("key_features", [])
        recent_updates = research_data.get("recent_updates")
        use_cases = research_data.get("use_cases")
        interesting_facts = research_data.get("interesting_facts")
        get_started = research_data.get("get_started")
        related_tools = research_data.get("related_tools", [])

    if not summary:
        summary = item.get("description", "Research for this project is currently in progress.")

    front_matter_yaml = yaml.dump(
        front_matter, default_flow_style=False, allow_unicode=True
    )

    template_file = cfg.templates_dir / "tool_page.md.j2"
    if template_file.exists():
        loader = jinja2.FileSystemLoader(searchpath=str(cfg.templates_dir))
        env = jinja2.Environment(loader=loader, autoescape=False)
        template = env.get_template("tool_page.md.j2")
        return template.render(
            front_matter_yaml=front_matter_yaml,
            letter=letter.lower(),
            project_name=project_name,
            status=status_val,
            summary=summary,
            key_features=key_features,
            recent_updates=recent_updates,
            use_cases=use_cases,
            interesting_facts=interesting_facts,
            get_started=get_started,
            related_tools=related_tools,
        )
    raise FileNotFoundError(f"Template not found at {template_file}")


def generate_single_tool_page(
    research_file_or_name: str | Path,
    week_id: Optional[str] = None,
) -> Optional[Path]:
    """Generate a single Hugo tool page from a research file path or project name."""
    cfg = load_config()
    tools_content_dir = cfg.hugo_tools_dir
    tools_content_dir.mkdir(parents=True, exist_ok=True)

    project_cache = _get_project_data_cache()
    path = Path(research_file_or_name)

    if path.is_file():
        # Derive project_name from research YAML
        try:
            with path.open("r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            project_name = data.get("project_name", path.stem)
        except Exception:
            project_name = path.stem
        research_file = path
        week_id_value = week_id or path.parent.parent.name
    else:
        project_name = str(research_file_or_name)
        sanitized = sanitize_for_filename(project_name)
        week_id_value = week_id or "00-A"
        research_file = cfg.weeks_dir / week_id_value / "research" / f"{sanitized}.yaml"

    info = project_cache.get(project_name, {})
    item = info.get("item", {"name": project_name})
    if "week_id" in info:
        week_id_value = info["week_id"]

    sanitized_name = sanitize_for_filename(project_name)
    output_file = tools_content_dir / f"{sanitized_name}.md"
    if _is_protected_tool_page(output_file):
        print(f"↷ Skipping protected tool page {output_file}")
        return output_file

    existing_date = _extract_existing_date(output_file)

    content = generate_tool_page_content(
        project_name=project_name,
        item=item,
        week_id_value=week_id_value,
        research_file=research_file,
        existing_date=existing_date,
    )
    if not content:
        return None

    if not output_file.exists() or output_file.read_text(encoding="utf-8") != content:
        with output_file.open("w", encoding="utf-8") as f:
            f.write(content)
        print(f"✓ Generated {output_file}")
    return output_file


def generate_tool_pages() -> int:
    """Generate all tool pages from research files and category project items."""
    cfg = load_config()
    tools_content_dir = cfg.hugo_tools_dir
    tools_content_dir.mkdir(parents=True, exist_ok=True)

    project_cache = _get_project_data_cache()

    generated_count = 0
    skipped_count = 0
    seen_sanitized = set()

    for project_name, info in project_cache.items():
        item = info.get("item", {})
        week_id_value = info.get("week_id", "00-A")
        sanitized_name = sanitize_for_filename(project_name)
        if sanitized_name in seen_sanitized:
            continue
        seen_sanitized.add(sanitized_name)

        research_file = cfg.weeks_dir / week_id_value / "research" / f"{sanitized_name}.yaml"
        # If research YAML exists with a preferred project_name casing, use it
        if research_file.exists():
            try:
                with research_file.open("r", encoding="utf-8") as rf:
                    res_yaml = yaml.safe_load(rf)
                    if isinstance(res_yaml, dict) and "project_name" in res_yaml:
                        project_name = res_yaml["project_name"]
            except Exception:
                pass

        output_file = tools_content_dir / f"{sanitized_name}.md"
        if _is_protected_tool_page(output_file):
            skipped_count += 1
            continue

        existing_date = _extract_existing_date(output_file)

        try:
            content = generate_tool_page_content(
                project_name=project_name,
                item=item,
                week_id_value=week_id_value,
                research_file=research_file,
                existing_date=existing_date,
            )
            if content:
                if not output_file.exists() or output_file.read_text(encoding="utf-8") != content:
                    with output_file.open("w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"✓ Generated {output_file}")
                generated_count += 1
            else:
                skipped_count += 1
        except Exception as exc:
            print(f"Error generating tool page for {project_name}: {exc}")
            skipped_count += 1

    print(f"\nGenerated: {generated_count} tool pages")
    print(f"Skipped: {skipped_count} tool pages")
    return generated_count


if __name__ == "__main__":
    generate_tool_pages()


