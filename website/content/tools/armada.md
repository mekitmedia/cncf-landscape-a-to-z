---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.089558'
description: Armada is a multi-Kubernetes cluster batch job scheduler
homepage_url: https://armadaproject.io
latest_release: v0.22.26
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Armada
release_url: https://github.com/armadaproject/armada/releases/tag/v0.22.26
repo_url: https://github.com/armadaproject/armada
status: completed
title: Armada
---

## Overview

Armada is a **CNCF Sandbox** multi-cluster batch job meta-scheduler built to bridge a core [Kubernetes](/tools/kubernetes/) gap: *Kubernetes was built for services; Armada was built for batch.* When job volume outgrows a single cluster, Armada sits above a fleet of Kubernetes worker clusters as one unified control plane—queuing, fairly sharing, gang-scheduling, and dispatching **millions of batch jobs per day** across tens of thousands of nodes.

An Armada job wraps a Kubernetes Pod, zero or more auxiliary objects (such as Services or Ingresses), and Armada metadata (such as queue membership). Jobs stay inside Armada's control plane until leased to a specific worker cluster and node, protecting individual `kube-api` servers from massive queued backlogs.

## Architecture & How It Works

Armada separates its **event-sourced control plane** from per-cluster **Executors** running inside each Kubernetes worker cluster. Control-plane subsystems communicate via **[Apache Pulsar](/tools/pulsar/)** alongside PostgreSQL and Redis state stores.

```mermaid
flowchart LR
    Client["Clients / armadactl / SDK"] -->|"Submit Jobs"| Server["Armada Server"]
    Server <-->|"Event Stream"| Pulsar["Apache Pulsar"]
    Pulsar <--> Sched["Armada Scheduler (DRF + Gang + Preemption)"]
    Pulsar <--> Ing["Event / Lookout / Scheduler Ingesters"]
    Ing --> Store["PostgreSQL & Redis"]
    Store --> Lookout["Lookout Web UI"]
    Sched -->|"Lease Job to Cluster + Node"| Exec1["Executor (Worker Cluster 1)"]
    Sched -->|"Lease Job to Cluster + Node"| Exec2["Executor (Worker Cluster N)"]
    Exec1 --> K8s1["kube-api (Direct Node Binding)"]
    Exec2 --> K8s2["kube-api (Direct Node Binding)"]
```

### Job Lifecycle Across Five Stages

1. **`queued`:** Stored inside Armada's control plane queues; no Kubernetes objects exist yet.
2. **`leased`:** Armada's scheduler assigns the job to a specific worker cluster and node (**bypassing `kube-scheduler`**).
3. **`pending`:** The target cluster's `Executor` creates the Pod and auxiliary objects via `kube-api`, bound directly to the chosen node.
4. **`running`:** Images pull, volumes/secrets mount, and containers execute.
5. **`succeeded` / `failed`:** Once all containers exit, Armada cleans up all associated Kubernetes resources automatically.

## Key Capabilities

- **One API Across Unlimited Clusters:** Submits, reprioritizes, cancels, and streams job status across an entire fleet of Kubernetes worker clusters.
- **Fair-Share Queuing (DRF) & Preemption:** Enforces Dominant Resource Fairness across competing teams and queues (including hierarchical fair-share weights updated in `v0.22.26`), preempting lower-priority or over-share workloads automatically.
- **Fine-Grained Gang Scheduling:** Holds distributed jobs requiring co-scheduled workers (MPI, PyTorch, Spark) in queue until every worker fits, integrated directly with fairness and preemption.
- **Custom Meta-Scheduler Properties:** Deliberately bypasses `kube-scheduler` to uphold throughput, timeliness, fairness, sharing incentive, strategy-proofness, envy-freeness, Pareto efficiency, and preemption stability.
- **Lookout UI & Observability:** Ships the **Lookout** web interface for queue/job/cluster visibility, `Binoculars` for inspecting logs/nodes, and [Prometheus](/tools/prometheus/) metrics for utilization and queue health.
- **Enterprise Auth & CLI:** Supports OIDC authentication, high-availability component bundles, and the universal **`armadactl`** CLI.

## Security, Governance & Operations

