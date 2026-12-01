---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.613062'
description: Deploy, scale and upgrade Kubernetes clusters across multiple physical
  or virtual machines with Charmed Kubernetes.
homepage_url: https://ubuntu.com/kubernetes
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Canonical Charmed Kubernetes
repo_url: https://github.com/charmed-kubernetes/bundle
status: completed
title: Canonical Charmed Kubernetes
---



## Overview

Canonical Charmed Kubernetes is an automated, model-driven multi-cloud Kubernetes distribution managed through Juju charms.



## Key Features


- Model-driven operations automating Kubernetes deployment, scaling, and lifecycle upgrades.

- Multi-cloud deployment portability across bare metal, VMware, OpenStack, AWS, Azure, and GCP.

- Integrated enterprise storage, Calico/Cilium networking, and Ubuntu Pro security patching.

- Declarative Day-2 operational charms for logging, monitoring, and live cluster upgrades.




## Use Cases

Enterprise multi-cloud Kubernetes deployments, telco NFV edge clouds, and automated bare-metal cluster lifecycle management.



{{< callout title="Getting Started" type="code" >}}
Deploy Charmed Kubernetes using Juju with juju deploy charmed-kubernetes, and monitor progress with juju status.
{{< /callout >}}



## Recent Updates

Updated bundle releases tracking upstream Kubernetes minor versions, with improved Calico CNI integration and microcloud support.



{{< callout title="Did You Know?" type="info" >}}
Charmed Kubernetes represents each Kubernetes component (etcd, control-plane, worker, CNI) as a reusable Juju charm model.
{{< /callout >}}



## Related Tools


- [MicroK8s](/tools/microk8s/)

- [KubeSpray](/tools/kubespray/)

- [RKE2](/tools/rke2/)


