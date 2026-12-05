from src.logger import get_logger

import yaml
from pathlib import Path
from src.config import load_config

def _get_overlay_data() -> dict:
    config = load_config()
    overlay_path = config.data_dir / "overlay" / "overlay.yaml"
    if overlay_path.exists():
        with open(overlay_path, 'r') as f:
            return yaml.safe_load(f) or {}
    return {}


logger = get_logger(__name__)

def make_path(c: str, s: str) -> str:
    """
    This function sanitize a category and subcategory name to make it a viable folder name
    """
    return (c + "_" + s).lower() \
        .replace(" & ", "_") \
        .replace(" ", "_") \
        .replace("_-", "") \
        .replace(",", "") \
        .replace("/", "_")

def _is_valid_item(item: dict) -> bool:
    """
    This function checks if an item is valid (not archived and has a repo_url)
    """
    return item.get('project') != 'archived' and item.get('repo_url') is not None

def _get_featured_priority(item: dict) -> tuple:
    """
    This function returns a priority tuple for featured selection.
    Priority: graduated > incubating > sandbox (alphabetically within same status)
    """
    project_status = item.get('project')
    if project_status is None:
        project_status = 'sandbox'
    project_status = project_status.lower()
    
    status_priority = {
        'graduated': 0,
        'incubating': 1,
        'sandbox': 2
    }
    
    priority = status_priority.get(project_status, 3)
    name = item.get('name', '')
    
    return (priority, name)

def _prepare_item_for_output(item: dict, is_featured: bool = False, overlay_data: dict = None) -> dict:
    """
    This function prepares an item for YAML output, adding featured flag and description.
    """
    output_item = {
        'name': item.get('name'),
        'repo_url': item.get('repo_url'),
        'homepage_url': item.get('homepage_url'),
        'project': item.get('project'),
        'featured': is_featured
    }
    
    # Add optional fields if they exist
    if item.get('logo'):
        output_item['logo'] = item.get('logo')
    if item.get('description'):
        output_item['description'] = item.get('description')
    if item.get('twitter'):
        output_item['twitter'] = item.get('twitter')
    if item.get('crunchbase'):
        output_item['crunchbase'] = item.get('crunchbase')

    if overlay_data and item.get('name') in overlay_data:
        for k, v in overlay_data[item.get('name')].items():
            output_item[k] = v
    
    return output_item

def get_items_without_repo_url(landscape: list) -> list:
    """
    This function returns a list of all items in the landscape that do not have a repo_url
    """
    return sorted([
        item['name']
        for c in landscape
        for sub in (c.get('subcategories') or [])
        for item in (sub.get('items') or [])
        if item.get('repo_url') is None
    ])

def get_only_letter(x: str, landscape: list) -> dict:
    """
    This function gets the letter we want, not best performance but does the job
    """
    logger.info(f"Filtering landscape data for letter {x}")
    return {
        make_path(c['name'], sub['name']): [
            item for item in (sub.get('items') or []) if item['name'].startswith(x) and _is_valid_item(item)
        ]
        for c in landscape for sub in (c.get('subcategories') or [])
    }

def get_tasks_for_letter(x: str, landscape: list) -> list:
    """
    This function returns a list of tasks (items) for a specific letter
    """
    logger.info(f"Getting tasks for letter {x}")
    tasks = []
    for c in landscape:
        for sub in (c.get('subcategories') or []):
            for item in (sub.get('items') or []):
                if item['name'].startswith(x) and _is_valid_item(item):
                    tasks.append(item['name'])
    return sorted(tasks)

def get_categories(landscape: list) -> dict:
    """
    This function gets the categories from the landscape data
    """
    logger.info("Getting categories from landscape data")
    return {
        c['name']: {
            sub['name']: make_path(c['name'], sub['name'])
            for sub in (c.get('subcategories') or [])
        }
        for c in landscape
    }

def get_items(landscape: list) -> dict:
    """
    This function gets the items from the landscape data
    """
    logger.info("Getting items from landscape data")
    return {
        c['name']: {
            sub['name']: [
                item['name'] for item in (sub.get('items') or []) if _is_valid_item(item)
            ]
            for sub in (c.get('subcategories') or [])
        }
        for c in landscape
    }

def get_all_categories(landscape: list) -> list:
    """
    This function gets all the categories from the landscape data
    """
    logger.info("Getting all categories from landscape data")
    return [{
        'category': c['name'],
        'subcategories': [{
            'subcategory': sub['name'],
            'path': make_path(c['name'], sub['name']),
            'items': [
                item['name'] for item in (sub.get('items') or []) if _is_valid_item(item)
            ]
        } for sub in (c.get('subcategories') or [])]
    } for c in landscape]

def get_stats_per_category(landscape: list) -> dict:
    """
    This function gets the stats per category from the landscape data
    """
    logger.info("Getting stats per category from landscape data")
    return {c['name']: len((c.get('subcategories') or [])) for c in landscape}

