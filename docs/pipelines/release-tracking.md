# Continuous Release Tracking (Renovate MVP)

This feature provides a continuous flow of latest upstream releases for CNCF projects using [Renovate](https://docs.renovatebot.com/) custom regex managers, cleanly separated from the weekly ETL pipeline.

## Architecture Overview

```text
Upstream CNCF Landscape ──► ETL (run_etl) ──► seeds/prunes entries in data/releases/<week>.yaml
                                                        ▲
GitHub Releases / Tags  ──► Renovate      ──────────────┘  (updates latest_release only)
                                                        │
                        ┌───────────────────────────────┴───────────────────────────────┐
                        ▼                                                               ▼
          Deterministic Website Layer                                       Event-Driven Agentic Layer
 src/pipeline/tool_pages.py reads data/releases/                 .github/workflows/releases.yml diffs push to main
 └─► Injects latest_release + release_url into Hugo pages        └─► Appends major / tier-1 minor bumps to
     and displays a "Latest Release" badge                           data/adhoc_tasks.yaml for roulette/researcher
```

## Write-Zone Contract

To preserve the repository's Exclusive Write Zones ([docs/architecture/architecture.md](../architecture/architecture.md)):

- **`data/weeks/*/categories/*.yaml`** remains strictly owned by the deterministic ETL.
- **`data/releases/<week_id>.yaml`** is shared cleanly:
  - `run_etl()` / `just releases-sync` adds newly discovered Tier-1 CNCF GitHub repositories, updates non-version metadata (`name`, `cncf_status`, `repo`), and prunes archived/removed projects — **never clobbering** existing Renovate-managed `latest_release` values.
  - **Renovate** (`renovate.json`) updates `latest_release` via its `custom.regex` manager.
- **`data/releases/overrides.yaml`** is human-managed for per-project exceptions (`repo`, `datasource`, `versioning`, `extractVersion`, `exclude`, or `include` for non-CNCF opt-ins).

## Scope & Noise Controls

- **Tier-1 CNCF Scope (MVP)**: Automatically tracks CNCF `graduated`, `incubating`, and `sandbox` projects hosted on GitHub (`owner/repo`).
- **Pre-releases Ignored**: `ignoreUnstable: true` skips `-alpha`, `-beta`, and `-rc` tags.
- **Minor & Patch Releases**: Grouped into a single rollup PR (`CNCF minor & patch releases`, or one per shard when staggered sharding is enabled) with `fetchChangeLogs: "off"` to minimize GitHub API calls. Runs twice weekly via `.github/workflows/renovate.yml` (Monday & Thursday 04:00 UTC).
- **Major Releases**: Opened as individual PRs labeled `cncf-major-release` and `editorial-review` with Renovate's rendered release notes in the PR description.

## Event-Driven Research Refresh Policy

When a release manifest change lands on `main`, `.github/workflows/releases.yml` runs `python -m src.pipeline.releases enqueue --base-ref HEAD~1`:

| CNCF Status | Bump Type | Enqueued to `data/adhoc_tasks.yaml`? | Priority |
|---|---|---|---|
| Any tracked project | `major` | Yes | `high` |
| `graduated`, `incubating` | `minor` | Yes | `medium` |
| `sandbox` | `minor` | No (website badge updates immediately) | — |
| Any | `patch` | No (website badge updates immediately) | — |

Active (`pending` / `in_progress`) tasks for the same project are deduplicated automatically.

## CLI & Operations

```bash
# Sync data/releases/ manifests from local ETL files (offline, preserves existing versions)
just releases-sync

# Sync and seed missing initial versions via batched GitHub GraphQL queries
just releases-seed

# Validate all release manifests against the Renovate schema contract
just releases-validate
```

You can also trigger initial seeding for newly discovered CNCF projects via the GitHub Actions UI (`Release Tracking` workflow → `Run workflow` → `seed: true`).

## Running Renovate via GitHub Actions (Zero Extra Secrets)

`.github/workflows/renovate.yml` runs `renovatebot/github-action` directly inside this repository using **only the built-in `secrets.GITHUB_TOKEN`** (no PAT or external app installation required):

1. Ensure **Allow GitHub Actions to create and approve pull requests** is enabled in repository Settings → Actions → General → Workflow permissions.
2. Test on demand via **Actions → Renovate Release Tracker → Run workflow** (supports `dry_run: lookup` or `full`, `log_level: debug`, and selecting a single `shard`).
3. **Important `GITHUB_TOKEN` nuance**: PRs created with the default `GITHUB_TOKEN` do not trigger `pull_request` workflows automatically, and merges performed by `GITHUB_TOKEN` would not trigger `push` workflows. Keeping `automerge: false` means Renovate opens clean grouped PRs and your 1-click merge triggers both `releases.yml` (ad-hoc queue enqueue) and `website.yaml` (Hugo deploy).

### Scaling with Staggered Shards

GitHub's built-in `secrets.GITHUB_TOKEN` has a **repo-wide** 1,000 req/hr API rate limit (shared across parallel jobs). When expanding beyond Tier-1 (~209 repos) to the full landscape (~900 repos), `.github/workflows/renovate.yml` uses **staggered cron schedules** spaced 4 hours apart (`02:00`, `06:00`, `10:00`, `14:00` UTC) rather than a parallel matrix, giving each ~225-repo shard (`a-g`, `h-m`, `n-s`, `t-z`) a fresh hourly API budget without cron-jitter overlap.

Each shard isolates:
- `RENOVATE_INCLUDE_PATHS` (glob patterns matching only its letter range),
- `RENOVATE_BRANCH_PREFIX` (`renovate/shard-<range>/` so shards never autoclose each other's open PRs),
- `RENOVATE_COMMIT_MESSAGE_SUFFIX` (`(A-G)`, `(H-M)`, `(N-S)`, `(T-Z)` to distinguish shard rollup PR titles),
- `RENOVATE_DEPENDENCY_DASHBOARD` (separate dashboard issue title per shard), and
- its own `actions/cache` key.

To activate staggered sharding, comment out `'0 4 * * 1,4'` and uncomment the 4 staggered crons under `on.schedule` in `.github/workflows/renovate.yml`.
