---
cncf_status: incubating
date: '2026-10-04T18:37:42.552288'
description: The most popular Kubernetes Operator for PostgreSQL.
homepage_url: https://www.cloudnative-pg.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CloudNativePG
repo_url: https://github.com/cloudnative-pg/cloudnative-pg
status: completed
title: CloudNativePG
---



## Overview

CloudNativePG is an open-source CNCF Incubating operator that manages high-availability PostgreSQL clusters natively within Kubernetes.



## Key Features


- Kubernetes-native controller pattern orchestrating PostgreSQL instances directly without external failover tools.

- High-availability replication with automated zero-data-loss failover and self-healing standby promotion.

- Continuous WAL archiving and point-in-time recovery (PITR) integrated with cloud object storage (S3, GCS, Azure Blob).

- Zero-downtime rolling minor and major PostgreSQL version upgrades and automated TLS certificate management.




## Use Cases

Production enterprise PostgreSQL on Kubernetes, stateful microservice databases, automated disaster recovery, and cloud-agnostic DBaaS.



{{< callout title="Getting Started" type="code" >}}
Deploy the operator with kubectl apply -f https://raw.githubusercontent.com/cloudnative-pg/cloudnative-pg/main/releases/cnpg-operator.yaml and define a Cluster CR.
{{< /callout >}}



## Recent Updates

Recent v1.24+ releases bring PostgreSQL 17 support, connection pooling improvements, enhanced volume snapshots, and declarative tablespaces.



{{< callout title="Did You Know?" type="info" >}}
CloudNativePG treats PostgreSQL primary and replica instances as native Kubernetes Pods, using Kubernetes' own Raft consensus for failover decisions.
{{< /callout >}}



## Related Tools


- [Crunchy Postgres Operator](/tools/crunchy_postgres_operator/)

- [Zalando Postgres Operator](/tools/zalando_postgres_operator/)

- [Spilo](/tools/spilo/)


