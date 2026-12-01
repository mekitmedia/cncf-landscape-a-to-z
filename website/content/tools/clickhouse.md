---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.538738'
homepage_url: https://clickhouse.com
layout: single
letter: C
lifecycle_stage: first_pass
project_name: ClickHouse
repo_url: https://github.com/ClickHouse/ClickHouse
status: completed
title: ClickHouse
---



## Overview

ClickHouse is an open-source column-oriented database management system that delivers blazing-fast real-time analytical query performance at scale.



## Key Features


- Columnar storage architecture with vectorized SIMD query execution processing billions of rows per second per server.

- Unrivaled data compression ratios (5x-10x) reducing disk footprint and maximizing I/O cache efficiency.

- Native distributed query execution across petabyte-scale clusters with multi-master asynchronous replication.

- Full SQL support with specialized analytical functions for time-series, arrays, and geospatial data.




## Use Cases

Real-time observability logging (OpenTelemetry), financial market analytics, web traffic clickstream analysis, and telemetry event storage.



{{< callout title="Getting Started" type="code" >}}
Download the single standalone binary with curl https://clickhouse.com/ | sh, and start an interactive SQL shell with ./clickhouse local.
{{< /callout >}}



## Recent Updates

Continuous releases adding inverted indexes for full-text search, enhanced S3 object storage caching, and optimized vector search capabilities.



{{< callout title="Did You Know?" type="info" >}}
ClickHouse was originally developed at Yandex to power Yandex.Metrica—the second-largest web analytics platform in the world—before being open-sourced.
{{< /callout >}}



## Related Tools


- [Apache Pinot](/tools/apache_pinot/)

- [Apache Druid](/tools/apache_druid/)

- [Trino](/tools/trino/)


