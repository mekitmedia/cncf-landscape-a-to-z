---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:38.996718'
description: Kubernetes networking based on Open vSwitch
homepage_url: https://antrea.io
latest_release: v2.8.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Antrea
release_url: https://github.com/antrea-io/antrea/releases/tag/v2.8.0
repo_url: https://github.com/antrea-io/antrea
status: completed
title: Antrea
---

## Overview

Antrea is a **CNCF Sandbox** Kubernetes-native Container Network Interface (CNI) operating at Layer 3/4 to deliver Pod networking, Service load balancing, tiered security policies, and flow observability on top of **[Open vSwitch (OVS)](https://www.openvswitch.org/)**. Because OVS runs portably on both Linux and Windows, Antrea provides the same programmable virtual-switch data plane across mixed-OS [Kubernetes](/tools/kubernetes/) clusters on bare metal, private clouds, and public clouds.

## Architecture & How It Works

Antrea deploys a single-replica `Antrea Controller` `Deployment` alongside an `antrea-agent` `DaemonSet` on every Node (running two containers: `antrea-agent` and the OVS daemons, plus an init container that installs `antrea-cni` chained with `portmap` and `bandwidth` plugins and loads the OVS kernel module). All components ship in a single container image.

```mermaid
flowchart LR
    K8sAPI["Kubernetes API Server"] -->|"Watch Pods, NS, NetworkPolicies"| Ctrl["Antrea Controller (In-Memory API Server)"]
    Ctrl -->|"Incremental Protobuf Updates"| Agent["antrea-agent DaemonSet (Per Node)"]
    CLI["antctl / antctl observe"] -->|"REST API"| Ctrl
    CLI -->|"FlowStreamService (RBAC)"| Agg["Flow Aggregator"]
    Agent -->|"Flow Export (IPFIX)"| Agg
    Agent --> OVS["Open vSwitch Data Plane (Linux & Windows)"]
    OVS --> Pods["Pod Network Interfaces (antrea-cni)"]
    OVS <-->|"Overlay or noEncap / Hybrid"| Peer["Peer Node OVS"]
```

### Optimized Controller API Server

Rather than requiring an external database, Antrea Controller embeds the Kubernetes `apiserver` library to keep computed policy state **strictly in memory**:

- **Selective Node Delivery:** A Node receives a computed `NetworkPolicy` *if and only if* it applies to at least one Pod scheduled on that Node.
- **Incremental Protobuf Streaming:** Policy deltas are pushed incrementally serialized as Protobuf for minimal network overhead and fast convergence.
- **Optional for Pure Connectivity:** Clusters needing only Pod networking (without `NetworkPolicy`) can run without deploying the Controller.

## Key Capabilities

- **Tiered Antrea-Native Network Policies:** Extends standard Kubernetes `NetworkPolicy` with `Tier`, `Antrea ClusterNetworkPolicy` (ACNP), and `Antrea NetworkPolicy` (ANP) CRDs supporting priority ordering, cluster-level defaults, Node policies, L7 rules, ICMP/IGMP/multicast rules, and decision logging.
- **Overlay, `noEncap` & Hybrid Modes:** Supports encapsulated overlays and unencapsulated routing across cloud/bare-metal topologies—plus **`noEncap` Antrea Egress** and **dual-stack IPv4/IPv6 Egress** (`crd.antrea.io/v1beta2`) added in `v2.8.0`.
- **Flow Visibility & `antctl observe`:** Flow Aggregator collects Pod and host-network-to-Pod flows; `antctl observe` (`v2.8.0`) streams live or historical records with Namespace, Pod, Service, IP, label, direction, and policy-outcome filters in text, table, or JSON.
- **Traceflow & PacketCapture:** `Traceflow` CRDs inject synthetic packets—or trace live Pod traffic—through OVS to report hop-by-hop observations via `kubectl`, `antctl`, or the Antrea Web UI. `PacketCapture` and `SupportBundleCollection` aid deep incident triage.
- **Hardware Offloading & Multi-Cluster Federation:** Leverages OVS for hardware offload and federates multiple clusters with unified data-plane Services and security posture.
- **Windows Node Parity:** Shares the same OVS data-plane design on Linux and Windows Nodes (deployed exclusively as Pod Agents on Windows starting in `v2.8.0`).

## Security, Governance & Operations

- **Policy-Ready Pod Startup (`v2.8.0`):** Before enabling networking for a new Pod, Antrea waits for selecting `NetworkPolicy` rules to be realized (and, by default, for Controller policy sync via `waitForControllerBeforePodStart`). On Linux, containers wait to start until policies are ready; on Windows, containers lack connectivity until realization completes.
- **RBAC-Protected Flow Streaming:** `FlowStreamService` authenticates clients via Kubernetes bearer tokens or client certificates, enforces RBAC on virtual `flows` and `flows/identity` resources, and scopes disclosures by Namespace.
- **Host Firewall & SFTP Hardening (`v2.8.0`):** Installs host-network allow rules for Antrea tunnels, IPsec, WireGuard, and APIs on Nodes with default-drop host firewalls, and requires verified SFTP server host keys (`spec.fileServer.hostPublicKey`) for `SupportBundleCollection`/`PacketCapture` uploads unless explicitly opted out.
- **Node Requirements:** Every Linux Node requires the OVS kernel module, and `NodeIPAM` must run either in `kube-controller-manager` (e.g. `kubeadm --pod-network-cidr`) or in Antrea Controller.
- **Governance:** Apache-2.0 licensed, CII Best Practices badge, FOSSA license checks, and Go Report Card monitoring.

## Real-World Use Cases

- **Mixed Linux & Windows Microsegmentation:** Operate one consistent OVS-based CNI and tiered policy model across heterogeneous Linux and Windows Kubernetes clusters.
- **Zero-Trust Enterprise Policy Enforcement:** Use `Tier` and `Antrea ClusterNetworkPolicy` priorities to enforce non-overridable security baselines above application-team rules.
- **Self-Service Network Troubleshooting:** Diagnose dropped packets and asymmetric routes in seconds using `Traceflow`, `PacketCapture`, and `antctl observe`.
- **Dual-Stack Egress Control:** Pin outbound Pod traffic to predictable IPv4/IPv6 Egress IPs on the same Node—even in `noEncap` clusters.

{{< callout title="Getting Started" type="code" >}}
Verify `NodeIPAM` is enabled (for example via `--pod-network-cidr` on `kubeadm init`) and the Open vSwitch kernel module is available on each Node, then apply the `v2.8.0` manifest:

```bash
kubectl apply -f https://github.com/antrea-io/antrea/releases/download/v2.8.0/antrea.yml
```

Once running, stream live flow records from Flow Aggregator with the new `v2.8.0` CLI subcommand:

```bash
antctl observe --follow --namespace default --output table
```

For Helm installations, AKS/EKS/GKE setups, or Multi-cluster guides, see the [Antrea documentation](https://antrea.io/docs/).
{{< /callout >}}

## Latest Release & Momentum

**[Antrea `v2.8.0`](https://github.com/antrea-io/antrea/releases/tag/v2.8.0)** (published **December 17, 2026**) delivers major observability, Egress, and hardening improvements:

- **Flow Observability Suite:** Introduces `antctl observe`, `FlowStreamService` sequence numbers/resume tokens, allowed/denied/unprotected policy-outcome filters, Kubernetes RBAC auth, and host-network-to-Pod flow export.
- **Dual-Stack & `noEncap` Egress:** Adds dual-stack IPv4/IPv6 Egress via `crd.antrea.io/v1beta2` (retaining `v1beta1` as storage version) and `noEncap` Antrea Egress.
- **Hardening & Supply Chain:** Adds policy-ready Pod startup gating, default-drop host firewall allow rules, SFTP host key verification, release-matched embedded Multi-cluster manifests in `antctl`, and CNI plugins `v1.10.0`.
- **Breaking / Upgrade Notes:** Removes standalone Windows service Agents (replace with Pod Agents—no in-place migration), drops `linux/arm/v7` images/binaries, and makes `ExternalIPPool` gateway IPs non-allocatable and immutable.

## Ecosystem Comparison & Tradeoffs

| Dimension | Antrea | [Cilium](/tools/cilium/) | [Flannel](/tools/flannel/) |
| --- | --- | --- | --- |
| **Data Plane** | Open vSwitch (OVS) | eBPF | Linux bridge / VXLAN / host-gw |
| **Windows Support** | First-class OVS parity (Pod Agents) | Limited / Linux-first | Community / minimal |
| **Policy Model** | K8s `NetworkPolicy` + tiered ACNP/ANP/L7 | K8s `NetworkPolicy` + Cilium L3–L7/FQDN | None built in (pair with separate engine) |
| **Built-in Diagnostics** | `Traceflow`, `PacketCapture`, `antctl observe` | Hubble UI & CLI | Basic OS networking tools |

### Strengths

- **Linux + Windows Data-Plane Parity:** OVS enables one uniform networking and security architecture across both operating systems.
- **Rich Built-In Operations Tooling:** `Traceflow`, `PacketCapture`, `SupportBundleCollection`, and `antctl observe` dramatically shrink network debugging MTTR.
- **Lean, Datastore-Free Control Plane:** Selective Protobuf streaming keeps Agent memory and API chatter low with ~`1,822` GitHub stars, Apache-2.0 license, and active CNCF Sandbox velocity (`v2.8.0`).

### Considerations

- **Single-Replica Controller:** `Antrea Controller` currently supports only one replica (in-memory state without external persistence).
- **`v2.8.0` Upgrade Constraints:** Clusters using Windows service Agents, `linux/arm/v7` nodes, unverified SFTP uploads, or `ExternalIPPool` gateway IPs require planning before upgrading.
- **Kernel Module Prerequisite:** Every Linux Node needs the Open vSwitch kernel module loaded, and `NodeIPAM` must be explicitly configured.

{{< callout title="Did You Know?" type="info" >}}
All of Antrea's runtime components—Controller, Agent, OVS daemons, and `antrea-cni`—are packaged inside **one single container image**, and `Antrea Controller` needs no external datastore because it holds computed policy state in memory using the Kubernetes `apiserver` library.
{{< /callout >}}

## Related Tools

- [Cilium](/tools/cilium/) — eBPF-based CNCF Graduated CNI and observability alternative
- [Flannel](/tools/flannel/) — Lightweight Layer 3 overlay CNI for simple Kubernetes networking
- [Kubernetes](/tools/kubernetes/) — Orchestration platform providing Pod, Namespace, and `NetworkPolicy` APIs
- [Prometheus](/tools/prometheus/) — Metrics collection backend supported by Antrea's Prometheus integration

## Primary Sources

- [Antrea GitHub Repository & README](https://github.com/antrea-io/antrea/blob/main/README.md)
- [Antrea v2.8.0 Release Notes](https://github.com/antrea-io/antrea/releases/tag/v2.8.0)
- [Antrea Architecture Documentation](https://github.com/antrea-io/antrea/blob/main/docs/design/architecture.md)
- [Antrea Traceflow User Guide](https://github.com/antrea-io/antrea/blob/main/docs/traceflow-guide.md)
- [Antrea Getting Started Documentation](https://github.com/antrea-io/antrea/blob/main/docs/getting-started.md)
