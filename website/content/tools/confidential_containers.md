---
cncf_status: incubating
date: '2026-10-04T18:37:42.736994'
description: Confidential Containers is an open source community working to enable
  cloud native  confidential computing by leveraging Trusted Execution Environments
  to protect  containers and data.
homepage_url: https://confidentialcontainers.org/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Confidential Containers
repo_url: https://github.com/confidential-containers/confidential-containers
status: completed
title: Confidential Containers
---



## Overview

Confidential Containers is an open-source CNCF project that enables cloud-native confidential computing using hardware-isolated execution environments.



## Key Features


- Hardware-level memory encryption and attestation leveraging AMD SEV, Intel TDX, and ARM CCA.

- Seamless Kubernetes integration deploying confidential pods without modifying application container images.

- Peer-pod architecture enabling confidential computing on public cloud bare metal and managed Kubernetes (EKS, AKS, GKE).

- Remote attestation integration ensuring untrusted infrastructure hosts cannot access decrypted memory.




## Use Cases

Processing sensitive healthcare and financial data in public clouds, multi-party confidential AI model inference, and zero-trust cloud hosting.



{{< callout title="Getting Started" type="code" >}}
Deploy the Confidential Containers operator on a compatible Kubernetes cluster and use the kata-qemu-coco or peer-pod runtimeClass in your pod spec.
{{< /callout >}}



## Recent Updates

Recent releases bring Intel TDX support, refined cloud-api-adaptor image provisioning, and enhanced remote attestation services.



{{< callout title="Did You Know?" type="info" >}}
With Confidential Containers, even cloud provider administrators with root access to the physical host cannot inspect the memory of your running pod.
{{< /callout >}}



## Related Tools


- [Kata Containers](/tools/kata_containers/)

- [Inclavare Containers](/tools/inclavare_containers/)

- [gVisor](/tools/gvisor/)


