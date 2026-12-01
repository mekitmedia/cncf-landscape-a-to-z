---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.571597'
homepage_url: https://www.botkube.io
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Botkube
repo_url: https://github.com/kubeshop/botkube
status: completed
title: Botkube
---



## Overview

Botkube is a messaging and ChatOps bot for monitoring, debugging, and operating Kubernetes clusters directly from Slack, Microsoft Teams, Discord, and Mattermost.



## Key Features


- Real-time event notifications filtering pod crashes, configuration changes, and cluster warnings directly into chat channels.

- Interactive kubectl command execution and automated troubleshooting workflows from conversational interfaces.

- Multi-platform ChatOps support for Slack, Teams, Discord, Mattermost, and webhooks.

- Role-based access control (RBAC) and automated command audit logging for secure cluster access.




## Use Cases

Collaborative Kubernetes incident response, real-time alert triage in team channels, running non-intrusive debug queries without bastion hosts, and auditing deployment events.



{{< callout title="Getting Started" type="code" >}}
Install Botkube on your cluster using Helm with helm install botkube --namespace botkube botkube/botkube, configure your Slack/Teams token, and begin chatting.
{{< /callout >}}



## Recent Updates

Release v1.14.0 introduces interactive multi-cluster selector tabs, AI remediation prompt assistants, and updated Helm charts.



{{< callout title="Did You Know?" type="info" >}}
Created by Kubeshop to democratize Kubernetes operations by eliminating the need for every developer to have direct terminal kubectl access.
{{< /callout >}}



## Related Tools


- [Kagent](/tools/kagent/)

- [Robusta](/tools/robusta/)

- [Prometheus Alertmanager](/tools/prometheus_alertmanager/)


