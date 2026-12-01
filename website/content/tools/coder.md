---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.947303'
description: Self-hosted cloud development environments consistently provisioned as
  code and pre-configured for developer activity on day one.
homepage_url: https://www.coder.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Coder
repo_url: https://github.com/coder/coder
status: completed
title: Coder
---



## Overview

Coder is an open-source platform that provisions self-hosted Cloud Development Environments (CDEs) on your own infrastructure using Terraform.



## Key Features


- Provisions cloud developer environments on any infrastructure (Kubernetes, Docker, VMs, bare metal, public clouds) via standard Terraform templates.

- Zero vendor lock-in: developers connect via their favorite local IDEs (VS Code, JetBrains), web browsers, and standard SSH.

- Automated workspace lifecycle management: automated scheduling, auto-stop on idle, and pre-warmed workspace pools.

- Fine-grained enterprise security: centralized access control, role-based permissions, and end-to-end WireGuard peer-to-peer encryption.




## Use Cases

Remote engineering workspaces, secure developer environments for regulated industries, rapid engineer onboarding, and AI workstation provisioning.



{{< callout title="Getting Started" type="code" >}}
Install Coder with curl -L https://coder.com/install.sh | sh, run coder server to start the server, and provision workspaces via the web UI.
{{< /callout >}}



## Recent Updates

Recent versions bring support for multi-organization workspaces, enhanced workspace proxies for low-latency global teams, and updated JetBrains Gateway plugins.



{{< callout title="Did You Know?" type="info" >}}
Coder establishes direct peer-to-peer WireGuard connections between a developer's laptop and their remote workspace for near-zero latency typing.
{{< /callout >}}



## Related Tools


- [Gitpod](/tools/gitpod/)

- [DevSpace](/tools/devspace/)

- [Devcontainer](/tools/devcontainer/)


