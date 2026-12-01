---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.564755'
homepage_url: https://www.cockroachlabs.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CockroachDB
repo_url: https://github.com/cockroachdb/cockroach
status: completed
title: CockroachDB
---



## Overview

CockroachDB is an open-source, cloud-native distributed SQL database that provides horizontal scalability, serializable transactions, and global survival.



## Key Features


- Distributed SQL architecture combining standard PostgreSQL wire protocol compatibility with linear horizontal scalability.

- Strict serializable ACID transactions across multi-node, multi-region clusters using distributed consensus (Raft).

- Automated data sharding, rebalancing, and self-healing surviving disk, node, and whole-region availability zone failures.

- Multi-region data domiciling pinning specific rows to geographic regions for low latency and data residency compliance (GDPR).




## Use Cases

Global transactional banking backends, mission-critical e-commerce platforms, multi-region cloud applications, and resilient SaaS architectures.



{{< callout title="Getting Started" type="code" >}}
Run a single-node test cluster using Docker via docker run -d --name roach -p 26257:26257 -p 8080:8080 cockroachdb/cockroach:latest start-single-node --insecure.
{{< /callout >}}



## Recent Updates

Continuous releases adding vector indexing for AI workloads, optimized distributed execution plans, and enhanced Kubernetes operator features.



{{< callout title="Did You Know?" type="info" >}}
Named CockroachDB because it was designed to survive catastrophic infrastructure disasters—like a cockroach surviving an apocalypse.
{{< /callout >}}



## Related Tools


- [YugabyteDB](/tools/yugabytedb/)

- [TiDB](/tools/tidb/)

- [PostgreSQL](/tools/postgresql/)


