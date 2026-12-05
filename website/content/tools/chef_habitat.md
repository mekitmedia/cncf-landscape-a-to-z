---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.912598'
homepage_url: https://community.chef.io/tools/chef-habitat
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chef Habitat
repo_url: https://github.com/habitat-sh/habitat
status: completed
title: Chef Habitat
---



## Overview

Chef Habitat is an automation platform that packages applications together with their configuration, dependencies, and lifecycle behaviors.



## Key Features


- Application-centric packaging format encapsulating runtime dependencies, secrets, and configuration.

- Habitat Supervisor managing runtime clustering, automated rolling updates, and health monitoring.

- Exportable to multiple deployment targets including Docker containers, tarballs, and native virtual machine packages.

- Dynamic peer-to-peer configuration gossiping across running service topologies.




## Use Cases

Modernizing legacy applications for container deployment, multi-cloud application packaging, and automated software release management.



{{< callout title="Getting Started" type="code" >}}
Download the hab CLI, run hab setup to configure your environment, and build a plan using hab pkg build .
{{< /callout >}}



## Recent Updates

Maintenance releases providing security patches, updated core plan dependencies, and container exporter enhancements.



{{< callout title="Did You Know?" type="info" >}}
Habitat's core philosophy is that applications should be responsible for managing their own lifecycle behaviors, not the underlying host.
{{< /callout >}}



## Related Tools


- [Cloud Native Buildpacks](/tools/cloud_native_buildpacks/)

- [Nix](/tools/nix/)

- [Docker](/tools/docker/)


