---
cncf_status: incubating
custom_content: true
date: '2026-10-04T18:37:38.935534'
description: Artifact Hub is a web-based application that enables finding, installing,
  and publishing Cloud Native packages
homepage_url: https://artifacthub.io
latest_release: v1.26.0
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Artifact Hub
release_url: https://github.com/artifacthub/hub/releases/tag/v1.26.0
repo_url: https://github.com/artifacthub/hub
status: completed
title: Artifact Hub
---

## Overview

Artifact Hub is a **CNCF Incubating** web-based discovery and publishing platform that eliminates registry fragmentation across the cloud-native ecosystem. Rather than forcing every CNCF project to build and operate its own standalone hub, Artifact Hub provides one consistent, vendor-neutral portal—publicly operated at [artifacthub.io](https://artifacthub.io) and fully open source for self-hosting—spanning **27 supported artifact kinds**.

Crucially, Artifact Hub is a **metadata indexer, not a package store or proxy**: it discovers, indexes, validates, and security-scans metadata from upstream repositories, while giving users exact install commands to pull artifacts directly from the publisher's native registry.

## Architecture & How It Works

Artifact Hub follows a clean layered architecture combining **PostgreSQL (with stored SQL functions)**, **internal Go API packages** (`internal/*`), **three backend applications** (`cmd/hub`, `cmd/tracker`, `cmd/scanner`), a **React/TypeScript SPA** (`web`) plus embeddable `widget`, and the **`ah` CLI**:

```mermaid
flowchart TB
    Browser["Web SPA (React/TS) & Widget"] --> Hub["hub (HTTP API, Static UI, Webhooks & Emails)"]
    CI["Publisher CI (ah lint)"] -.->|"Validate before push"| Repos["External Helm / Git / OCI Repositories"]
    Hub --> Internal["Internal Go APIs (internal/*)"]
    Tracker["tracker CronJob (Every 30m)"] --> Repos
    Tracker --> Internal
    Scanner["scanner CronJob (Trivy)"] --> Internal
    Scanner -->|"Scan public images"| Registries["Public Container Registries"]
    Migrator["db-migrator Jobs (Tern)"] --> PG["PostgreSQL (Schema & JSON SQL Functions)"]
    Internal --> PG
```

- **PostgreSQL Datastore & SQL Functions:** Schema migrations and stored functions are managed via [Tern](https://github.com/jackc/tern) and run automatically during Helm installs/upgrades through `db-migrator-install` and `db-migrator-upgrade` jobs. Several SQL functions (such as `get_package`) build and return JSON directly, proxied cleanly through the Go API layer.
- **`hub` Server:** Serves the HTTP API, React SPA static assets, event processing, and email/webhook notifications.
- **`tracker` CronJob:** Indexes every registered repository periodically (every **30 minutes** by default; updates typically become visible within 5 minutes of processing).
- **`scanner` CronJob:** Uses **[Trivy](https://github.com/aquasecurity/trivy)** to scan container images referenced by registered packages and stores full JSON vulnerability reports.
- **`ah` CLI:** Companion command-line tool (distributed via Homebrew, Scoop, Docker, or Go source) for linting packages in CI before publishing.

### Reference Production Infrastructure (`artifacthub.io`)

The public CNCF-hosted `artifacthub.io` service runs on CNCF-owned AWS infrastructure: **Route 53** DNS → **CloudFront** CDN (with **WAF** web ACLs and S3 maintenance fallback) → **AWS Load Balancer Controller** ALB → **EKS** clusters (separate staging and production clusters) → **Multi-AZ RDS PostgreSQL** + **SES** SMTP email. Commit-level CI images go to private ECR, while tagged releases are published publicly to Docker Hub.

## Key Capabilities

- **27 Vendor-Neutral Artifact Kinds:** Indexes [Helm](/tools/helm/) charts and plugins, [Argo](/tools/argo/) templates, Backstage plugins, Bootable containers (`bootc`), OCI container images, CoreDNS plugins, [Falco](/tools/falco/) configurations, Gatekeeper policies, Headlamp plugins, Inspektor Gadgets, Kagent agents, KCL modules, KEDA scalers, Keptn integrations, Knative client plugins, KubeArmor policies, Krew plugins, Kubewarden policies, Kyverno policies, Meshery designs, OLM operators, OpenCost plugins, OPA policies, Radius Recipes, [Tekton](/tools/tekton/) tasks/pipelines/stepactions, and Tinkerbell actions.
- **Interactive Package Inspection:** Browse Helm chart `values` schemas, rendered Kubernetes manifests/templates, and package changelogs directly in the web UI without cloning repositories.
- **Automated Trust Badges:**
  - **`Verified Publisher`** (automated): Confirms the publisher owns the upstream repository via `artifacthub-repo.yml` containing the repository ID (placed beside `index.yaml` for Helm repos or at the packages path root for `artifacthub-pkg.yml` kinds).
  - **`Official`** (manually granted via GitHub issue): Confirms the publisher owns the software the package primarily focuses on (must be under an organization account for org-owned projects).
- **CI Validation with `ah lint`:** Validates repository metadata and package structure early in CI—including `--tekton-versioning git` tag traversal (requires `fetch-depth: 0`) and `--ignore 'name@regex'` rules to tolerate immutable legacy releases.
- **Notifications & Integration APIs:** Email/webhook alerts for new releases and security advisories, programmatic security reports (`/Packages/getPackageSecurityReport`), and bulk Harbor replication dumps (`/Integrations/getHarborReplicationDump`) for syncing without hitting per-endpoint rate limits.

## Security, Governance & Operations

### Organization Authorization Powered by OPA / Rego

Artifact Hub embeds **[Open Policy Agent (OPA)](https://www.openpolicyagent.org/)** to enforce fine-grained organization RBAC via the `data.artifacthub.authz.allowed_actions` query:

- **Predefined `rbac.v1` Policy:** Organizations provide a JSON role-mapping data file defining `users` and `allowed_actions` (plus a special `owner` role granting `all`) across **10 granular actions**: `addOrganizationMember`, `addOrganizationRepository`, `deleteOrganization`, `deleteOrganizationMember`, `deleteOrganizationRepository`, `getAuthorizationPolicy`, `transferOrganizationRepository`, `updateAuthorizationPolicy`, `updateOrganization`, and `updateOrganizationRepository`.
- **Custom Rego Policies & API Sync:** Teams can supply completely custom Rego policies and automate policy-data updates via the Artifact Hub HTTP API. When authorization is disabled (default), all org members can perform all actions.

### Trivy Security Scanning & Known Limits

- **Cadence:** Latest package versions are scanned **daily**; older versions are scanned **weekly**, even when package contents are unchanged.
- **Hard Boundaries:** Versions released **more than one year ago** or referencing **more than 15 container images** are skipped, and **private registry images cannot be scanned**.
- **Image Detection:** Images are inferred by regex over dry-run Helm install output with default values; when automatic detection misses images, publishers can declare them explicitly via the `artifacthub.io/images` annotation in `Chart.yaml` (which also enables allowlisting/excluding specific images from scans).

### Self-Hosted Helm Hardening

The official Helm chart's default values are explicitly intended for evaluation—not hardened production: `dbMigrator.loadSampleData` defaults to `true`, seeding sample repositories and a demo login (`demo@artifacthub.io` / `changeme`). Disable sample data, configure secure cookie/CSRF keys, external PostgreSQL, SMTP, and OAuth credentials before exposing an internal instance.

## Real-World Use Cases

- **Central Public CNCF Package Discovery:** Search vetted Helm charts, Falco rules, OPA/Kyverno policies, Tekton pipelines, and Kagent agents in one UI at [artifacthub.io](https://artifacthub.io).
- **Private Internal Enterprise Catalogs:** Self-host Artifact Hub inside Kubernetes with OPA/Rego org RBAC to publish and govern internal golden-path charts, plugins, and AI agent definitions.
- **Supply Chain Automation:** Gate repository PRs with `ah lint` in GitHub Actions, subscribe webhooks to new releases/CVEs, and pull Trivy JSON reports from the API.

{{< callout title="Getting Started" type="code" >}}
Deploy a self-hosted Artifact Hub instance on Kubernetes using the official Helm chart:

```bash
helm repo add artifact-hub https://artifacthub.github.io/helm-charts
helm install hub artifact-hub/artifact-hub
```

To trigger the `tracker` indexer immediately instead of waiting for the 30-minute CronJob schedule:

```bash
kubectl create job initial-tracker-job --from=cronjob/tracker
```

Publishers can validate packages locally or in CI with the **`ah`** CLI:

```bash
brew install artifacthub/cmd/ah
ah lint --kind tekton-task --path task --tekton-versioning git
```

To list your public repository on [artifacthub.io](https://artifacthub.io), follow the [repositories guide](https://artifacthub.io/docs/topics/repositories/).
{{< /callout >}}

## Latest Release & Momentum

**[Artifact Hub `v1.26.0`](https://github.com/artifacthub/hub/releases/tag/v1.26.0)** (published **December 14, 2026**) continues a rapid release cadence following `v1.25.0` (December 5, 2026) and `v1.24.0` (November 17, 2026).

Release notes redirect directly to the live [Artifact Hub package changelog](https://artifacthub.io/packages/helm/artifact-hub/artifact-hub?modal=changelog), showcasing the platform's own changelog viewer.

## Ecosystem Comparison & Tradeoffs

| Dimension | Artifact Hub | OCI / Container Registries (e.g. Harbor, GHCR) | Project-Specific Hubs |
| --- | --- | --- | --- |
| **Artifact Scope** | 27 vendor-neutral CNCF/cloud-native kinds | Stores & serves OCI blobs/charts/images | Single project format only |
| **Hosts Package Binaries?** | No (metadata indexer only) | Yes (stores & proxies content) | Varies |
| **Discovery & Values UX** | Unified search, values schema, templates, changelogs | Basic tags/metadata | Fragmented UX per project |
| **Built-in AuthZ & Scanning** | OPA/Rego org RBAC + daily/weekly Trivy reports | Registry RBAC & scanner integrations | Often minimal |

### Strengths

- **Unmatched Vendor-Neutral Breadth:** One portal covering 27 formats—from Helm and OLM operators to newer additions like `bootc` bootable containers, KCL modules, and Kagent agents.
- **Built-in Security & Policy Architecture:** Trivy scanning, Verified Publisher vs. Official badges, OPA/Rego org RBAC, and `ah lint` CI checks come built in.
- **Strong Governance & Production Pedigree:** CNCF Incubating status, Apache-2.0 licensing, `~2,128` GitHub stars, CLOMonitor/CII Best Practices/OpenSSF Scorecard badges, and transparent AWS reference architecture.

### Considerations

- **Not a Registry or Mirror:** Artifact Hub never stores or proxies artifact binaries—you must still operate reliable Helm/Git/OCI hosting separately.
- **Trivy Scanner Limits:** Cannot scan private registries, skips versions older than 1 year or containing >15 images, and relies on regex dry-run detection unless `artifacthub.io/images` is annotated.
- **Self-Hosting & Changelog Quirks:** Default Helm chart values enable demo sample data (`demo@artifacthub.io` / `changeme`), and GitHub release entries point externally to `artifacthub.io` rather than embedding full notes.

{{< callout title="Did You Know?" type="info" >}}
Artifact Hub enforces its own organization RBAC using **Open Policy Agent (Rego)**—the very same policy ecosystem whose OPA and Gatekeeper policies it catalogs! It also dogfoods its own UI by hosting its Helm chart, values schema, security reports, and release changelogs on [artifacthub.io](https://artifacthub.io/packages/helm/artifact-hub/artifact-hub).
{{< /callout >}}

## Related Tools

- [Helm](/tools/helm/) — Primary Kubernetes package manager indexed by Artifact Hub
- [Falco](/tools/falco/) — Runtime security rules published as a supported artifact kind
- [Argo](/tools/argo/) — Argo CD charts and Argo Workflows templates indexed on Artifact Hub
- [Tekton](/tools/tekton/) — Tasks, pipelines, and stepactions indexed and linted via `ah lint`
- [Open Policy Agent (OPA)](https://www.openpolicyagent.org/) — Powers Artifact Hub's organization authorization engine and cataloged policy kinds

## Primary Sources

- [Artifact Hub GitHub Repository & README](https://github.com/artifacthub/hub/blob/master/README.md)
- [Artifact Hub v1.26.0 Release](https://github.com/artifacthub/hub/releases/tag/v1.26.0)
- [Artifact Hub Architecture Documentation](https://github.com/artifacthub/hub/blob/master/docs/architecture.md)
- [Artifact Hub Authorization Documentation (OPA / Rego)](https://github.com/artifacthub/hub/blob/master/docs/authorization.md)
- [Artifact Hub CLI (`ah`) Documentation](https://github.com/artifacthub/hub/blob/master/docs/cli.md)
- [Artifact Hub FAQ](https://github.com/artifacthub/hub/blob/master/docs/faq.md)
- [Artifact Hub Infrastructure Documentation](https://github.com/artifacthub/hub/blob/master/docs/infrastructure.md)
- [Artifact Hub Helm Chart README](https://github.com/artifacthub/hub/blob/master/charts/artifact-hub/README.md)
