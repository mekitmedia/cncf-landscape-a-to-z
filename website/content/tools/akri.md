---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.401846'
description: A Kubernetes Resource Interface for the Edge
homepage_url: https://docs.akri.sh/
latest_release: v0.14.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Akri
release_url: https://github.com/project-akri/akri/releases/tag/v0.14.0
repo_url: https://github.com/project-akri/akri
status: completed
title: Akri
---

## Overview

Akri (**A Kubernetes Resource Interface for the Edge**) is a **CNCF Sandbox** project written in Rust that exposes heterogeneous leaf devices—such as IP cameras, USB sensors, and OPC UA industrial equipment—as native resources in a [Kubernetes](/tools/kubernetes/) cluster. Many edge devices are far too small to run Kubernetes themselves; Akri extends the Kubernetes **device plugin framework** from static cloud hardware (like GPUs) to dynamic, intermittently connected edge peripherals.

Its control loop follows three plain steps: **you name it** (`Configuration` CRD), **Akri finds it** (Discovery Handlers + Agent + `Instance` CRD), and **you use it** (Controller-deployed broker Pods + stable Services).

## Architecture & How It Works

Akri consists of **five key components**: two Custom Resource Definitions (`Configuration` and `Instance`), pluggable **Discovery Handlers**, a per-Node **Agent** implementing the Kubernetes Device Plugin interface, and a custom **Controller**.

```mermaid
flowchart LR
    Op["Operator"] -->|"Apply Configuration CRD"| K8sAPI["Kubernetes API Server"]
    K8sAPI -->|"Watch Config"| Agent["Akri Agent (Device Plugin, Rust)"]
    DH["Discovery Handlers (ONVIF, udev, OPC UA)"] -->|"Report Devices"| Agent
    Agent -->|"Create / Update Instance CRD"| K8sAPI
    K8sAPI -->|"Watch Instances"| Ctrl["Akri Controller"]
    Ctrl -->|"Deploy Broker Pods + Services"| Broker["Broker Pods (Instance & Config Services)"]
    Broker <-->|"Connect & Read"| Leaf["Edge Leaf Devices (Cameras, USB, OPC UA)"]
```

### Two-CRD Coordination Model

- **`Configuration` CRD:** Declares *what* to discover (protocol filter such as ONVIF, udev, or OPC UA), how many nodes may share a device (`spec.capacity`), the `brokerPodSpec` to launch when a device appears, an `instanceServiceSpec` targeting one specific device's broker(s), and a `configurationServiceSpec` exposing *all* brokers for that Configuration behind one stable Service.
- **`Instance` CRD:** Represents an individual discovered resource (e.g. 5 visible IP cameras produce 5 `Instance` resources). Stores internal sharing and availability state and is managed exclusively by Akri—not manually edited by operators.

## Key Capabilities

- **Dynamic Edge Device Discovery:** Continuously monitors node visibility as leaf devices appear, disappear, or reconnect, updating Kubernetes resource advertisements automatically.
- **Built-In & Extensible Discovery Handlers:** Ships **ONVIF**, **udev**, **OPC UA**, and **debug-echo** handlers. Since `v0.4.0`, handlers deploy as standalone DaemonSets (`<handler>.discovery.enabled=true`) to keep the Agent footprint small (or bundled together via `agent.full=true`).
- **Automated Broker Pods & Dual Services:** Eliminates manual Pod/Node tracking by launching broker Pods per discovered device and creating stable Kubernetes Services at both per-device (`Instance`) and fleet (`Configuration`) granularity.
- **High-Availability Resource Sharing:** Setting `spec.capacity` > 1 allows multiple nodes to access a shared network-attached device (such as an IP camera), enabling failover if one node goes offline.
- **Multi-Architecture Linux Edge Support:** Supports Linux Nodes on **`amd64`**, **`arm64v8`**, and **`arm32v7`** (tested across K3s, Kubernetes, and [MicroK8s](/tools/microk8s/)).
- **Modern Rust Control Plane (`v0.14.0`):** Built on `kube-rs` `1.0`, `tonic` `0.13`, `prost` `0.13`, `hyper` `1.0`, `rustls` `0.23`, and Rust `1.88`, clearing key RUSTSEC advisories and supporting ArgoCD-safe CRD sync.

## Security, Governance & Operations

- **Device Mount Validation (`v0.14.0`):** Adds configurable device mount permissions in the `udev` Discovery Handler plus mount-permission checks and YAML `discoveryDetails` validation inside Akri's validating webhook.
- **Scheduling & Tolerations (`v0.14.0`):** Supports Kubernetes tolerations on the Agent, Controller, and webhook deployments for tainted edge nodes, and fixes `imagePullPolicy` / `nodeSelector` indentation in Helm templates.
- **GitOps-Safe CRDs:** `v0.14.0` strips null values and preserves `name`/`namespace` for clean [Argo](/tools/argo/) CD CRD syncing, and adds Akri CRDs to `kubectl get all`.
- **Kubernetes Baseline & Governance:** Apache-2.0 licensed. Requires **Kubernetes v1.33 or higher** as of `v0.14.0` (CI matrix covers `1.33`, `1.34`, and `1.36`).

## Real-World Use Cases

- **Retail & Smart-City Video Analytics:** Automatically discover IP/ONVIF cameras across branch sites and deploy frame-server broker Pods feeding inference pipelines.
- **Warehouse & Lab USB Peripherals:** Expose USB barcode scanners, serial adapters, or depth sensors on edge Linux nodes via `udev` without static hostPath wiring.
- **Industrial IoT (IIoT):** Connect OPC UA factory machinery to containerized telemetry collectors with automatic recovery when devices or nodes cycle.
- **Embedded Hardware Exposure:** Expose embedded GPUs and FPGAs alongside leaf devices inside one unified edge resource model.

