"""Tests ensuring tool_pages generator preserves custom_content and editorial_lock pages."""

from pathlib import Path
from unittest.mock import MagicMock, patch

from src.pipeline.tool_pages import generate_single_tool_page, generate_tool_pages


def _setup_mock_repo(tmp_path: Path):
    """Create minimal week/category/research/tools structure inside tmp_path."""
    weeks_dir = tmp_path / "data" / "weeks"
    week_dir = weeks_dir / "00-A"
    categories_dir = week_dir / "categories"
    research_dir = week_dir / "research"
    tools_dir = tmp_path / "website" / "content" / "tools"
    templates_dir = Path(__file__).resolve().parent.parent / "src" / "templates"

    categories_dir.mkdir(parents=True)
    research_dir.mkdir(parents=True)
    tools_dir.mkdir(parents=True)

    (categories_dir / "cat.yaml").write_text(
        "- name: CustomTool\n"
        "  project: sandbox\n"
        "  repo_url: https://github.com/example/custom\n"
        "  homepage_url: https://custom.example.com\n"
        "- name: LockedTool\n"
        "  project: incubating\n"
        "  repo_url: https://github.com/example/locked\n"
        "  homepage_url: https://locked.example.com\n"
        "- name: NormalTool\n"
        "  project: graduated\n"
        "  repo_url: https://github.com/example/normal\n"
        "  homepage_url: https://normal.example.com\n",
        encoding="utf-8",
    )

    for slug, name in [
        ("customtool", "CustomTool"),
        ("lockedtool", "LockedTool"),
        ("normaltool", "NormalTool"),
    ]:
        (research_dir / f"{slug}.yaml").write_text(
            f"project_name: {name}\n"
            f"summary: Generated summary for {name}.\n"
            f"key_features:\n"
            f"  - Feature A\n"
            f"recent_updates: Update A\n"
            f"use_cases: Use case A\n",
            encoding="utf-8",
        )

    custom_content = (
        "---\n"
        "title: CustomTool\n"
        "project_name: CustomTool\n"
        "letter: A\n"
        "lifecycle_stage: tech_writing\n"
        "custom_content: true\n"
        "status: completed\n"
        "---\n\n"
        "## Hand-Crafted Content\n\nDo not overwrite me.\n"
    )
    locked_content = (
        "---\n"
        "title: LockedTool\n"
        "project_name: LockedTool\n"
        "letter: A\n"
        "lifecycle_stage: approved\n"
        "editorial_lock: true\n"
        "status: completed\n"
        "---\n\n"
        "## Editorially Locked Content\n\nDo not overwrite me either.\n"
    )
    normal_content = (
        "---\n"
        "title: NormalTool\n"
        "project_name: NormalTool\n"
        "letter: A\n"
        "lifecycle_stage: first_pass\n"
        "status: completed\n"
        "---\n\n"
        "## Old Auto-Generated Content\n"
    )

    (tools_dir / "customtool.md").write_text(custom_content, encoding="utf-8")
    (tools_dir / "lockedtool.md").write_text(locked_content, encoding="utf-8")
    (tools_dir / "normaltool.md").write_text(normal_content, encoding="utf-8")

    cfg = MagicMock()
    cfg.weeks_dir = weeks_dir
    cfg.hugo_tools_dir = tools_dir
    cfg.templates_dir = templates_dir
    return cfg, research_dir, tools_dir, custom_content, locked_content


def test_generate_tool_pages_preserves_custom_and_locked(tmp_path: Path):
    from src.pipeline import tool_pages

    cfg, _, tools_dir, custom_content, locked_content = _setup_mock_repo(tmp_path)
    tool_pages._get_project_data_cache.cache_clear()
    tool_pages._get_tracker_data.cache_clear()

    with patch("src.pipeline.tool_pages.load_config", return_value=cfg):
        generate_tool_pages()

    tool_pages._get_project_data_cache.cache_clear()
    tool_pages._get_tracker_data.cache_clear()

    assert (tools_dir / "customtool.md").read_text(encoding="utf-8") == custom_content
    assert (tools_dir / "lockedtool.md").read_text(encoding="utf-8") == locked_content
    normal_text = (tools_dir / "normaltool.md").read_text(encoding="utf-8")
    assert "Generated summary for NormalTool." in normal_text
    assert "## Old Auto-Generated Content" not in normal_text


def test_generate_single_tool_page_preserves_custom_and_locked(tmp_path: Path):
    from src.pipeline import tool_pages

    cfg, research_dir, tools_dir, custom_content, locked_content = _setup_mock_repo(tmp_path)
    tool_pages._get_project_data_cache.cache_clear()
    tool_pages._get_tracker_data.cache_clear()

    with patch("src.pipeline.tool_pages.load_config", return_value=cfg):
        generate_single_tool_page(research_dir / "customtool.yaml", week_id="00-A")
        generate_single_tool_page(research_dir / "lockedtool.yaml", week_id="00-A")
        generate_single_tool_page(research_dir / "normaltool.yaml", week_id="00-A")

    tool_pages._get_project_data_cache.cache_clear()
    tool_pages._get_tracker_data.cache_clear()

    assert (tools_dir / "customtool.md").read_text(encoding="utf-8") == custom_content
    assert (tools_dir / "lockedtool.md").read_text(encoding="utf-8") == locked_content
    normal_text = (tools_dir / "normaltool.md").read_text(encoding="utf-8")
    assert "Generated summary for NormalTool." in normal_text
