---
cncf_status: sandbox
custom_content: true
date: '2026-10-27T15:20:44.206499'
description: A secure-by-default agent execution runtime for running millions of sandboxes.
homepage_url: https://ate.dev/
latest_release: v1.1.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Agent Substrate
release_url: https://github.com/agent-substrate/substrate/releases/tag/v1.1.0
repo_url: https://github.com/agent-substrate/substrate
status: completed
title: Agent Substrate
---

## Overview

Agent Substrate is a **CNCF Sandbox** security-hardened, zero-trust runtime engineered to run millions of sandboxed, stateful AI agents—referred to as **actors**—on [Kubernetes](/tools/kubernetes/). Because autonomous agents spend most of their lifetime idle waiting for LLM responses, tool callbacks, or human input, Substrate decouples the actor lifecycle from Kubernetes Pod scheduling: idle actors are suspended (capturing full RAM and filesystem snapshots) and active actors resume in **under 500ms** on a small pool of pre-warmed sandbox workers.

The result is **10x–30x higher density** than standard containers with **VM-grade isolation**, **zero credentials inside the sandbox**, and compatibility with standard OCI container images across any agent framework.

## Architecture & How It Works

Instead of creating one Kubernetes Pod per agent, Agent Substrate runs a focused control plane (`ate-api-server`) built for high-QPS, low-latency actor operations (>500 activations/second) while relying on Kubernetes for infrastructure and `WorkerPool` Pod provisioning.

```mermaid
flowchart LR
    Client["Client / Agent Harness"] -->|"Inbound Request"| Router["atenet-router (Ingress Router)"]
    Router --> API["ate-api-server (Actor Control Plane)"]
    API -->|"Suspend / Resume (<500ms)"| Worker["Pre-Warmed WorkerPool Pods"]
    Worker --> Sandbox["gVisor (runsc) or MicroVM (Kata / Cloud Hypervisor)"]
    Worker <-->|"RAM + FS Snapshots"| Store["Object Store / RustFS / GCS"]
    Sandbox -->|"Default-Deny Outbound"| Egress["atenet-egress (PEP + Credential Injection)"]
    Egress -->|"Injected Auth / Tokens"| Ext["LLM APIs / External Services"]
```

### Core Architectural Mechanisms

- **Actor Teleport & Full-State Snapshots:** Actors suspend onto snapshot storage (capturing both RAM and filesystem state) and resume onto any available worker in the pool without losing in-flight sessions or tool state.
- **Zero-Plain-Container Policy:** Every actor executes inside a dedicated gVisor (`runsc`) or Cloud Hypervisor / Kata Containers microVM sandbox with segregated compute, network, and storage. Plain Linux containers are explicitly unsupported.
- **Framework-Agnostic OCI Execution:** Runs unmodified OCI images, supporting [Agent Development Kit (ADK)](/tools/agent_development_kit/), LangChain, coding harnesses (Claude Code, Codex, Antigravity), and MCP servers without SDK lock-in.

## Key Capabilities

- **10x–30x Oversubscription:** Multiplexes large registries of stateful actors onto compact warm worker pools (the upstream Counter Demo runs ~250 stateful actors across just 8 physical pods).
- **Sub-500ms Resume & High Activation Rate:** Architecture docs document resume latency under `500ms` and throughput exceeding `500` activations per second.
- **Per-Agent Cryptographic Identity:** Active actors receive short-lived [SPIFFE](/tools/spiffe/) X.509 certificates by default, and the egress gateway can mint per-actor JWTs on demand carrying both actor identity and `atespace` grouping.
- **Zero Credentials in the Sandbox:** API keys, cloud tokens, and actor identity certs stay strictly outside the sandbox. `atenet-egress` injects credentials into approved outbound requests, denying prompt-injected or compromised agents anything to exfiltrate.
- **Default-Deny Networking & Replaceable PEP:** Actors boot on a private network stack with ingress exclusively through `atenet-router`, no lateral actor-to-actor or control-plane reachability, and a pluggable egress gateway acting as an external Policy Enforcement Point (PEP).
- **v1.0 API Stability & v1.1 Egress Features:** Committed to v1.0+ compatibility for public APIs, CLI, and config formats. `v1.1.0` adds IPv6 actor networking, WebSocket over HTTP/1.1 egress, RFC 8693 token exchange, HTTPS client-cert injection, custom CA bundles, and preview `ExternalVolumes`.

