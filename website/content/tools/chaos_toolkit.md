---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.029013'
homepage_url: https://chaostoolkit.org/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chaos Toolkit
repo_url: https://github.com/chaostoolkit/chaostoolkit
status: completed
title: Chaos Toolkit
---



## Overview

Chaos Toolkit is an open-source, vendor-neutral automation platform for practicing chaos engineering across diverse systems and clouds.



## Key Features


- Open, declarative JSON/YAML experiment specification defining steady-state hypotheses, probes, and actions.

- Automated hypothesis verification ensuring systems return to steady-state after injected disruptions.

- Extensible driver plugin ecosystem connecting Kubernetes, AWS, Azure, GCP, Cloud Foundry, and Istio.

- Pipeline-native CLI easily integrated into CI/CD automated resilience testing workflows.




## Use Cases

Automating continuous resilience tests, verifying disaster recovery hypotheses, and embedding chaos experiments into release pipelines.



{{< callout title="Getting Started" type="code" >}}
Install via pip install -U chaostoolkit, initialize an experiment with chaos init, and execute it using chaos run experiment.json.
{{< /callout >}}



## Recent Updates

Updates refining hypothesis validation reporting, enhanced OpenTelemetry tracing of experiment runs, and updated cloud driver plugins.



{{< callout title="Did You Know?" type="info" >}}
Chaos Toolkit emphasizes the 'Steady State Hypothesis'—requiring you to mathematically prove your system is healthy before and after injecting faults.
{{< /callout >}}



## Related Tools


- [Chaos Mesh](/tools/chaos_mesh/)

- [LitmusChaos](/tools/litmuschaos/)

- [Gremlin](/tools/gremlin/)