{{< callout title="Getting Started" type="code" >}}
On a **Kubernetes v1.33+** cluster with [Helm](/tools/helm/) installed, add the stable Akri chart repository and enable only the Discovery Handler(s) you need:

```bash
helm repo add akri-helm-charts https://project-akri.github.io/akri/
helm repo update

# Install Akri with the udev Discovery Handler enabled
helm install akri akri-helm-charts/akri \
  --set udev.discovery.enabled=true
```

Enable `onvif.discovery.enabled=true` or `opcua.discovery.enabled=true` as needed, or set `agent.full=true` to use the legacy all-in-one Agent image with embedded handlers. Sample brokers and apps now live in [`project-akri/examples`](https://github.com/project-akri/examples).
{{< /callout >}}

## Latest Release & Momentum

**[Akri `v0.14.0`](https://github.com/project-akri/akri/releases/tag/v0.14.0)** (published **September 1, 2026**) is Akri's first release since `v0.13.8`, delivering a major stack modernization:

- **Rust & Kubernetes Stack Upgrade:** Moves to `kube-rs` `1.0`, `tonic` `0.13`, `prost` `0.13`, `hyper` `1.0`, `rustls` `0.23`, `prometheus` `0.14.0`, and Rust `1.88`, while dropping `async-std`, `humantime`, and `rustls-pemfile`.
- **Security & Advisories Cleared:** Resolves `RUSTSEC-2024-0437`, `RUSTSEC-2025-0052`, `RUSTSEC-2025-0134`, and `RUSTSEC-2026-0098` / `-0099` / `-0104`, and adds device mount-permission checks in the webhook.
- **Operational Ergonomics:** Adds toleration support for Agent/Controller/webhook, device-plugin environment variables, YAML `udev` `discoveryDetails` in the validating webhook, ArgoCD-safe CRD sync, and `kubectl get all` inclusion.
- **Repo Separation & K8s Baseline:** Moves sample brokers/apps to `project-akri/examples` and advances the supported Kubernetes baseline to **≥ 1.33** (CI testing `1.33`, `1.34`, `1.36`).

## Ecosystem Comparison & Tradeoffs

| Dimension | Akri | Native K8s Device Plugin | [KubeEdge](/tools/kubeedge/) |
| --- | --- | --- | --- |
| **Target Problem** | Discover & expose dynamic leaf devices as K8s resources | Advertise static node-local hardware (e.g. GPUs) | Full edge-cloud Kubernetes node & device-twin platform |
| **Device Volatility** | Built for devices appearing/disappearing constantly | Assumes mostly static attached hardware | Edge autonomy + MQTT device twin sync |
| **Footprint** | Lightweight Rust Agent + Controller + modular handlers | Single daemon per hardware vendor | Broader cloudcore/edgecore control plane |
| **Protocol Extensibility** | Pluggable gRPC Discovery Handlers (`ONVIF`, `udev`, `OPC UA`) | Vendor-specific Go plugin binary | Device mappers / CRD device models |

### Strengths

- **Clean Abstraction for Edge Peripherals:** Bridges the gap between tiny non-Kubernetes leaf devices and standard Kubernetes scheduling/Service discovery.
- **Lean, Modern Rust Footprint:** Low memory overhead on constrained edge nodes (`amd64`, `arm64v8`, `arm32v7`) with ~`1,270` GitHub stars, Apache-2.0 license, and freshly cleared RUSTSEC advisories.
- **Modular Handler Architecture:** Install only the Discovery Handlers your site actually needs, and write custom handlers for proprietary protocols.

### Considerations

- **Kubernetes ≥ 1.33 Required:** Edge clusters pinned to older Kubernetes minors must upgrade before adopting `v0.14.0`.
- **Custom Protocol Effort:** Proprietary industrial or serial protocols require authoring both a custom Discovery Handler and a broker Pod container.
- **Relocated Examples:** Sample brokers and demo apps moved to `project-akri/examples` in `v0.14.0`, so older external guides may contain outdated repo paths.

{{< callout title="Did You Know?" type="info" >}}
*Akri* means **“edge”** in Greek and also serves as an acronym for **“A Kubernetes Resource Interface.”** Its docs and `Instance` coordination model are designed so even a cluster of Raspberry Pi 4 nodes can discover IP cameras and automatically fail over brokers if a node drops offline.
{{< /callout >}}

## Related Tools

- [Kubernetes](/tools/kubernetes/) — Core container orchestrator whose Device Plugin framework Akri extends
- [Helm](/tools/helm/) — Recommended deployment mechanism via `akri-helm-charts/akri`
- [MicroK8s](/tools/microk8s/) — Lightweight Kubernetes distribution regularly tested in Akri CI
- [KubeEdge](/tools/kubeedge/) — Broader CNCF edge-computing platform extending Kubernetes to edge nodes

## Primary Sources

- [Akri GitHub Repository & README](https://github.com/project-akri/akri/blob/main/README.md)
- [Akri v0.14.0 Release Notes](https://github.com/project-akri/akri/releases/tag/v0.14.0)
- [Akri Architecture Overview](https://github.com/project-akri/akri-docs/blob/main/docs/architecture/architecture-overview.md)
- [Akri Getting Started Documentation](https://github.com/project-akri/akri-docs/blob/main/docs/user-guide/getting-started.md)