def get_stats_per_category_per_week(landscape: list) -> dict:
    """
    This function gets the stats per category per week from the landscape data
    """
    logger.info("Getting stats per category per week from landscape data")
    stats_per_category = {c['name']: len((c.get('subcategories') or [])) for c in landscape}
    return {
        f"week_{str(index).zfill(2)}_{chr(letter)}": stats_per_category.copy()
        for index, letter in enumerate(range(ord('A'), ord('Z') + 1))
    }

def get_stats_by_status(landscape: list) -> dict:
    """
    This function gets the stats by status from the landscape data
    """
    logger.info("Getting stats by status from landscape data")
    stats = {}
    for c in landscape:
        for sub in (c.get('subcategories') or []):
            for item in (sub.get('items') or []):
                if not _is_valid_item(item):
                    continue
                status = item.get('project')
                if status:
                    stats[status] = stats.get(status, 0) + 1
    return stats

def get_landscape_by_letter(landscape: list) -> dict:
    """
    This function processes the landscape once and returns data for all letters.
    Returns a dict { 'A': {'partial': {...}, 'tasks': [...]}, ... }
    Includes featured flag (top 6 items per category based on CNCF status).
    """
    logger.info("Indexing landscape data by letter")
    index = {}
    overlay_data = _get_overlay_data()

    # Initialize index for all letters A-Z
    for letter_code in range(ord('A'), ord('Z') + 1):
        letter = chr(letter_code)
        index[letter] = {
            'partial': {},
            'tasks': []
        }

    # Pre-calculate all paths
    all_paths = [
        make_path(c['name'], sub['name'])
        for c in landscape for sub in (c.get('subcategories') or [])
    ]

    # Iterate landscape once, collecting by letter and path
    for c in landscape:
        for sub in (c.get('subcategories') or []):
            path = make_path(c['name'], sub['name'])
            # Group items by first letter
            items_by_letter = {}
            for item in (sub.get('items') or []):
                if _is_valid_item(item):
                    name = item['name']
                    if not name:
                        continue
                    first_char = name[0]
                    if 'A' <= first_char <= 'Z':
                        if first_char not in items_by_letter:
                            items_by_letter[first_char] = []
                        items_by_letter[first_char].append(item)
            
            # For each letter, sort items and mark top 6 as featured
            for letter, letter_items in items_by_letter.items():
                # Sort by featured priority (status then alphabetically)
                sorted_items = sorted(letter_items, key=_get_featured_priority)
                
                # Mark top 6 as featured
                for idx, item in enumerate(sorted_items):
                    is_featured = idx < 6
                    prepared_item = _prepare_item_for_output(item, is_featured, overlay_data)

                    if path not in index[letter]['partial']:
                        index[letter]['partial'][path] = []

                    index[letter]['partial'][path].append(prepared_item)
                    index[letter]['tasks'].append(item['name'])

    # Sort tasks
    for letter in index:
        index[letter]['tasks'].sort()

    return index

def _parse_frontmatter(md_path: Path) -> dict:
    """Parse YAML frontmatter from a Markdown file; return empty dict if absent or invalid."""
    try:
        text = md_path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            return {}
        parts = text.split("---", 2)
        if len(parts) < 3:
            return {}
        data = yaml.safe_load(parts[1])
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _scan_blog_post_statuses(posts_dir: Path) -> dict:
    """Derive per-letter blog post status ('completed' or 'in_progress') from Hugo posts."""
    statuses: dict[str, str] = {}
    if not posts_dir.exists():
        return statuses

    for post_path in sorted(posts_dir.glob("*.md")):
        if post_path.name == "_index.md":
            continue
        fm = _parse_frontmatter(post_path)
        raw_letter = fm.get("letter")
        if raw_letter is False:
            letter = "N"
        elif raw_letter is True:
            letter = "Y"
        elif isinstance(raw_letter, str):
            letter = raw_letter.strip().upper()
        else:
            continue

        if len(letter) != 1 or not ("A" <= letter <= "Z"):
            continue

        is_published = fm.get("draft") is False
        if is_published:
            statuses[letter] = "completed"
        elif letter not in statuses:
            statuses[letter] = "in_progress"

    return statuses


def _item_slug_candidates(name: str) -> tuple:
    """Return possible sanitized filename slugs for a project name."""
    from src.tracker.lifecycle import sanitize_for_filename

    s1 = sanitize_for_filename(name)
    s2 = (
        name.lower()
        .replace(" ", "_")
        .replace("&", "and")
        .replace("/", "_")
        .replace(".", "_")
        .replace(",", "")
    )
    return (s1,) if s1 == s2 else (s1, s2)


def _is_tool_content_completed(tools_dir: Path, slugs: tuple) -> bool:
    """Return True if a Hugo tool page exists and is past the initial placeholder stage."""
    if not tools_dir.exists():
        return False
    for slug in slugs:
        tool_path = tools_dir / f"{slug}.md"
        if not tool_path.exists():
            continue
        fm = _parse_frontmatter(tool_path)
        if fm.get("status") == "completed" or fm.get("lifecycle_stage") in (
            "first_pass",
            "tech_writing",
            "approved",
        ):
            return True
    return False


