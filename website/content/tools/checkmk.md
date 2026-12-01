---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.155689'
homepage_url: https://checkmk.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Checkmk
repo_url: https://github.com/Checkmk/checkmk
status: completed
title: Checkmk
---



## Overview

Checkmk is a scalable, comprehensive infrastructure and application monitoring platform that combines agent-based and agentless monitoring.



## Key Features


- Rule-based monitoring configuration automating service discovery and threshold configuration across thousands of hosts.

- Over 2,000 official check plugins covering servers, networks, cloud providers, and Kubernetes clusters.

- Ultra-fast monitoring core (Micro Core) processing millions of checks per minute with minimal CPU footprint.

- Comprehensive alerting engine with flexible escalation rules, SMS/webhook notifications, and event consoles.




## Use Cases

Enterprise IT monitoring, hybrid cloud infrastructure tracking, network device monitoring, and high-density server fleet observability.



{{< callout title="Getting Started" type="code" >}}
Deploy the Checkmk Docker container with docker run -p 8080:5000 checkmk/checkmk-raw-edition:latest, and access the web UI at http://localhost:8080.
{{< /callout >}}



## Recent Updates

Recent versions bring enhanced Kubernetes monitoring dashboards, native Prometheus metric ingestion, and synthetic monitoring capabilities.



{{< callout title="Did You Know?" type="info" >}}
Checkmk can automatically discover all hardware, network interfaces, and running services on a newly deployed server in less than 30 seconds.
{{< /callout >}}



## Related Tools


- [Centreon](/tools/centreon/)

- [Zabbix](/tools/zabbix/)

- [Prometheus](/tools/prometheus/)


