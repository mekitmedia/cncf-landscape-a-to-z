---
cncf_status: sandbox
date: '2026-10-04T18:37:42.853554'
description: ContainerSSH launches a new container for each SSH connection in Kubernetes,
  Podman or Docker. The user is transparently dropped in the container and the container
  is removed when the user disconnects. Authentication and container configuration
  are dynamic using webhooks, no system users required.
homepage_url: https://containerssh.io
layout: single
letter: C
lifecycle_stage: first_pass
project_name: ContainerSSH
repo_url: https://github.com/containerssh/containerssh
status: completed
title: ContainerSSH
---



## Overview

ContainerSSH is an open-source CNCF Sandbox project that launches a dedicated, isolated container for each incoming SSH connection.



## Key Features


- Dynamic backend provisioning launching ephemeral containers in Kubernetes, Docker, or Podman per SSH session.

- Zero persistent host access: users interact exclusively within their own isolated container environment.

- Pluggable authentication and authorization webhooks integrating with OAuth2, LDAP, and custom enterprise APIs.

- Full session audit logging and terminal playback recording user keystrokes and session output securely.




## Use Cases

Secure cloud bastion hosts, student/developer sandbox environments, interactive terminal hosting, and isolated support access.



{{< callout title="Getting Started" type="code" >}}
Deploy ContainerSSH using Docker or Helm, configure an authentication webhook, and connect using standard ssh user@containerssh-host.
{{< /callout >}}



## Recent Updates

Releases adding expanded Kubernetes backend configuration options, enhanced auditing storage, and optimized connection handshakes.



{{< callout title="Did You Know?" type="info" >}}
When an SSH session ends in ContainerSSH, the backend container is completely destroyed, leaving zero leftover artifacts or credential traces.
{{< /callout >}}



## Related Tools


- [Teleport](/tools/teleport/)

- [CloudTTY](/tools/cloudtty/)

- [Boundary](/tools/boundary/)


