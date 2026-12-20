from datetime import datetime, timezone
from unittest.mock import patch
import yaml

from src.pipeline.load import build_changelog
from src.pipeline.runner import run_etl

def test_build_changelog_new(tmp_path):
    output_dir = tmp_path
    old_items = {}
    new_items = {
        "Tool A": {"name": "Tool A", "repo_url": "https://github.com/example/tool-a"},
        "Tool B": {"name": "Tool B"}
    }

    build_changelog(old_items, new_items, str(output_dir))

    changelog_path = output_dir / "changelog.md"
    assert changelog_path.exists()

    content = changelog_path.read_text()
    assert content.startswith("# Data Update Changelog")
    assert "### 🚀 Added Tools" in content
    assert "- **Tool A** ([Repo](https://github.com/example/tool-a))" in content
    assert "- **Tool B**" in content


def test_build_changelog_prepend(tmp_path):
    output_dir = tmp_path
    changelog_path = output_dir / "changelog.md"

    initial_content = """# Data Update Changelog

## [2026-01-01] Data Update

### 🚀 Added Tools

- **Old Tool** ([Repo](https://github.com/example/old-tool))
"""
    changelog_path.write_text(initial_content)

    old_items = {
        "Tool X": {"name": "Tool X", "project": "sandbox"}
    }
    new_items = {
        "Tool X": {"name": "Tool X", "project": "incubating"},
        "Tool Y": {"name": "Tool Y"}
    }

    build_changelog(old_items, new_items, str(output_dir))

    content = changelog_path.read_text()
    assert content.startswith("# Data Update Changelog")
    assert "## [" in content
    assert "### 🚀 Added Tools" in content
    assert "- **Tool Y**" in content
    assert "### 🔄 Updated Tools" in content
    assert "- **Tool X**: Status changed from **sandbox** to **incubating**" in content
    assert "## [2026-01-01] Data Update" in content
    assert "- **Old Tool**" in content

    # Check order: new update comes before old update
    new_pos = content.find("Tool Y")
    old_pos = content.find("Old Tool")
    assert new_pos < old_pos


def test_build_changelog_no_changes(tmp_path):
    output_dir = tmp_path
    old_items = {"Tool A": {"name": "Tool A", "project": "sandbox"}}
    new_items = {"Tool A": {"name": "Tool A", "project": "sandbox"}}

    result = build_changelog(old_items, new_items, str(output_dir))

    assert result is None
    changelog_path = output_dir / "changelog.md"
    assert not changelog_path.exists()


def test_build_changelog_same_day_replaces_existing_entry(tmp_path):
    output_dir = tmp_path
    changelog_path = output_dir / "changelog.md"
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    changelog_path.write_text(
        f"""# Data Update Changelog

## [{today_str}] Data Update

### 🚀 Added Tools

- **Stale Same Day Tool**

## [2026-01-01] Data Update

### 🚀 Added Tools

- **Historical Tool**
""",
        encoding="utf-8",
    )

    old_items = {"Tool A": {"name": "Tool A", "project": "sandbox"}}
    new_items = {
        "Tool A": {"name": "Tool A", "project": "sandbox"},
        "Fresh Tool": {"name": "Fresh Tool", "repo_url": "https://github.com/example/fresh"},
    }

    entry = build_changelog(old_items, new_items, str(output_dir))
    assert entry is not None

    content = changelog_path.read_text(encoding="utf-8")
    assert content.count(f"## [{today_str}] Data Update") == 1
    assert "Stale Same Day Tool" not in content
    assert "**Fresh Tool**" in content
    assert "## [2026-01-01] Data Update" in content
    assert "**Historical Tool**" in content


def test_run_etl_cleans_stale_categories_no_repeat_diff(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    landscape_path = tmp_path / "landscape.yml"

    def write_landscape(include_b: bool):
        sub2_items = (
            [
                {
                    "name": "BetaTool",
                    "repo_url": "https://github.com/example/beta",
                    "project": "sandbox",
                }
            ]
            if include_b
            else []
        )
        landscape = {
            "landscape": [
                {
                    "name": "Category 1",
                    "subcategories": [
                        {
                            "name": "Subcategory 1",
                            "items": [
                                {
                                    "name": "AlphaTool",
                                    "repo_url": "https://github.com/example/alpha",
                                    "project": "graduated",
                                }
                            ],
                        }
                    ],
                },
                {
                    "name": "Category 2",
                    "subcategories": [
                        {
                            "name": "Subcategory 2",
                            "items": sub2_items,
                        }
                    ],
                },
            ]
        }
        landscape_path.write_text(yaml.safe_dump(landscape), encoding="utf-8")

    with patch("src.pipeline.runner.generate_letter_pages", return_value=None):
        # Run 1: AlphaTool + BetaTool
        write_landscape(include_b=True)
        run_etl(input_path=str(landscape_path), output_dir=str(data_dir))

        beta_cat = data_dir / "weeks" / "01-B" / "categories" / "category_2_subcategory_2.yaml"
        assert beta_cat.exists()

        # Run 2: BetaTool removed -> stale category deleted, BetaTool logged once
        write_landscape(include_b=False)
        run_etl(input_path=str(landscape_path), output_dir=str(data_dir))

        assert not beta_cat.exists()
        changelog_path = data_dir / "changelog.md"
        assert changelog_path.exists()
        content_after_run2 = changelog_path.read_text(encoding="utf-8")
        assert content_after_run2.count("- **BetaTool**") == 1

        # Run 3: Same reduced landscape -> no new changelog entry, no repeat
        changelog_path.unlink()
        run_etl(input_path=str(landscape_path), output_dir=str(data_dir))
        assert not changelog_path.exists()
