---
cncf_status: sandbox
custom_content: true
date: '2026-10-04T18:37:38.825414'
description: Apicurio Registry is an open-source registry for API and schema artifacts
  (OpenAPI, AsyncAPI, Avro, Protobuf, JSON Schema, GraphQL and more) and AI agent
  artifacts (A2A Agent Cards, MCP tool definitions, prompt templates, model schemas),
  with immutable versioning, validity and compatibility rules, role-based access control,
  and standards-based discovery through AI Catalog and ARD well-known endpoints.
homepage_url: https://www.apicur.io/registry/
latest_release: '3.3.7'
layout: single
letter: A
lifecycle_stage: tech_writing
project_name: Apicurio Registry
release_url: https://github.com/Apicurio/apicurio-registry/releases/tag/3.3.7
repo_url: https://github.com/Apicurio/apicurio-registry
status: completed
title: Apicurio Registry
---

## Overview

Apicurio Registry is a **CNCF Sandbox** open-source datastore built on **Quarkus** for storing, retrieving, validating, and governing event schemas, API designs, and AI/agent artifacts across event-driven and API architectures. By decoupling data structure definitions from client applications, teams avoid breaking changes in streaming pipelines, shrink message payloads, and share versioned contracts at runtime without redeploying services.

Alongside classic formats ([Avro](/tools/avro/), Protobuf, JSON Schema, OpenAPI, AsyncAPI, OpenRPC), Apicurio Registry 3.x adds native artifact types for LLMOps and AI agents—including `PROMPT_TEMPLATE`, `AGENT_CARD` (A2A), `MCP_TOOL`, `MCP_SERVER`, and `SKILL` (`SKILL.md`).

## Architecture & How It Works

Apicurio Registry separates its **Java 21 Quarkus server & Kubernetes Operator** from **Java 17 client libraries** (SDKs, Kafka SerDes, Maven plugin), exposing a REST API, Confluent-compatible schema endpoints, and a standalone web UI backed by pluggable storage.

```mermaid
flowchart LR
    Producers["Kafka Producers / Consumers (SerDes)"] -->|"Fetch / Register Schema"| API["Apicurio Registry Server (Quarkus / Java 21)"]
    Dev["Developers / CI (UI, CLI, Maven)"] -->|"OIDC-Secured REST API"| API
    Agents["AI Agents / MCP Clients"] -->|"A2A & MCP Discovery"| API
    API --> Rules["Rules Engine (Validity, Compatibility, Integrity)"]
    Rules --> Store["Pluggable Storage (PostgreSQL, Kafka, In-Memory, GitOps RO)"]
    Op["Kubernetes / OpenShift Operator (OLM 3.3.x / 3.x)"] -->|"Reconciles"| API
```

### Pluggable Storage Backends

- **PostgreSQL / SQL Database:** Relational persistence for general-purpose enterprise deployments.
- **Apache Kafka (`KafkaSQL`):** Stores registry events directly in [Kafka](/tools/kafka/) topics for event-driven infrastructures wanting zero extra database dependencies.
- **Git Repository (Read-Only GitOps):** Serves curated read-only schemas and API contracts straight from Git.
- **In-Memory:** Fast ephemeral storage for local development, testing, and CI pipelines.

## Key Capabilities

- **Multi-Format Event & API Registry:** Stores and versions Apache Avro, JSON Schema, Google Protobuf, AsyncAPI, OpenAPI, and OpenRPC artifacts with immutable versioning and cross-artifact references.
- **AI/ML & Agent Artifact Types:** Supports `PROMPT_TEMPLATE` (version-controlled prompts with variable schemas), `AGENT_CARD` (A2A agent cards), `MCP_TOOL` and `MCP_SERVER` (Model Context Protocol definitions), and `SKILL` (`SKILL.md`), plus an experimental AI Agent Registry quickstart stack.
- **Validation, Compatibility & Integrity Rules:** Gates every uploaded version against configurable rules *before* persistence—blocking malformed or backward-incompatible schema updates automatically.
- **Kafka SerDes & Confluent Compatibility:** Ships [Kafka](/tools/kafka/) client serializers/deserializers (SerDes), Kafka Connect integration, and compatibility endpoints for existing Confluent Schema Registry client applications.
- **Multiple Client Surfaces:** Manage artifacts via Web Console (separate UI container), REST API (`/apis`), CLI, Maven plugin, or language SDKs.
- **OIDC-Federated Security:** Protects both the REST API and UI with a single OpenID Connect (OIDC) provider (e.g. Keycloak) via `QUARKUS_OIDC_*` environment variables.

