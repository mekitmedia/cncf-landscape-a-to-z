---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.257088'
homepage_url: https://www.envoyproxy.io
layout: single
letter: E
lifecycle_stage: first_pass
project_name: Envoy (Wasm)
repo_url: https://github.com/envoyproxy/envoy
status: completed
title: Envoy (Wasm)
---



## Overview

Envoy (Wasm) represents the WebAssembly extension runtime in Envoy Proxy, allowing dynamic L7 filter development in Rust, C++, and Go.



## Key Features


- Dynamic filter loading and execution without recompiling or rebooting Envoy.

- Sandboxed WebAssembly memory isolation protecting the host proxy process.

- Polyglot development using proxy-wasm SDKs across Rust, Go, AssemblyScript, and C++.




## Use Cases

Writing custom authentication, transformation, and rate-limiting proxy plugins deployed dynamically at runtime.



{{< callout title="Getting Started" type="code" >}}
Check the official documentation at https://www.envoyproxy.io and repository at https://github.com/envoyproxy/envoy to get started.
{{< /callout >}}



## Recent Updates

Enhanced V8 and Wasmtime engine performance and standardized Proxy-Wasm specification compliance.



{{< callout title="Did You Know?" type="info" >}}
Envoy (Wasm) is an essential cloud-native technology in Letter E.
{{< /callout >}}



## Related Tools


- [Envoy](/tools/envoy/)

- [Kubernetes](/tools/kubernetes/)

- [Prometheus](/tools/prometheus/)


