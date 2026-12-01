---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.341188'
description: CloudWeGo is ByteDance's open source Golang-centric middleware that can
  be used to quickly build enterprise-class cloud native architectures.
homepage_url: https://www.cloudwego.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CloudWeGo
repo_url: https://github.com/cloudwego/kitex
status: completed
title: CloudWeGo
---



## Overview

CloudWeGo Kitex is a high-performance, enterprise-grade Golang RPC microservice framework developed and battle-tested by ByteDance.



## Key Features


- Extremely high-throughput, low-latency Golang RPC framework powered by Netpoll network library.

- Dual support for Thrift and gRPC/Protobuf protocols with zero-copy deserialization optimizations.

- Rich service governance features: service discovery, circuit breaking, rate limiting, and distributed tracing.

- Modular and extensible architecture allowing custom transport, codec, and middleware implementations.




## Use Cases

Ultra-high-concurrency microservices, real-time streaming backends, enterprise RPC service meshes, and financial payment systems.



{{< callout title="Getting Started" type="code" >}}
Install the Kitex code generation tool with go install github.com/cloudwego/kitex/tool/cmd/kitex@latest, and generate an RPC server from an IDL.
{{< /callout >}}



## Recent Updates

Recent versions provide enhanced gRPC HTTP/2 stream multiplexing, updated Thrift codecs, and refined OpenTelemetry integration.



{{< callout title="Did You Know?" type="info" >}}
Kitex powers the internal backend microservices for TikTok, handling hundreds of millions of concurrent requests daily.
{{< /callout >}}



## Related Tools


- [gRPC](/tools/grpc/)

- [Connect RPC](/tools/connect_rpc/)

- [Dubbo](/tools/dubbo/)


