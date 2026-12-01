---
cncf_status: graduated
date: '2026-10-04T18:37:43.364659'
description: CubeFS (formerly ChubaoFS) is a cloud native distributed file system
  and object store
homepage_url: https://cubefs.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CubeFS
repo_url: https://github.com/cubeFS/cubefs
status: completed
title: CubeFS
---



## Overview

CubeFS is an open-source CNCF Graduated cloud-native distributed file system and object storage platform built for large-scale data and AI workloads.



## Key Features


- Multi-access protocol support: seamlessly access the same data via POSIX filesystem interfaces, S3-compatible APIs, and HDFS protocols.

- Separation of metadata and data storage engines, scaling to hundreds of billions of files across petabytes of storage.

- Multi-tier storage caching integrating local NVMe/SSD caching with high-density HDD cold storage for cost optimization.

- Kubernetes CSI driver providing scalable, high-concurrency ReadWriteMany (RWX) volume storage.




## Use Cases

Large-scale AI model training datasets, big data analytics (Spark, Flink), enterprise data lakes, and shared Kubernetes container storage.



{{< callout title="Getting Started" type="code" >}}
Deploy CubeFS on Kubernetes using the official Helm chart, deploy the CubeFS CSI driver, and provision persistent volume claims with ReadWriteMany access.
{{< /callout >}}



## Recent Updates

Recent versions bring optimized S3 object storage compatibility, improved erasure coding performance, and enhanced metadata memory caching.



{{< callout title="Did You Know?" type="info" >}}
CubeFS powers the core storage infrastructure behind JD.com's e-commerce platform, surviving massive traffic surges during global shopping festivals.
{{< /callout >}}



## Related Tools


- [Ceph](/tools/ceph/)

- [SeaweedFS](/tools/seaweedfs/)

- [MinIO](/tools/minio/)


