---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.970913'
description: Cybozu Kubernetes Engine, a distributed service that automates Kubernetes
  cluster management.
homepage_url: https://github.com/cybozu-go/cke
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cybozu Kubernetes Engine
repo_url: https://github.com/cybozu-go/cke
status: completed
title: Cybozu Kubernetes Engine
---



## Overview

Cybozu Kubernetes Engine (CKE) is an automated, distributed service that manages and bootstraps Kubernetes clusters on bare-metal servers.



## Key Features


- Bare-metal focused automated Kubernetes clustering and lifecycle maintenance.

- Built-in distributed etcd clustering and control-plane bootstrapping.

- Continuous reconciliation ensuring cluster node state aligns with the declarative configuration.

- Zero-downtime rolling updates of Kubernetes components on physical servers.




## Use Cases

Bare-metal on-premises data centers, private cloud infrastructure, and automated physical server Kubernetes provisioning.



{{< callout title="Getting Started" type="code" >}}
Install the cke and ckecli binaries, configure an etcd backend, define your cluster configuration in YAML, and run ckecli cluster set cluster.yml.
{{< /callout >}}



## Recent Updates

Releases updating supported Kubernetes minor versions, improving bare-metal hardware health checks, and optimizing etcd operations.



{{< callout title="Did You Know?" type="info" >}}
CKE manages etcd itself as part of its reconciliation loop, automatically handling etcd member additions and removals as physical nodes change.
{{< /callout >}}



## Related Tools


- [KubeOne](/tools/kubeone/)

- [KubeSpray](/tools/kubespray/)

- [Talos Linux](/tools/talos_linux/)


