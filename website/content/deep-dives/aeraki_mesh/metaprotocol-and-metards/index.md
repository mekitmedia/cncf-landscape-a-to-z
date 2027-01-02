---
title: "Aeraki Mesh Deep Dive: MetaProtocol, MetaRDS & Istio Compatibility"
date: 2026-12-28T20:18:00Z
draft: false
description: "Inside Aeraki Mesh's EnvoyFilter control plane, MetaRDS gRPC server, CRD constraints, C++ codec interface, and the Istio version skew every evaluator should know before running a PoC."
tools: ["aeraki_mesh"]
related_tools: ["istio", "envoy", "linkerd", "kubernetes"]
focus: "architecture-and-usage"
tech_watch_signal: "watch"
target_version: "1.4.1"
lab_verified: false
editorial_lock: false
---

If you already read the [Aeraki Mesh catalog page](/tools/aeraki_mesh/), you know *what* it does: extend [Istio](/tools/istio/) and [Envoy](/tools/envoy/) to manage non-HTTP Layer-7 protocols like Dubbo, Thrift, bRPC, tRPC, Kafka, and Redis.

This guide goes one level deeper—into the actual Go control plane, protobuf CRD definitions, C++ proxy codec interface, and real maintenance signals—so you can decide whether Aeraki Mesh deserves a PoC and kick-start informed tech watching.

---

## Tech-Watch Verdict & Health Check

- **Signal:** `watch` — *Strong architectural pattern for non-HTTP L7 service meshes, but active compatibility lag on the control plane makes it unsuitable to adopt blindly on modern Istio/Kubernetes clusters.*
- **Latest Tagged Release:** `1.4.1` (published August 20, 2023)
- **Repository Status:** Active / not archived across `aeraki-mesh/aeraki` (~758 stars, last commit May 12, 2025, last push December 5, 2025), `aeraki-mesh/api` (last push April 15, 2025), and `aeraki-mesh/meta-protocol-proxy` (~83 stars, last push March 29, 2025).

### The Key Finding: Control-Plane vs. Data-Plane Version Skew

Inspecting the actual dependency pins and PR history reveals a split between the two halves of Aeraki Mesh:

