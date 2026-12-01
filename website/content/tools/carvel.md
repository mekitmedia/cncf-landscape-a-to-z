---
cncf_status: sandbox
date: '2026-10-04T18:37:42.900819'
description: Carvel provides a set of reliable, single-purpose, composable tools that
  aid in your application building, configuration, and deployment to Kubernetes.
homepage_url: https://carvel.dev
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Carvel
repo_url: https://github.com/carvel-dev/ytt
status: completed
title: Carvel
---



## Overview

Carvel provides a set of reliable, single-purpose, composable tools that aid in packaging, building, and deploying Kubernetes applications.



## Key Features


- kapp: Explicit, deterministic Kubernetes resource deployment engine that tracks resource groups and calculates precise diffs before applying.

- ytt: Structural, YAML-aware templating engine using the Python-like Starlark language to prevent syntax errors.

- kbld: Seamless image building and digest resolution ensuring immutable image references in production manifests.

- imgpkg: Bundling and distributing Kubernetes configurations and dependencies as standard OCI container image artifacts.




## Use Cases

Deterministic GitOps delivery, air-gapped application distribution, enterprise YAML configuration templating, and image digest pinning.



{{< callout title="Getting Started" type="code" >}}
Download the Carvel tool binaries (or brew install carvel-dev/carvel/kapp) and deploy manifests deterministically with kapp deploy -a app -f manifests/.
{{< /callout >}}



## Recent Updates

Recent versions bring enhanced kapp waiting rules, updated ytt Starlark modules, and expanded imgpkg OCI registry authentication support.



{{< callout title="Did You Know?" type="info" >}}
kapp calculates diffs against the live cluster state rather than local files, showing you exactly what changes will take place before you confirm.
{{< /callout >}}



## Related Tools


- [Helm](/tools/helm/)

- [Kustomize](/tools/kustomize/)

- [Flux](/tools/flux/)


