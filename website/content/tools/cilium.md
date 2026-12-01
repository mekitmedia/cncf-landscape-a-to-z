---
cncf_status: graduated
date: '2026-10-04T18:37:42.994314'
description: eBPF-based Networking, Observability, and Security
homepage_url: https://cilium.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cilium
repo_url: https://github.com/cilium/cilium
status: completed
title: Cilium
---



## Overview

Cilium is an open-source, eBPF-based networking, observability, and security solution for containerized and cloud-native workloads.



## Key Features


- High-performance eBPF-powered dataplane replacing kube-proxy with scalable BPF hash tables.

- Identity-based Layer 3 to Layer 7 network security policy enforcement decoupled from IP addresses.

- Hubble deep observability platform providing interactive service dependency maps and network metrics.

- Transparent encryption (WireGuard and IPsec), integrated ingress/egress gateways, and sidecarless service mesh.




## Use Cases

Enterprise Kubernetes CNI, high-throughput container networking, multi-cluster mesh connectivity, and zero-trust runtime network security.



{{< callout title="Getting Started" type="code" >}}
Install the Cilium CLI and deploy Cilium into your Kubernetes cluster by running cilium install, then verify health with cilium status.
{{< /callout >}}



## Recent Updates

Recent releases bring expanded eBPF mutual authentication (mTLS), BGP enhancements, and improved Gateway API performance.



{{< callout title="Did You Know?" type="info" >}}
Cilium was the project that catalyzed the entire cloud-native eBPF revolution, leading to the creation of the eBPF Foundation.
{{< /callout >}}



## Related Tools


- [Calico](/tools/calico/)

- [Flannel](/tools/flannel/)

- [Istio](/tools/istio/)


