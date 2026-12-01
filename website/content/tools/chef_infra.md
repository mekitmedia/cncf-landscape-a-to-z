---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.271948'
homepage_url: https://www.chef.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chef Infra
repo_url: https://github.com/chef/chef
status: completed
title: Chef Infra
---



## Overview

Chef Infra is a foundational infrastructure-as-code automation platform that configures and manages fleet operating environments declaratively.



## Key Features


- Idempotent declarative configuration management using Ruby-based cookbooks and recipes.

- Chef Infra Client ensuring continuous node convergence and preventing configuration drift.

- Extensive resource library covering package management, user provisioning, system services, and storage mounts.

- Scalable client-server architecture managing tens of thousands of heterogeneous Linux, Windows, and macOS nodes.




## Use Cases

Automating OS configuration across enterprise server fleets, bare-metal server provisioning, and consistent VM baseline enforcement.



{{< callout title="Getting Started" type="code" >}}
Install Chef Workstation, generate a new cookbook with chef generate cookbook my_cookbook, and converge locally using chef-client -z.
{{< /callout >}}



## Recent Updates

Continuous releases adding support for the latest Linux distributions, updated Ruby runtime libraries, and performance optimizations.



{{< callout title="Did You Know?" type="info" >}}
Chef pioneered the culinary naming convention (cookbooks, recipes, knife, chef-server) that popularized DevOps culture worldwide.
{{< /callout >}}



## Related Tools


- [Ansible](/tools/ansible/)

- [Puppet](/tools/puppet/)

- [CFEngine](/tools/cfengine/)


