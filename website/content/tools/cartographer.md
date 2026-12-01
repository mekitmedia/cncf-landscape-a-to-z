---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.190139'
description: Cartographer is a Kubernetes-native Choreographer providing higher modularity
  and scalability for the software supply chain.
homepage_url: https://cartographer.sh/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cartographer
repo_url: https://github.com/vmware-tanzu/cartographer
status: completed
title: Cartographer
---



## Overview

Cartographer is a Kubernetes-native choreographing framework that ties disparate CI/CD tools into unified software supply chain pipelines.



## Key Features


- SupplyChain and Delivery custom resources connecting source repositories, image builders, security scanners, and GitOps deployments.

- Choreography model: components interact asynchronously through Kubernetes resource state rather than tight imperative step coupling.

- Workload specification allowing developers to specify only source code and parameters while platform engineers own the supply chain template.

- Pluggable ecosystem coordinating Tekton, Knative, Tanzu Build Service, Kpack, and Argo CD.




## Use Cases

Enterprise software supply chains, secure path-to-production automation, and decoupling developer code from infrastructure CI/CD pipelines.



{{< callout title="Getting Started" type="code" >}}
Install Cartographer with Helm, define a ClusterSupplyChain template, and create a Workload resource pointing to your git repository.
{{< /callout >}}



## Recent Updates

Maintenance releases improving supply chain templating, parameter propagation, and status condition reporting.



{{< callout title="Did You Know?" type="info" >}}
Unlike traditional orchestrators that push tasks step-by-step, Cartographer uses choreography where each tool watches the output of the preceding tool.
{{< /callout >}}



## Related Tools


- [Tekton](/tools/tekton/)

- [Argo Workflows](/tools/argo_workflows/)

- [Kpack](/tools/kpack/)


