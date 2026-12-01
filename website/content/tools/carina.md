---
cncf_status: sandbox
date: '2026-10-04T18:37:43.376550'
description: 'Carina: an high performance and ops-free local storage for kubernetes'
homepage_url: https://carina-io.github.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Carina
repo_url: https://github.com/carina-io/carina
status: completed
title: Carina
---



## Overview

Carina is an open-source CNCF Sandbox CSI plugin that provides high-performance, operations-free local storage virtualization for Kubernetes.



## Key Features


- Local storage virtualization pooling local NVMe, SSD, and HDD disks into managed dynamic volume groups.

- CSI-compliant dynamic volume provisioning with automated LVM (Logical Volume Manager) management.

- Storage-aware pod scheduling matching workloads to nodes with optimal available local disk capacity.

- Volume resizing, disk tiering, and raw block volume support for maximum I/O throughput.




## Use Cases

High-IOPS databases (ClickHouse, MySQL, Elasticsearch), local cache nodes, and latency-critical stateful Kubernetes applications.



{{< callout title="Getting Started" type="code" >}}
Install Carina via Helm, annotate worker nodes with local disks, and create PersistentVolumeClaims referencing the carina-sc storage class.
{{< /callout >}}



## Recent Updates

Recent updates add support for Kubernetes 1.30+ CSI specifications, optimized LVM snapshotting, and improved disk failure detection.



{{< callout title="Did You Know?" type="info" >}}
Carina dynamically manages Linux LVM under the hood to slice physical NVMe drives into micro-volumes without requiring manual node intervention.
{{< /callout >}}



## Related Tools


- [OpenEBS LocalPV](/tools/openebs_localpv/)

- [Rook](/tools/rook/)

- [Ceph](/tools/ceph/)


