---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.622380'
description: Open source platform for X.509 certificate based service authentication
  and fine grained access control in dynamic infrastructures
homepage_url: https://www.athenz.io
latest_release: v1.12.54
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Athenz
release_url: https://github.com/AthenZ/athenz/releases/tag/v1.12.54
repo_url: https://github.com/AthenZ/athenz
status: completed
title: Athenz
---

## Overview

Athenz is a **CNCF Sandbox** open-source platform for **X.509 certificate-based service authentication** and **fine-grained role-based access control (RBAC)** in dynamic cloud and on-premises infrastructures. It covers both **provisioning/configuration (centralized authorization)** and **serving/runtime (decentralized authorization)** using short-lived X.509 certificates and industry-standard mTLS-bound OAuth2 access tokens.

Rather than scattering static API keys or long-lived secrets across workloads, Athenz treats every service, job, daemon, workflow, or container as a cryptographic identity backed by automated rotation and delegated multi-tenant RBAC.

## Architecture & How It Works

Athenz divides identity and authorization responsibilities across five modular subsystems—so deployments needing only centralized control-plane access checks can run **ZMS** alone, while high-QPS data planes add regional **ZTS** instances and local **ZPE/ZPU** enforcement.

```mermaid
flowchart LR
    Admin["Domain Admin / UI"] -->|"Domains, Roles, Policies"| ZMS["ZMS (authZ Management System)"]
    ZMS -->|"Per-Domain Replication"| ZTS["ZTS (authZ Token System, Regional)"]
    SIA["SIA (Service Identity Agent)"] -->|"CSR + Identity Doc"| ZTS
    ZTS -->|"Verify Launcher Callback"| Provider["Infra Provider (K8s, AWS, OpenStack)"]
    ZTS -->|"Sign X.509 (30-Day Cert)"| CSD["Certificate Signer Daemon (HSM)"]
    ZTS -->|"ZTokens / mTLS-Bound OAuth2 / AWS Temp Creds"| Svc["Service / Workload"]
    ZPU["ZPU (PolicyEngine Updater)"] -->|"Signed Policy Bundles"| ZPE["ZPE (Local Policy Engine)"]
    Svc -->|"Data-Plane AuthZ Check"| ZPE
```

### Core Subsystems

- **ZMS (`authZ Management System`):** Source of truth for domains, roles, and policies. Exposes CRUD APIs, delegated multi-tenant self-service administration, centralized access checks, and per-domain replication to ZTS.
- **ZTS (`authZ Token System`):** Horizontally scalable regional service replicating ZMS domain state to issue signed role/access tokens (`ZTokens` / mTLS-bound OAuth2 tokens) and broker temporary AWS IAM credentials.
- **SIA (`Service Identity Agent`) & Copper Argos:** Bootstraps workload identities without pre-provisioned static keys. SIA generates a local key pair and CSR, submits it with a provider-signed identity document to ZTS, and refreshes the resulting 30-day X.509 certificate **daily**.
- **ZPU & ZPE (`PolicyEngine Updater` / `Engine`):** Pulls signed policy bundles so services evaluate data-plane authorization decisions locally with zero latency hit against ZMS.

## Key Capabilities

- **Automated 30-Day X.509 Workload Identity:** Issues short-lived X.509 certificates rotated daily across private clouds (OpenStack, [Kubernetes](/tools/kubernetes/), Screwdriver) and public clouds (AWS EC2, ECS, Fargate, Lambda).
- **Two-Sided Copper Argos Attestation:** Before signing a certificate, ZTS checks *both* that the provider is authorized to launch services *and* that the target service explicitly authorized that provider as its launcher—preventing lateral impersonation.
- **Centralized & Decentralized RBAC:** Supports control-plane checks directly via ZMS and low-latency data-plane enforcement via ZTS-signed tokens + ZPE/ZPU, paired with delegated multi-tenant domain ownership.
- **AWS Temporary Credentials for On-Premises Workloads:** Enables on-prem services to request scoped AWS IAM temporary credentials from ZTS rather than embedding static IAM access keys.
- **HSM-Backed Certificate Signing:** Integrates with Certificate Signer Daemons keeping CA private keys inside hardware security modules (e.g., AWS CloudHSM).
- **Post-Quantum ML-DSA Key Support (`v1.12.54`):** Adds support for ML-DSA keys and additional server key types across ZMS and ZTS, alongside self-issued `sys.auth.zts` client certificates.

## Security, Governance & Operations

- **Dual-Authorization Launch Guard:** Copper Argos strictly separates launcher authority from service consent and validates the signed instance identity document back against the launching provider before calling the Certificate Signer Daemon.
- **Database Schema Upgrade Hygiene:** Releases such as `v1.12.54` can ship mandatory ZMS SQL schema updates (specifically `servers/zms/schema/updates/update-20261201.sql`). Always inspect release notes for schema migrations before rolling ZMS.
- **Auditability & Hardening:** `v1.12.54` preserves non-ASCII `Y-Audit-Ref` justification text across the UI and ZMS, adds regression tests for role CSR CNs exceeding 64 characters, and updates Java, Go, and UI dependencies.
- **Governance:** Apache-2.0 licensed with CII Best Practices badge and FOSSA license tracking.

## Real-World Use Cases

- **Zero-Trust Hybrid Identity Plane:** Issue uniform short-lived X.509 mTLS certificates to workloads spanning on-premises Kubernetes, VMs, and AWS compute.
- **Multi-Tenant Platform RBAC:** Delegate role and policy administration to application-team domains while enforcing centralized audit justifications (`Y-Audit-Ref`) and regional data-plane checks.
- **Keyless On-Prem-to-AWS Access:** Replace long-lived AWS IAM access keys inside data-center services with short-lived IAM credentials brokered by ZTS.
- **Service-to-Service Authorization:** Pair X.509 mTLS authentication with mTLS-bound OAuth2 access tokens and [Istio](/tools/istio/) or servlet/Go middleware.

