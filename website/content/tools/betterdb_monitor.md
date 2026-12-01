---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.559562'
description: BetterDB Monitor is a monitoring dashboard for Valkey, Redis and Dragonfly
  that persists slowlogs, command patterns and client activity for historical debugging,
  exports Prometheus metrics and OTLP telemetry, and detects anomalies in real time.
homepage_url: https://betterdb.com
layout: single
letter: B
lifecycle_stage: first_pass
project_name: BetterDB Monitor
repo_url: https://github.com/BetterDB-inc/monitor
status: completed
title: BetterDB Monitor
---



## Overview

BetterDB Monitor is a real-time observability dashboard and telemetry layer for Valkey, Redis, and Dragonfly that persists slowlogs, command patterns, client activity, and anomaly signals for historical debugging.



## Key Features


- Continuous telemetry persistence capturing slowlogs, client activities, and hot key patterns that in-memory stores discard.

- Native support across Valkey, Redis, and Dragonfly instances.

- Standard Prometheus metrics exporter and OpenTelemetry (OTLP) tracing integration.

- Real-time anomaly detection identifying throughput spikes, memory exhaustion, and latency regressions.




## Use Cases

Troubleshooting in-memory cache slowdowns, tracking Redis command regressions, monitoring Valkey production clusters, and exporting OTLP metrics.



{{< callout title="Getting Started" type="code" >}}
Launch with Docker via docker run -d --name betterdb -p 3001:3001 betterdb/monitor:latest and point the dashboard at your Valkey/Redis instance.
{{< /callout >}}



## Recent Updates

Release v0.56.0 provides enhanced Valkey 8 cluster topology visualization, new query analysis filters, and reduced memory footprint.



{{< callout title="Did You Know?" type="info" >}}
Created by a public benefit company operating under the principle of empowering the open-source Valkey database community.
{{< /callout >}}



## Related Tools


- [Valkey](/tools/valkey/)

- [Redis](/tools/redis/)

- [Prometheus](/tools/prometheus/)


