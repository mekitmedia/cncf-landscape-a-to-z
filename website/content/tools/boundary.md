---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.477564'
description: Boundary is designed to grant access to critical systems using the principle
  of least privilege, solving challenges organizations encounter when users need to
  securely access applications and machines.
homepage_url: https://www.boundaryproject.io/
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Boundary
repo_url: https://github.com/hashicorp/boundary
status: completed
title: Boundary
---



## Overview

HashiCorp Boundary is an identity-based secure remote access platform designed to grant least-privileged access to private infrastructure and endpoints without exposing underlying networks.



## Key Features


- Identity-based access control leveraging existing identity providers (OIDC, Okta, Azure AD).

- Dynamic session authorization without distributing static VPN credentials or SSH keys.

- Separation of control plane and worker data plane for secure multi-cloud ingress.

- Session auditing and recording capabilities for strict security compliance.




## Use Cases

Replacing traditional bastion jump hosts and perimeter VPNs, least-privilege database access, and secure multi-cloud developer connectivity.



{{< callout title="Getting Started" type="code" >}}
Review the official HashiCorp documentation to evaluate migration options or commercial managed service offerings at developer.hashicorp.com/boundary.
{{< /callout >}}



## Recent Updates

HashiCorp announced that the open-source Boundary Community Edition (CE) repository is now archived and in read-only mode, with ongoing capabilities maintained in commercial editions.



{{< callout title="Did You Know?" type="info" >}}
The repository README explicitly notes that Boundary Community Edition has been archived and no new releases or patches are planned.
{{< /callout >}}



## Related Tools


- [Teleport](/tools/teleport/)

- [StrongDM](/tools/strongdm/)

- [HashiCorp Vault](/tools/hashicorp_vault/)


