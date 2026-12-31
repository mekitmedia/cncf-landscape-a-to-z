# CNCF Landscape A-to-Z Documentation

Welcome to the technical documentation for the CNCF Landscape A-to-Z project. This documentation covers the deterministic ETL pipeline, release tracking, AI-powered agentic workflows, editorial governance, portable contributor skills, and active engineering explorations.

---

## 📚 Documentation Structure

```
docs/
├── architecture/                              # System design & Hugo site hierarchy
│   ├── architecture.md                        # Overall 2-layer architecture & write zones
│   └── website-architecture.md                # Hugo content hierarchy, deep dives & tool pages
│
├── pipelines/                                 # ETL, orchestration, state & release tracking
│   ├── etl-pipeline.md                        # Deterministic CNCF extraction & taxonomy ETL
│   ├── graph-driven-orchestration.md          # Parallel graph execution & task dependencies
│   ├── release-tracking.md                    # Continuous Renovate release tracking MVP
│   └── tracker.md                             # State tracking, task lifecycle & tracker.yaml
│
├── governance/                                # Editorial standards, grounding & judges
│   ├── editorial-governance-and-grounding.md  # Provenance, quote grounding, no-vector-DB design
│   └── model-capabilities-and-judge-design.md # Model tiers, bias mitigation & LLM judge blueprints
│
├── agents/                                    # Agent runtimes & Kubernetes automation
│   ├── agentic-workflow.md                    # Editor, Researcher, Writer agents & iteration loop
│   └── kubeopencode-agent-templates.md        # KubeOpenCode AgentTemplate & GitOps automation
│
├── domain-memory/                             # Persistent agent learnings (referenced by CronTasks)
│   ├── content.md                             # Content & quote-grounding learnings
│   ├── engineering.md                         # Schema, testing & CLI learnings
│   └── palette.md                             # UI layout, accessibility & Hugo learnings
│
├── memos/                                     # Editorial ideation & topic clusters
│   ├── README.md                              # Editorial memo directory & conventions
│   └── 2026-11-22-kubernetes-fleet-and-platform-architecture.md
│
└── explorations/                              # Spikes, hypotheses & experiment plans
    ├── README.md                              # Exploration index & conventions
    ├── google-search-grounding.md             # Google Search Grounding (OpenCode & Pydantic AI)
    ├── token-optimization.md                  # Token reduction & prompt engineering
    └── iteration-and-tokens.md                # Cost vs. quality trade-offs in feedback loops
```

---

## 📖 Directory of Documentation Files

### Core Architecture & System Design (`architecture/`)

#### [architecture/architecture.md](architecture/architecture.md)
**System Architecture & Design**
- Two-layer architecture (Deterministic ETL + Agentic content generation)
- End-to-end data flow from upstream CNCF landscape to published Hugo site
- Conflict prevention through exclusive write zones
- GitHub Actions CI/CD integration and automated pull request workflow

#### [architecture/website-architecture.md](architecture/website-architecture.md)
**Website Design, Tool Pages & Content Hierarchy**
- Content hierarchy (Featured Tools → Letter Categories → Tool Pages → Deep Dives)
- Tool page generation (`website/content/tools/`) from research notes
- Hugo template structure, taxonomy mapping, and navigation

---

### Pipelines, Orchestration & State (`pipelines/`)

#### [pipelines/etl-pipeline.md](pipelines/etl-pipeline.md)
**ETL Pipeline Documentation**
- Deterministic data processing (Extract, Transform, Load)
- Input sources (`landscape.yml`) and output taxonomy files (`data/weeks/<WEEK_ID>/categories/`)
- Data contracts, guarantees, sanitization, and category grouping

#### [pipelines/graph-driven-orchestration.md](pipelines/graph-driven-orchestration.md)
**Graph-Driven Parallel Orchestration**
- Parallel execution of independent item-level research tasks
- Embedded task dependency graph (`research` → `content` → `blog_post`)
- Batch scheduler (`get_ready_tasks`) for maximum concurrency

#### [pipelines/release-tracking.md](pipelines/release-tracking.md)
**Continuous Release Tracking (Renovate MVP)**
- Automated upstream GitHub release tracking into `data/releases/<week>.yaml`
- Event-driven research refresh queue (`data/adhoc_tasks.yaml`)
- Shared write-zone contract between ETL and Renovate

#### [pipelines/tracker.md](pipelines/tracker.md)
**Task Tracker & State Machine**
- Persistent task tracking via `data/weeks/<WEEK_ID>/tracker.yaml`
- Task types (`research`, `content`, `blog_post`), states (`PENDING`, `IN_PROGRESS`, `COMPLETED`, `FAILED`), and retry policies
- Tracker interface and synchronization with upstream ETL changes

---

### Editorial Governance & Content Quality (`governance/`)

#### [governance/editorial-governance-and-grounding.md](governance/editorial-governance-and-grounding.md)
**Editorial Governance, Provenance & Grounding Validation**
- Separation of target publications (**Tool Pages**, **Deep Dives**, and **Weekly Blog Posts**) from intermediate artifacts (**Research Note-Taking**)
- Multi-source provenance capturing verbatim quotes without requiring an external vector database
- Decoupling of the orchestration tracker from the automated evaluation suite
- Human-in-the-Loop (HITL) review gates and PR audit reporting

#### [governance/model-capabilities-and-judge-design.md](governance/model-capabilities-and-judge-design.md)
**Model Capabilities & LLM Judge Design Guide**
- Model evaluation tiers (Tier 1 Flash NLI, Tier 2 Frontier Editorial, Tier 3 Deep Reasoning)
- Bias mitigations: self-enhancement, verbosity, position, and premature verdict biases
- Rationale-first Pydantic schemas and 2-stage cascading judge architecture

