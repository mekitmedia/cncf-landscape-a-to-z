---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.588950'
homepage_url: https://crate.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Crate.io
repo_url: https://github.com/crate/crate
status: completed
title: Crate.io
---



## Overview

CrateDB is a distributed, open-source SQL database built for real-time analytics, time-series, and large-scale industrial IoT data.



## Key Features


- Distributed SQL database combining the familiarity of PostgreSQL SQL syntax with the search power of Lucene.

- Dynamic document schemas with full-text search, geospatial queries, and automatic column indexing.

- Shared-nothing distributed architecture with automatic horizontal sharding and self-healing replication.

- High-throughput ingestion handling millions of sensor readings and time-series events per second.




## Use Cases

Industrial IoT telemetry, smart city sensor monitoring, time-series metrics logging, and real-time operational analytics.



{{< callout title="Getting Started" type="code" >}}
Run CrateDB locally with Docker via docker run -d -p 4200:4200 -p 5432:5432 crate:latest, and access the web administration console at http://localhost:4200.
{{< /callout >}}



## Recent Updates

Recent versions bring vector search indexing for AI applications, PostgreSQL 14 protocol compatibility improvements, and optimized aggregation queries.



{{< callout title="Did You Know?" type="info" >}}
CrateDB natively speaks the PostgreSQL wire protocol, allowing users to connect to it using standard PostgreSQL drivers and tools like Grafana.
{{< /callout >}}



## Related Tools


- [ClickHouse](/tools/clickhouse/)

- [TimescaleDB](/tools/timescaledb/)

- [InfluxDB](/tools/influxdb/)


