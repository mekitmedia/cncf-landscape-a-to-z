---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:39.450398'
description: Terraform Pull Request Automation for Teams
homepage_url: https://www.runatlantis.io/
latest_release: v0.50.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Atlantis
release_url: https://github.com/runatlantis/atlantis/releases/tag/v0.50.0
repo_url: https://github.com/runatlantis/atlantis
status: completed
title: Atlantis
---

## Overview

Atlantis is a **CNCF Sandbox** self-hosted Go application that automates Terraform (and OpenTofu) workflows directly inside pull requests. When an engineer opens a pull request or comments commands such as `atlantis plan`, `atlantis import`, or `atlantis apply`, Atlantis receives the VCS webhook, acquires a lock scoped to that directory and Terraform workspace, runs the command remotely with centralized credentials, and posts the output back to the pull request thread.

Because `atlantis apply` executes **before** merging to `main`, teams gain the safety of reviewing exact plans and fixing failed applies on the feature branch—without handing broad cloud IAM credentials out to individual laptops.

## Architecture & How It Works

Atlantis runs as a **single self-hosted Go binary** (container image `ghcr.io/runatlantis/atlantis`) with **no external database required by default**. Plan files and state metadata live on local disk (optionally backed up to S3 via external plan storage):

```mermaid
flowchart LR
    Dev["Developer / Reviewer"] --> VCS["Git Host (GitHub, GitLab, Bitbucket, Gitea, Azure DevOps)"]
    VCS -->|"Webhook (Signed)"| Server["Atlantis Server (Go Binary)"]
    Server --> Lock["Lock Manager (Dir + Workspace Lock)"]
    Server --> Runner["Terraform / OpenTofu Runner"]
    Runner -->|"Optional --enable-policy-checks"| Policy["Conftest / OPA Policy Sets"]
    Runner <--> Cloud["Cloud APIs & State Backend"]
    Runner --> Disk["Local Disk (.tfplan)"]
    Disk <-->|"Optional external_stores.plan_store"| S3["S3 / MinIO Plan Store"]
    Server -->|"Plan / Apply Comments & Statuses"| VCS
```

### Locking Model (Complementary to State Locking)

- **Directory + Workspace Scope:** Running `plan` locks only the specific repository directory and Terraform workspace—not the entire repository—until the PR is merged, closed, or unlocked (`atlantis unlock` or clicking **Discard Plan and Unlock** in the Locks UI).
- **Pre-Merge Apply Safety:** Prevents concurrent PRs from planning against stale state while an earlier apply has modified live infrastructure ahead of merge.
- **Fail-Closed Global Apply Lock:** Before running `atlantis apply`, Atlantis checks the global apply lock. If the lock backend is unreachable, it **fails closed** and rejects the apply until connectivity recovers.
- **Layering with Terraform State Locking:** Terraform's native state locking prevents simultaneous `apply` calls inside one state file; Atlantis's locking operates one level higher to stop multiple PRs from working on the same state concurrently.
- **Drift Detection Locks:** Even non-PR API drift runs (`PR: 0`) acquire and release internal working-directory locks to prevent races without showing PR locks in the Locks UI.

## Key Capabilities

