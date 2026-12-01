import pytest
import yaml
from pydantic import ValidationError

from src.config import Config
from src.pipeline.stats import refresh_workflow_stats
from src.pipeline.transform import get_workflow_stats
from src.tracker.models import WeekTracker


def test_week_tracker_rejects_extra_top_level_keys():
    """WeekTracker must reject stray top-level keys like misplaced blog_post."""
    with pytest.raises(ValidationError):
        WeekTracker.model_validate({
            "items": {},
            "week_tasks": {"tasks": {}},
            "metadata": {"week_letter": "D"},
            "blog_post": {"status": "in_progress"},
        })


def _seed_tracker(week_dir, items):
    week_dir.mkdir(parents=True, exist_ok=True)
    tracker_data = {
        "items": {
            name: {
                "tasks": {
                    "research": {"status": "pending"},
                    "content": {"status": "pending"},
                },
                "removed": False,
            }
            for name in items
        },
        "week_tasks": {
            "tasks": {
                "blog_post": {"status": "pending"},
            }
        },
        "metadata": {},
    }
    (week_dir / "tracker.yaml").write_text(yaml.safe_dump(tracker_data), encoding="utf-8")


def test_get_workflow_stats_derives_progress_from_disk(tmp_path):
    """Research, content, and blog post status are derived from disk even when tracker says pending."""
    cfg = Config(tmp_path)
    tools_dir = cfg.hugo_tools_dir
    posts_dir = cfg.hugo_posts_dir
    tools_dir.mkdir(parents=True, exist_ok=True)
    posts_dir.mkdir(parents=True, exist_ok=True)

    # Letter A (00-A): 1 research file, 1 completed tool page, published post (draft: false)
    week_a = cfg.weeks_dir / "00-A"
    _seed_tracker(week_a, ["Alpha"])
    (week_a / "research").mkdir()
    (week_a / "research" / "alpha.yaml").write_text("project_name: Alpha\n", encoding="utf-8")
    (tools_dir / "alpha.md").write_text(
        "---\ntitle: Alpha\nstatus: completed\nlifecycle_stage: first_pass\n---\n",
        encoding="utf-8",
    )
    (posts_dir / "2027-A.md").write_text(
        '---\ntitle: "A"\ndate: 2027-01-01T00:00:00Z\ndraft: false\nletter: "A"\n---\n',
        encoding="utf-8",
    )

    # Letter B (01-B): 1 research file, placeholder tool page, draft post (draft: true)
    week_b = cfg.weeks_dir / "01-B"
    _seed_tracker(week_b, ["Beta"])
    (week_b / "research").mkdir()
    (week_b / "research" / "beta.yaml").write_text("project_name: Beta\n", encoding="utf-8")
    (tools_dir / "beta.md").write_text(
        "---\ntitle: Beta\nstatus: in_progress\nlifecycle_stage: initial\n---\n",
        encoding="utf-8",
    )
    (posts_dir / "2027-B.md").write_text(
        '---\ntitle: "B"\ndate: 2027-01-15T00:00:00Z\ndraft: true\nletter: "B"\n---\n',
        encoding="utf-8",
    )

    # Letter C (02-C): nothing completed, no post
    week_c = cfg.weeks_dir / "02-C"
    _seed_tracker(week_c, ["Gamma"])

    stats = get_workflow_stats([], config=cfg)
    by_letter = {row["letter"]: row for row in stats["letter_progress"]}

    assert by_letter["A"]["research_completed"] == 1
    assert by_letter["A"]["content_completed"] == 1
    assert by_letter["A"]["blog_post_status"] == "completed"
    assert by_letter["A"]["completed_tasks"] == 3
    assert by_letter["A"]["total_tasks"] == 3
    assert by_letter["A"]["completion_percentage"] == 100.0

    assert by_letter["B"]["research_completed"] == 1
    assert by_letter["B"]["content_completed"] == 0
    assert by_letter["B"]["blog_post_status"] == "in_progress"
    assert by_letter["B"]["completed_tasks"] == 1
    assert by_letter["B"]["total_tasks"] == 3

    assert by_letter["C"]["research_completed"] == 0
    assert by_letter["C"]["content_completed"] == 0
    assert by_letter["C"]["blog_post_status"] == "pending"
    assert stats["summary"]["completed_blog_posts"] == 1


def test_refresh_workflow_stats_preserves_landscape_counts(tmp_path):
    """Offline refresh preserves existing ETL category/status counts while updating letter progress."""
    cfg = Config(tmp_path)
    cfg.stats_dir.mkdir(parents=True, exist_ok=True)
    (cfg.stats_dir / "workflow_stats.yaml").write_text(
        yaml.safe_dump({
            "summary": {"total_tools": 999, "total_categories": 13},
            "status_counts": {"graduated": 30},
            "category_counts": {"Runtime": 70},
            "letter_progress": [],
        }),
        encoding="utf-8",
    )

    week_d = cfg.weeks_dir / "03-D"
    _seed_tracker(week_d, ["Dapr"])
    cfg.hugo_posts_dir.mkdir(parents=True, exist_ok=True)
    (cfg.hugo_posts_dir / "2027-D.md").write_text(
        '---\ntitle: "D"\ndate: 2027-02-15T00:00:00Z\ndraft: true\nletter: "D"\n---\n',
        encoding="utf-8",
    )

    refreshed = refresh_workflow_stats(config=cfg)
    assert refreshed["summary"]["total_tools"] == 999
    assert refreshed["summary"]["total_categories"] == 13
    assert refreshed["status_counts"] == {"graduated": 30}
    assert refreshed["category_counts"] == {"Runtime": 70}
    by_letter = {row["letter"]: row for row in refreshed["letter_progress"]}
    assert by_letter["D"]["blog_post_status"] == "in_progress"
