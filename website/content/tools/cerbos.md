---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.794172'
homepage_url: https://www.cerbos.dev/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cerbos
repo_url: https://github.com/cerbos/cerbos
status: completed
title: Cerbos
---



## Overview

Cerbos is a stateless, cloud-native authorization service that decouples access control policies from application source code.



## Key Features


- Stateless authorization engine evaluating context-aware access control policies via high-performance gRPC and REST APIs.

- Human-readable declarative YAML policies combining Role-Based (RBAC) and Attribute-Based (ABAC) rules.

- Embedded WebAssembly runtime and Cerbos Hub for distributed edge policy synchronization.

- Interactive policy testing framework with built-in unit tests and CI/CD validation.




## Use Cases

Decoupling authorization logic from microservices, multi-tenant B2B SaaS permissions, and centralized policy enforcement.



{{< callout title="Getting Started" type="code" >}}
Run Cerbos locally with Docker using docker run -p 3592:3592 ghcr.io/cerbos/cerbos:latest server, and test policies with the cerbosctl CLI.
{{< /callout >}}



## Recent Updates

Recent versions added Cerbos Hub edge policy distribution, expanded WebAssembly compilation targets, and optimized query plan evaluations.



{{< callout title="Did You Know?" type="info" >}}
Cerbos policies can generate executable database query filters (PlanResources API) so SQL queries automatically return only authorized rows.
{{< /callout >}}



## Related Tools


- [Open Policy Agent](/tools/open_policy_agent/)

- [Cedar](/tools/cedar/)

- [SpiceDB](/tools/spicedb/)


