from pathlib import Path

import yaml

from src.pipeline.pr_summary import (
    build_pr_summary,
    extract_latest_changelog,
    format_rotation_section,
)


def _make_git_runner(responses: dict[tuple[str, ...], str]):
    def runner(args: list[str], cwd: Path) -> str:
        return responses.get(tuple(args), "")

    return runner


def _base_env(tmp_path: Path) -> dict[str, str]:
    return {
        "GITHUB_SERVER_URL": "https://github.com",
        "GITHUB_REPOSITORY": "mekitmedia/cncf-landscape-a-to-z",
        "GITHUB_RUN_ID": "12345",
        "GITHUB_EVENT_NAME": "schedule",
        "GITHUB_OUTPUT": str(tmp_path / "github_output"),
        "GITHUB_STEP_SUMMARY": str(tmp_path / "step_summary.md"),
    }


def test_extract_latest_changelog_multiple_entries():
    changelog = (
        "# Changelog\n\n"
        "## [2026-12-21] Data Update\n\n"
        "### Added Tools\n"
        "- **NewTool**\n\n"
        "## [2026-12-14] Data Update\n\n"
        "### Added Tools\n"
        "- **OldTool**\n"
    )
    latest = extract_latest_changelog(changelog)
    assert "## [2026-12-21] Data Update" in latest
    assert "**NewTool**" in latest
    assert "2026-12-14" not in latest
    assert "OldTool" not in latest


def test_extract_latest_changelog_single_entry_and_empty():
    single = "## [2026-12-21] Data Update\n- **OnlyTool**\n"
    assert extract_latest_changelog(single) == single.strip()
    assert extract_latest_changelog("# Changelog\n\nNo entries yet.\n") == ""


def test_format_rotation_section():
    md = format_rotation_section(
        {
            "letter": "A",
            "data_key": "00-A",
            "period_start_week": 1,
            "period_end_week": 2,
        }
    )
    assert "## 🔄 Bi-Weekly Letter Rotation" in md
    assert "**A** (`00-A`, Weeks 1-2)" in md
    assert "Merging this PR triggers the site build and deploys the rotated letter." in md


def test_build_pr_summary_no_changes(tmp_path: Path):
    env = _base_env(tmp_path)
    pr_body = tmp_path / "pr_body.md"
    git_runner = _make_git_runner({})

    has_changes = build_pr_summary(
        repo_root=tmp_path,
        pr_body_path=pr_body,
        env=env,
        git_runner=git_runner,
    )

    assert has_changes is False
    assert not pr_body.exists()
    assert Path(env["GITHUB_OUTPUT"]).read_text(encoding="utf-8") == "has_changes=false\n"
    summary = Path(env["GITHUB_STEP_SUMMARY"]).read_text(encoding="utf-8")
    assert "No data or letter changes were detected." in summary


