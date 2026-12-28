---
cncf_status: graduated
custom_content: true
date: '2026-10-04T18:37:39.350279'
description: Kubernetes-native tools to run workflows, manage clusters, and do GitOps
  right.
homepage_url: https://argoproj.github.io/
latest_release: v3.6.7
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Argo
release_url: https://github.com/argoproj/argo-cd/releases/tag/v3.6.7
repo_url: https://github.com/argoproj/argo-cd
status: completed
title: Argo
---

## Overview

Argo is a **CNCF Graduated** suite of Kubernetes-native tools built to keep application delivery, workflow execution, progressive rollouts, and event-driven automation declarative and version controlled. While the broader Argoproj umbrella spans four core projects—plus community extensions under [`argoproj-labs`](https://github.com/argoproj-labs)—**Argo CD** serves as the flagship GitOps continuous delivery controller, treating Git repositories as the single source of truth for desired cluster state and continuously reconciling live clusters against it.

By shifting deployments from imperative CI push scripts to a declarative, pull-based reconciliation loop, Argo makes every environment change auditable, repeatable, and recoverable through standard Git and Kubernetes workflows.

## Architecture & How It Works

Argo CD is **largely stateless**: all application state and configuration are persisted as Kubernetes objects in `etcd`, while **Redis** serves strictly as a disposable cache that can be rebuilt without service disruption. Internally, responsibilities are split cleanly across core components:

- **API Server (`argocd-server`):** A gRPC/REST server powering the Web UI, CLI, and CI/CD integrations. Handles application management and status reporting, sync/rollback operations, repository and cluster credentials (stored as Kubernetes Secrets), SSO/OIDC authentication delegation, RBAC enforcement, and incoming Git webhook events.
- **Repository Server (`argocd-repo-server`):** An internal service maintaining a local Git clone cache under `/tmp` (or `TMPDIR`). Given a repository URL, revision, path, and tool settings (Helm `values.yaml`, Kustomize overlays, Jsonnet, or Config Management Plugins), it generates and returns rendered Kubernetes manifests.
- **Application Controller (`argocd-application-controller`):** A Kubernetes controller that watches live cluster state via Kubernetes watch APIs (caching preferred resource versions), compares it against rendered target manifests from the repo server, flags `OutOfSync` drift, executes corrective syncs, and runs lifecycle hooks (`PreSync`, `Sync`, `PostSync`).
- **ApplicationSet Controller (`argocd-applicationset-controller`):** Bundled with Argo CD since `v2.3`, automating `Application` generation from generators (clusters, Git files, pull requests, matrices, OCI, and more) across large fleets.

```mermaid
flowchart LR
    Git["Git Repositories & Helm/OCI"] --> RepoSrv["Repository Server (argocd-repo-server)"]
    Users["Engineers / CI / Webhooks"] --> APISrv["API Server (gRPC/REST & UI)"]
    APISrv --> K8sEtcd["Kubernetes API & etcd (CRDs & Secrets)"]
    APISrv --> Redis["Redis (Disposable Cache)"]
    AppSet["ApplicationSet Controller"] --> K8sEtcd
    Ctrl["Application Controller (Drift & Hooks)"] --> RepoSrv
    Ctrl --> Redis
    Ctrl --> K8sEtcd
    Ctrl --> Target["Target Kubernetes Clusters"]
    RepoSrv --> Redis
```

## Key Capabilities

- **Argo CD (Declarative GitOps CD):** Supports Kustomize, Helm charts, Jsonnet, plain YAML/JSON directories, and custom Config Management Plugins (CMP), tracking branches, tags, or pinned commits with visual diffing and instant rollbacks.
- **Argo Workflows (Container-Native Orchestration):** Workflow engine for parallel compute, CI/CD pipelines, and ML DAGs on Kubernetes. Latest release: [`v4.1.8`](https://github.com/argoproj/argo-workflows/releases/tag/v4.1.8) (December 18, 2026).
- **Argo Rollouts (Progressive Delivery):** Controller enabling canary and blue-green deployment strategies with traffic-shaping integrations such as [Istio](/tools/istio/). Latest release: [`v1.11.0`](https://github.com/argoproj/argo-rollouts/releases/tag/v1.11.0) (December 9, 2026).
- **Argo Events (Event-Driven Automation):** Event-based dependency manager triggering Kubernetes resources and workflows from external event sources. Latest release: [`v1.9.14`](https://github.com/argoproj/argo-events/releases/tag/v1.9.14) (December 14, 2026).
- **Multi-Cluster Fleet Management:** Manages both local and remote clusters from one control plane—or runs in lightweight `core` mode (without UI, SSO, or multi-cluster features) per cluster.
- **Verified Release Provenance:** Argo CD container images are signed with cosign, and provenance generated for container images and CLI binaries meets **SLSA Level 3** specifications.

## Security, Governance & Operations

### RBAC & Multi-Tenancy (`Applications` in Any Namespace)

- **Casbin-Based RBAC:** Argo CD ships only one built-in superuser (`admin`) and delegates user management to SSO or configured local users. Access policies use [Casbin](https://casbin.org/docs/overview) syntax across the global `argocd-rbac-cm` ConfigMap and project-scoped `AppProject` roles, with built-in `role:readonly` and `role:admin` profiles.
  - **Default policy caveat:** Authenticated users (and unauthenticated visitors if `users.anonymous.enabled` is turned on) receive at least the permissions in `policy.default`, and that baseline **cannot be overridden by a `deny` rule**.
- **Applications in Any Namespace (since `v2.5`):** Unprivileged teams can manage `Application` CRs declaratively outside the `argocd` namespace only when **both** controls match:
  1. The namespace is allowlisted globally via `--application-namespaces` (or `application.namespaces` in `argocd-cmd-params-cm`, supporting wildcards or regex).
  2. The referenced `AppProject` explicitly lists that namespace in `.spec.sourceNamespaces`.
  - Requires a cluster-scoped Argo CD installation, extended RBAC for `argocd-server` (and `argocd-application-controller` if restricted), and **`annotation` resource tracking** (the default) so composite `<namespace>/<app>` names do not collide with Kubernetes' 63-character label value limit.

### High Availability, Scaling & Monorepo Tuning

- **HA Requirements:** The official HA manifests deploy redundant replicas and HA Redis, requiring **at least three distinct nodes** due to pod anti-affinity rules. Note that **IPv6-only clusters are not supported** by the HA specs.
- **Controller Sharding:** Scale `argocd-application-controller` horizontally by increasing `StatefulSet` replicas and matching `ARGOCD_CONTROLLER_REPLICAS`, choosing `--sharding-method` (or `controller.sharding.algorithm`) from `legacy` (`uid`-based, non-uniform), `round-robin` (equal distribution), or `consistent-hashing` (bounded-load hashing minimizing reshuffling on shard changes).
- **Concurrency & Caching Knobs:**
  - `--status-processors` (default `20`; `50` recommended for ~1,000 apps) and `--operation-processors` (default `10`; `25` for ~1,000 apps) tune reconciliation and sync parallelism; `--hydration-processors` (default `5`) tunes Source Hydrator concurrency.
  - `--parallelismlimit` caps concurrent manifest-generation forks inside `argocd-repo-server` to prevent OOMKills, while `ARGOCD_EXEC_TIMEOUT` (default `90s`) and `ARGOCD_EXEC_FATAL_TIMEOUT` guard stalled Helm/Kustomize runs.
  - `--repo-cache-expiration` defaults to `24h` (polled every `3m` via `timeout.reconciliation`); `controller.reconciled.at.heartbeat` reduces Kubernetes API write pressure from `status.reconciledAt` stamps on large fleets.
  - `--git-ls-remote-optimized` uses Git protocol v2 with `--depth=1 --filter=tree:0` to narrow ref discovery on huge repositories (requiring `uploadpack.allowFilter` on self-hosted Git servers).

## Real-World Use Cases

- **Multi-Cluster Fleet GitOps:** Manage dozens or hundreds of Kubernetes clusters declaratively from one control plane with auditable Git commit history, automated drift correction, and consistent-hashing shard balance.
- **Self-Service Team Isolation:** Give application teams declarative control over `Application` resources inside their own namespaces (`--application-namespaces` + `AppProject.spec.sourceNamespaces`) without granting admin access to the `argocd` control-plane namespace.
- **Pull-Request Preview Environments:** Use `ApplicationSet` pull-request generators to spin up temporary environments per PR and clean them up automatically on close/merge.
- **ML Pipelines & Progressive Delivery:** Combine Argo Workflows and Argo Events for data/ML DAG orchestration, and pair Argo CD with Argo Rollouts + Istio for metric-gated canary promotions.

{{< callout title="Getting Started" type="code" >}}
Create the `argocd` namespace and install Argo CD **`v3.6.7`** using server-side apply (required because CRDs such as `ApplicationSet` exceed the 262KB client-side `kubectl apply` annotation limit):

```bash
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml
```

For high availability (3+ nodes), apply `manifests/ha/install.yaml` instead. To scope an `AppProject` for delegated multi-tenant `Application` namespaces, explicitly allow `sourceNamespaces`:

```yaml
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: project-one
  namespace: argocd
spec:
  sourceNamespaces:
    - namespace-one
```

Configure a trusted TLS certificate (default installs use a self-signed cert) before exposing the API server in production.
{{< /callout >}}

## Latest Release & Momentum

**[Argo CD `v3.6.7`](https://github.com/argoproj/argo-cd/releases/tag/v3.6.7)** (published **December 15, 2026**) concentrates on security hardening and reliability fixes:

- **Security & Isolation Hardening:** Escapes text inserted into status badge SVGs, stops forwarding client-supplied Argo CD headers to extension backends, refuses implicit bare Git repositories, and refuses Helm post-renderers inside the Kustomize Helm wrapper.
- **Integrity & Bug Fixes:** Ensures `ARGOCD_GPG_ENABLED=false` only skips the first source integrity check, prevents a stack overflow in `PodLogs` on cyclic `parentRefs`, and hides Azure Workload Identity in the UI for OCI repositories.
- **Suite-Wide Velocity:** Every core Argoproj project shipped in December 2026—Argo Workflows `v4.1.8` (Dec 18), Argo Events `v1.9.14` (Dec 14), and Argo Rollouts `v1.11.0` (Dec 9).

## Ecosystem Comparison & Tradeoffs

| Dimension | Argo (Argo CD) | [Flux](/tools/flux/) | [Tekton](/tools/tekton/) |
| --- | --- | --- | --- |
| **Primary Role** | Declarative GitOps CD (+ suite: Workflows, Rollouts, Events) | Toolkit of GitOps controllers for Kubernetes | Kubernetes-native CI/CD pipeline building blocks |
| **Built-in Web UI** | Yes (plus live demo & CLI) | No built-in dashboard in core toolkit | Optional dashboard / external integrations |
| **Multi-Cluster Scaling** | Centralized control plane with `ARGOCD_CONTROLLER_REPLICAS` sharding (or `core` mode) | Typically per-cluster controller model | Pipeline runner / trigger model |
| **Manifest Tools** | Helm, Kustomize, Jsonnet, plain YAML/JSON, CMP plugins | Native Kustomize & Helm controllers | Executes arbitrary container steps |

### Strengths

- **Broadest GitOps Adoption & Modularity:** `~24,908` GitHub stars on `argoproj/argo-cd`, CNCF Graduated governance, and four cohesive projects you can adopt incrementally (plus `core` mode for minimal footprints).
- **Stateless Persistence & Horizontal Sharding:** Backed by Kubernetes `etcd` with disposable Redis, plus mature knobs for massive monorepos and multi-cluster fleets (`consistent-hashing`, `--git-ls-remote-optimized`, `controller.reconciled.at.heartbeat`).
- **Strong Supply Chain & Security Posture:** Cosign-signed container images, SLSA Level 3 provenance, Casbin RBAC, and `AppProject`-gated multi-tenancy.

### Considerations

- **Server-Side Apply & CRD Ownership:** Large CRDs require `--server-side --force-conflicts`, which takes ownership of fields defined in upstream manifests (preserving unspecified fields like resource limits or tolerations).
- **Operational & Network Constraints:** Default installs use self-signed TLS and reference the `argocd` namespace in `ClusterRoleBinding`s; HA requires 3+ nodes and does not support IPv6-only clusters.
- **Upgrade Hygiene & RBAC Defaults:** Minor-version upgrades (e.g. `3.x`) require reviewing breaking-change docs (such as the Helm external-ref change noted in `3.6.6`), and `policy.default` must stay tightly restricted because `deny` rules cannot block it.

{{< callout title="Did You Know?" type="info" >}}
Argo CD stores zero durable application state inside Redis—Redis is purely a disposable cache that can be wiped and rebuilt without disrupting running workloads. You can test drive the live read-only UI at [cd.apps.argoproj.io](https://cd.apps.argoproj.io/), join weekly Contributors Office Hours every Thursday, or read Argoproj's [Generative AI Contribution Policy](https://github.com/argoproj/argoproj/blob/main/community/genai.md).
{{< /callout >}}

## Related Tools

- [Flux](/tools/flux/) — Alternative CNCF Graduated GitOps toolkit for Kubernetes
- [Tekton](/tools/tekton/) — Kubernetes-native CI/CD pipeline building blocks
- [Spinnaker](/tools/spinnaker/) — Multi-cloud continuous delivery platform
- [Istio](/tools/istio/) — Service mesh commonly paired with Argo Rollouts for progressive delivery
- [Helm](/tools/helm/) — Kubernetes package manager natively rendered by Argo CD
- [Artifact Hub](/tools/artifact_hub/) — Central catalog hosting Argo CD Helm charts and Argo Workflows templates

## Primary Sources

- [Argo CD GitHub Repository & README](https://github.com/argoproj/argo-cd/blob/master/README.md)
- [Argoproj Umbrella Repository README](https://github.com/argoproj/argoproj/blob/main/README.md)
- [Argo CD v3.6.7 Release Notes](https://github.com/argoproj/argo-cd/releases/tag/v3.6.7)
- [Argo CD Getting Started Documentation](https://argo-cd.readthedocs.io/en/stable/getting_started/)
- [Argo CD Architectural Overview](https://github.com/argoproj/argo-cd/blob/master/docs/operator-manual/architecture.md)
- [Argo CD High Availability Operator Manual](https://github.com/argoproj/argo-cd/blob/master/docs/operator-manual/high_availability.md)
- [Argo CD Applications in Any Namespace](https://github.com/argoproj/argo-cd/blob/master/docs/operator-manual/app-any-namespace.md)
- [Argo CD RBAC Configuration](https://github.com/argoproj/argo-cd/blob/master/docs/operator-manual/rbac.md)
- [Argo Workflows v4.1.8](https://github.com/argoproj/argo-workflows/releases/tag/v4.1.8) | [Argo Rollouts v1.11.0](https://github.com/argoproj/argo-rollouts/releases/tag/v1.11.0) | [Argo Events v1.9.14](https://github.com/argoproj/argo-events/releases/tag/v1.9.14)