## Security, Governance & Operations

- **Security Fix in `3.3.7` (`CVE-2026-133354`):** Patches a cross-namespace RBAC write vulnerability in the Operator via `KubernetesOps` and ungated `ConsolePlugin` creation, and removes an ineffective Java4Shell workaround while fixing a vulnerable support-chat base image.
- **LTS Support & Upgrade Policy:** Apicurio Registry follows SemVer with quarterly minor releases and **18-month LTS windows** (supported until 6 months after the next LTS). **`3.3` is the current LTS series** (next LTS: `3.7`); **`3.2` and earlier are EOL** and no longer receive security patches.
- **OLM Channels & Pinned Tags:** Kubernetes/OpenShift Operator deployments can track minor-pinned OLM channels (e.g. `3.3.x`) or the rolling `3.x` channel. Container tags distinguish exact pins (`3.3.7`), floating LTS (`3.3`), and unstable `latest-snapshot`.
- **Local AI Demo Warning:** The `ai-agent-registry` Docker Compose quickstart runs **without authentication** and is strictly for local evaluation.

## Real-World Use Cases

- **Event-Driven Kafka Schema Governance:** Enforce Avro/Protobuf/JSON Schema compatibility across [Kafka](/tools/kafka/) and [Apache Flink](/tools/apache_flink/) streaming jobs via runtime SerDes validation.
- **Contract-First API Management:** Publish and share OpenAPI, AsyncAPI, and OpenRPC specs across microservices teams with CI/CD registration via Maven plugin or CLI.
- **AI Agent & MCP Catalogs:** Version-control prompt templates, A2A Agent Cards, MCP tool/server specs, and `SKILL.md` bundles with compatibility rules alongside traditional APIs.
- **GitOps Read-Only Contract Distribution:** Serve approved schemas directly from a Git repository to isolated production environments.

{{< callout title="Getting Started" type="code" >}}
Run Apicurio Registry **`3.3.7`** (current LTS) and its standalone web UI locally with Docker:

```bash
# Start the registry server (REST API docs at http://localhost:8080/apis)
docker run -it -p 8080:8080 apicurio/apicurio-registry:3.3.7

# Optional: start the web UI on port 8888
docker run -it -p 8888:8080 apicurio/apicurio-registry-ui:3.3.7
```

To evaluate the experimental AI Agent Registry (A2A agent cards, MCP servers/tools—**no auth, local eval only**):

```bash
docker compose -f distro/docker-compose/ai-agent-registry/docker-compose.yml up -d
```

For production deployments, enable OIDC (`QUARKUS_OIDC_TENANT_ENABLED=true`, `QUARKUS_OIDC_AUTH_SERVER_URL`, `QUARKUS_OIDC_CLIENT_ID`) and back it with PostgreSQL or Kafka storage.
{{< /callout >}}

## Latest Release & Momentum

