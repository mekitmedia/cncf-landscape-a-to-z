---
cncf_status: sandbox
date: '2026-10-04T18:37:44.453851'
description: 'Bank-Vaults is a Vault swiss-army knife: a K8s operator, Go client with
  automatic token renewal, automatic configuration, multiple unseal options and more.
  A CLI tool to init, unseal and configure Vault (auth methods, secret engines). Direct
  secret injection into Pods.'
homepage_url: https://bank-vaults.dev/
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Bank-Vaults
repo_url: https://github.com/bank-vaults/bank-vaults
status: completed
title: Bank-Vaults
---



## Overview

Bank-Vaults is a comprehensive CLI tool and suite of components designed to simplify the operation, unsealing, configuration, and secret management of HashiCorp Vault in cloud-native environments.



## Key Features


- Automated Vault initialization and multi-cloud KMS unsealing across AWS, Azure, GCP, Alibaba, and Kubernetes secrets.

- Automatic external configuration management for Vault auth methods, secret engines, and policies.

- Direct secret injection into Kubernetes pods using mutating webhook admission controllers.

- Go client library with automatic token renewal and dynamic credential management.




## Use Cases

Automating production Vault deployment and disaster recovery on Kubernetes, zero-touch unsealing, and seamless pod secret injection without sidecars.



{{< callout title="Getting Started" type="code" >}}
Install the bank-vaults CLI via Homebrew or deploy the Bank-Vaults Kubernetes operator using Helm.
{{< /callout >}}



## Recent Updates

Release v1.33.2 adds compatibility updates for recent HashiCorp Vault releases and updated Kubernetes client dependencies.



{{< callout title="Did You Know?" type="info" >}}
Originally created by Banzai Cloud and subsequently donated to the CNCF as a vendor-neutral sandbox project.
{{< /callout >}}



## Related Tools


- [HashiCorp Vault](/tools/hashicorp_vault/)

- [External Secrets Operator](/tools/external_secrets_operator/)

- [Cert-Manager](/tools/cert-manager/)


