---
cncf_status: sandbox
date: '2026-10-04T18:37:44.122134'
description: Eraser uses vulnerability data to remove non-running images from all
  Kubernetes nodes in a cluster.
homepage_url: https://eraser-dev.github.io/eraser/
layout: single
letter: E
lifecycle_stage: first_pass
project_name: Eraser
repo_url: https://github.com/eraser-dev/eraser
status: completed
title: Eraser
---



## Overview

Eraser is a CNCF Sandbox tool that automates the cleanup and removal of unused, non-running container images across Kubernetes nodes.



## Key Features


- Automated removal of non-running and vulnerable container images from all nodes.

- Pattern-matching exclusions protecting essential daemonsets and infrastructure images.

- Scheduled CronJob cleanup reducing node disk pressure and container registry pull quotas.




## Use Cases

Preventing Kubernetes worker node disk exhaustion and eliminating stale vulnerable images automatically.



{{< callout title="Getting Started" type="code" >}}
Check the official documentation at https://eraser-dev.github.io/eraser/ and repository at https://github.com/eraser-dev/eraser to get started.
{{< /callout >}}



## Recent Updates

Added container vulnerability scanner integration and refined containerd/CRI-O image deletion hooks.



{{< callout title="Did You Know?" type="info" >}}
Eraser is an essential cloud-native technology in Letter E.
{{< /callout >}}



## Related Tools


- [Envoy](/tools/envoy/)

- [Kubernetes](/tools/kubernetes/)

- [Prometheus](/tools/prometheus/)


