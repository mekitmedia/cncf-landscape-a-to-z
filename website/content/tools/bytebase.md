---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.583259'
description: Reliable Database CI/CD for Developers and DBAs
homepage_url: https://www.bytebase.com/
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Bytebase
repo_url: https://github.com/bytebase/bytebase
status: completed
title: Bytebase
---



## Overview

Bytebase is an open-source database governance and CI/CD platform providing a unified control plane for schema migrations, database change reviews, and data access policies across heterogeneous database fleets.



## Key Features


- Unified Database CI/CD automating schema change migrations with automated reviews, linting, and rollback generation.

- Broad database support across MySQL, PostgreSQL, Oracle, SQL Server, Snowflake, ClickHouse, TiDB, and Spanner.

- GitOps integration syncing database schema definitions with GitHub, GitLab, and Bitbucket repositories.

- Centralized data masking, SQL editor with RBAC, and granular audit logging for security compliance.




## Use Cases

Automating safe database schema migrations, enforcing enterprise DBA review workflows, eliminating rogue direct production SQL updates, and complying with SOC2/HIPAA audit requirements.



{{< callout title="Getting Started" type="code" >}}
Run Bytebase locally in a single command using docker run -d --name bytebase -p 8080:8080 bytebase/bytebase:latest and visit http://localhost:8080.
{{< /callout >}}



## Recent Updates

Release 3.25.0 brings expanded SQL linting rules for PostgreSQL 17, enhanced multi-tenant schema sync, and improved database backup verification.



{{< callout title="Did You Know?" type="info" >}}
Founded by former Google Cloud Database and ex-Ant Group engineers to bring modern software engineering workflows to database administration.
{{< /callout >}}



## Related Tools


- [Liquibase](/tools/liquibase/)

- [Flyway](/tools/flyway/)

- [Atlas](/tools/atlas/)


