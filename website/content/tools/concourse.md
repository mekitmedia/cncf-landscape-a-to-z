---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.202129'
homepage_url: https://concourse-ci.org/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Concourse
repo_url: https://github.com/concourse/concourse
status: completed
title: Concourse
---



## Overview

Concourse is an open-source, pipeline-based continuous integration and continuous delivery system built on stateless, declarative container abstractions.



## Key Features


- Pipelines as first-class citizens visualized as an interactive visual flow graph in the web UI.

- Stateless, container-native execution: every build step runs inside a clean, ephemeral container.

- Resource abstraction model: all inputs and outputs (git repos, s3 buckets, docker images) are represented as standard Resources.

- Zero hidden configuration: entire pipelines and credentials are fully defined in declarative YAML and version-controlled.




## Use Cases

Enterprise continuous integration, automated multi-stage software delivery, artifact promotion, and infrastructure verification.



{{< callout title="Getting Started" type="code" >}}
Run Concourse locally with Docker Compose using the official quickstart, install the fly CLI, and execute fly -t local set-pipeline -p hello -c pipeline.yml.
{{< /callout >}}



## Recent Updates

Recent maintenance releases bring container runtime optimizations, updated web dashboard dependencies, and security patches.



{{< callout title="Did You Know?" type="info" >}}
Concourse was designed around the core principle that everything in a pipeline is an input, a task, or an output, making all builds 100% reproducible.
{{< /callout >}}



## Related Tools


- [Tekton](/tools/tekton/)

- [Argo Workflows](/tools/argo_workflows/)

- [Jenkins](/tools/jenkins/)


