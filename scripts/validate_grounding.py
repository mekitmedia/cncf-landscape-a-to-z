#!/usr/bin/env python3
import argparse
import sys
import os
import yaml
import subprocess
from pathlib import Path
from typing import List

# Add src to python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utils.text_normalizer import is_quote_in_source
from src.agentic.models import DeepDiveGrounding, ResearchOutput
from urllib.parse import urlparse

def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme in ['http', 'https'], result.netloc])
    except ValueError:
        return False

def is_deep_dive_grounding_file(filepath: Path) -> bool:
    return filepath.name == "grounding.yaml" or "deep-dives" in filepath.parts

def validate_yaml_file(filepath: Path) -> List[str]:
    errors = []

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
    except Exception as e:
        return [f"Failed to parse YAML: {e}"]

    if data is None:
        return ["YAML file is empty"]
    if not isinstance(data, dict):
        return [f"YAML content must be a mapping, got {type(data).__name__}"]

    is_deep_dive = is_deep_dive_grounding_file(filepath)

    if is_deep_dive:
        try:
            DeepDiveGrounding.model_validate(data)
        except Exception as e:
            errors.append(f"DeepDiveGrounding schema error: {e}")

        tools = data.get('tools', [])
        if not tools or not isinstance(tools, list) or not all(isinstance(t, str) and t.strip() for t in tools):
            errors.append("Missing or empty 'tools'")

        key_findings = data.get('key_findings', [])
        if not key_findings or not isinstance(key_findings, list) or not all(isinstance(k, str) and k.strip() for k in key_findings):
            errors.append("Missing or empty 'key_findings'")
    else:
        try:
            # Validate schema structure
            research_output = ResearchOutput(**data)
        except Exception as e:
            pass

        key_features = data.get('key_features', [])
        if not key_features or not isinstance(key_features, list) or len(key_features) == 0:
            errors.append("Missing or empty 'key_features'")

    # Summary Grounding Attribution
    summary = data.get('summary')
    if not summary or not isinstance(summary, str) or not summary.strip():
        errors.append("Missing or empty 'summary'")

    sources = data.get('sources', [])
    if not sources:
        errors.append("No sources found")
        return errors

    project_slug = (
        str(data.get('slug') or filepath.parent.name).lower()
        if is_deep_dive
        else data.get('project_name', filepath.stem).lower()
    )
    cache_dir = filepath.parent / '.cache'

    # 1. & 3. Quote existence & Link syntax
    for source in sources:
        source_id = source.get('id')
        if not source_id:
            errors.append(f"Source missing 'id'")
            continue

        url = source.get('url')
        if not url or not is_valid_url(url):
            errors.append(f"Source '{source_id}' has invalid or missing url: {url}")

        quotes = source.get('quotes', [])
        if not quotes or not isinstance(quotes, list):
            errors.append(f"Source '{source_id}' has missing or empty 'quotes' list")
            continue

        # 2. Local Cache / Snapshot Substring Check
        cache_candidates = [cache_dir / f"{project_slug}_{source_id}.txt"]
        if is_deep_dive:
            cache_candidates.append(cache_dir / f"{source_id}.txt")
        cache_file = next((c for c in cache_candidates if c.exists()), None)
        cached_text = None
        if cache_file is not None:
            try:
                cached_text = cache_file.read_text(encoding="utf-8")
            except Exception as e:
                errors.append(f"Failed to read cache file {cache_file}: {e}")

        for quote in quotes:
            if not isinstance(quote, str) or not quote.strip():
                errors.append(f"Source '{source_id}' has empty or invalid quote")
                continue

            if summary and quote.strip().lower() == summary.strip().lower():
                errors.append(f"Source '{source_id}' quote is identical to summary (circular grounding)")

            if cached_text is not None and not is_quote_in_source(quote, cached_text):
                errors.append(f"Quote '{quote[:50]}...' not found in cached source {source_id}")

    return errors

def get_git_diff_files(ref: str) -> List[Path]:
    repo_root = Path(__file__).resolve().parent.parent
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=ACMRT", ref],
            capture_output=True,
            text=True,
            check=True,
            cwd=repo_root,
        )
        files = [f.strip() for f in result.stdout.splitlines() if f.strip()]

        # Filter for research YAMLs and deep-dive grounding YAMLs
        target_files: List[Path] = []
        for f in files:
            p = repo_root / f
            if not p.exists():
                continue
            if p.suffix == ".yaml" and (
                "research" in p.parts
                or (p.name == "grounding.yaml" and "deep-dives" in p.parts)
            ):
                target_files.append(p)

        return target_files
    except Exception as e:
        print(f"Warning: Could not get git diff against '{ref}': {e}", file=sys.stderr)
        return []

def main():
    parser = argparse.ArgumentParser(description="Validate grounding of research notes and deep-dive grounding files")
    parser.add_argument("files", nargs="*", help="Files to validate")
    parser.add_argument("--week", help="Week ID to validate (e.g., 00-A)")
    parser.add_argument("--all-files", action="store_true", help="Validate all research and deep-dive grounding files")
    parser.add_argument("--git-diff", nargs="?", const="HEAD", help="Check changed files relative to git ref")

    args = parser.parse_args()

    files_to_check = set()

    if args.files:
        files_to_check.update([Path(f) for f in args.files])

    if args.week:
        week_dir = Path("data/weeks") / args.week / "research"
        if week_dir.exists():
            files_to_check.update(week_dir.glob("*.yaml"))

    if args.all_files:
        files_to_check.update(Path("data/weeks").glob("*/research/*.yaml"))
        files_to_check.update(Path("website/content/deep-dives").glob("**/grounding.yaml"))

    if args.git_diff is not None:
        files_to_check.update(get_git_diff_files(args.git_diff))

    if not files_to_check:
        print("No files specified for validation.")
        return 0

    has_errors = False

    for filepath in sorted(files_to_check):
        # Ignore tracker.yaml, tasks.yaml, and any cache files
        if filepath.name in ('tracker.yaml', 'tasks.yaml') or filepath.parent.name == '.cache':
            continue

        print(f"Validating {filepath}...")
        errors = validate_yaml_file(filepath)

        if errors:
            has_errors = True
            for error in errors:
                print(f"  ❌ {error}")
        else:
            print(f"  ✅ Passed")

    if has_errors:
        sys.exit(1)
    else:
        print("All checks passed.")
        sys.exit(0)

if __name__ == "__main__":
    main()
