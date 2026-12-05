---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.460269'
homepage_url: https://www.conjur.org
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CyberArk Conjur
repo_url: https://github.com/cyberark/conjur
status: completed
title: CyberArk Conjur
---



## Overview

CyberArk Conjur is an enterprise-grade open-source secrets management and machine identity platform designed for cloud-native workflows and CI/CD pipelines.



## Key Features


- Centralized secrets storage, automatic rotation, and fine-grained role-based access control (RBAC).

- Native Kubernetes integration: authenticates pods using native Kubernetes ServiceAccount tokens via mutual TLS.

- Comprehensive audit trail recording every secret access request for compliance and forensic auditing.

- Seamless integrations with CI/CD tools (Jenkins, GitHub Actions, GitLab) and DevOps platforms (Ansible, Terraform).




## Use Cases

Securing database credentials in Kubernetes pods, eliminating hardcoded secrets in CI/CD pipelines, and enforcing zero-trust machine identity.



{{< callout title="Getting Started" type="code" >}}
Deploy Conjur Open Source with Docker Compose using the quickstart guide at conjur.org, and authenticate via the conjur CLI.
{{< /callout >}}



## Recent Updates

Releases featuring optimized Kubernetes authenticator sidecars, improved REST API throughput, and updated OpenID Connect integrations.



{{< callout title="Did You Know?" type="info" >}}
Conjur was designed specifically for 'machine identities'—ensuring that microservices, scripts, and CI jobs authenticate securely without human intervention.
{{< /callout >}}



## Related Tools


- [HashiCorp Vault](/tools/hashicorp_vault/)

- [Bank-Vaults](/tools/bank-vaults/)

- [SPIRE](/tools/spire/)


