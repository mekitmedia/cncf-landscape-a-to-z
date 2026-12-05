---
cncf_status: incubating
date: '2026-10-04T18:37:43.017042'
description: A Chaos Engineering Platform for Kubernetes
homepage_url: https://chaos-mesh.org/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chaos Mesh
repo_url: https://github.com/chaos-mesh/chaos-mesh
status: completed
title: Chaos Mesh
---



## Overview

Chaos Mesh is a cloud-native Chaos Engineering platform for Kubernetes that orchestrates fault injection experiments across pods, networks, and disks.



## Key Features


- Comprehensive fault injection: pod kills, network delays, packet loss, DNS tampering, disk I/O faults, and stress tests.

- Kernel-level and JVM fault simulation using eBPF and JVM byte-code injection.

- Intuitive web dashboard (Chaos Dashboard) for designing experiments, visualizing timelines, and monitoring blast radius.

- Chaos Schedule and Workflow custom resources integrating chaos experiments directly into CI/CD automated test pipelines.




## Use Cases

Validating microservice resilience, testing Kubernetes failover behavior, evaluating disaster recovery playbooks, and continuous chaos CI testing.



{{< callout title="Getting Started" type="code" >}}
Install Chaos Mesh via Helm with helm install chaos-mesh chaos-mesh/chaos-mesh, access the dashboard, and submit your first NetworkChaos CR.
{{< /callout >}}



## Recent Updates

Recent versions bring optimized eBPF kernel fault probes, improved Chaos Dashboard UX, and enhanced multi-tenant security RBAC.



{{< callout title="Did You Know?" type="info" >}}
Chaos Mesh uses eBPF and Linux cgroups to inject network latency and disk throttling without ever modifying application container binaries.
{{< /callout >}}



## Related Tools


- [Chaos Toolkit](/tools/chaos_toolkit/)

- [LitmusChaos](/tools/litmuschaos/)

- [Chaosblade](/tools/chaosblade/)