- **Multi-VCS Webhook Automation:** Native support for GitHub, GitLab, Gitea, Bitbucket Cloud, Bitbucket Server, and Azure DevOps—executing `plan`, `import`, `apply`, and `unlock` from PR events and comments.
- **Server-Side Repo Config (`repos.yaml`):** Centrally enforces `plan_requirements` and `apply_requirements` (`approved`, `mergeable`, `undiverged`), allowed overrides, custom workflows, and per-repo settings via `--repo-config` or `--repo-config-json` / `ATLANTIS_REPO_CONFIG_JSON`.
- **Conftest / OPA Policy Checking:** Enabling `--enable-policy-checks` evaluates server-side [Conftest](https://www.conftest.dev/) policy sets against plan output (denying disallowed modules, catching unintended deletions, or blocking public ports). Policy failures require fixes or explicit `atlantis approve_policies` approval from designated policy owners (with optional `sticky_policy_approvals` and `prevent_self_approve`).
  - *Team allowlist note:* When using `--gh-team-allowlist`, `policy_check` **must** also be allowlisted (e.g., `*:plan,*:policy_check,*:unlock,myteam:apply`) or manual `atlantis plan` runs will skip policy checks.
- **S3 External Plan Storage:** With `--enable-external-stores` and `external_stores.plan_store` (`type: s3`), Atlantis uploads `.tfplan` artifacts to S3 or S3-compatible storage (such as MinIO) and restores them before `apply`. Each object records the **PR head commit SHA** in metadata (rejecting stale plans from different commits), and startup verifies bucket reachability with a 10-second `HeadBucket` check.
- **OpenTofu Compatibility:** Supports provider-installation controls via `~/.tofurc` (`registry.opentofu.org`) alongside Terraform's `~/.terraformrc`.
- **Flexible Deployment Targets:** Runs on Kubernetes (official Helm chart, manifests, or Kustomize), Docker, OpenShift, AWS Fargate, GKE, or standalone VMs.

## Security, Governance & Operations

Because an Atlantis server typically holds privileged cloud credentials **and** executes `terraform plan` on pull request code, upstream documentation highlights an explicit threat model:

- **Critical Threat Vectors:**
  - Malicious `external` data sources or custom providers can execute code during `terraform plan`—not just `apply`.
  - Atlantis reads `atlantis.yaml` from the **pull request branch, not `main`**, so unguarded custom workflow commands can run attacker-controlled shell code.
  - Comment-driven `-var-file` arguments could read local server files if unconstrained.
- **Essential Hardening Controls:**
  - Avoid running Atlantis on public repositories, and leave `--allow-fork-prs` disabled (`false`, default).
  - Always combine **`--repo-allowlist`** (e.g. `github.com/your-org/*`) with **webhook secrets** (`$ATLANTIS_GH_WEBHOOK_SECRET` / `$ATLANTIS_GITLAB_WEBHOOK_SECRET`, or Basic Auth over HTTPS for Azure DevOps), plus TLS (`--ssl-cert-file` / `--ssl-key-file`).
  - Lock down installed providers via `provider_installation` (`include`/`exclude`) in `~/.terraformrc` or `~/.tofurc`, bake providers into the image with egress denied, and disallow PRs from overriding `TF_CLI_CONFIG_FILE`.
  - Rely on **`--var-file-allowlist`** (defaults to Atlantis's data directory; resolves symlinks across comment commands).
  - Enable Web UI BasicAuth (`--web-basic-auth=true`, `--web-username`, `--web-password`).
  - For **S3 External Plan Storage**, remember Atlantis **does not set encryption options on uploads**—enable default SSE-S3/SSE-KMS, Block Public Access, restrictive IAM (`s3:ListBucket`, `GetObject`, `PutObject`, `DeleteObject`), and lifecycle expiry on the bucket.
- **Experiment Permission Gates (`v0.50.0+`):** The `experiments` server setting (empty by default, read only at startup) governs `api`, `drift-detection`, and `durable-storage`. Repository `atlantis.yaml` files **cannot** grant experiment permissions. Unknown names, wildcards, or `all` prevent startup.

## Real-World Use Cases

- **Monorepo & Multi-Repo IaC Standardization:** Enforce consistent Terraform/OpenTofu versions, plan/apply approval gates, and Conftest policies across hundreds of repositories from one centralized `repos.yaml`.
- **Self-Service Infrastructure Without Shared IAM Keys:** Let application teams open pull requests against approved modules while keeping cloud credentials strictly inside the Atlantis runtime.
- **Restart-Resilient Kubernetes Deployments:** Pair Atlantis with S3 external plan storage (and persistent volumes) so in-flight PR plans survive pod restarts or horizontal replacements without forcing re-plans.

{{< callout title="Getting Started" type="code" >}}
Install Atlantis on Kubernetes with the official Helm chart:

```bash
helm repo add runatlantis https://runatlantis.github.io/helm-charts
helm inspect values runatlantis/atlantis > values.yaml
```

Configure VCS credentials, webhook secret, `orgAllowlist`, and `defaultTFVersion` in `values.yaml`:

```yaml
github:
  user: foo
  token: bar
  secret: baz
orgAllowlist: github.com/your-org/*
```

To persist plan files to S3 in server-side `repos.yaml` (passed with `--repo-config=repos.yaml --enable-external-stores`):

```yaml
external_stores:
  plan_store:
    type: s3
    s3:
      bucket: "my-atlantis-plans"
      region: "us-east-1"
      prefix: "plans"
```

On `v0.50.0+`, pass `--experiments=api,drift-detection` (or `ATLANTIS_EXPERIMENTS=api,drift-detection`) **only** if you use the experimental HTTP API or drift detection routes.
{{< /callout >}}

## Latest Release & Momentum

**[Atlantis `v0.50.0`](https://github.com/runatlantis/atlantis/releases/tag/v0.50.0)** (published **November 21, 2026**) is a **high-severity security release** and **breaking release** for API/drift users:

- **Security Fix (`GHSA-7v86-958w-j7hj`, CVSS 7.2):** Previously, `team_authz.command` built an external command string executed via `sh -c` without quoting the VCS repository full name—enabling command injection or auth bypass via crafted repository/project names on Bitbucket Server or Azure DevOps. `v0.50.0` passes the command name, repo full name, and each `owner/team` value as separate arguments so the shell never parses them.
- **Breaking `experiments` Opt-In:** API routes (`/api/plan`, `/api/apply`, `/api/locks`) and drift detection now require explicit opt-in via `experiments`. Atlantis **refuses to start** if `api-secret`, `enable-drift-detection`, or `enable-drift-remediation` is configured without matching permission, and unpermitted `/api/*` routes return HTTP `404` (including the previously public `GET /api/locks`). Note: remove `experiments` before rolling back to `v0.49.0` or earlier.
- **Reliability & Supply Chain Updates:** Suppresses bot self-reply loops on validation/help comments; bumps Alpine base (`3.24.4`), OpenSSH (`10.3_p1-r2` for CVE-2026-123158), Git (`2.54.1-r0`), `git-lfs` (`3.8.1`), `curl`, and Go crypto/net libraries.
- **Docs & Community:** Adds a version selector back to `v0.28.0`, publishes accepted ADRs (`0002` API/drift detection and `0005` durable storage), adopts official CNCF Atlantis logos, welcomes ClickUp as an adopter, and adds Ross Strickland as a maintainer.

## Ecosystem Comparison & Tradeoffs

| Dimension | Atlantis | [Argo](/tools/argo/) (Argo CD) | Raw [Terraform](/tools/terraform/) / [OpenTofu](/tools/opentofu/) CI |
| --- | --- | --- | --- |
| **Target Domain** | IaC pull requests (Terraform / OpenTofu) | Kubernetes manifests & GitOps continuous delivery | General CI pipelines running IaC scripts |
| **Concurrency Control** | Built-in dir + workspace PR locks (fail-closed) | Continuous reconciliation loop in Kubernetes | Manual CI job concurrency / state lock only |
| **Policy Enforcement** | Built-in Conftest/OPA (`--enable-policy-checks`) | External admission / policy engines | Custom pipeline steps |
| **External Database** | None required (local disk; optional S3 plan store) | Kubernetes `etcd` + disposable Redis | Depends on CI / state backend |

### Strengths

- **Focused Operational Simplicity:** Single Go binary, zero external database needed by default, `~9,410` GitHub stars, Apache-2.0 licensing, and battle-tested in production since 2017.
- **Best-in-Class PR Review UX:** Keeps plans, locks, Conftest policy checks, and apply logs right where engineers already review code.
- **Mature Security & Governance Transparency:** Clear threat-model documentation, OpenSSF Scorecard & Best Practices badges, structured upgrade checklists, and public ADRs.

### Considerations

- **Execution Surface on `plan`:** Because PR branches control Terraform definitions and `atlantis.yaml`, teams must enforce server-side repo config, provider allowlists (`~/.terraformrc` / `~/.tofurc`), webhook secrets, and egress limits.
- **Bidirectional Networking:** Your Git host must reach Atlantis's webhook endpoint, and Atlantis must reach your Git host's API.
- **Plan Persistence Planning:** Without S3 external plan storage or persistent disks, container restarts drop in-flight plans between `plan` and `apply`. (Broader durable storage is actively tracked under ADR 0005 / `durable-storage`.)

{{< callout title="Did You Know?" type="info" >}}
Atlantis has been running in production since 2017 across teams managing hundreds of repositories—and its README still displays Kelsey Hightower's classic "Super Dope" badge. Even when drift detection runs via the API (`PR: 0`), Atlantis acquires and releases working-directory locks internally to stop concurrent races.
{{< /callout >}}

## Related Tools

- [Terraform](/tools/terraform/) — Primary Infrastructure-as-Code engine orchestrated by Atlantis
- [OpenTofu](/tools/opentofu/) — Open-source Terraform fork supported with `~/.tofurc` provider controls
- [Kubernetes](/tools/kubernetes/) — Common deployment target using the official Atlantis Helm chart
- [Argo](/tools/argo/) — Complementary GitOps controller focused on Kubernetes continuous delivery

## Primary Sources

- [Atlantis GitHub Repository & README](https://github.com/runatlantis/atlantis/blob/main/README.md)
- [Atlantis v0.50.0 Release Notes](https://github.com/runatlantis/atlantis/releases/tag/v0.50.0)
- [Atlantis Deployment Documentation](https://www.runatlantis.io/docs/deployment.html)
- [Atlantis Locking Documentation](https://github.com/runatlantis/atlantis/blob/main/runatlantis.io/docs/locking.md)
- [Atlantis Security Documentation](https://github.com/runatlantis/atlantis/blob/main/runatlantis.io/docs/security.md)
- [Atlantis Conftest Policy Checking](https://github.com/runatlantis/atlantis/blob/main/runatlantis.io/docs/policy-checking.md)
- [Atlantis Server-Side Repo Config & S3 Plan Store](https://github.com/runatlantis/atlantis/blob/main/runatlantis.io/docs/server-side-repo-config.md)
- [Atlantis Experiments Documentation](https://github.com/runatlantis/atlantis/blob/main/runatlantis.io/docs/experiments.md)