{{< callout title="Getting Started" type="code" >}}
Follow the official local Docker and server setup guides in the repository to bring up ZMS, ZTS, and the UI for evaluation:

```bash
git clone https://github.com/AthenZ/athenz.git
cd athenz
```

- **Local Docker Walkthrough:** [`docs/local_athenz_on_docker.md`](https://github.com/AthenZ/athenz/blob/master/docs/local_athenz_on_docker.md)
- **ZMS / ZTS / UI Server Guides:** [`docs/setup_zms.md`](https://github.com/AthenZ/athenz/blob/master/docs/setup_zms.md), [`docs/setup_zts.md`](https://github.com/AthenZ/athenz/blob/master/docs/setup_zts.md), [`docs/setup_ui.md`](https://github.com/AthenZ/athenz/blob/master/docs/setup_ui.md)
- **AWS Production Setup:** [`docs/aws_athenz_setup.md`](https://github.com/AthenZ/athenz/blob/master/docs/aws_athenz_setup.md)

When upgrading to **`v1.12.54`**, apply the required ZMS SQL update first: `servers/zms/schema/updates/update-20261201.sql`.
{{< /callout >}}

## Latest Release & Momentum

**[Athenz `v1.12.54`](https://github.com/AthenZ/athenz/releases/tag/v1.12.54)** (published **December 12, 2026**) advances cryptographic agility and audit reliability:

- **ML-DSA & Server Key Flexibility:** Adds support for **ML-DSA** keys and allows additional key types for ZMS and ZTS server keys.
- **ZTS Self-Issued Client Certs:** Implements self-issued `sys.auth.zts` client certificates inside ZTS.
- **ZMS/UI Fixes & External PDP:** Improves the ZMS resource access role-name lookup SQL query, uses name-based assertion ID lookup when no action is supplied, preserves non-ASCII `Y-Audit-Ref` justification text across UI and ZMS, and refines external PDP integration.
- **Required Schema Update:** Ships `servers/zms/schema/updates/update-20261201.sql` alongside Java, Go, and UI dependency updates.

## Ecosystem Comparison & Tradeoffs

| Dimension | Athenz | [SPIRE](/tools/spire/) ([SPIFFE](/tools/spiffe/)) | Static IAM Keys / Secrets |
| --- | --- | --- | --- |
| **Workload Identity** | 30-day X.509 certs via Copper Argos + daily SIA rotation | Short-lived SPIFFE X.509/JWT SVIDs | Long-lived static credentials |
| **Authorization (RBAC)** | Built-in ZMS/ZTS/ZPE/ZPU domain RBAC & policies | Identity-only (pair with external authZ engine) | Provider-specific IAM policies |
| **AWS Temp Credentials** | Native ZTS brokering for on-prem services | Via federation / STS integrations | Often relies on static keys |
| **Operational Footprint** | Multi-component (ZMS, ZTS, UI, DB, Signer, SIA) | SPIRE Server + Node Agents | Low setup, high rotation risk |

### Strengths

- **Unified AuthN + AuthZ Platform:** Combines short-lived X.509 identity issuance *and* fine-grained delegated RBAC in one battle-tested system (`~1,016` GitHub stars, Apache-2.0 license, CII Best Practices badge).
- **Strong Attestation & HSM Integration:** Copper Argos enforces two-sided provider/service authorization and isolates signing keys in HSM-backed Certificate Signer Daemons.
- **Active Post-Quantum Readiness:** Rapid release cadence (`v1.12.54`) now adding ML-DSA key support alongside traditional RSA/EC keys.

### Considerations

- **Component Footprint:** Full decentralized deployments involve ZMS, ZTS, database storage, UI, Certificate Signer Daemon, ZPU/ZPE, and per-host/pod SIA agents.
- **Mandatory SQL Migrations:** Minor/patch releases such as `v1.12.54` can require applying ZMS schema updates (`update-20261201.sql`) during rollout.
- **PKI Learning Curve:** Operating X.509 mTLS, CSR flows, and HSM signers requires stronger PKI hygiene than basic bearer-token setups.

{{< callout title="Did You Know?" type="info" >}}
The name **Athenz** is derived from **“AuthNZ”**—*N* for authentication and *Z* for authorization. Its Copper Argos protocol issues 30-day X.509 service identity certificates that SIA automatically refreshes **every single day**, and `v1.12.54` introduced support for post-quantum **ML-DSA** keys.
{{< /callout >}}

## Related Tools

- [SPIFFE](/tools/spiffe/) — Open workload identity specification complementary to X.509 service auth
- [SPIRE](/tools/spire/) — Production runtime for issuing SPIFFE identities (identity-only counterpart)
- [Istio](/tools/istio/) — Service mesh enforcing mTLS and L7 authorization policies
- [Kubernetes](/tools/kubernetes/) — Primary container orchestrator hosting Athenz workloads and SIA agents

## Primary Sources

- [Athenz GitHub Repository & README](https://github.com/AthenZ/athenz/blob/master/README.md)
- [Athenz v1.12.54 Release Notes](https://github.com/AthenZ/athenz/releases/tag/v1.12.54)
- [Athenz Architecture - System View](https://github.com/AthenZ/athenz/blob/master/docs/system_view.md)
- [Athenz Copper Argos X.509 Identity Documentation](https://github.com/AthenZ/athenz/blob/master/docs/copper_argos.md)