- **Control-Plane Isolation:** The Armada control plane can live inside a dedicated cluster, share a worker cluster, or run outside Kubernetes anywhere reachable by per-cluster `Executor` agents.
- **Component & Data-Store Footprint:** Full production stacks operate Pulsar, PostgreSQL, Redis, `armada-server`, `armada-scheduler`, `armada-event-ingester`, `armada-lookout-ingester`, `armada-scheduler-ingester`, `armada-lookout`, `armada-binoculars`, and one `armada-executor` per worker cluster.
- **Governance & Supply Chain:** Apache-2.0 licensed, OpenSSF Best Practices badge, LFX Health Score monitoring, and Helm chart distribution on [Artifact Hub](https://artifacthub.io/packages/helm/gresearch/armada). Note that container images remain published under the `gresearch/armada*` Docker Hub namespace.

## Real-World Use Cases

- **Quantitative Research & HPC:** Run millions of short- and long-lived simulation/modeling jobs daily across tens of thousands of nodes (proven at G-Research since 2020).
- **Distributed ML Training:** Gang-schedule multi-GPU PyTorch and MPI training jobs across whichever cluster currently holds contiguous capacity.
- **Data Processing & Spark/ETL Pipelines:** Share one unified batch fleet across teams without noisy-neighbor queue starvation.
- **CI/CD & Integration Test Farms:** Offload bursty build and test queues away from single-cluster `kube-scheduler` limits.

{{< callout title="Getting Started" type="code" >}}
The fastest way to run Armada locally (including `armadactl`) is via the [Armada Operator](https://github.com/armadaproject/armada-operator):

```bash
git clone https://github.com/armadaproject/armada-operator.git
cd armada-operator
make kind-all
```

For local component development using Goreman (Redis, Postgres, and Pulsar in containers; Armada binaries on host):

```bash
mage kind
export KUBECONFIG=.kube/external/config
mage dev:up no-auth   # or: auth | fake-executor
```

Standalone `armadactl` binaries (including universal macOS) and container images (`gresearch/armada:0.22.26`) are attached to each GitHub release.
{{< /callout >}}

## Latest Release & Momentum

**[Armada `v0.22.26`](https://github.com/armadaproject/armada/releases/tag/v0.22.26)** (published **December 11, 2026**) continues steady refinement of hierarchical fair-share scheduling:

- **Hierarchical Fair-Share Queue Weights:** Updates queue weight to the hierarchical fair-share value on hierarchy-enabled pools (`#5620`).
- **Complete Multi-Service Artifacts:** Publishes synchronized `0.22.26` container images across bundles (`armada`, `armada-lookout-bundle`, `armada-full-bundle`), core services (`server`, `scheduler`, `executor`), ingesters (`event`, `lookout`, `scheduler`), `binoculars`, and `armadactl`.

## Ecosystem Comparison & Tradeoffs

| Dimension | Armada | [Kueue](/tools/kueue/) | [Volcano](/tools/volcano/) |
| --- | --- | --- | --- |
| **Scope** | Multi-cluster meta-scheduler above K8s | Native single-cluster (plus MultiKueue) job queuing | Single-cluster batch/AI scheduler |
| **Scheduler Integration** | Bypasses `kube-scheduler` with direct node binding | Works *with* `kube-scheduler` via admission gating | Custom Kubernetes scheduler plugin |
| **Event Backbone** | Apache Pulsar + PostgreSQL + Redis | Kubernetes CRDs / API server | Kubernetes CRDs / API server |
| **Sweet Spot** | Millions of jobs/day across huge fleets | Lightweight Kubernetes-native queue governance | Single-cluster HPC/AI gang scheduling |

### Strengths

- **Battle-Tested Extreme Scale:** Proven in production at G-Research since 2020 processing millions of jobs per day across tens of thousands of nodes.
- **True Multi-Cluster Fairness:** Event-sourced queuing with DRF, hierarchical fair-share weights, preemption stability, and gang scheduling behind one API.
- **Rich Ecosystem Visibility:** Built-in Lookout UI, Binoculars, [Prometheus](/tools/prometheus/) metrics, OpenSSF Best Practices badge, and active CNCF Sandbox commits (`v0.22.26`).

### Considerations

- **Higher Operational Complexity:** Operating Apache Pulsar, PostgreSQL, Redis, multiple ingesters, and per-cluster Executors is overkill for small single-cluster teams.
- **Bypasses `kube-scheduler`:** Teams relying heavily on custom in-cluster scheduler plugins or mutating admission behaviors should validate compatibility with Armada's direct node-binding flow.
- **Upstream Image Namespace:** Docker images are published under `gresearch/armada*` rather than an `armadaproject` org namespace.

{{< callout title="Did You Know?" type="info" >}}
Armada's scheduler explicitly targets classic game-theoretic fairness criteria—**sharing incentive**, **strategy-proofness**, **envy-freeness**, **Pareto efficiency**, and **preemption stability**—and has been handling millions of daily batch jobs in production since 2020.
{{< /callout >}}

## Related Tools

- [Kubernetes](/tools/kubernetes/) — Worker cluster platform executing Armada-leased Pods
- [Kueue](/tools/kueue/) — Lightweight Kubernetes-native job-queuing alternative
- [Volcano](/tools/volcano/) — CNCF batch and AI scheduling system operating inside Kubernetes clusters
- [Apache Pulsar](/tools/pulsar/) — Event-streaming backbone powering Armada's control-plane messaging
- [Prometheus](/tools/prometheus/) — Metrics backend for monitoring queue depth and cluster utilization
- [Helm](/tools/helm/) — Package manager hosting the Armada chart on Artifact Hub

## Primary Sources

- [Armada GitHub Repository & README](https://github.com/armadaproject/armada/blob/master/README.md)
- [Armada v0.22.26 Release Notes](https://github.com/armadaproject/armada/releases/tag/v0.22.26)
- [Armada System Overview Documentation](https://github.com/armadaproject/armada/blob/master/docs/system_overview.md)
- [Armada Scheduling and Preempting Jobs](https://github.com/armadaproject/armada/blob/master/docs/scheduling_and_preempting_jobs.md)
