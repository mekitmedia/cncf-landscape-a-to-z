#!/usr/bin/env python3
"""Refresh workflow_stats.yaml directly from repository files without network ETL."""

from __future__ import annotations

import yaml

from src.config import load_config
from src.pipeline.load import to_yaml
from src.pipeline.transform import get_workflow_stats


def refresh_workflow_stats(config=None) -> dict:
    """Recompute letter/overall workflow progress offline while preserving ETL landscape counts."""
    cfg = config if config is not None else load_config()
    stats_path = cfg.stats_dir / "workflow_stats.yaml"

    existing: dict = {}
    if stats_path.exists():
        with stats_path.open("r", encoding="utf-8") as f:
            loaded = yaml.safe_load(f)
            if isinstance(loaded, dict):
                existing = loaded

    stats = get_workflow_stats([], config=cfg)

    if existing:
        if "status_counts" in existing:
            stats["status_counts"] = existing["status_counts"]
        if "category_counts" in existing:
            stats["category_counts"] = existing["category_counts"]
        existing_summary = existing.get("summary") or {}
        if "total_tools" in existing_summary:
            stats["summary"]["total_tools"] = existing_summary["total_tools"]
        if "total_categories" in existing_summary:
            stats["summary"]["total_categories"] = existing_summary["total_categories"]

    cfg.stats_dir.mkdir(parents=True, exist_ok=True)
    to_yaml(stats, str(stats_path))
    return stats


if __name__ == "__main__":
    refresh_workflow_stats()
