---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.829987'
homepage_url: https://www.redhat.com/en/topics/containers/what-is-clair
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Clair
repo_url: https://github.com/quay/clair
status: completed
title: Clair
---



## Overview

Clair is an open-source vulnerability analysis and static security scanning engine for container images and OCI artifacts.



## Key Features


- Static analysis of container image layers to discover installed software packages and dependencies.

- Automated vulnerability matching against national and OS security advisories (CVEs).

- Extensible notification system dispatching alerts when new CVEs affect previously scanned images.

- Tight native integration with Project Quay and enterprise container registries.




## Use Cases

Container registry security scanning, CI/CD image vulnerability gating, and continuous container fleet CVE monitoring.



{{< callout title="Getting Started" type="code" >}}
Deploy Clair with Docker or Kubernetes using the official quay.io/projectquay/clair container image and connect it to a PostgreSQL database.
{{< /callout >}}



## Recent Updates

Recent versions feature indexing performance optimizations, updated security data fetchers, and improved OCI artifact support.



{{< callout title="Did You Know?" type="info" >}}
Clair was originally created by CoreOS to provide automated security scanning for their Quay container registry.
{{< /callout >}}



## Related Tools


- [Trivy](/tools/trivy/)

- [Grype](/tools/grype/)

- [Harbor](/tools/harbor/)


