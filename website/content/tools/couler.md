---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.295078'
homepage_url: https://couler-proj.github.io/couler/index.html
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Couler
repo_url: https://github.com/couler-proj/couler
status: completed
title: Couler
---



## Overview

Couler is an open-source Python programming interface for constructing and managing machine learning workflow pipelines on cloud-native engines.



## Key Features


- Unified Pythonic interface for expressing complex directed acyclic graph (DAG) machine learning workflows.

- Multi-backend engine compilation generating native pipelines for Argo Workflows, Tekton, and Airflow.

- Step caching, automated artifact passing, and conditional execution primitives.

- Extensible integration with distributed training and model inference runtimes.




## Use Cases

End-to-end machine learning workflows, distributed model training pipelines, automated feature engineering, and MLOps CI/CD.



{{< callout title="Getting Started" type="code" >}}
Install with pip install couler, write a simple pipeline script in Python, and compile it to Argo Workflows YAML using couler.run().
{{< /callout >}}



## Recent Updates

Updates expanding Argo Workflows v3.5+ schema compatibility, improved artifact tracking, and streamlined Python SDK imports.



{{< callout title="Did You Know?" type="info" >}}
Couler is named after the French word for 'to flow', symbolizing the seamless flow of data through machine learning pipelines.
{{< /callout >}}



## Related Tools


- [Argo Workflows](/tools/argo_workflows/)

- [Kubeflow Pipelines](/tools/kubeflow_pipelines/)

- [Prefect](/tools/prefect/)


