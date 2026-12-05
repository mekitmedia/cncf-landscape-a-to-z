---
cncf_status: sandbox
date: '2026-10-04T18:37:43.075744'
description: '[CNCF Sandbox Project] Managing your Kubernetes clusters (including
  public, private, edge, etc.) as easily as visiting the Internet'
homepage_url: https://clusternet.io
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Clusternet
repo_url: https://github.com/clusternet/clusternet
status: completed
title: Clusternet
---



## Overview

Clusternet is an open-source CNCF Sandbox project designed for managing massive-scale multi-cluster Kubernetes deployments across edge and hybrid clouds.



## Key Features


- Universal multi-cluster management coordinating public, private, hybrid, and edge Kubernetes clusters.

- Direct scheduling of raw Kubernetes manifests, Helm charts, and custom resources without translation wrappers.

- Dual push and pull management modes tailored for edge networks with intermittent connectivity.

- Cross-cluster service discovery, multi-cluster RBAC, and unified traffic routing.




## Use Cases

Edge computing cluster fleets, multi-cloud redundancy, hybrid on-premises and cloud Kubernetes orchestration, and IoT gateway fleets.



{{< callout title="Getting Started" type="code" >}}
Install Clusternet control plane using Helm via helm install clusternet-hub clusternet/clusternet-hub, and register worker clusters with clusternet-agent.
{{< /callout >}}



## Recent Updates

Recent v0.16+ releases bring refined multi-cluster scheduling algorithms, improved Helm deployment sync, and edge networking stabilization.



{{< callout title="Did You Know?" type="info" >}}
Clusternet was built to scale to tens of thousands of edge clusters while maintaining native Kubernetes API compatibility.
{{< /callout >}}



## Related Tools


- [Karmada](/tools/karmada/)

- [Open Cluster Management](/tools/open_cluster_management/)

- [Submariner](/tools/submariner/)


