---
cncf_status: graduated
date: '2026-10-04T18:37:43.052139'
description: Crossplane is the cloud native control plane framework that allows you
  to build control planes without needing to write code. Crossplane has a highly extensible
  backend that enables you to orchestrate applications and infrastructure no matter
  where they run and a highly configurable frontend that lets you define the declarative
  API it offers.
homepage_url: https://crossplane.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Crossplane
repo_url: https://github.com/crossplane/crossplane
status: completed
title: Crossplane
---



## Overview

Crossplane is an open-source CNCF Graduated control plane framework that transforms Kubernetes into a universal cloud infrastructure orchestrator.



## Key Features


- Compositions and Composite Resource Definitions (XRDs) creating custom self-service cloud infrastructure APIs.

- Extensible Provider ecosystem managing resources across AWS, GCP, Azure, GitHub, and bare-metal providers.

- Continuous reconciliation ensuring cloud infrastructure matches desired GitOps state and automatically fixing drift.

- Crossplane Functions providing programmable composition pipelines using Go, Python, or KCL.




## Use Cases

Building Internal Developer Platforms (IDPs), replacing static Terraform runs with active Kubernetes reconciliation, and GitOps multi-cloud provisioning.



{{< callout title="Getting Started" type="code" >}}
Install Crossplane via Helm with helm install crossplane --namespace crossplane-system crossplane-stable/crossplane, then install your cloud Provider.
{{< /callout >}}



## Recent Updates

Crossplane 1.16+ releases bring stable Composition Functions, improved provider memory footprints, and enhanced validation CLI tools.



{{< callout title="Did You Know?" type="info" >}}
Crossplane allows developers to request a database using a simple Custom Resource like 'kind: PostgreSQLInstance' without knowing whether it is running on AWS RDS, GCP CloudSQL, or on-prem.
{{< /callout >}}



## Related Tools


- [Terraform](/tools/terraform/)

- [OpenTofu](/tools/opentofu/)

- [Backstage](/tools/backstage/)


