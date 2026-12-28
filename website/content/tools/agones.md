---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.057000'
description: Agones is a library for hosting, running, and scaling dedicated game
  servers on Kubernetes.
homepage_url: https://agones.dev
latest_release: v1.63.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Agones
release_url: https://github.com/agones-dev/agones/releases/tag/v1.63.0
repo_url: https://github.com/agones-dev/agones
status: completed
title: Agones
---

## Overview

Agones is a **CNCF Sandbox** open-source platform for deploying, hosting, scaling, and orchestrating **dedicated multiplayer game servers** on [Kubernetes](/tools/kubernetes/). Rather than maintaining bespoke cluster-management software or proprietary game-server orchestrators, studios run any Linux-compatible game server binary inside a container and manage its full lifecycle through standard Kubernetes APIs and Custom Resource Definitions (CRDs).

Because backend game services (matchmaking, lobbies, leaderboards) and dedicated game servers can share the same Kubernetes foundation, teams consolidate tooling, observability, and operational practices across cloud and on-premises environments.

## Architecture & How It Works

Agones extends Kubernetes with custom controllers and CRDs (`GameServer`, `GameServerSet`, `Fleet`, `FleetAutoscaler`, and `GameServerAllocation`). Each game server pod runs alongside the Agones SDK sidecar so the server process can signal readiness, emit health pings, inspect configuration, and update Counters and Lists without speaking directly to the Kubernetes API server.

```mermaid
flowchart LR
    Match["Matchmaker / Backend"] -->|"GameServerAllocation"| Alloc["Agones Allocator / K8s API"]
    Autoscaler["FleetAutoscaler (Buffer Policy)"] --> Fleet["Fleet (Warm Pool)"]
    Fleet --> GSS["GameServerSet"]
    GSS --> GS["GameServer Pod + SDK Sidecar"]
    Alloc --> GS
    Player["Game Clients"] -->|"Direct HostPort (UDP/TCP)"| GS
    Ctrl["Agones Controller (Dedicated Node Pool)"] --> Fleet
    Ctrl --> GS
```

### Core Resource Model

- **`GameServer` (`agones.dev/v1`):** Represents a single dedicated game server process and its network exposure via four `portPolicy` modes: `Dynamic` (allocates a free `hostPort`), `Static` (user-defined `hostPort`), `Passthrough` (sets `containerPort` equal to the dynamically selected `hostPort`), or `None`.
- **`Fleet` (`agones.dev/v1`):** Maintains a warm pool of `Ready` or `Allocated` `GameServer` instances available for immediate player allocation. Supports `RollingUpdate` (default `maxSurge: 25%`, `maxUnavailable: 25%`) and `Recreate` replacement strategies so servers with active players are never abruptly terminated.
- **`FleetAutoscaler` (`autoscaling.agones.dev/v1`):** Dynamically scales a target `Fleet` in the same namespace using buffer policies (absolute count or percentage of `Ready` capacity maintained above `Allocated` servers).

## Key Capabilities

- **Language-Agnostic Linux Containers:** Host any game server that runs on Linux—written in C++, C#, Rust, Go, Unity, or Unreal—inside standard container images with whatever runtime dependencies it needs.
- **Cloud & On-Premises Scheduling Modes:** `Packed` scheduling (default) bin-packs `GameServer` pods onto dynamic cloud node pools to maximize cluster autoscaling efficiency; `Distributed` scheduling spreads servers across static on-premises clusters.
- **Stable Counters & Lists Capacity Tracking:** As of `v1.63.0`, Counter and List RPCs are part of the stable SDK proto and promoted to stable in the **Go, C#, and Rust SDKs**, replacing the removed alpha `PlayerTracking` model.
- **Wasm Allocation Plugins (Alpha in `v1.63.0`):** With the `WasmAllocation` feature gate enabled, a `wasm` field on `GameServerAllocation` executes a WebAssembly plugin against the selected `GameServer` JSON during allocation (including via the allocator service).
- **Metrics, Diagnostics & Ping Service:** Exports game-server-specific metrics for [Prometheus](/tools/prometheus/) and ops dashboards, alongside a ping service for client latency checks and PodDisruptionBudgets placed in the release namespace.
- **Kubernetes 1.35–1.37 Compatibility:** Maintained on an active release cadence matching recent Kubernetes releases.

