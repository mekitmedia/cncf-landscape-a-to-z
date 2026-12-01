---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.805900'
description: Checkov scans cloud infrastructure configurations to find misconfigurations
  before they are deployed. Checkov manages and analyzes infrastructure as code (IaC)
  scan results across platforms such as Terraform, CloudFormation, Kubernetes, Helm,
  ARM Templates and Serverless framework.
homepage_url: https://www.checkov.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Checkov
repo_url: https://github.com/bridgecrewio/checkov
status: completed
title: Checkov
---



## Overview

Checkov is a static code analysis tool that scans Infrastructure as Code (IaC) configurations for security and compliance misconfigurations.



## Key Features


- Scans Terraform, CloudFormation, Kubernetes manifests, Helm charts, Dockerfiles, and Bicep.

- Over 1,000 built-in security policies enforcing CIS benchmarks and industry compliance frameworks (PCI-DSS, HIPAA, SOC 2).

- Graph-based framework analysis detecting multi-resource security relationships and blast radius exposures.

- Seamless CI/CD pipeline integration with automated pull request comments and blocking gates.




## Use Cases

Shift-left cloud security, automated CI/CD pipeline gates, infrastructure compliance auditing, and containerfile hardening.



{{< callout title="Getting Started" type="code" >}}
Install Checkov via pip install checkov, and scan a Terraform directory by running checkov -d /path/to/tf/code.
{{< /callout >}}



## Recent Updates

Continuous releases adding graph-based Terraform policy evaluations, SBOM generation, and expanded container scanning modules.



{{< callout title="Did You Know?" type="info" >}}
Checkov builds an in-memory graph of all infrastructure resources to detect complex misconfigurations that simple regex linters miss.
{{< /callout >}}



## Related Tools


- [Trivy](/tools/trivy/)

- [KubeLinter](/tools/kubelinter/)

- [tfsec](/tools/tfsec/)


