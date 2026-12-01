---
cncf_status: sandbox
date: '2026-10-04T18:37:43.353056'
description: Connect is a family of libraries for building browser and gRPC-compatible
  HTTP APIs.
homepage_url: https://connectrpc.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Connect RPC
repo_url: https://github.com/connectrpc/connect-go
status: completed
title: Connect RPC
---



## Overview

Connect RPC is a family of lightweight, type-safe libraries for building browser-friendly, gRPC-compatible HTTP APIs in Go, TypeScript, and Swift.



## Key Features


- Tri-protocol support: seamlessly handles the Connect protocol, standard gRPC, and gRPC-Web on a single endpoint.

- Direct browser accessibility without requiring complex gRPC-Web proxy sidecars (Envoy).

- Built entirely on standard HTTP/1.1 and HTTP/2 semantics, easily working with standard reverse proxies and CDNs.

- Rich type-safety generated from standard Protocol Buffer (Protobuf) schema definitions.




## Use Cases

Modern web application APIs, microservice RPC backends, mobile-to-cloud communications, and replacing REST/GraphQL with type-safe RPC.



{{< callout title="Getting Started" type="code" >}}
Install connectrpc.com/connect, generate Go or TypeScript code from your .proto schema using buf, and mount the handler on http.DefaultServeMux.
{{< /callout >}}



## Recent Updates

Recent releases feature enhanced streaming performance, expanded interceptor support, and refined Go 1.22+ routing integration.



{{< callout title="Did You Know?" type="info" >}}
Connect requests can be inspected and called directly using standard cURL commands: curl -X POST -H 'Content-Type: application/json' ...
{{< /callout >}}



## Related Tools


- [gRPC](/tools/grpc/)

- [Buf](/tools/buf/)

- [Twirp](/tools/twirp/)


