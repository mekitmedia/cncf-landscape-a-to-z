---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.818105'
homepage_url: https://community.chef.io/tools/chef-inspec
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chef InSpec
repo_url: https://github.com/inspec/inspec
status: completed
title: Chef InSpec
---



## Overview

Chef InSpec is an open-source testing framework for infrastructure, security, and compliance as code.



## Key Features


- Human-readable declarative language for expressing security benchmarks and compliance requirements.

- Agentless execution scanning local systems, SSH/WinRM remote servers, and cloud APIs (AWS, Azure, GCP).

- Comprehensive resource library testing files, ports, users, firewall rules, and container settings.

- Automated compliance report generation supporting CIS Benchmarks and DISA STIGs.




## Use Cases

Continuous security compliance testing, infrastructure regression verification, and automated regulatory auditing.



{{< callout title="Getting Started" type="code" >}}
Install the InSpec CLI and execute a local security check by running inspec exec https://github.com/dev-sec/linux-baseline.
{{< /callout >}}



## Recent Updates

Recent versions provide expanded cloud resource matchers, improved Windows WinRM connection handling, and updated reporting output formats.



{{< callout title="Did You Know?" type="info" >}}
InSpec was created to turn dense PDF compliance checklists into automated, executable unit tests that run in CI/CD pipelines.
{{< /callout >}}



## Related Tools


- [OpenSCAP](/tools/openscap/)

- [Checkov](/tools/checkov/)

- [Falco](/tools/falco/)


