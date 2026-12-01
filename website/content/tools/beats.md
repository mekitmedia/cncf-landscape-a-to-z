---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.548122'
homepage_url: https://www.elastic.co/beats
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Beats
repo_url: https://github.com/elastic/beats
status: completed
title: Beats
---



## Overview

Beats are open-source, lightweight operational data shippers written in Go that capture logs, metrics, audit trails, and network packet data to send to Elasticsearch or Logstash.



## Key Features


- Lightweight Go binary design with small memory and CPU footprint and zero runtime dependencies.

- Specialized purpose-built shippers: Filebeat (logs), Metricbeat (system/app metrics), Packetbeat (network data), Heartbeat (uptime), and Auditbeat (security audit).

- Built-in data processors for filtering, enrichment, parsing, and dropping events prior to shipment.

- Direct ingestion into Elasticsearch indices or buffering through Logstash, Kafka, and Redis.




## Use Cases

Node-level log tailing, Kubernetes container metrics collection, network transaction analysis, uptime probing, and security compliance telemetry.



{{< callout title="Getting Started" type="code" >}}
Download the desired Beat binary (e.g., Filebeat), configure inputs and Elasticsearch output in the yaml configuration file, and start the service.
{{< /callout >}}



## Recent Updates

Release v9.5.6 delivers updated Kubernetes metadata enrichment processors, bug fixes, and performance tuning across Metricbeat and Filebeat modules.



{{< callout title="Did You Know?" type="info" >}}
Started as Packetbeat before Elastic adopted the framework and created libbeat to enable an entire family of open-source metric and log collectors.
{{< /callout >}}



## Related Tools


- [Fluentbit](/tools/fluentbit/)

- [Vector](/tools/vector/)

- [Logstash](/tools/logstash/)


