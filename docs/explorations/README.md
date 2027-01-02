# Explorations & Engineering Spikes

This directory collects engineering explorations, architecture spikes, hypotheses, and experiment plans for the CNCF Landscape A-to-Z project. Documents here capture **questions we want to test empirically** before committing to production changes across the ETL pipeline, Pydantic AI runtime, or KubeOpenCode agents.

---

## Index

| Document | Topic | Status |
| :--- | :--- | :--- |
| [google-search-grounding.md](google-search-grounding.md) | Google Gemini Search Grounding across OpenCode/KubeOpenCode & Pydantic AI | 🔬 Active — Ready for Experimentation |
| [token-optimization.md](token-optimization.md) | Token reduction, context pruning, and prompt engineering | ✅ Reference / Completed |
| [iteration-and-tokens.md](iteration-and-tokens.md) | Cost vs. quality trade-offs in iterative feedback loops | ✅ Reference / Completed |

---

## Conventions for New Explorations

Keep each exploration lightweight, falsifiable, and grounded in actual repo files:

1. **Metadata header**: Date, status (`Active`, `In Experiment`, `Adopted`, `Rejected`, `Reference`), and affected components.
2. **Hypothesis & Motivation**: What problem we are trying to solve and why existing behavior falls short.
3. **Options Under Evaluation**: Concrete trade-offs rather than a single pre-decided design.
4. **Experiment Plan**: Small, runnable tests with clear measurements (latency, token/API cost, citation accuracy, failure modes).
5. **Exit Criteria & Decision Log**: Record the outcome once tested so future contributors know *why* a path was chosen or discarded.
