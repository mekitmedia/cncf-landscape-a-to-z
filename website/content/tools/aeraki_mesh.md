---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.544435'
description: Aeraki Mesh allows you to manage any layer-7 traffic in a service mesh
homepage_url: https://www.aeraki.net
latest_release: '1.4.1'
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Aeraki Mesh
release_url: https://github.com/aeraki-mesh/aeraki/releases/tag/1.4.1
repo_url: https://github.com/aeraki-mesh/aeraki
status: completed
title: Aeraki Mesh
---

## Overview

Aeraki Mesh is a **CNCF Sandbox** project designed to manage **non-HTTP Layer-7 traffic** inside a service mesh—specifically complementing [Istio](/tools/istio/) and [Envoy](/tools/envoy/). While most service meshes focus heavily on HTTP and gRPC and treat everything else as opaque TCP, Aeraki handles RPC, messaging, and caching protocols such as **Dubbo, Thrift, bRPC, tRPC, Kafka, Redis**, and proprietary internal protocols.

By explicitly leaving HTTP/gRPC traffic to Istio, Aeraki avoids reinventing existing HTTP mesh capabilities while letting enterprises apply uniform routing, rate limiting, observability, and security policies across *all* microservices protocols.

## Architecture & How It Works

Aeraki Mesh splits responsibilities between the **Aeraki control plane** (which translates high-level rules into Istio `EnvoyFilter` CRDs and acts as the **MetaRDS** dynamic route server) and **[MetaProtocol Proxy](https://github.com/aeraki-mesh/meta-protocol-proxy)** running inside Envoy sidecars on the data plane.

```mermaid
flowchart LR
    Op["Operator"] -->|"ApplicationProtocol & Traffic Rules"| Aeraki["Aeraki Control Plane"]
    Aeraki -->|"Istio EnvoyFilter API"| Sidecar["Envoy Sidecar Proxy"]
    Aeraki -->|"MetaRDS (Dynamic Routes)"| Meta["MetaProtocol Proxy (Codec + Filter Chain)"]
    Sidecar --> Meta
    Meta -->|"Dubbo / Thrift / bRPC / Custom RPC"| Svc["Backend Service"]
    Sidecar -->|"Envoy Native Filters (Redis / Kafka)"| DataSvc["Redis / Kafka"]
```

### Why MetaRDS Matters

Standard Envoy **RDS (Route Discovery Service)** is built exclusively for HTTP. For protocols like Dubbo or Thrift, Envoy traditionally falls back to listener in-line routes—meaning any route update **breaks existing connections**. Aeraki's **MetaRDS** generalizes dynamic route discovery across Layer-7 protocols so route updates apply cleanly without dropping active connections.

## Key Capabilities

- **Extensible MetaProtocol Codec Model:** To add a proprietary RPC protocol, developers implement the C++ codec interface in `meta-protocol-proxy` and register an `ApplicationProtocol` CRD (`metaprotocol.aeraki.io/v1alpha1`)—no custom control plane required.
- **Broad Protocol Coverage:** Supports MetaProtocol implementations for **Dubbo, Thrift, bRPC, tRPC, qza, videoPacket**, and private protocols, alongside **Envoy native filters** for Dubbo, Thrift, Kafka, and slot-routed **Redis**.
- **Rich Traffic Management (MetaProtocol):** Request-level load balancing (including consistent hash / sticky sessions), circuit breaking, flexible Layer-7 packet-property route matching, version-based routing, traffic splitting, traffic mirroring, message mutation, and local/global rate limiting.
- **Observability:** Exports request-level metrics (latency, count, error rate), distributed tracing, and access logs for supported protocols.
- **Application-Level Filter Chain:** Lets teams write custom Layer-7 filters inside MetaProtocol Proxy when built-in policies are insufficient.
- **Peer Authorization:** Supports peer authorization at the interface/method granularity (note: *Request Authorization* remains unchecked on the upstream feature matrix).

## Security, Governance & Operations

- **Release & Maintenance Cadence (Important):** Although `aeraki-mesh/aeraki` is **not archived**, its last tagged release is **`1.4.1`** (August 20, 2023, upgrading Istio dependencies to **`1.18.1`**). Commit activity slowed to sporadic dependency bumps and a README update (latest commit **May 12, 2025**; last repo push **December 5, 2025**). Teams running current Istio/Kubernetes releases should thoroughly validate compatibility before adopting Aeraki in production.
- **Feature Parity Nuance:** Protocols built on **MetaProtocol** receive Aeraki's full feature matrix; **Envoy native filters** (such as Redis and Kafka) support only the subset of features exposed by the underlying Envoy filter.
- **Governance:** Apache-2.0 licensed, FOSSA license badge, and Steering Committee governance formalized in `1.4.1` (including Alauda and Boss Zhipin).

## Real-World Use Cases

- **Polyglot RPC Service Meshes:** Bring Dubbo, Thrift, or bRPC services under the same Istio control plane, tracing, and canary traffic-splitting workflows as HTTP/gRPC workloads.
- **Proprietary Internal Protocols:** Onboard closed-source binary RPC protocols into Envoy via a MetaProtocol codec without building a bespoke control plane from scratch.
- **Redis & Kafka Mesh Visibility:** Manage specialized slot-based Redis and Kafka traffic using Envoy native filters managed by Aeraki alongside Istio.

{{< callout title="Getting Started" type="code" >}}
Follow the official v1.x installation and quickstart docs to deploy Aeraki alongside [Istio](/tools/istio/):

- **Install Guide:** [aeraki.net/docs/v1.x/install/](https://www.aeraki.net/docs/v1.x/install/)
- **Quickstart Demo:** [aeraki.net/docs/v1.x/quickstart/](https://www.aeraki.net/docs/v1.x/quickstart/)

To register a protocol with MetaProtocol, apply an `ApplicationProtocol` CRD:

```yaml
apiVersion: metaprotocol.aeraki.io/v1alpha1
kind: ApplicationProtocol
metadata:
  name: dubbo
  namespace: istio-system
spec:
  protocol: dubbo
  codec: aeraki.meta_protocol.codec.dubbo
```

Building from source requires Go and Docker/Docker Compose (`make build` and `make docker-build`).
{{< /callout >}}

## Latest Release & Momentum

**[Aeraki Mesh `1.4.1`](https://github.com/aeraki-mesh/aeraki/releases/tag/1.4.1)** (published **August 20, 2023**) is the project's most recent tagged release:

- **Istio `1.18.1` & Repo Split:** Upgraded Istio dependencies to `1.18.1` (`#385`) and moved `api` and `client-go` packages into standalone repositories (`#366`).
- **Governance & Concurrency Updates:** Added Steering Committee definitions (`#374`–`#376`), aligned CoC mediation with the CNCF Code of Conduct Committee (`#380`), replaced `map[string]string` with `sync.Map` (`#363`), and bumped `golang.org/x/net`, `jwx`, and `runc`.
- **Current Activity Note:** Subsequent commits on `master` through May 2025 consist mainly of Go dependency bumps (`protobuf`, `x/net`, `x/crypto`), a flaky test fix, and README updates—with no newer release tag published yet.

## Ecosystem Comparison & Tradeoffs

| Dimension | Aeraki Mesh | [Istio](/tools/istio/) (Standalone) | [Linkerd](/tools/linkerd/) |
| --- | --- | --- | --- |
| **HTTP / gRPC Handling** | Delegated to Istio | Native first-class | Native first-class |
| **Non-HTTP L7 Protocols** | Dubbo, Thrift, bRPC, Redis, Kafka + custom MetaProtocol codecs | Limited built-in support; mostly opaque TCP | Primarily HTTP/gRPC/TCP |
| **Dynamic Non-HTTP Routing** | Aeraki **MetaRDS** (no dropped connections) | Static / inline EnvoyFilter config | Not applicable |
| **Release Velocity (2026)** | Slowed (last tag `1.4.1`, Aug 2023; last commit May 2025) | Very active | Active |

### Strengths

- **Focused Problem Statement:** Leaves HTTP to Istio and concentrates squarely on the hard non-HTTP Layer-7 gap (`~758` GitHub stars, Apache-2.0 license).
- **Reusable MetaProtocol Framework:** Makes onboarding proprietary RPC protocols dramatically easier than authoring full Envoy filters and control planes from scratch.
- **Connection-Safe Dynamic Routes:** MetaRDS prevents route-change disconnects common with Envoy inline routes.

### Considerations

- **Stalled Release Cadence:** Last release tag (`1.4.1`) dates from August 2023 targeting Istio `1.18.1`; carefully test compatibility against modern Istio and [Kubernetes](/tools/kubernetes/) versions.
- **Incomplete Security Checklist:** Upstream README leaves *Request Authorization* unchecked.
- **Split Feature Matrix:** Protocols using Envoy native filters do not inherit every MetaProtocol feature.

{{< callout title="Did You Know?" type="info" >}}
**Aeraki** (*Air-rah-ki*) is the Greek word for **“breeze.”** It deliberately refuses to manage HTTP traffic—relying on Istio instead—and was showcased at IstioCon 2021 and 2022, including Tencent Music's production deployment managing non-HTTP RPC protocols at scale.
{{< /callout >}}

## Related Tools

- [Istio](/tools/istio/) — Primary service mesh extended by Aeraki's `EnvoyFilter` control plane
- [Envoy](/tools/envoy/) — Sidecar data-plane proxy hosting MetaProtocol Proxy and native L7 filters
- [Linkerd](/tools/linkerd/) — Lightweight alternative CNCF Graduated service mesh focused on HTTP/gRPC/TCP
- [Kubernetes](/tools/kubernetes/) — Container orchestration platform hosting Aeraki CRDs and sidecar workloads

## Primary Sources

- [Aeraki Mesh GitHub Repository & README](https://github.com/aeraki-mesh/aeraki/blob/master/README.md)
- [Aeraki Mesh 1.4.1 Release Notes](https://github.com/aeraki-mesh/aeraki/releases/tag/1.4.1)
- [Aeraki Mesh MetaProtocol Documentation](https://github.com/aeraki-mesh/aeraki/blob/master/docs/metaprotocol.md)
- [Aeraki MetaProtocol Proxy Repository](https://github.com/aeraki-mesh/meta-protocol-proxy)
