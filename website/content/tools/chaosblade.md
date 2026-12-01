---
cncf_status: sandbox
date: '2026-10-04T18:37:43.040438'
description: An easy to use and powerful chaos engineering experiment toolkit.
homepage_url: https://chaosblade.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chaosblade
repo_url: https://github.com/chaosblade-io/chaosblade
status: completed
title: Chaosblade
---



## Overview

Chaosblade is an easy-to-use and powerful chaos engineering experiment toolkit supporting multi-platform, multi-environment fault injection.



## Key Features


- Broad multi-environment support: injects faults across bare metal, Docker, Kubernetes, and JVM applications.

- Rich fault injection library: CPU stress, memory overload, disk filling, network loss, process killing, and Java exception injection.

- CLI-first architecture with lightweight agent footprint and zero runtime background overhead when idle.

- Integration with chaos engineering platforms via standardized command-line and REST APIs.




## Use Cases

Testing application resilience during high CPU/memory pressure, simulating network latency between microservices, and validating Java middleware timeouts.



{{< callout title="Getting Started" type="code" >}}
Download the chaosblade release tarball, extract blade CLI, and inject a 50% CPU load experiment with blade create cpu load --cpu-percent 50.
{{< /callout >}}



## Recent Updates

Recent versions bring support for modern Java 21 JVM fault injection, updated Kubernetes operator compatibility, and arm64 binary builds.



{{< callout title="Did You Know?" type="info" >}}
Chaosblade includes specialized modules capable of injecting arbitrary latency or exceptions into specific Java methods without recompiling code.
{{< /callout >}}



## Related Tools


- [Chaos Mesh](/tools/chaos_mesh/)

- [Chaos Toolkit](/tools/chaos_toolkit/)

- [LitmusChaos](/tools/litmuschaos/)


