---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.725087'
homepage_url: https://cdevents.dev
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CDEvents
repo_url: https://github.com/cdevents/spec
status: completed
title: CDEvents
---



## Overview

CDEvents is an open-source common specification for Continuous Delivery events, enabling vendor-neutral interoperability across CI/CD tools.



## Key Features


- Standardized event schema covering the full software lifecycle (builds, tests, deployments, environments).

- Built on the CloudEvents standard, ensuring broad compatibility with cloud messaging systems.

- Decouples CI/CD pipeline tools, allowing automated tool swapping without rewriting integration logic.

- Enables unified DORA metrics collection and enterprise delivery observability across diverse pipeline platforms.




## Use Cases

Multi-tool CI/CD orchestration, automated DORA metrics tracking, software supply chain traceability, and event-driven release gating.



{{< callout title="Getting Started" type="code" >}}
Explore the specification at cdevents.dev and use the official Python or Go SDKs to emit your first CDEvent.
{{< /callout >}}



## Recent Updates

Specification v0.4 release introducing expanded incident events, software supply chain security metadata, and enhanced SDKs in Go, Python, and Java.



{{< callout title="Did You Know?" type="info" >}}
CDEvents standardizes critical pipeline milestones like 'pipelinerun started' or 'artifact packaged' so analytics tools can ingest metrics uniformly.
{{< /callout >}}



## Related Tools


- [CloudEvents](/tools/cloudevents/)

- [Tekton](/tools/tekton/)

- [Argo Events](/tools/argo_events/)


