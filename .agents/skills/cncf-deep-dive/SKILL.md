---
name: cncf-deep-dive
description: On-demand advanced technical research and practitioner-focused tech writing to kick-start tech watching without mutating existing tool pages.
---
# CNCF Deep Dive & Tech Watch Contributor

## Purpose
Use this skill across all agent harnesses (Claude Code, GitHub Copilot, Codex/OpenAI, OpenCode, Antigravity, KubeOpenCode) to produce **deep, practitioner-focused technical guides** on demand from an existing CNCF tool page (or multiple tools) without modifying or polluting the catalog card in `website/content/tools/<slug>.md`.

The goal of a deep dive is to help engineers understand **how the tool actually works internally**, **how to run a minimal PoC**, **where the sharp edges are**, and **what to watch next** upstream.

---

## Required Inputs
- Target tool page path (e.g., `website/content/tools/aeraki_mesh.md`) or one or more tool slugs matching `website/content/tools/<slug>.md`
- Optional topic/focus angle (e.g., `metaprotocol-and-metards`, `hands-on-lab`, `mesh-comparison`)
- Optional multi-tool scope (for cross-cutting architectural comparisons or stacks)
- Access to upstream primary sources (via `gh api`, repository inspection, or official docs)

## Output Paths (1-to-Many, Optional Per-Tool Subfolder)
Each deep dive is a Hugo leaf bundle containing both the guide and its **co-located verifiable grounding file**:

- **Single-tool deep dive** (supports multiple guides per tool):
  - `website/content/deep-dives/<tool_slug>/<topic-slug>/index.md`
  - `website/content/deep-dives/<tool_slug>/<topic-slug>/grounding.yaml`
- **Multi-tool / cross-cutting deep dive**:
  - `website/content/deep-dives/<topic-slug>/index.md`
  - `website/content/deep-dives/<topic-slug>/grounding.yaml`

> **Important:** Do **not** create intermediate `<tool_slug>/_index.md` files unless deliberately adding a dedicated per-tool archive layout. Hugo's `.RegularPagesRecursive` in `layouts/deep-dives/list.html` automatically indexes nested leaf bundles, and `layouts/tools/single.html` automatically links every deep dive whose `tools:` frontmatter contains `<tool_slug>`.

`grounding.yaml` is excluded from published static output via `ignoreFiles` in `website/hugo.toml`.

---

## Non-Pollution & Governance Guardrails
1. **Read Baseline First**: Always read the existing `website/content/tools/<slug>.md` and `data/weeks/<WEEK_ID>/research/<slug>.yaml` (if present). Do **not** repeat generic catalog summaries—build beyond them.
2. **Never Mutate Catalog Pages or Trackers**: Do **not** edit `website/content/tools/<slug>.md`, `data/weeks/*/tracker.yaml`, or `data/weeks/*/research/*.yaml` during a deep-dive run. Cross-linking happens automatically via frontmatter (`tools: [...]`).
3. **Strict Source Grounding (`editorial-governance`)**: Every architectural claim, CRD field, API path, version pin, dependency version, limitation, and metric must be backed by verbatim excerpts from upstream primary sources in the sibling `grounding.yaml` conforming to `DeepDiveGrounding` (`src/agentic/models.py`).
4. **Honest Lab Verification**: Set `lab_verified: true` **only** if you actually executed the lab commands in a live environment. Otherwise set `lab_verified: false` and explicitly label the lab as *source-verified / docs-verified* in the article.
5. **Respect Editorial Lock**: If an existing `grounding.yaml` or `index.md` has `editorial_lock: true`, do **not** overwrite it unless the user explicitly asks for an override.
6. **Draft Default**: Set `draft: true` for unattended or PR workflows unless the user explicitly asks to publish (`draft: false`).

---

## Research & Writing Workflow

### Step 1: Baseline Ingestion
- Read `website/content/tools/<slug>.md` for each target tool.
- Find and read `data/weeks/<WEEK_ID>/research/<slug>.yaml` if it exists.
- Identify gaps the catalog card leaves unanswered for a practicing engineer (internals, CRD schemas, control-plane/data-plane flow, exact version pins, production gotchas, hands-on setup).

### Step 2: Deep Upstream Investigation
Inspect primary sources directly (prefer `gh api` or upstream raw files over second-hand blogs):
- Repository structure, key packages (controllers, xDS/API servers, data-plane plugins/codecs, SDKs)
- Dependency manifests (`go.mod`, `Cargo.toml`, `package.json`, `pom.xml`) for exact compatibility pins
- Actual CRD / API definitions so every YAML snippet uses real, verified field names
- Quickstart / demo manifests and install docs
- Release cadence, latest commits, archived status, open issues, and maintainer activity
- Real adopter case studies, conference talks, and direct ecosystem alternatives

### Step 3: Write Co-Located `grounding.yaml`
Create `grounding.yaml` right beside `index.md` following the `DeepDiveGrounding` schema (see `references/template.md`).
- Store verbatim quotes/excerpts (never paraphrases) in `sources[].quotes`.
- Record exact URLs (prefer pinned blob/commit/release URLs when citing code or specs).
- Optionally save fetched source snapshots in `.cache/<source_id>.txt` (ignored by git) to enable deterministic substring checks in `scripts/validate_grounding.py`.

### Step 4: Write Practitioner-Oriented `index.md`
Use the template in `references/template.md` and cover:
1. **Tech-Watch Verdict & Health Check** (`adopt` | `trial` | `watch` | `hold`, maintenance cadence, compatibility snapshot)
2. **Mental Model & Architecture Internals** (Mermaid diagrams + concrete package/component roles)
3. **Core Primitives & Configuration Anatomy** (annotated real CRDs/configs verified from upstream)
4. **Hands-On Kickstart Lab** (minimal local setup, verification commands, cleanup, explicit `lab_verified` disclosure)
5. **Sharp Edges, Gaps & Compatibility Gotchas** (honest risks, version pins, missing features)
6. **When to Use It vs. Alternatives** (decision matrix)
7. **Tech-Watch Radar & PoC Checklist** (upstream issues/releases to track + concrete questions to validate in a PoC)
8. **Verified Primary & Code Sources**

### Step 5: Verify
Run both validators on your new bundle:
```bash
uv run python scripts/validate_contract.py website/content/deep-dives/<bundle-path>/index.md website/content/deep-dives/<bundle-path>/grounding.yaml
uv run python scripts/validate_grounding.py website/content/deep-dives/<bundle-path>/grounding.yaml
```

Also verify with `git status` that `website/content/tools/<slug>.md` and `data/weeks/*/tracker.yaml` were not modified.

---

## Definition of Done
- `index.md` and sibling `grounding.yaml` exist under `website/content/deep-dives/<tool_slug>/<topic-slug>/` (or `website/content/deep-dives/<topic-slug>/` for multi-tool guides).
- `validate_contract.py` and `validate_grounding.py` both pass with zero errors.
- No edits were made to `website/content/tools/<slug>.md` or `data/weeks/*/tracker.yaml`.
- All code/YAML fields, versions, and quotes match verified upstream primary sources.
- `lab_verified` accurately reflects whether commands were actually executed.
