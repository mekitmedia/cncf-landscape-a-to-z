---
cncf_status: sandbox
date: '2026-10-04T18:37:43.249041'
description: Cadence is a distributed, scalable, durable, and highly available fault-oblivious
  stateful code platform.
homepage_url: https://cadenceworkflow.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cadence Workflow
repo_url: https://github.com/cadence-workflow/cadence
status: completed
title: Cadence Workflow
---



## Overview

Cadence is a distributed, scalable, and fault-oblivious stateful code orchestration engine originally developed by Uber.



## Key Features


- Fault-oblivious stateful code execution allowing developers to write long-running business logic as standard procedural code.

- Automatic durability: workflow state, local variables, and execution threads survive process crashes and node reboots seamlessly.

- Scalable microservice activity execution with built-in retries, backoffs, timeouts, and heartbeat monitoring.

- Multi-language SDK support in Go, Java, and Python with comprehensive workflow history auditing.




## Use Cases

Distributed financial transactions, order fulfillment pipelines, long-running human-in-the-loop approvals, and complex microservice sagas.



{{< callout title="Getting Started" type="code" >}}
Run Cadence server locally with Docker Compose, and build your first workflow in Go using the cadence-client SDK.
{{< /callout >}}



## Recent Updates

Recent releases bring optimized Cassandra and MySQL history persistence, improved async event queue processing, and updated observability exporters.



{{< callout title="Did You Know?" type="info" >}}
Cadence workflows can sleep or wait for external signals for months or even years without consuming active CPU or memory while waiting.
{{< /callout >}}



## Related Tools


- [Temporal](/tools/temporal/)

- [Airflow](/tools/airflow/)

- [Argo Workflows](/tools/argo_workflows/)