| Component | Repository | Verified Istio / K8s Target | Latest Notable Activity |
| --- | --- | --- | --- |
| **Control Plane** | [`aeraki-mesh/aeraki`](https://github.com/aeraki-mesh/aeraki/blob/master/go.mod) | **Istio `1.18.1`**, `k8s.io/client-go v0.27.0`, `controller-runtime v0.15.1`, `gateway-api v0.6.2` | Dependency bumps (`x/net`, `x/crypto`, `protobuf`) on Mar 29, 2025; README edit May 12, 2025. No tag after `1.4.1`. |
| **CRD / API Schemas** | [`aeraki-mesh/api`](https://github.com/aeraki-mesh/api) | Istio `1.18.1` (`8da6554`) | `SECURITY.md` added Apr 15, 2025. |
| **Data-Plane Proxy** | [`aeraki-mesh/meta-protocol-proxy`](https://github.com/aeraki-mesh/meta-protocol-proxy/pull/129) | **Istio `1.21`** (via PR `#129`) | Upgraded to Istio `1.21` and fixed build on Mar 29, 2025; tRPC added Dec 17, 2023. |

Meanwhile, [`aeraki-mesh/aeraki#422`](https://github.com/aeraki-mesh/aeraki/issues/422) (*"Adapt Aeraki to Istio 1.20"*) remains open alongside `#383` (*"CNCF TOC annual review due"*) and `#421` (*"Report the use of components with vulnerabilities in Aeraki"*).

> **Bottom line for evaluators:** Aeraki's architecture is genuinely worth studying—even if you are on a newer Istio release where you cannot drop `1.4.1` straight into production.

---

## Mental Model & Architecture Internals

Aeraki intentionally avoids replacing `istiod`. Instead, it acts as a **companion control plane** that watches Kubernetes/Istio services and Aeraki CRDs, emits Istio `EnvoyFilter` resources, and serves dynamic non-HTTP routes over **MetaRDS**.

```mermaid
sequenceDiagram
    participant Op as Platform Operator
    participant API as Kubernetes API Server
    participant Aeraki as Aeraki Control Plane (internal/)
    participant Istiod as istiod
    participant Proxy as Envoy Sidecar + MetaProtocol Proxy

    Op->>API: Apply ApplicationProtocol, ServiceEntry & MetaRouter
    API-->>Aeraki: Watch events (debounced 1s / max 10s)
    Aeraki->>API: Create/update Istio EnvoyFilter CRDs
    API-->>Istiod: Reconcile EnvoyFilter
    Istiod->>Proxy: Push listener & MetaProtocol filter config (xDS)
    Proxy->>Aeraki: Subscribe to MetaRDS (gRPC RouteDiscoveryService :15010)
    Aeraki-->>Proxy: Push dynamic RouteConfiguration (no connection drop)
```

### Control Plane Layout (`aeraki-mesh/aeraki/internal/`)

Instead of a monolithic `pkg/` tree, the Go control plane (`go 1.24`) is organized under `internal/`:

- **`internal/model/protocol/instance.go`** — Maps Kubernetes service port names to supported protocol enums (`Dubbo`, `Thrift`, `Mongo`, `Redis`, `MySQL`, `Kafka`, `Zookeeper`, `MetaProtocol`).
- **`internal/plugin/`** — Protocol-specific generators: `dubbo`, `kafka`, `metaprotocol`, `redis`, `thrift`, and `zookeeper`.
- **`internal/envoyfilter/`** — Defines the `Generator` interface (`Generate(*model.EnvoyFilterContext) ([]*model.EnvoyFilterWrapper, error)`) and writes `EnvoyFilter` CRDs to configure sidecar network filters.
- **`internal/xds/server.go`** — Runs a TLS-secured gRPC server (default `aeraki.istio-system:15010`, `grpcMaxConcurrentStreams = 1000000`) registering Envoy's standard **`routeservice.RegisterRouteDiscoveryServiceServer`**.
- **`internal/xds/cache_mgr.go`** — Maintains a `go-control-plane` `cachev3.SnapshotCache` keyed by `IDHash{}` and debounces pushes (`debounceAfter = 1s`, `debounceMax = 10s`) using `github.com/zhaohuabing/debounce`.

### Why Port Naming Is Load-Bearing

In `internal/model/protocol/instance.go`, Aeraki detects which services to manage strictly by splitting the port name on `-` and inspecting **token index 1**:

```go
func GetLayer7ProtocolFromPortName(name string) Instance {
	s := strings.Split(name, "-")
	if len(s) > 1 {
		return Parse(s[1])
	}
	return Unsupported
}
```

That means:
- `tcp-metaprotocol-dubbo` → `s[1] == "metaprotocol"` → handled by **MetaProtocol Proxy** with the `dubbo` codec.
- `tcp-redis-cache` → `s[1] == "redis"` → handled by **Envoy's native Redis filter** (via `internal/plugin/redis`).
- `dubbo-20880` → `s[1] == "20880"` → returns `Unsupported` and is silently ignored!

### MetaProtocol vs. Envoy Native Filters

Aeraki explicitly splits protocols into two integration tracks:
1. **MetaProtocol Track** (`brpc`, `dubbo`, `thrift`, `trpc`, and custom codecs) — Normalized request/response model with full feature parity: dynamic MetaRDS routes, consistent-hash LB, local/global rate limiting, traffic mirroring, message mutation, Istio stats, tracing, and peer auth.
2. **Envoy Native Filter Track** (`dubbo`, `thrift`, `kafka`, `redis`) — Used when a protocol's routing semantics don't fit stateless request/response matching (for example, Redis Cluster slot hashing based on request keys). Supports only the subset exposed by Envoy's built-in filter.

---

## Core Primitives & Configuration Anatomy

Every field below is verified directly against the protobuf definitions in [`aeraki-mesh/api`](https://github.com/aeraki-mesh/api/tree/main/metaprotocol/v1alpha1) and [`demo/metaprotocol-dubbo/`](https://github.com/aeraki-mesh/aeraki/tree/master/demo/metaprotocol-dubbo).

### 1. `ApplicationProtocol` (`metaprotocol.aeraki.io/v1alpha1`)

Registers a codec inside `meta-protocol-proxy` with the control plane. Notice from the protobuf codegen tag that it is **Cluster-scoped** (`+cue-gen:ApplicationProtocol:scope:Cluster`), even though upstream examples include `namespace: istio-system`:

```yaml
apiVersion: metaprotocol.aeraki.io/v1alpha1
kind: ApplicationProtocol
metadata:
  name: dubbo
  namespace: istio-system # ignored by K8s since CRD scope is Cluster
spec:
  protocol: dubbo
  codec: aeraki.meta_protocol.codec.dubbo
```

### 2. Service Port Binding (`ServiceEntry`)

From `demo/metaprotocol-dubbo/serviceentry.yaml`, a Dubbo service binds to MetaProtocol via `name: tcp-metaprotocol-dubbo`:

```yaml
apiVersion: networking.istio.io/v1alpha3
kind: ServiceEntry
metadata:
  name: dubbo-demoservice
  namespace: meta-dubbo
  annotations:
    interface: org.apache.dubbo.samples.basic.api.DemoService
spec:
  hosts:
    - org.apache.dubbo.samples.basic.api.demoservice
  ports:
    - number: 20880
      name: tcp-metaprotocol-dubbo
      protocol: TCP
  workloadSelector:
    labels:
      app: dubbo-sample-provider
  resolution: STATIC
```

### 3. `MetaRouter` (`metaprotocol.aeraki.io/v1alpha1`)

`MetaRouter` is the non-HTTP counterpart to Istio's `VirtualService`. Verified working example from `demo/metaprotocol-dubbo/metarouter-v1.yaml`:

```yaml
apiVersion: metaprotocol.aeraki.io/v1alpha1
kind: MetaRouter
metadata:
  name: test-metaprotocol-dubbo-route
  namespace: meta-dubbo
spec:
  hosts:
    - org.apache.dubbo.samples.basic.api.demoservice
  routes:
    - name: v1
      match:
        attributes:
          interface:
            exact: org.apache.dubbo.samples.basic.api.DemoService
          method:
            exact: sayHello
          foo:
            exact: bar
      route:
        - destination:
            host: org.apache.dubbo.samples.basic.api.demoservice
            subset: v1
```

Additional supported fields directly in `metaprotocol_metarouter.proto`:
- `gateways` (`repeated string`): attach routes to ingress gateways as well as sidecars.
- `routes[].match.attributes`: map of attribute name to `StringMatch` (`exact`, `prefix`, or RE2 `regex`). All conditions in a single `match` block use **AND** semantics; an empty value checks attribute presence.
- `routes[].route[].weight`: traffic splitting (`0`–`100`).
- `routes[].mirror` & `mirror_percentage`: shadow traffic mirroring.
- `routes[].request_mutation` & `response_mutation`: `KeyValue` pairs passed into the codec's `encode()` method.
- `local_rate_limit` (token bucket + conditional buckets) & `global_rate_limit` (domain, descriptor mapping, `request_timeout`, `deny_on_fail`).
- `export_to`: namespace visibility control (`"."`, `"*"`, or explicit namespaces).

### 4. Extending with a Proprietary Protocol (`meta-protocol-proxy`)

Inside [`aeraki-mesh/meta-protocol-proxy`](https://github.com/aeraki-mesh/meta-protocol-proxy), built-in codecs live under `src/application_protocols/` (`brpc`, `dubbo`, `thrift`, `trpc`), and built-in L7 filters live under `src/meta_protocol_proxy/filters/`:
- `router`
- `local_ratelimit`
- `global_ratelimit`
- `istio_stats`
- `metadata_exchange`

To add a proprietary RPC protocol, you implement three pure virtual methods in [`src/meta_protocol_proxy/codec/codec.h`](https://github.com/aeraki-mesh/meta-protocol-proxy/blob/master/src/meta_protocol_proxy/codec/codec.h):

1. `DecodeStatus decode(Buffer::Instance& buffer, Metadata& metadata)` — Return `WaitForData` until a full frame arrives, then `Done`.
2. `void encode(const Metadata& metadata, const Mutation& mutation, Buffer::Instance& buffer)` — Re-encode with any `request_mutation` / `response_mutation` key-values.
3. `void onError(const Metadata& metadata, const Error& error, Buffer::Instance& buffer)` — Emit protocol-native local replies (`RouteNotFound`, `ClusterNotFound`, `NoHealthyUpstream`, `BadResponse`, `OverLimit`).

> **Subtle API trap from `codec.h`:** Calling `metadata.put(key, value)` stores `std::any` metadata that is **never used for routing**. You *must* call **`metadata.putString(key, value)`** for any attribute you want `MetaRouter.spec.routes[].match.attributes` to match.

---

## Hands-On Kickstart Lab

{{< callout title="Lab Verification Status" type="info" >}}
**Source-verified from upstream manifests (`lab_verified: false`).** Commands below mirror `demo/install-demo.sh`, `test/e2e/scripts/istio.sh`, and `demo/metaprotocol-dubbo/install.sh` verbatim, and target **Istio `1.18.1`** + **Aeraki `1.4.1`** in an isolated local cluster (e.g., `kind` or `k3d`). They were not executed in this environment.
{{< /callout >}}

### 1. Clone Upstream and Install the Pinned Stack

Because `aeraki-mesh/aeraki` `1.4.1` is pinned to Istio `1.18.1`, use an isolated cluster matching that target version:

```bash
git clone https://github.com/aeraki-mesh/aeraki.git
cd aeraki

# Matches defaults in demo/install-demo.sh and test/e2e/scripts/istio.sh
export ISTIO_VERSION=1.18.1
export AERAKI_TAG=1.4.1

bash demo/install-demo.sh default
```

This runs `istio.sh`, `addons.sh`, `aeraki.sh`, and installs both `demo/metaprotocol-dubbo/` (namespace `meta-dubbo`) and `demo/metaprotocol-thrift/`.

### 2. Inspect Generated Control-Plane Artifacts

```bash
# Verify Aeraki control plane and MetaProtocol CRDs
kubectl get pods -n istio-system -l app=aeraki
kubectl get crd | grep aeraki.io

# Inspect EnvoyFilters generated from ServiceEntry port tcp-metaprotocol-dubbo
kubectl get envoyfilter -A
```

### 3. Apply and Test Dynamic Route Updates (MetaRDS)

```bash
# Route matching interface=DemoService, method=sayHello, foo=bar to subset v1
kubectl apply -f demo/metaprotocol-dubbo/metarouter-v1.yaml

# Switch to v2 or traffic split without dropping active TCP connections
kubectl apply -f demo/metaprotocol-dubbo/traffic-split.yaml

# Inspect MetaRouter resources and Aeraki logs for MetaRDS SnapshotCache pushes
kubectl get metarouter -n meta-dubbo
kubectl logs -n istio-system -l app=aeraki --tail=50
```

### 4. Clean Up

```bash
bash demo/metaprotocol-dubbo/uninstall.sh
bash demo/uninstall-demo.sh
```

---

## Sharp Edges, Gaps & Compatibility Gotchas

1. **Silent Random Winner on Duplicate `MetaRouter`s:** The `metaprotocol_metarouter.proto` spec explicitly warns: *"Only one MetaRouter should be defined for a MetaProtocol service. If more than one MetaRouters are found for a service, Aeraki will choose a random one to apply to that service."* Also, although the CRD is `Namespaced`, it behaves **mesh-scoped** unless restricted with `export_to`.
2. **Single-Host Limitation in `MetaRouter`:** `spec.hosts` is a list in the schema, yet the proto comment states: *"Only one host is supported now. If multiple hosts are specified, Only the first one takes effect."*
3. **Upstream Documentation Typo in `docs/metaprotocol.md`:** The example YAML in `aeraki-mesh/aeraki/blob/master/docs/metaprotocol.md` accidentally writes `- name: v2` and `- match:` as two separate list items. Always copy from `demo/metaprotocol-dubbo/*.yaml` or check the proto schema rather than that snippet.
4. **Custom Envoy Proxy Image Requirement:** Standard upstream `istio/proxyv2` images do not bundle `meta-protocol-proxy` C++ codecs—deploying custom codecs requires building and rolling out a custom Envoy/sidecar image via Bazel (see `aeraki-mesh/meta-protocol-proxy`).
5. **Security Feature Gap:** On the upstream feature matrix, *Peer Authorization on Interface/Method* is checked, while ***Request Authorization*** remains unchecked.
6. **Istio Compatibility Risk:** Running `aeraki-mesh/aeraki` `1.4.1` against newer Istio versions (1.20+) can fail on `EnvoyFilter` schema or `istio.io/api` changes; see open issue `#422`.

---

## When to Use It vs. Alternatives

| Dimension | Aeraki Mesh | [Istio](/tools/istio/) (Standalone) | Envoy Native L7 Filters (DIY) | [Linkerd](/tools/linkerd/) |
| --- | --- | --- | --- | --- |
| **Non-HTTP L7 Routing** | Dubbo, Thrift, bRPC, tRPC, custom codecs + Redis/Kafka | Opaque TCP unless using experimental/custom EnvoyFilters | Supported only for Envoy built-in filters (Dubbo, Thrift, Redis, Kafka) | Primarily HTTP/gRPC/TCP |
| **Dynamic Route Reload (No Drops)** | **MetaRDS** (`RouteDiscoveryService` gRPC) | HTTP/gRPC only (RDS); inline routes drop non-HTTP conns | Inline listener routes drop connections on update | N/A |
| **Onboarding Proprietary RPC** | Implement C++ `Codec` + `ApplicationProtocol` CRD | Build full Envoy filter + custom control plane | Build full Envoy filter + custom control plane | Not targeted |
| **Control-Plane Freshness (2026)** | Stalled at `1.4.1` (Istio `1.18.1`); proxy repo moved to Istio `1.21` | Very active | Follows Envoy release train | Active |
| **Best Fit** | Large orgs with legacy Dubbo/Thrift/proprietary RPC willing to maintain Envoy builds | Standard HTTP/gRPC/TCP microservices | Teams needing only basic Redis/Kafka Envoy features without a second control plane | Lightweight HTTP/gRPC meshes |

---

## Tech-Watch Radar & PoC Checklist

### What to Track Upstream
- [`aeraki-mesh/aeraki#422`](https://github.com/aeraki-mesh/aeraki/issues/422) — Control-plane adaptation to Istio 1.20+ (and whether a `1.5.x` release ever lands to align with `meta-protocol-proxy` PR `#129` on Istio `1.21`).
- [`aeraki-mesh/aeraki#383`](https://github.com/aeraki-mesh/aeraki/issues/383) — CNCF TOC annual review status and Sandbox health.
- [`aeraki-mesh/aeraki#421`](https://github.com/aeraki-mesh/aeraki/issues/421) — Open vulnerability report tracking transitive dependencies.
- [`aeraki-mesh/aeraki#105`](https://github.com/aeraki-mesh/aeraki/issues/105) — Production adopter stories and real-world protocol implementations.

### PoC Questions to Validate Before Adopting
- [ ] **Control-plane upgrade path:** Can `aeraki` `master` operate cleanly with your target Istio control-plane version, or would your team need to fork/maintain `EnvoyFilter` compatibility?
- [ ] **Image supply chain:** Are you prepared to build, patch, and CVE-scan custom Envoy sidecar images containing `meta-protocol-proxy` (and any proprietary C++ codecs)?
- [ ] **Failure semantics:** What happens to live RPC connections if the `aeraki` MetaRDS server restarts or if two teams accidentally create conflicting `MetaRouter` objects for the same FQDN?
- [ ] **Security posture:** Do you require L7 *Request Authorization* (JWT/claims) on non-HTTP RPC, which is currently unchecked on the upstream roadmap?

---

## Verified Primary & Code Sources

- [aeraki-mesh/aeraki README](https://github.com/aeraki-mesh/aeraki/blob/master/README.md)
- [aeraki-mesh/aeraki `go.mod`](https://github.com/aeraki-mesh/aeraki/blob/master/go.mod)
- [aeraki-mesh/aeraki `internal/xds/server.go`](https://github.com/aeraki-mesh/aeraki/blob/master/internal/xds/server.go)
- [aeraki-mesh/aeraki `internal/xds/cache_mgr.go`](https://github.com/aeraki-mesh/aeraki/blob/master/internal/xds/cache_mgr.go)
- [aeraki-mesh/aeraki `internal/model/protocol/instance.go`](https://github.com/aeraki-mesh/aeraki/blob/master/internal/model/protocol/instance.go)
- [aeraki-mesh/aeraki `docs/metaprotocol.md`](https://github.com/aeraki-mesh/aeraki/blob/master/docs/metaprotocol.md)
- [aeraki-mesh/aeraki `demo/install-demo.sh`](https://github.com/aeraki-mesh/aeraki/blob/master/demo/install-demo.sh)
- [aeraki-mesh/api `metaprotocol_application_protocol.proto`](https://github.com/aeraki-mesh/api/blob/main/metaprotocol/v1alpha1/metaprotocol_application_protocol.proto)
- [aeraki-mesh/api `metaprotocol_metarouter.proto`](https://github.com/aeraki-mesh/api/blob/main/metaprotocol/v1alpha1/metaprotocol_metarouter.proto)
- [aeraki-mesh/meta-protocol-proxy `codec.h`](https://github.com/aeraki-mesh/meta-protocol-proxy/blob/master/src/meta_protocol_proxy/codec/codec.h)
- [aeraki-mesh/meta-protocol-proxy PR #129 (Upgrade to Istio 1.21)](https://github.com/aeraki-mesh/meta-protocol-proxy/pull/129)
- [Aeraki Mesh 1.4.1 Release Notes](https://github.com/aeraki-mesh/aeraki/releases/tag/1.4.1)
- [Issue #422: Adapt Aeraki to Istio 1.20](https://github.com/aeraki-mesh/aeraki/issues/422)
- [Issue #383: CNCF TOC annual review due](https://github.com/aeraki-mesh/aeraki/issues/383)
- [Issue #421: Report vulnerable components](https://github.com/aeraki-mesh/aeraki/issues/421)
