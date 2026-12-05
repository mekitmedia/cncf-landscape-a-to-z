---
cncf_status: incubating
date: '2026-10-04T18:37:42.678273'
description: Contour is an open source Kubernetes ingress controller providing the
  control plane for the Envoy edge and service proxy
homepage_url: https://projectcontour.io
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Contour
repo_url: https://github.com/projectcontour/contour
status: completed
title: Contour
---



## Overview

Contour is an open-source CNCF Incubating ingress controller for Kubernetes that deploys and configures the Envoy service proxy dynamically.



## Key Features


- Envoy control plane dynamically translating Kubernetes resources into high-performance Envoy xDS configurations.

- HTTPProxy custom resource enabling multi-team ingress delegation, path routing, and header rewrites.

- Full support for native Kubernetes Ingress and the modern Kubernetes Gateway API.

- Advanced traffic management: weighted canary deployments, TLS certificate termination, and rate limiting.




## Use Cases

Enterprise Kubernetes ingress routing, multi-team ingress delegation, zero-downtime canary rollouts, and edge TLS termination.



{{< callout title="Getting Started" type="code" >}}
Install Contour with Helm via helm install contour bitnami/contour, or apply the official quickstart manifest from projectcontour.io.
{{< /callout >}}



## Recent Updates

Recent releases bring expanded Gateway API v1.1 conformance, updated Envoy proxy versions, and refined rate limiting integration.



{{< callout title="Did You Know?" type="info" >}}
Contour's HTTPProxy CRD introduced the concept of 'route delegation', allowing cluster admins to delegate specific subpaths or domains to application teams safely.
{{< /callout >}}



## Related Tools


- [Envoy](/tools/envoy/)

- [Emissary-ingress](/tools/emissary-ingress/)

- [Traefik](/tools/traefik/)