---

### Agent Workflows & Contributor Skills (`agents/` & `.agents/skills/`)

#### [agents/agentic-workflow.md](agents/agentic-workflow.md)
**Agentic Workflow & Editorial Feedback Loop**
- Specialized agent roles: **Editor** (orchestration & quality review), **Researcher** (fact gathering & source extraction), **Writer** (synthesis of tool pages & blog posts)
- Iterative editorial revision cycles (up to 3 rounds)
- Prompt guidelines and editorial standards

#### [agents/kubeopencode-agent-templates.md](agents/kubeopencode-agent-templates.md)
**KubeOpenCode Agent Templates & GitOps Automation**
- Declarative Kubernetes-native autonomous agents using `kubeopencode.io/v1alpha1`
- Reusable `AgentTemplate` with workspace Git auto-sync (`HotReload`) and secret mounts
- Scheduled `CronTask` execution and Flux GitOps reconciliation

#### Portable Skills (`.agents/skills/`)
- **[`cncf-weekly-content`](../.agents/skills/cncf-weekly-content/SKILL.md)** — Harness-agnostic weekly Editor → Researcher → Writer workflow
- **[`cncf-deep-dive`](../.agents/skills/cncf-deep-dive/SKILL.md)** — On-demand technical deep dives & tech-watch guides with co-located grounding
- **[`editorial-governance`](../.agents/skills/editorial-governance/SKILL.md)** — Verifiable source quote grounding, text normalization & editorial locking

---

### Domain Memory (`domain-memory/`)

Persistent operational learnings consulted by KubeOpenCode `CronTask`s (kept at `docs/domain-memory/` for path stability across templates and prompts):
- [content.md](domain-memory/content.md) — Source quote grounding & tracker state updates
- [engineering.md](domain-memory/engineering.md) — Pydantic schemas, testing fixtures & CLI validation
- [palette.md](domain-memory/palette.md) — UI layout, accessibility semantics & Hugo templates

---

### Editorial Memos & Content Ideation (`memos/`)

#### [memos/README.md](memos/README.md)
**Editorial Ideation & Topic Clusters**
- Long-form deep dive concepts, tool synergy memos, and comparative architecture blueprints
- Active memos: [Modern Kubernetes Fleet & Platform Architecture](memos/2026-11-22-kubernetes-fleet-and-platform-architecture.md) (Cozystack, Capsule, Clusternet, Clusterpedia)

---

### Explorations & Engineering Spikes (`explorations/`)

#### [explorations/README.md](explorations/README.md)
**Active Explorations & Reference Benchmarks**
- 🔬 [google-search-grounding.md](explorations/google-search-grounding.md) — Experiment plan for Google Gemini Search Grounding across OpenCode/KubeOpenCode and Pydantic AI
- ✅ [token-optimization.md](explorations/token-optimization.md) — Token reduction, context window pruning & prompt compression
- ✅ [iteration-and-tokens.md](explorations/iteration-and-tokens.md) — Cost-benefit analysis of multi-cycle editorial iterations

---

## 🚀 Quick Start

### 1. Deterministic ETL Run
```bash
# Extract and process CNCF landscape data into structured week buckets
python src/cli.py run etl
```

### 2. State & Task Inspection
```bash
# Check current tasks and status for Week 00-A
cat data/weeks/00-A/tracker.yaml
```

### 3. Agentic Workflow Execution

```bash
# Option A: Run via 1Password CLI (recommended)
op run -- python src/cli.py run workflow

# Option B: Set environment variables directly
export GOOGLE_API_KEY="your_gemini_api_key"
export GEMINI_MODEL="gateway/google-vertex:gemini-2.5-flash"
export LOGFIRE_TOKEN="your_logfire_token"  # Optional
python src/cli.py run workflow
```

> **Tip for Git Worktrees**: Place your local `.env` in the parent directory containing your worktrees (e.g. `../.env`). `just` and 1Password CLI walk up parent directories to locate `../.env`, sharing configuration across all worktrees cleanly.

### 4. Inspect Generated Outputs
```bash
# Inspect intermediate research notes
ls data/weeks/00-A/research/

# Inspect target blog post
cat website/content/posts/2026-A.md

# Inspect target tool pages & deep dives
ls website/content/tools/
ls website/content/deep-dives/
```

---

## 🤝 Key Governance & Contribution Rules

1. **Exclusive Write Zones**:
   - `data/weeks/<WEEK_ID>/categories/*.yaml` → **ETL only** (Read-only for agents)
   - `data/weeks/<WEEK_ID>/tracker.yaml` → **Tracker / Orchestrator only**
   - `data/weeks/<WEEK_ID>/research/*.yaml` → **Researcher notes only**
   - `website/content/tools/*.md` & `website/content/posts/*.md` → **Writer only**
   - `website/content/deep-dives/**` → **`cncf-deep-dive` skill / on-demand guides** (must not mutate `website/content/tools/*.md`)
2. **Grounding by Construction**:
   - Every claim in research notes and deep-dive `grounding.yaml` files must link to a valid source with an exact quote excerpt.
   - Never hallucinate facts or release dates; leave explicit placeholders if unverified.
3. **Documentation Hygiene**:
   - When modifying data structures or agent workflows, update the corresponding document under `docs/`.
   - Capture open technical spikes and experiment plans under `docs/explorations/` before committing to production changes.