## Security, Governance & Operations

- **Strict Threat Model (Mutually Hostile Actors):** Designed so multiple untrusted tenants can share physical nodes without sharing a security boundary. In `v1.1.0`, every `WorkerPool`'s `NetworkPolicy` restricts worker egress strictly to `atenet-egress` (TCP `443` and `8443`) and DNS (`53`).
- **Sandbox Runtime Upgrades (`v1.1.0`):** Default `microvm` `SandboxConfig` advances to `v3` (Kata `4.4.0` and Cloud Hypervisor `v53.1`, addressing `GHSA-3r3x-6hgg-2m38`), and `gvisor-default` advances to `v9` (gVisor `20261207.3`), disabling `v6` and `v7` for security fixes. Custom gVisor configs require `20261026.0` or newer.
- **Host Kernel Tuning at Scale:** Linux hosts running more than ~1,000 sandboxes need larger kernel neighbor tables (`net.ipv4.neigh.default.gc_thresh1/2/3` set to `4096/16384/32768`); `hack/create-kind-cluster.sh` warns when the host remains at the default `1024`.
- **Contributor & Governance Discipline:** Apache-2.0 licensed. `CONTRIBUTING.md` enforces that every PR must link an issue labeled `ready-for-pr` before review.

## Real-World Use Cases