def test_build_pr_summary_rotation_only(tmp_path: Path):
    rotation_file = tmp_path / "data" / "rotation.yaml"
    rotation_file.parent.mkdir(parents=True)
    rotation_file.write_text(
        yaml.safe_dump(
            {
                "letter": "A",
                "index": 0,
                "data_key": "00-A",
                "period_start_week": 1,
                "period_end_week": 2,
                "iso_year": 2027,
                "next_rotation_date": "2027-01-18",
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )

    env = _base_env(tmp_path)
    pr_body = tmp_path / "pr_body.md"
    git_runner = _make_git_runner(
        {
            ("status", "--porcelain", "--", "data/", "website/content/letters/"): " M data/rotation.yaml\n",
            ("status", "--porcelain", "--", "data/rotation.yaml"): " M data/rotation.yaml\n",
            ("status", "--short", "--", "data/", "website/content/letters/"): " M data/rotation.yaml\n",
            ("diff", "--stat", "--", "data/", "website/content/letters/"): " data/rotation.yaml | 4 ++--\n",
        }
    )

    has_changes = build_pr_summary(
        repo_root=tmp_path,
        pr_body_path=pr_body,
        env=env,
        git_runner=git_runner,
    )

    assert has_changes is True
    assert Path(env["GITHUB_OUTPUT"]).read_text(encoding="utf-8") == "has_changes=true\n"
    body_text = pr_body.read_text(encoding="utf-8")
    assert "https://github.com/mekitmedia/cncf-landscape-a-to-z/actions/runs/12345" in body_text
    assert "Trigger: `schedule`" in body_text
    assert "## 🔄 Bi-Weekly Letter Rotation" in body_text
    assert "**A** (`00-A`, Weeks 1-2)" in body_text
    assert "Data Update Changelog" not in body_text

    summary = Path(env["GITHUB_STEP_SUMMARY"]).read_text(encoding="utf-8")
    assert "## 🔄 Bi-Weekly Letter Rotation" in summary
    assert "### Changed files" in summary
    assert " M data/rotation.yaml" in summary
    assert "### Change stats" in summary


def test_build_pr_summary_changelog_only(tmp_path: Path):
    changelog_file = tmp_path / "data" / "changelog.md"
    changelog_file.parent.mkdir(parents=True)
    changelog_file.write_text(
        "# Changelog\n\n"
        "## [2026-12-21] Data Update\n"
        "- **LatestTool**\n\n"
        "## [2026-12-14] Data Update\n"
        "- **OlderTool**\n",
        encoding="utf-8",
    )

    env = _base_env(tmp_path)
    pr_body = tmp_path / "pr_body.md"
    git_runner = _make_git_runner(
        {
            ("status", "--porcelain", "--", "data/", "website/content/letters/"): " M data/changelog.md\n",
            ("status", "--porcelain", "--", "data/changelog.md"): " M data/changelog.md\n",
            ("status", "--short", "--", "data/", "website/content/letters/"): " M data/changelog.md\n",
            ("diff", "--stat", "--", "data/", "website/content/letters/"): " data/changelog.md | 2 ++\n",
        }
    )

    has_changes = build_pr_summary(
        repo_root=tmp_path,
        pr_body_path=pr_body,
        env=env,
        git_runner=git_runner,
    )

    assert has_changes is True
    body_text = pr_body.read_text(encoding="utf-8")
    assert "Bi-Weekly Letter Rotation" not in body_text
    assert "# Data Update Changelog" in body_text
    assert "**LatestTool**" in body_text
    assert "OlderTool" not in body_text


def test_build_pr_summary_rotation_and_changelog(tmp_path: Path):
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True)
    (data_dir / "rotation.yaml").write_text(
        yaml.safe_dump(
            {
                "letter": "B",
                "index": 1,
                "data_key": "01-B",
                "period_start_week": 3,
                "period_end_week": 4,
                "iso_year": 2027,
                "next_rotation_date": "2027-02-01",
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    (data_dir / "changelog.md").write_text(
        "## [2027-01-18] Data Update\n"
        "- **BetaTool**\n\n"
        "## [2027-01-04] Data Update\n"
        "- **AlphaTool**\n",
        encoding="utf-8",
    )

    env = _base_env(tmp_path)
    pr_body = tmp_path / "pr_body.md"
    git_runner = _make_git_runner(
        {
            ("status", "--porcelain", "--", "data/", "website/content/letters/"): (
                " M data/rotation.yaml\n M data/changelog.md\n"
            ),
            ("status", "--porcelain", "--", "data/rotation.yaml"): " M data/rotation.yaml\n",
            ("status", "--porcelain", "--", "data/changelog.md"): " M data/changelog.md\n",
            ("status", "--short", "--", "data/", "website/content/letters/"): (
                " M data/rotation.yaml\n M data/changelog.md\n"
            ),
            ("diff", "--stat", "--", "data/", "website/content/letters/"): " 2 files changed\n",
        }
    )

    has_changes = build_pr_summary(
        repo_root=tmp_path,
        pr_body_path=pr_body,
        env=env,
        git_runner=git_runner,
    )

    assert has_changes is True
    body_text = pr_body.read_text(encoding="utf-8")
    assert "**B** (`01-B`, Weeks 3-4)" in body_text
    assert "**BetaTool**" in body_text
    assert "AlphaTool" not in body_text

    summary = Path(env["GITHUB_STEP_SUMMARY"]).read_text(encoding="utf-8")
    assert "**B** (`01-B`, Weeks 3-4)" in summary
    assert "**BetaTool**" in summary
    assert "AlphaTool" not in summary