**[Apicurio Registry `3.3.7`](https://github.com/Apicurio/apicurio-registry/releases/tag/3.3.7)** (published **December 14, 2026**, GitHub's latest release tag and current **3.3 LTS** branch) delivers targeted security fixes:

- **Operator RBAC Fix (`CVE-2026-133354`):** Resolves cross-namespace RBAC writes via `KubernetesOps` and ungated `ConsolePlugin` creation (`#11739`).
- **Base Image & Workaround Cleanup:** Removes an ineffective Java4Shell workaround and updates the vulnerable support-chat base image (`#11577`).
- **Dual Release Tracks:** Alongside the `3.3.7` LTS patch, the newer `3.4` minor line also published [`3.4.1`](https://github.com/Apicurio/apicurio-registry/releases/tag/3.4.1) on **December 14, 2026** (following `3.4.0` on December 10).

## Ecosystem Comparison & Tradeoffs

| Dimension | Apicurio Registry | Confluent Schema Registry | Git / Static Repo Only |
| --- | --- | --- | --- |
| **License & Governance** | Apache-2.0 (CNCF Sandbox) | Confluent Community License (source-available) | VCS-dependent |
| **Artifact Types** | Avro, Protobuf, JSON Schema, OpenAPI, AsyncAPI, OpenRPC + AI/MCP/A2A | Primarily Kafka schemas (Avro, Protobuf, JSON Schema) | Any file, no runtime API |
| **Storage Options** | PostgreSQL, Kafka, In-Memory, read-only Git | Kafka topics | Git only |
| **Client Compatibility** | Native v3 API + Confluent-compatible endpoints | Native Confluent API | Static download / build-time only |

### Strengths

- **True Open-Source Governance & LTS Clarity:** Apache-2.0 licensed CNCF Sandbox project (`~978` GitHub stars) with predictable 18-month LTS support (`3.3.x`).
- **Beyond Kafka Schemas:** Unifies event schemas, REST/Async APIs, *and* emerging A2A/MCP AI agent artifacts in one Quarkus runtime.
- **Drop-In Storage & Client Flexibility:** Supports PostgreSQL, Kafka, or read-only Git storage plus Confluent Schema Registry client compatibility and OIDC SSO.

### Considerations

- **Patch Operator Promptly:** Deployments on `3.3.x` using the Kubernetes/OpenShift Operator must upgrade to `3.3.7` to mitigate `CVE-2026-133354`.
- **EOL Minor Branches:** Versions `3.2` and earlier no longer receive security fixes; plan migrations to `3.3` LTS (or `3.4.x` for newer features).
- **Java 21 Build/Runtime Baseline:** While client libraries still target Java 17, server/operator builds and runtimes require Java 21+.

{{< callout title="Did You Know?" type="info" >}}
Apicurio Registry runs on **Quarkus** for low memory usage and fast startup—and has quietly become one of the earliest CNCF schema registries to model **AI agent artifacts** natively, including `AGENT_CARD` (A2A), `MCP_TOOL`, `MCP_SERVER`, `PROMPT_TEMPLATE`, and `SKILL` (`SKILL.md`).
{{< /callout >}}

## Related Tools

- [Kafka](/tools/kafka/) — Event streaming platform integrated via SerDes, Kafka Connect, and KafkaSQL storage
- [Avro](/tools/avro/) — Compact binary serialization format natively validated and versioned by Apicurio Registry
- [Apache Flink](/tools/apache_flink/) — Stream processing engine supported via Flink Catalog integration
- [SchemaHero](/tools/schemahero/) — Companion declarative database schema management tool for Kubernetes
- [Kubernetes](/tools/kubernetes/) — Orchestration platform running Apicurio Registry via its OLM-packaged Operator

## Primary Sources

- [Apicurio Registry GitHub Repository & README](https://github.com/Apicurio/apicurio-registry/blob/main/README.md)
- [Apicurio Registry 3.3.7 Release Notes](https://github.com/Apicurio/apicurio-registry/releases/tag/3.3.7)
- [Apicurio Registry 3.4.1 Release Notes](https://github.com/Apicurio/apicurio-registry/releases/tag/3.4.1)
- [Introduction to Apicurio Registry Documentation](https://github.com/Apicurio/apicurio-registry/blob/main/docs/modules/ROOT/pages/getting-started/assembly-intro-to-the-registry.adoc)