- **Multi-Tenant Autonomous AI Agents:** Safely execute untrusted LLM-generated code and tool calls in VM-grade sandboxes while keeping cloud credentials and API keys out of reach.
- **Stateful Coding Environments:** Keep persistent filesystem and working-memory state across long-running coding agent sessions (Claude Code, Codex, Antigravity) while paying for compute only during active turns.
- **Sandboxed MCP Servers:** Deploy Model Context Protocol servers as isolated actors with per-actor SPIFFE identity and fine-grained egress policy.
- **Ecosystem Runtimes:** Used as the underlying sandboxed runtime by CNCF Sandbox project [kagent](https://github.com/kagent-dev/kagent) and Google's [Agent Executor (`google/ax`)](https://github.com/google/ax).

{{< callout title="Getting Started" type="code" >}}
With Go, `kubectl`, and Docker (`buildx`) installed, spin up Agent Substrate and the stateful **Counter** demo on a local `kind` cluster:

```bash
git clone https://github.com/agent-substrate/substrate.git
cd substrate

# 1. Create a local kind cluster and image registry
hack/create-kind-cluster.sh
export ATE_INSTALL_KIND=true

# 2. Install Agent Substrate, PostgreSQL, and snapshot storage (rustfs)
go run ./cmd/ate-setup deploy ate-system --credential-provider='{"name":"k8s.io"}' \
  --ingress-allowed-spiffe-ids=spiffe://cluster.local/ns/ate-system/sa/atenet-client

# 3. Deploy the Counter demo and create/proxy an actor
go run ./cmd/ate-setup deploy demo counter
go install ./cmd/kubectl-ate
kubectl ate create actor my-counter-1 -a ate-demo-counter --template counter
kubectl ate proxy actor my-counter-1 -a ate-demo-counter
```
{{< /callout >}}

## Latest Release & Momentum

**[Agent Substrate `v1.1.0`](https://github.com/agent-substrate/substrate/releases/tag/v1.1.0)** (published **December 15, 2026**) builds on the project's v1.0 stability milestone:

- **Networking & Egress Expansion:** Adds IPv6 actor networking, WebSocket over HTTP/1.1 through `atenet-egress`, RFC 8693 token exchange, HTTPS client-cert injection, and custom CA bundles.
- **Security & Runtime Upgrades:** Upgrades default `microvm` SandboxConfig to `v3` (Kata `4.4.0` + Cloud Hypervisor `v53.1`, `GHSA-3r3x-6hgg-2m38`) and `gvisor-default` to `v9` (gVisor `20261207.3`), disabling `v6`/`v7`.
- **Preview Storage & Reliability:** Introduces preview `ExternalVolumes` and volume snapshots, local GCS snapshot token minting (avoiding STS quota bottlenecks), and forwarded actor DNS validation/sanitization.
- **Upgrade Caveats:** Tightens `WorkerPool` `NetworkPolicy` egress, enforces stricter `credential_uri` validation, sends EOF on stdin for microVM containers, and drops RAM (preserving files) when resuming actors suspended on disabled `v2`/`v6`/`v7` SandboxConfigs.

## Ecosystem Comparison & Tradeoffs

| Dimension | Agent Substrate | Standard K8s Pods | Raw gVisor / MicroVM Nodes |
| --- | --- | --- | --- |
| **Idle Resource Model** | Suspend/resume RAM + FS snapshots (`10x–30x` density) | Reserves CPU/RAM while idle | Manual snapshot lifecycle |
| **Resume Latency** | `<500ms` via pre-warmed worker pool | Full Pod scheduling & image pull | Runtime-dependent |
| **Isolation Boundary** | Mandatory gVisor or microVM (no plain containers) | Shared host kernel by default | Strong sandbox, no actor multiplexing |
| **Credential Handling** | Zero secrets in sandbox; injected by `atenet-egress` | Env vars / mounted Secrets inside container | Left to application / platform team |

### Strengths

- **High-Signal Momentum & Stability:** `~9,376` GitHub stars, Apache-2.0 license, CNCF Sandbox governance, and a formal v1.0+ API compatibility commitment.
- **Defense-in-Depth by Default:** Combines VM-grade sandboxing, [SPIFFE](/tools/spiffe/) X.509 identity, default-deny networking, and out-of-sandbox credential injection in one cohesive design.
- **Exceptional Density Economics:** Multiplexes hundreds or thousands of bursty stateful actors onto small warm worker pools without paying idle compute costs.

### Considerations

- **Upgrade State Transitions (`v1.0 -> v1.1`):** Actors suspended on old `v2` microVM or `v6`/`v7` gVisor SandboxConfigs resume without RAM (keeping files) when moving to security-patched `v3`/`v9` configs; rolling `ate-api-server` updates can also transiently reject `UpdateActor` calls during mixed-version rollouts.
- **Operational Prerequisites:** Large hosts (>1,000 sandboxes) require kernel neighbor-table tuning, and custom egress destinations/OTLP collectors require explicit `WorkerPool` `NetworkPolicy` rules under `v1.1.0`.
- **Plain Containers Unsupported:** Workloads that require direct host kernel features, unrestricted lateral networking, or raw in-container cloud IAM tokens do not fit Substrate's zero-trust model.

{{< callout title="Did You Know?" type="info" >}}
Agent Substrate intentionally calls its workloads **actors** rather than strictly AI agents—covering any bursty, untrusted, mostly-idle code execution. Its public Counter Demo multiplexes **~250 stateful actors across just 8 physical pods**, preserving both RAM and filesystem state across suspend/resume cycles.
{{< /callout >}}

## Related Tools

- [Kubernetes](/tools/kubernetes/) — Infrastructure layer managing Substrate's pre-warmed `WorkerPool` Pods
- [SPIFFE](/tools/spiffe/) — Workload identity standard used for short-lived per-actor X.509 certificates
- [SPIRE](/tools/spire/) — Production SPIFFE identity runtime commonly paired with zero-trust clusters
- [Agent Development Kit](/tools/agent_development_kit/) — Agent framework explicitly supported on Substrate while preserving session state across invocations

## Primary Sources

- [Agent Substrate GitHub Repository & README](https://github.com/agent-substrate/substrate/blob/main/README.md)
- [Agent Substrate v1.1.0 Release Notes](https://github.com/agent-substrate/substrate/releases/tag/v1.1.0)
- [Agent Substrate Architecture Documentation](https://github.com/agent-substrate/substrate/blob/main/docs/concepts/architecture.md)
- [Agent Substrate Quickstart & Installation Guide](https://github.com/agent-substrate/substrate/blob/main/docs/get-started/quickstart.md)
