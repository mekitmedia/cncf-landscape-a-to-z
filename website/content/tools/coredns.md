---
cncf_status: graduated
date: '2026-10-04T18:37:43.471678'
description: CoreDNS is a DNS server. It is written in Go. It can be used in a multitude
  of environments because of its flexibility.
homepage_url: https://coredns.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CoreDNS
repo_url: https://github.com/coredns/coredns
status: completed
title: CoreDNS
---



## Overview

CoreDNS is a fast, flexible, and extensible DNS server written in Go that serves as the default cluster DNS provider for Kubernetes.



## Key Features


- Chained plugin architecture where every DNS feature (caching, logging, Kubernetes discovery, rewrite) is a standalone plugin.

- Default DNS service discovery provider for Kubernetes clusters worldwide.

- Multi-backend support: etcd, file zones, cloud DNS providers, and upstream forwarders.

- Support for modern DNS transport protocols including DNS-over-TLS (DoT), DNS-over-gRPC, and DNS-over-HTTPS (DoH).




## Use Cases

Kubernetes cluster service discovery, hybrid cloud split-horizon DNS routing, edge gateway DNS forwarding, and private enterprise naming.



{{< callout title="Getting Started" type="code" >}}
Download the CoreDNS binary, configure a simple Corefile (e.g., . { forward . 8.8.8.8; log }), and run ./coredns.
{{< /callout >}}



## Recent Updates

Continuous releases adding memory efficiency optimizations, updated Kubernetes client libraries, and improved forward plugin health checks.



{{< callout title="Did You Know?" type="info" >}}
CoreDNS was originally created by Miek Gieben as a fork of the Caddy web server, repurposing Caddy's plugin architecture for DNS.
{{< /callout >}}



## Related Tools


- [kube-dns](/tools/kube-dns/)

- [Bind9](/tools/bind9/)

- [Unbound](/tools/unbound/)


