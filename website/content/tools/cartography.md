---
cncf_status: sandbox
date: '2026-10-04T18:37:42.749235'
description: Cartography is a Python tool that consolidates infrastructure assets
  and the relationships between them in an intuitive graph view.
homepage_url: https://cartography.dev
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Cartography
repo_url: https://github.com/cartography-cncf/cartography
status: completed
title: Cartography
---



## Overview

Cartography is an open-source Python tool that consolidates infrastructure assets and security relationships into an intuitive Neo4j graph.



## Key Features


- Consolidates complex multi-cloud assets across AWS, GCP, Azure, Kubernetes, Okta, and GitHub.

- Graph-based representation of infrastructure dependencies, IAM permissions, and exposed assets in Neo4j.

- Automated vulnerability and blast radius analysis using Cypher queries.

- Extensible plugin architecture for ingesting custom enterprise asset data.




## Use Cases

Cloud security posture management (CSPM), attack surface mapping, IAM privilege escalation detection, and compliance auditing.



{{< callout title="Getting Started" type="code" >}}
Start a Neo4j database with Docker, install cartography via pip, and execute cartography --neo4j-uri bolt://localhost:7687.
{{< /callout >}}



## Recent Updates

Releases bring expanded GCP security coverage, improved Kubernetes cluster topology mapping, and updated sync scheduling modules.



{{< callout title="Did You Know?" type="info" >}}
Cartography's graph approach was inspired by the insight that attackers think in graphs while defenders often think in lists.
{{< /callout >}}



## Related Tools


- [Cloud Custodian](/tools/cloud_custodian/)

- [Steampipe](/tools/steampipe/)

- [BloodHound](/tools/bloodhound/)


