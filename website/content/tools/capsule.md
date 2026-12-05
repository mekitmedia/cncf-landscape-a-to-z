---
cncf_status: sandbox
date: '2026-10-04T18:37:43.064282'
description: Capsule implements a multi-tenant and policy-based environment in your
  Kubernetes cluster. It is designed as a micro-services-based ecosystem with the
  minimalist approach, leveraging only on upstream Kubernetes.
homepage_url: https://projectcapsule.dev
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Capsule
repo_url: https://github.com/projectcapsule/capsule
status: completed
title: Capsule
---



## Overview

Capsule provides multi-tenancy and policy-based resource governance for Kubernetes clusters using lightweight Tenant abstractions.



## Key Features


- Tenant custom resource aggregating multiple Kubernetes namespaces under single administrative ownership.

- Policy enforcement for resource quotas, node selectors, ingress hostnames, and storage classes.

- Self-service namespace creation for tenant users without granting cluster-admin privileges.

- Zero cluster disruption by working seamlessly alongside native Kubernetes RBAC and admission controllers.




## Use Cases

SaaS multi-tenancy on shared Kubernetes clusters, corporate team isolation, and self-service developer namespace provisioning.



{{< callout title="Getting Started" type="code" >}}
Install Capsule with Helm via helm install capsule projectcapsule/capsule, and define your first Tenant custom resource.
{{< /callout >}}



## Recent Updates

Recent v0.7.x releases bring enhanced tenant namespace labeling, cross-tenant isolation enforcement, and improved proxy authentication.



{{< callout title="Did You Know?" type="info" >}}
Capsule overcomes Kubernetes' lack of hierarchical tenancy by treating groups of namespaces as managed tenant boundaries.
{{< /callout >}}



## Related Tools


- [vcluster](/tools/vcluster/)

- [Kiosk](/tools/kiosk/)

- [Hierarchical Namespace Controller (HNC)](/tools/hierarchical_namespace_controller_(hnc)/)


