# Deep Dive & Grounding Templates

## `index.md` Template

```markdown
---
title: "<Tool Name> Deep Dive: <Specific Technical Angle>"
date: <TIMESTAMP_ISO8601_UTC>
draft: true
description: "<One-sentence engineering takeaway for readers and cards.>"
tools: ["<tool_slug>"]              # Primary tool slug(s) matching website/content/tools/<slug>.md
related_tools: ["<related_slug>"]  # Optional cross-reference slugs
focus: "architecture-and-usage"    # architecture-and-usage | hands-on-lab | comparison | internals
tech_watch_signal: "watch"         # adopt | trial | watch | hold
target_version: "<vX.Y.Z>"
lab_verified: false                # true ONLY if lab commands were actually executed
editorial_lock: false
---

## Tech-Watch Verdict & Health Check

- **Signal:** `watch` — *<concise rationale>*
- **Target Version / Commit:** `<version>` (released `<date>`)
- **Maintenance & Compatibility:** <evidence-backed summary>

## Mental Model & Architecture Internals

<Mermaid diagram + concrete package/component breakdown>

## Core Primitives & Configuration Anatomy

<Annotated real CRDs/configs verified from upstream source>

## Hands-On Kickstart Lab

{{< callout title="Lab Verification Status" type="info" >}}
Source-verified from upstream documentation and manifests (`lab_verified: false`). Review version pins before running in a local cluster.
{{< /callout >}}

<Minimal setup, verification steps, and cleanup>

## Sharp Edges, Gaps & Compatibility Gotchas

- **<Gotcha 1>:** <evidence-backed explanation>

## When to Use It vs. Alternatives

| Dimension | <Tool> | <Alternative 1> | <Alternative 2> |
| --- | --- | --- | --- |
| ... | ... | ... | ... |

## Tech-Watch Radar & PoC Checklist

- **Track Upstream:** <repos, issues, PRs, releases>
- **PoC Questions to Validate:**
  - [ ] <concrete test question>

## Verified Primary & Code Sources

- [<Source Title>](<URL>)
```

## `grounding.yaml` Template

```yaml
title: "<Tool Name> Deep Dive: <Specific Technical Angle>"
slug: "<topic-slug>"
tools:
  - "<tool_slug>"
related_tools:
  - "<related_slug>"
focus: "architecture-and-usage" # architecture-and-usage | hands-on-lab | comparison | internals
tech_watch_signal: "watch"      # adopt | trial | watch | hold
target_version: "<vX.Y.Z>"
summary: "<Concise summary grounded in the source quotes below.>"
key_findings:
  - "<Verified technical finding 1>"
lab_verified: false
sources:
  - id: "src_readme"
    title: "<Official Source Title>"
    url: "https://github.com/<org>/<repo>/blob/<branch>/<path>"
    source_type: "github_readme" # github_readme | github_release | official_docs | source_code | github_issue | cncf_landscape
    quotes:
      - "<Exact verbatim quote from source>"
editorial_lock: false
last_researched_at: "<TIMESTAMP_ISO8601_UTC>"
research_version: 1
```