## Security, Governance & Operations

- **Dedicated System Node Pools:** For production isolation and resiliency, upstream docs recommend scheduling Agones control-plane components on dedicated nodes labeled `agones.dev/agones-system=true` and tainted `agones.dev/agones-system=true:NoExecute`, separate from player-facing game server nodes.
- **Helm 4.1.3+ & Schema Validation:** Current Helm installation docs require **Helm 4.1.3+** and validate chart values with a Helm JSON schema (if an edge case triggers a false positive, `--skip-schema-validation` provides an escape hatch).
- **Unhealthy-Before-Ready Backoff:** When the `SidecarContainers` feature gate is enabled in `v1.63.0`, a `GameServer` that becomes `Unhealthy` before calling `Ready()` is replaced after an exponential backoff delay (starting at 10s after the initial failure window, doubling up to 5m, and resetting after a healthy sibling reaches `Ready` or 10m without failure) to prevent tight crash-restart loops.
- **Governance & Supply Chain:** Apache-2.0 licensed with OpenSSF Best Practices badge, FOSSA license scanning, and a published release process under `docs/governance/release_process.md`.

## Real-World Use Cases

- **Session-Based Multiplayer Games:** Keep warm pools of dedicated match servers ready in `Fleet`s so matchmakers allocate zero-cold-start servers via `GameServerAllocation`.
- **Zero-Disruption Live Patches:** Roll out new game server builds using `Fleet` `RollingUpdate` strategies while draining older instances only after active player matches conclude.
- **Hybrid Cloud & Edge Hosting:** Run `Packed` fleets on hyperscaler node pools for burst demand and `Distributed` fleets on bare-metal POPs close to players to minimize RTT.
- **Unified Game Platform Operations:** Colocate matchmaking, social services, and dedicated game servers on one Kubernetes substrate instead of running two separate infrastructure stacks.

{{< callout title="Getting Started" type="code" >}}
With **Helm 4.1.3+** and a supported Kubernetes cluster (`1.35`, `1.36`, or `1.37`), install Agones into a dedicated `agones-system` namespace:

```bash
helm repo add agones https://agones.dev/chart/stable
helm repo update
helm install my-release --namespace agones-system --create-namespace agones/agones
```

Then declare a minimal `Fleet` (`agones.dev/v1`) and attach a buffer-based `FleetAutoscaler`:

```yaml
apiVersion: "autoscaling.agones.dev/v1"
kind: FleetAutoscaler
metadata:
  name: fleet-autoscaler-example
spec:
  fleetName: fleet-example
  policy:
    type: Buffer
    buffer:
      bufferSize: 5
```

For production clusters, label your control-plane node pool with `agones.dev/agones-system=true` and add the `NoExecute` taint before installing.
{{< /callout >}}

## Latest Release & Momentum

