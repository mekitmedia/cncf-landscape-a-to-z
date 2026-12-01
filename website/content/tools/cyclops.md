---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.958881'
description: Cyclops is a customizable UI for Kubernetes workloads.
homepage_url: https://cyclops-ui.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cyclops
repo_url: https://github.com/cyclops-ui/cyclops
status: completed
title: Cyclops
---



## Overview

Cyclops is an open-source, developer-friendly web UI for Kubernetes workloads that renders dynamic form interfaces from Helm charts.



## Key Features


- Dynamically generates intuitive web form UIs from complex Helm charts and values.yaml files.

- Empowers developers to configure and deploy applications to Kubernetes without writing raw YAML manifests.

- Customizable UI templates defined by platform teams to constrain options and enforce organizational standards.

- Integrated workload status monitoring and pod log viewing directly from the web interface.




## Use Cases

Self-service developer portals, reducing developer onboarding friction on Kubernetes, and eliminating YAML copy-paste errors.



{{< callout title="Getting Started" type="code" >}}
Install Cyclops in your cluster with kubectl apply -f https://raw.githubusercontent.com/cyclops-ui/cyclops/main/install/cyclops-install.yaml, and open the web UI.
{{< /callout >}}



## Recent Updates

Recent versions bring support for multi-cluster management, enhanced UI schema validation, and improved role-based access control.



{{< callout title="Did You Know?" type="info" >}}
Cyclops inspects your Helm chart's values schema and automatically decides whether to render a dropdown, text input, number slider, or checkbox.
{{< /callout >}}



## Related Tools


- [Backstage](/tools/backstage/)

- [Portainer](/tools/portainer/)

- [Lens](/tools/lens/)


