# KubeOpenCode Agent Templates & GitOps Automation

## Overview

This repository uses **[xNok/kubeopencode](https://github.com/xNok/kubeopencode)** (an OpenCode 2.x-compatible fork of KubeOpenCode with `rtk` bundled in agent images) to run autonomous AI coding agents inside Kubernetes. The system is declarative, Kubernetes-native (`apiVersion: kubeopencode.io/v1alpha1`), and managed via GitOps building blocks.

Rather than configuring individual agents or scheduled GitHub Actions from scratch, configuration is centralized in an **AgentTemplate** and orchestrated through **CronTasks**.

---

## Architecture & Building Blocks

```mermaid
graph TD
    subgraph GitOps["GitOps Reconciler (Flux or kubectl)"]
        GitRepo["Git Repository (mekitmedia/cncf-landscape-a-to-z)"] --> Kustomize[".kubeopencode/"]
    end

    subgraph KubeOpenCode["Kubernetes Cluster (KubeOpenCode Controller)"]
        Registry["Registry: cncf-landscape-registry<br/>- Images (ghcr.io/xnok/* with rtk)<br/>- Skills (.agents/skills/)<br/>- Plugin (opencode-rtk-plugin@^0.1.10)"]
        Template["AgentTemplate: cncf-landscape-base<br/>- Images (ghcr.io/xnok/* opencode, devbox, attach)<br/>- Plugin (opencode-rtk-plugin@^0.1.10)<br/>- Git context sync (HotReload, 5m)<br/>- OpenCode config (gemini-flash-lite-latest)<br/>- Credentials patched by cluster owner"]
        Agent["Agent: cncf-landscape-agent<br/>- templateRef: cncf-landscape-base<br/>- Standby idleTimeout: 30m"]
        
        Cron1["CronTask: daily research roulette<br/>(23 0 * * *)"]
        Cron2["CronTask: weekly compass check<br/>(0 9 * * 2)"]
        Cron3["CronTask: weekly palette UI check<br/>(0 9 * * 4)"]
        Cron4["CronTask: weekly engineering maintenance<br/>(0 9 * * 6)"]

        Registry -.->|catalogs assets| Template
        Template --> Agent
        Cron1 --> Agent
        Cron2 --> Agent
        Cron3 --> Agent
        Cron4 --> Agent
    end
```

---

## Directory Structure

```
.kubeopencode/
├── kustomization.yaml                               # Component kustomization aggregating all resources
├── registry.yaml                                    # Asset catalog (images, skills, rtk-token-optimizer plugin)
├── agent-template.yaml                              # Shared base template for the CNCF Landscape project
├── agents.yaml                                      # Persistent or live agent definitions
├── crontask-project-research.yaml                   # CNCF Landscape project research task (daily)
├── crontask-compass-audit.yaml                      # Compass alignment and backlog audit task
├── crontask-palette-review.yaml                     # Palette UI/UX and accessibility review task
└── crontask-engineering-maintenance.yaml            # Engineering codebase maintenance task
```

---

## Deployment & Usage

### 1. Direct Apply via `kubectl`

You can apply the building blocks directly to any cluster running KubeOpenCode:

```bash
# Apply all KubeOpenCode building blocks
kubectl apply -k .kubeopencode/
```

> [!NOTE]
> **Cluster Credentials Patching**: The base `AgentTemplate` in `.kubeopencode/agent-template.yaml` deliberately does not hardcode `credentials` or Kubernetes Secret references. Cluster administrators overlay credentials (e.g., `GITHUB_TOKEN`, `GOOGLE_API_KEY`) via environment-specific Kustomize patches or cluster overlays.


### 2. GitOps Reconciliation via Flux

To sync these building blocks continuously using Flux from your cluster management repository, define a Flux `GitRepository` and `Kustomization`:

```yaml
apiVersion: source.toolkit.fluxcd.io/v1
kind: GitRepository
metadata:
  name: cncf-landscape-a-to-z
  namespace: flux-system
spec:
  interval: 5m
  url: https://github.com/mekitmedia/cncf-landscape-a-to-z.git
  ref:
    branch: main
---
apiVersion: kustomize.toolkit.fluxcd.io/v1
kind: Kustomization
metadata:
  name: cncf-landscape-agents
  namespace: flux-system
spec:
  interval: 10m
  path: ./.kubeopencode
  prune: true
  sourceRef:
    kind: GitRepository
    name: cncf-landscape-a-to-z
  targetNamespace: kubeopencode
```

Flux will monitor this repository, apply the `AgentTemplate`, create the `Agent`, and register the scheduled `CronTasks`.

---

## Available Scheduled Tasks (`CronTask`)

> [!NOTE]
> Tasks are intentionally named by **purpose and domain** rather than schedule cadence (`daily`, `weekly`, etc.) so that schedules can be modified freely without renaming Kubernetes resources or GitOps references.

| CronTask Name | Manifest File | Schedule | Purpose |
|---|---|---|---|
| **`cncf-project-research`** | `crontask-project-research.yaml` | `23 0 * * *` (Daily) | Draws next pending or roulette task, conducts research, validates schema |
| **`cncf-compass-audit`** | `crontask-compass-audit.yaml` | `0 9 * * 2` (Tue 09:00 UTC) | Reviews tool gaps, letter progression, and category indexes |
| **`cncf-palette-review`** | `crontask-palette-review.yaml` | `0 9 * * 4` (Thu 09:00 UTC) | Reviews website theme accessibility, focus states, navigation |
| **`cncf-engineering-maintenance`** | `crontask-engineering-maintenance.yaml` | `0 9 * * 6` (Sat 09:00 UTC) | Runs test suite, verifies schemas, refactors technical debt |

---

## Manual Trigger & Control

You can trigger any `CronTask` immediately via kubectl without waiting for its schedule:

```bash
# Trigger an immediate run of the project research CronTask
kubectl annotate crontask cncf-project-research kubeopencode.io/trigger=true -n kubeopencode

# Suspend a CronTask
kubectl patch crontask cncf-project-research -n kubeopencode --type merge -p '{"spec":{"suspend":true}}'

# Resume a CronTask
kubectl patch crontask cncf-project-research -n kubeopencode --type merge -p '{"spec":{"suspend":false}}'
```

---

## Controller Upgrade, Asset Registry & RTK Token Optimization

### 1. Cluster Controller & Helm Chart Prerequisite (Flux GitOps Repo)

Because the `Registry` CRD, OpenCode 2.x protocol support, and bundled `rtk` agent images require **KubeOpenCode `v0.2.0`+** from [`xNok/kubeopencode`](https://github.com/xNok/kubeopencode), ensure your cluster's Flux management repository upgrades the `kubeopencode` Helm release and CRDs before reconciling `.kubeopencode/`:

> [!IMPORTANT]
> The `xNok/kubeopencode` Helm chart (`0.2.0`) still defaults `controller.image.repository` and `server.image.repository` to `ghcr.io/kubeopencode/kubeopencode` in its `values.yaml`. Override both `controller.image` and `server.image` explicitly in your `HelmRelease`, and set `install.crds` / `upgrade.crds` to `CreateReplace` so the `Registry` CRD and `v0.2.0` schemas are applied.

```yaml
apiVersion: source.toolkit.fluxcd.io/v1
kind: HelmRepository
metadata:
  name: kubeopencode
  namespace: flux-system
spec:
  type: oci
  interval: 10m
  url: oci://ghcr.io/xnok/helm-charts
---
apiVersion: helm.toolkit.fluxcd.io/v2
kind: HelmRelease
metadata:
  name: kubeopencode
  namespace: flux-system
spec:
  interval: 10m
  chart:
    spec:
      chart: kubeopencode
      version: 0.2.0
      sourceRef:
        kind: HelmRepository
        name: kubeopencode
        namespace: flux-system
  targetNamespace: kubeopencode-system
  install:
    crds: CreateReplace
  upgrade:
    crds: CreateReplace
  values:
    controller:
      image:
        repository: ghcr.io/xnok/kubeopencode
        tag: v0.2.0
    server:
      image:
        repository: ghcr.io/xnok/kubeopencode
        tag: v0.2.0
```

### 2. Asset Registry (`registry.yaml`)

`.kubeopencode/registry.yaml` defines a `kubeopencode.io/v1alpha1` `Registry` (`cncf-landscape-registry`) that catalogs:
- **Images**: `ghcr.io/xnok/kubeopencode-agent-opencode:latest`, `ghcr.io/xnok/kubeopencode-agent-devbox:latest` (both pre-bundled with `rtk`), and `ghcr.io/xnok/kubeopencode-agent-attach:latest`.
- **Skills**: `.agents/skills/` (`cncf-weekly-content`, `editorial-governance`).
- **Plugins**: `rtk-token-optimizer` (`opencode-rtk-plugin@^0.1.10`, `target: server`).

The KubeOpenCode Registry controller continuously checks that these container images, Git skill sources, and npm plugin packages are reachable and surfaces them in the UI. Because `Registry` is currently a catalog and discovery CRD (there is no `registryRef` field on `AgentTemplate` yet), `cncf-landscape-base` in `.kubeopencode/agent-template.yaml` also declares `spec.plugins` explicitly so OpenCode activates `opencode-rtk-plugin@^0.1.10` at runtime.

---

## Domain Memory & Skills Discovery

- **Skills**: KubeOpenCode automatically discovers skills in the workspace root at `.opencode/skills/` (and `.agents/skills/`). The `cncf-weekly-content` skill is immediately available to all agents.
- **Domain Memory**: Long-term technical patterns and guardrails are recorded under `docs/domain-memory/`:
  - `docs/domain-memory/palette.md`: UI layout, accessibility semantics, Hugo templates.
  - `docs/domain-memory/content.md`: Project quote grounding, tracker normalization.
  - `docs/domain-memory/engineering.md`: Pydantic schemas, testing fixtures, CLI validation.
