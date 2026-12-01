---
cncf_status: sandbox
date: '2026-10-04T18:37:42.865962'
description: CLI tool for directly patching container image vulnerabilities
homepage_url: https://project-copacetic.github.io/copacetic/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Copa
repo_url: https://github.com/project-copacetic/copacetic
status: completed
title: Copa
---



## Overview

Copa (Copacetic) is an open-source CNCF Sandbox CLI tool for directly patching security vulnerabilities in container images without rebuilding from source.



## Key Features


- Direct container image patching updating vulnerable OS packages in place using scanner vulnerability reports.

- Integrates seamlessly with vulnerability scanners like Trivy to automatically target reported CVEs.

- Fast patching performance executing in seconds without requiring full Dockerfile re-builds or source checkouts.

- Generates patched OCI container images with updated layers ready for registry publishing.




## Use Cases

Automated DevSecOps vulnerability remediation, patching third-party container images where source Dockerfiles are unavailable, and rapid CVE mitigation.



{{< callout title="Getting Started" type="code" >}}
Scan an image with Trivy to generate a report, then run copa patch -i image:tag -r report.json to produce an immediately patched container image.
{{< /callout >}}



## Recent Updates

Releases bring support for expanded Linux package managers (apk, dpkg, rpm), improved BuildKit backend integration, and multi-arch image patching.



{{< callout title="Did You Know?" type="info" >}}
The name 'Copa' is short for Copacetic, meaning 'in excellent order'—reflecting the goal of keeping container images continuously clean and compliant.
{{< /callout >}}



## Related Tools


- [Trivy](/tools/trivy/)

- [BuildKit](/tools/buildkit/)

- [Docker](/tools/docker/)