def _empty_letter_progress(letter: str, index: int, period_str: str, bp_status: str = "pending") -> dict:
    """Return zeroed progress metrics for a week letter without tracker items."""
    return {
        'letter': letter,
        'week_index': index,
        'period_weeks': period_str,
        'total_items': 0,
        'research_completed': 0,
        'content_completed': 0,
        'blog_post_status': bp_status,
        'completed_tasks': 0,
        'total_tasks': 0,
        'completion_percentage': 0.0,
    }


def get_workflow_stats(landscape: list, config=None) -> dict:
    """
    Returns aggregated statistics about tools, CNCF statuses, categories,
    and A-Z research/workflow progress derived from repository artifacts.
    """
    logger.info("Gathering workflow statistics...")
    from src.tracker import get_tracker

    cfg = config if config is not None else load_config()
    status_counts = get_stats_by_status(landscape)

    # Category tool counts
    category_counts = {}
    total_tools = 0
    for c in landscape:
        cat_name = c['name']
        cat_tools = 0
        for sub in (c.get('subcategories') or []):
            for item in (sub.get('items') or []):
                if _is_valid_item(item):
                    cat_tools += 1
                    total_tools += 1
        if cat_tools > 0:
            category_counts[cat_name] = cat_tools

    tracker = get_tracker(config=cfg)
    disk_blog_statuses = _scan_blog_post_statuses(cfg.hugo_posts_dir)
    letter_progress = []
    overall_completed = 0
    overall_total = 0
    completed_blog_posts = 0

    for letter_code in range(ord('A'), ord('Z') + 1):
        letter = chr(letter_code)
        index = letter_code - ord('A')
        week_start = index * 2 + 1
        week_end = index * 2 + 2
        period_str = f"Weeks {week_start}-{week_end}"
        week_id = f"{index:02d}-{letter}"
        research_dir = cfg.weeks_dir / week_id / "research"
        disk_bp_status = disk_blog_statuses.get(letter)

        if tracker.tracker_exists(letter):
            try:
                t = tracker.load_tracker(letter)
                active_items = [
                    (name, item) for name, item in t.items.items() if not item.removed
                ]
                res_done = 0
                content_done = 0
                for name, item in active_items:
                    slugs = _item_slug_candidates(name)
                    has_research_file = research_dir.exists() and any(
                        (research_dir / f"{slug}.yaml").exists() for slug in slugs
                    )
                    if has_research_file or (
                        item.get('research') and item['research'].status == 'completed'
                    ):
                        res_done += 1
                    if _is_tool_content_completed(cfg.hugo_tools_dir, slugs) or (
                        item.get('content') and item['content'].status == 'completed'
                    ):
                        content_done += 1

                bp_status = disk_bp_status
                if bp_status is None:
                    bp_status = 'pending'
                    if t.week_tasks and t.week_tasks.tasks.get('blog_post'):
                        bp_status = t.week_tasks.tasks['blog_post'].status
                if bp_status == 'completed':
                    completed_blog_posts += 1

                item_count = len(active_items)
                completed_tasks = res_done + content_done + (1 if bp_status == 'completed' else 0)
                total_tasks = 2 * item_count + (1 if item_count > 0 else 0)
                completion_pct = (
                    round((completed_tasks / total_tasks) * 100, 1) if total_tasks > 0 else 0.0
                )
                overall_completed += completed_tasks
                overall_total += total_tasks

                letter_progress.append({
                    'letter': letter,
                    'week_index': index,
                    'period_weeks': period_str,
                    'total_items': item_count,
                    'research_completed': res_done,
                    'content_completed': content_done,
                    'blog_post_status': bp_status,
                    'completed_tasks': completed_tasks,
                    'total_tasks': total_tasks,
                    'completion_percentage': completion_pct,
                })
            except Exception as e:
                logger.warning(f"Could not load tracker stats for letter {letter}: {e}")
                bp_status = disk_bp_status or 'pending'
                if bp_status == 'completed':
                    completed_blog_posts += 1
                letter_progress.append(
                    _empty_letter_progress(letter, index, period_str, bp_status=bp_status)
                )
        else:
            bp_status = disk_bp_status or 'pending'
            if bp_status == 'completed':
                completed_blog_posts += 1
            letter_progress.append(
                _empty_letter_progress(letter, index, period_str, bp_status=bp_status)
            )

    overall_pct = round((overall_completed / overall_total * 100), 1) if overall_total > 0 else 0.0

    return {
        'summary': {
            'total_tools': total_tools,
            'total_categories': len(category_counts),
            'overall_completed_tasks': overall_completed,
            'overall_total_tasks': overall_total,
            'overall_completion_percentage': overall_pct,
            'completed_blog_posts': completed_blog_posts,
            'total_blog_posts': 26,
        },
        'status_counts': status_counts,
        'category_counts': category_counts,
        'letter_progress': letter_progress
    }
