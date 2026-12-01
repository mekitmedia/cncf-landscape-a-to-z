---
cncf_status: sandbox
date: '2026-10-04T18:37:43.411563'
description: Curvine is a high-performance distributed multi-tier caching system written
  in Rust (memory/SSD/HDD), providing POSIX (FUSE), S3, and HDFS access to cloud object
  storage, with Kubernetes CSI integration.
homepage_url: https://curvineio.github.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Curvine
repo_url: https://github.com/CurvineIO/curvine
status: completed
title: Curvine
---



## Overview

Curvine is an open-source CNCF Sandbox distributed multi-tier caching system written in Rust designed for high-throughput AI and big data workloads.



## Key Features


- High-performance distributed caching architecture written in memory-safe Rust.

- Multi-tier caching hierarchy combining memory, NVMe SSDs, and remote cloud object storage.

- POSIX and S3 storage compatibility delivering low-latency cached data access to compute clusters.

- Optimized for distributed AI deep learning training pipelines reading massive dataset shards concurrently.




## Use Cases

Accelerating AI/ML model training data ingestion, big data analytics cache acceleration, and reducing cloud object storage egress costs.



{{< callout title="Getting Started" type="code" >}}
Clone the repository, build with cargo build --release, and configure local storage cache directories according to the documentation.
{{< /callout >}}



## Recent Updates

Recent developments expanding Kubernetes CSI driver integration, updated async Rust runtimes, and optimized NVMe page caching.



{{< callout title="Did You Know?" type="info" >}}
Curvine's Rust-based engine eliminates garbage collection pauses, ensuring predictable, sub-millisecond cache latency for GPU training jobs.
{{< /callout >}}



## Related Tools


- [Alluxio](/tools/alluxio/)

- [JuiceFS](/tools/juicefs/)

- [CubeFS](/tools/cubefs/)