**[Agones `v1.63.0`](https://github.com/agones-dev/agones/releases/tag/v1.63.0)** (published **December 17, 2026**) consolidates capacity tracking and advances allocation extensibility:

- **Stable Counters & Lists SDKs:** Counter and List RPCs moved into the stable SDK proto and are promoted to stable in the Go, C#, and Rust SDKs (zero-value Counter increments/decrements are now no-ops).
- **Breaking Change — `PlayerTracking` Removed:** Removes the alpha `PlayerTracking` feature, `spec.players` / `status.players` fields, the `PlayerAllocationFilter` feature gate, and `PlayerTracking` methods from SDK protos and Go, C#, and Unity SDKs. Migrate to Counters and Lists before upgrading.
- **Wasm Allocation Plugins (Alpha):** Promotes `WasmAllocation` to Alpha (off by default) with a compiled Wasm module cache and an `allocation-wasm` example plugin.
- **Batch Allocator & Helm Hardening:** Fixes concurrency and reconnect issues in the processor allocator gRPC stream handler, places controller/extensions/ping PDBs in the release namespace, adds `agones.extraObjects` for rendering arbitrary extra manifests, and updates supported Kubernetes versions to **1.35, 1.36, and 1.37**.

## Ecosystem Comparison & Tradeoffs

| Dimension | Agones | Standard K8s `Deployment` | [Armada](/tools/armada/) |
| --- | --- | --- | --- |
| **Workload Shape** | Stateful, direct-UDP/TCP dedicated game servers | Stateless HTTP/gRPC microservices | High-throughput batch / HPC jobs across clusters |
| **Update Safety** | Protects `Allocated` sessions with active players | Terminates pods via rolling replacement | Job-completion queue semantics |
| **Client Networking** | Direct `hostPort` (`Dynamic`, `Static`, `Passthrough`) | `Service` / Ingress / Gateway L4-L7 load balancing | Internal cluster job networking |
| **Autoscaling Unit** | Ready-server buffer via `FleetAutoscaler` | CPU/memory/custom metrics via HPA | Multi-user fair queuing (DRF) |

### Strengths

- **Purpose-Built Game Server Semantics:** Solves the hardest Kubernetes mismatches for multiplayer gaming—direct port exposure, active-player drain protection, and warm-pool allocation—out of the box.
- **Mature CNCF Sandbox Track Record:** Over `7,129` GitHub stars, active release cadence (`v1.63.0`), Apache-2.0 license, OpenSSF Best Practices badge, and broad multi-language SDK coverage.
- **Cost-Aware Placement:** Switch between `Packed` (dynamic cloud bin-packing) and `Distributed` (static on-prem spreading) without changing game server code.

### Considerations

- **Breaking Migration in `v1.63.0`:** Clusters or SDK callers still referencing alpha `PlayerTracking` fields or `PlayerAllocationFilter` must migrate to Counters and Lists before upgrading.
- **Operational Isolation Required:** Running Agones controllers on the same nodes as CPU/memory-saturated game servers risks control-plane contention; dedicate a tainted system node pool in production.
- **Experimental Allocation Hooks:** `WasmAllocation` is Alpha and disabled by default, and teams should verify Helm 4.1.3+ compatibility in CI/CD pipelines.

{{< callout title="Did You Know?" type="info" >}}
*Agones* derives from the Greek word *agōn*, translating roughly to “contest,” “competition at games,” and “gathering.” The project launched in 2018 and is currently running its first **Annual Agones Survey** (open through February 15, 2027) via the `v1.63.0` release announcement.
{{< /callout >}}

## Related Tools

- [Kubernetes](/tools/kubernetes/) — Underlying container orchestration platform extended by Agones CRDs
- [Helm](/tools/helm/) — Primary package manager for installing and configuring Agones (`4.1.3+`)
- [Prometheus](/tools/prometheus/) — Metrics scraping and alerting backend for GameServer and Fleet telemetry
- [Armada](/tools/armada/) — Companion CNCF Sandbox scheduler focused on multi-cluster batch/HPC workloads rather than real-time sessions

## Primary Sources

- [Agones GitHub Repository & README](https://github.com/agones-dev/agones/blob/main/README.md)
- [Agones v1.63.0 Release Notes](https://github.com/agones-dev/agones/releases/tag/v1.63.0)
- [Agones Overview Documentation](https://github.com/agones-dev/agones/blob/main/site/content/en/docs/Overview/_index.md)
- [Agones Fleet Specification](https://github.com/agones-dev/agones/blob/main/site/content/en/docs/Reference/fleet.md)
- [Agones GameServer Specification](https://github.com/agones-dev/agones/blob/main/site/content/en/docs/Reference/gameserver.md)
- [Agones Fleet Autoscaler Specification](https://github.com/agones-dev/agones/blob/main/site/content/en/docs/Reference/fleetautoscaler.md)
- [Agones Helm Installation Documentation](https://github.com/agones-dev/agones/blob/main/site/content/en/docs/Installation/Install%20Agones/helm.md)
