---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.601354'
homepage_url: https://www.crunchydata.com
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Crunchy Postgres Operator
repo_url: https://github.com/CrunchyData/postgres-operator
status: completed
title: Crunchy Postgres Operator
---



## Overview

Crunchy Postgres Operator (PGO) is an enterprise-grade Kubernetes operator that automates production PostgreSQL cluster management and high availability.



## Key Features


- High availability and automated failover powered by Patroni distributed consensus and active standby replicas.

- Disaster recovery and automated backup management using pgBackRest with streaming WAL archiving to S3, GCS, and Azure Blob.

- Integrated connection pooling using pgBouncer, and monitoring exporters for Prometheus and Grafana.

- Declarative custom resources managing major version upgrades, read-only replicas, and automated TLS certificate rotation.




## Use Cases

Enterprise production PostgreSQL on Kubernetes, financial database architectures, geo-distributed standby clusters, and AI vector data storage.



{{< callout title="Getting Started" type="code" >}}
Install PGO using the Crunchy Data Helm chart or Kustomize installer, and apply a PostgresCluster custom resource to deploy a cluster.
{{< /callout >}}



## Recent Updates

PGO v5 releases adding expanded volume snapshot support, pgvector integration for AI applications, and enhanced standby cluster replication.



{{< callout title="Did You Know?" type="info" >}}
Crunchy Data was among the very first companies to build a production Kubernetes operator for PostgreSQL, starting back in the Kubernetes 1.4 era.
{{< /callout >}}



## Related Tools


- [CloudNativePG](/tools/cloudnativepg/)

- [Zalando Postgres Operator](/tools/zalando_postgres_operator/)

- [StackGres](/tools/stackgres/)


