# Exploration: Google Search Grounding (OpenCode & Pydantic AI)

- **Date:** 2026-12-30
- **Status:** 🔬 Active Exploration — Ready for Experimentation
- **Scope:** KubeOpenCode / OpenCode 2.x (`.kubeopencode/agent-template.yaml`), Pydantic AI runtime (`src/agentic/`), deterministic grounding validator (`scripts/validate_grounding.py`)

---

## 1. Motivation & Problem Statement

Research tasks in both the weekly A-to-Z pipeline and on-demand deep dives need **fresh, verifiable web discovery** (official docs, release notes, KubeCon talks, adopter discussions, ecosystem alternatives).

Today, this repository already enforces deterministic quote checks via [scripts/validate_grounding.py](../../scripts/validate_grounding.py) (see [Editorial Governance & Grounding](../governance/editorial-governance-and-grounding.md)) and has `google-genai>=1.61.0` installed plus `GOOGLE_API_KEY` provisioned for agents. However, **Gemini's native Google Search Grounding** is not yet wired cleanly across both agent stacks, leaving open questions around OpenCode compatibility, Gemini tool-mixing limits, citation metadata capture, and cost control.

---

## 2. Current Stack Audit

### OpenCode / KubeOpenCode (`.kubeopencode/`)
- [agent-template.yaml](../../.kubeopencode/agent-template.yaml) currently configures OpenCode with `model: google/gemini-flash-lite-latest` and `opencode-rtk-plugin`.
- **No native Gemini Search Grounding:** OpenCode's built-in `websearch` tool supports Exa, Firecrawl, Parallel, Tavily, TinyFish, Claude Agent, and Perplexity — **not** Gemini's server-side `google_search` grounding tool ([OpenCode Web Search docs](https://opencode.ai/docs/websearch/)).
- **Tool-combination constraint:** OpenCode sends coding function-calling tools (`bash`, `read`, `edit`, etc.) on every turn. On Gemini 2.5 and Vertex/platform endpoints, combining server-side `google_search` with custom function-calling tools in a single `generateContent` request is restricted. On Google AI Studio, Gemini 3+ supports combining built-in tools with custom function calling.

### Pydantic AI Runtime (`src/agentic/`)
- [`researcher_agent`](../../src/agentic/agents/researcher.py) already passes `builtin_tools=[WebSearchTool(), WebFetchTool()]`, which maps to Gemini's `google_search` grounding + URL context under [`GoogleModel`](../../src/agentic/config.py).
- **Two current gaps:**
  1. **Tool-mixing risk:** `researcher_agent` mixes `builtin_tools` (`WebSearchTool`, `WebFetchTool`) with custom function tools (`update_tracker_status`, `get_ready_tasks`) and structured `output_type=ResearchOutput`. With the default `gemini-2.5-flash` in `src/agentic/config.py`, this combination needs empirical testing to verify whether grounding actually executes or silently degrades.
  2. **Uncaptured grounding metadata:** Gemini returns `groundingMetadata` (`groundingChunks` and `groundingSupports`), exposed in Pydantic AI via `BuiltinToolReturnPart`, but nothing in `src/agentic/` yet harvests those citations or snippets into `sources[]` or `.cache/` for `scripts/validate_grounding.py`.

---

## 3. Architectural Options Under Evaluation

| Option | Approach | Pros | Cons / Risks |
| :--- | :--- | :--- | :--- |
| **Option A *(Leading Candidate)*** | **Shared `google-genai` grounding helper** (e.g. `src/agentic/tools/grounding.py`) exposed via CLI (`src/cli.py`) and/or lightweight MCP server | Zero tool-mixing conflicts even on `gemini-flash-lite-latest`; works across OpenCode, Claude Code, Antigravity, **and** Pydantic AI; centralizes redirect URL resolution, caching, and cost controls; reuses existing `google-genai` + `GOOGLE_API_KEY`. | Adds one small wrapper module to maintain; agents must invoke it explicitly rather than receiving automatic grounding on every prompt. |
| **Option B** | **OpenCode server plugin** (e.g. `opencode-google-grounding` or custom plugin in `spec.plugins` alongside `opencode-rtk-plugin`) | Native tool UX inside OpenCode sessions without maintaining a separate MCP process. | Only solves OpenCode (not `src/agentic/`); third-party plugin maintenance/security review needed; needs separate verification for OpenCode 2.x compatibility. |
| **Option C** | **Split-pass native Pydantic AI `WebSearchTool()`** (dedicated search-only pass with no tracker function tools, or Gemini 3+ upgrade) + `BuiltinToolReturnPart` harvesting | Uses Pydantic AI's built-in abstraction directly without extra HTTP wrapper code. | Only solves `src/agentic/` (not KubeOpenCode CronTasks); still requires a separate step to resolve redirect URLs and fetch verbatim quotes for `.cache/`. |

---

## 4. Proposed Responsibility Split: Discovery vs. Verbatim Grounding

Google Search Grounding should complement — **not replace** — deterministic source verification:

1. **Discovery (Google Search Grounding):** Use `google_search` in an isolated call to locate official documentation, release announcements, KubeCon talks, adopter stories, and ecosystem alternatives.
2. **Verbatim Grounding (`gh api` / direct HTTP fetch):** Resolve Gemini's `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URLs to canonical URLs, fetch primary source pages directly, store raw snapshots in `.cache/` where appropriate, and extract exact quotes for `scripts/validate_grounding.py`.

---

## 5. Experiment Plan

Run these four lightweight experiments before committing to a production implementation:

### Experiment 1 — Isolated `google-genai` Grounding Spike
- Call `google-genai` directly with `tools=[{"google_search": {}}]` (and optionally `url_context`) against 3–5 representative CNCF projects (e.g., an active graduated project, a sandbox project like Aeraki Mesh, and a very new AI-native project).
- Compare `gemini-flash-lite-latest`, `gemini-2.5-flash`, and Gemini 3+ models on:
  - Whether `groundingMetadata.groundingChunks` returns usable, authoritative sources
  - How reliably redirect URIs resolve (`HEAD`/`GET`) to canonical URLs
  - End-to-end latency and query count per prompt

### Experiment 2 — Pydantic AI Tool-Mixing Verification
- Run `researcher_agent` in a controlled test script (without mutating `data/`) across `gemini-2.5-flash` and Gemini 3+:
  - Does combining `WebSearchTool()` / `WebFetchTool()` with `update_tracker_status`, `get_ready_tasks`, and `output_type=ResearchOutput` succeed and emit `BuiltinToolReturnPart`?
  - Or does it error, skip search, or drop `groundingMetadata`?
- Prototype extracting `groundingChunks` into `SourceEvidence` candidates.

### Experiment 3 — OpenCode / KubeOpenCode Integration Path
- Compare three integration mechanisms in a test agent run:
  1. **CLI invocation from skills** (e.g. `uv run python -m src.cli ground "<query>"`)
  2. **Local MCP server** exposing a single `google_grounding` tool to OpenCode
  3. **OpenCode server plugin** added under `spec.plugins` in `.kubeopencode/agent-template.yaml`
- Evaluate setup complexity, token overhead, error handling, and portability across harnesses (OpenCode, Claude Code, Codex, Antigravity).

### Experiment 4 — Cost, Quota & Quality Benchmark
- Measure average executed search queries per project researched (single-pass vs. multi-query deep dive).
- Estimate monthly spend against Gemini API pricing & quotas:
  - Gemini 3+: billed per executed search query after 5,000 free requests/month (then \$14 per 1,000 queries; default 1,500 RPD paid tier).
  - Gemini 2.5 and earlier: billed per grounded prompt.
- Compare source authority and factual accuracy against the current baseline (without Google Search Grounding).

---

## 6. Constraints, Policy & Guardrails

- **Opt-in per research call:** Do **not** blindly attach search grounding to every OpenCode coding/editing turn (prevents unnecessary search queries and quota burn).
- **Attribution & UI policy:** If raw grounded responses or widgets are ever rendered directly to end users, check Google's Search Suggestions display requirements on the Gemini API pricing/terms page.
- **No self-reported confidence scores:** Continue keeping research YAMLs free of LLM self-graded grounding scores (per [Editorial Governance & Grounding](../governance/editorial-governance-and-grounding.md)).

---

## 7. Open Questions & Decision Log

### Open Questions
- Do we prefer CLI-only invocation (zero daemon/plugin overhead) or an MCP server/plugin so OpenCode treats grounding as a first-class tool?
- Should we standardize on Gemini 2.5 per-prompt billing or Gemini 3+ per-query billing for daily KubeOpenCode CronTasks?
- How should redirect-resolution failures (403/bot-gated docs) be surfaced to agents?

### Decision Log

| Date | Experiment | Finding | Decision |
| :--- | :--- | :--- | :--- |
| *Pending* | Exp 1 | — | — |
| *Pending* | Exp 2 | — | — |
| *Pending* | Exp 3 | — | — |
| *Pending* | Exp 4 | — | — |
