---
cncf_status: incubating
date: '2026-10-04T18:37:43.213561'
description: Rules engine for cloud security, cost optimization, and governance, DSL
  in yaml for policies to query, filter, and take actions on resources
homepage_url: https://cloudcustodian.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cloud Custodian
repo_url: https://github.com/cloud-custodian/cloud-custodian
status: completed
title: Cloud Custodian
---



## Overview

Cloud Custodian is an open-source rules engine for cloud security, governance, and cost optimization defined via simple YAML DSL policies.



## Key Features


- Multi-cloud governance supporting AWS, Azure, Google Cloud Platform, and Kubernetes.

- Declarative YAML DSL expressing complex filters, tagging rules, and automated remediation actions.

- Real-time event-driven remediation triggered by CloudWatch/EventBridge and serverless Lambda functions.

- Automated cost optimization: stopping idle resources, resizing databases, and cleaning up unattached storage.




## Use Cases

Cloud compliance enforcement, automated FinOps cost reduction, security remediation, and garbage collection of unused cloud assets.



{{< callout title="Getting Started" type="code" >}}
Install with pip install c7n, define a policy in custodian.yml, and run custodian run --output-dir=. custodian.yml.
{{< /callout >}}



## Recent Updates

Recent releases bring enhanced GCP policy coverage, improved AWS IAM policy evaluation filters, and streamlined CLI telemetry controls.



{{< callout title="Did You Know?" type="info" >}}
Cloud Custodian policies can directly provision serverless lambdas on-the-fly to react to cloud events within milliseconds.
{{< /callout >}}



## Related Tools


- [Checkov](/tools/checkov/)

- [Steampipe](/tools/steampipe/)

- [Open Policy Agent](/tools/open_policy_agent/)


