---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.924229'
description: Build SaaS for your containerized applications
homepage_url: https://cloudark.io/kubeplus
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CloudARK KubePlus
repo_url: https://github.com/cloud-ark/kubeplus
status: completed
title: CloudARK KubePlus
---



## Overview

CloudARK KubePlus is a Kubernetes-native SaaS operator that automates multi-instance multi-tenancy for containerized applications.



## Key Features


- Transforms standard application Helm charts into self-service multi-tenant SaaS APIs.

- Automated namespace-per-tenant isolation with dedicated resource quotas, network policies, and RBAC.

- Consumer API endpoints enabling users to self-provision isolated application instances on demand.

- Resource relationship tracking monitoring tenant resource health and utilization across clusters.




## Use Cases

Building internal self-service developer platforms, delivering B2B multi-instance SaaS on Kubernetes, and automating sandbox provisioning.



{{< callout title="Getting Started" type="code" >}}
Install KubePlus operator with Helm, register your application Helm chart using the ResourceComposition CRD, and create tenant instances.
{{< /callout >}}



## Recent Updates

Releases updating support for modern Kubernetes versions, enhanced Helm 3 chart binding, and streamlined tenant metrics reporting.



{{< callout title="Did You Know?" type="info" >}}
KubePlus creates a Custom Resource Definition (CRD) directly from your Helm chart's values.yaml, instantly giving your chart a Kubernetes API.
{{< /callout >}}



## Related Tools


- [Capsule](/tools/capsule/)

- [vcluster](/tools/vcluster/)

- [Crossplane](/tools/crossplane/)


