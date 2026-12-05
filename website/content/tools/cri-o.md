---
cncf_status: graduated
date: '2026-10-04T18:37:42.877509'
description: Open Container Initiative-based implementation of Kubernetes Container
  Runtime Interface
homepage_url: https://cri-o.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CRI-O
repo_url: https://github.com/cri-o/cri-o
status: completed
title: CRI-O
---



## Overview

CRI-O is a lightweight, OCI-compliant container runtime engine purpose-built specifically for Kubernetes.



## Key Features


- Direct implementation of the Kubernetes Container Runtime Interface (CRI).

- OCI-compliant runtime supporting runc, crun, Kata Containers, and gVisor.

- Secure image management using containers/image and rootless container isolation.

- Optimized memory footprint and fast container startup performance without legacy daemon bloat.




## Use Cases

Production Kubernetes container execution, enterprise OpenShift clusters, and zero-overhead edge container runtime nodes.



{{< callout title="Getting Started" type="code" >}}
Install CRI-O packages for your Linux distribution, enable crio.service, and configure the kubelet with --container-runtime-endpoint=unix:///var/run/crio/crio.sock.
{{< /callout >}}



## Recent Updates

Ongoing releases delivering enhanced pod cgroup v2 support, NRI (Node Resource Interface) plugins, and improved image verification.



{{< callout title="Did You Know?" type="info" >}}
CRI-O was named to reflect the integration of the Kubernetes Container Runtime Interface (CRI) with Open Container Initiative (OCI) standards.
{{< /callout >}}



## Related Tools


- [containerd](/tools/containerd/)

- [runc](/tools/runc/)

- [crun](/tools/crun/)


