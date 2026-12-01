---
cncf_status: incubating
date: '2026-10-04T18:37:43.131825'
description: A multitenant, horizontally scalable Prometheus as a Service
homepage_url: https://cortexmetrics.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cortex
repo_url: https://github.com/cortexproject/cortex
status: completed
title: Cortex
---



## Overview

Cortex is an open-source CNCF Incubating project providing horizontally scalable, highly available, multi-tenant Prometheus as a Service.



## Key Features


- Horizontally scalable Prometheus-compatible metrics storage scaling to hundreds of millions of active time-series.

- Seamless multi-tenancy with strict tenant data isolation, query quotas, and rate limiting.

- Cost-effective long-term storage persisting compressed metric chunks directly to cloud object storage (S3, GCS, Azure Blob).

- Full PromQL query engine compatibility supporting native Prometheus dashboards and alerts in Grafana.




## Use Cases

Enterprise Prometheus long-term storage, centralized multi-cluster metrics aggregation, and multi-tenant observability platforms.



{{< callout title="Getting Started" type="code" >}}
Deploy Cortex on Kubernetes using the official Helm chart via helm install cortex cortex-helm/cortex, and configure Prometheus remote_write.
{{< /callout >}}



## Recent Updates

Recent versions bring query-frontend performance optimizations, improved compactor efficiency, and reduced memory utilization.



{{< callout title="Did You Know?" type="info" >}}
AWS Managed Service for Prometheus (AMP) is built directly upon the open-source Cortex codebase.
{{< /callout >}}



## Related Tools


- [Prometheus](/tools/prometheus/)

- [Thanos](/tools/thanos/)

- [Mimir](/tools/mimir/)


