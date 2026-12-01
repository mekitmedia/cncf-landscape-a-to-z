---
cncf_status: sandbox
date: '2026-10-04T18:37:43.099748'
description: CoHDI (Composable Hardware in Disaggregated Infrastructure) enables dynamic
  device scaling across next-generation architectures. As a community-driven, standards-based
  open ecosystem, CoHDI focuses on expanding cloud-native frameworks built on disaggregate
  infrastructure. Our core objective is to bridge the gap between Kubernetes and underlying
  hardware by actively collaborating with upstream projects to increase cloud native
  composability, specifically Dynamic Resource Allocation (DRA), Autoscaler, and Scheduling.
  By integrating these cloud-native capabilities, CoHDI empowers data center and infrastructure
  operators to maximize cost efficiency, achieve high availability, and drive sustainability
  through a seamlessly disaggregated computing system.
homepage_url: https://github.com/CoHDI
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CoHDI
repo_url: https://github.com/CoHDI
status: completed
title: CoHDI
---



## Overview

CoHDI (Composable Hardware in Disaggregated Infrastructure) is an open-source CNCF Sandbox project bridging Kubernetes with dynamically composable hardware.



## Key Features


- Integrates directly with Kubernetes Dynamic Resource Allocation (DRA) to dynamically attach PCIe and CXL devices to worker nodes.

- Composable-DRA-Driver reporting disaggregated hardware resource slices (GPUs, accelerators) to the Kubernetes scheduler.

- Dynamic-Device-Scaler coordinating PCIe switches to hot-add and hot-remove physical GPUs to servers on demand.

- Maximizes data center hardware utilization and energy efficiency by disaggregating compute and accelerator pools.




## Use Cases

Dynamic GPU hot-plugging for AI training pods, composable data center infrastructure, and maximizing GPU cluster ROI.



{{< callout title="Getting Started" type="code" >}}
Inspect the project architecture at github.com/CoHDI/.github, and review the composable-dra-driver and dynamic-device-scaler repositories.
{{< /callout >}}



## Recent Updates

Ongoing work aligning with upstream Kubernetes Dynamic Resource Allocation (KEP-5007) and expanding CXL fabric driver support.



{{< callout title="Did You Know?" type="info" >}}
CoHDI allows a Kubernetes pod to request a GPU, triggers a physical PCIe switch to attach a GPU to a node in real time, and detaches it when the pod terminates.
{{< /callout >}}



## Related Tools


- [Dynamic Resource Allocation (DRA)](/tools/dynamic_resource_allocation_(dra)/)

- [KubeRay](/tools/kuberay/)

- [Volcano](/tools/volcano/)


