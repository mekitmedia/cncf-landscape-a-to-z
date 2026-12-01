---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.761113'
description: Casdoor is an open-source UI-first identity access management (IAM) /
  Single-Sign-On (SSO) platform with web UI supporting OAuth 2.0, OIDC, SAML and CAS.
homepage_url: https://casdoor.org/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Casdoor
repo_url: https://github.com/casdoor/casdoor
status: completed
title: Casdoor
---



## Overview

Casdoor is a modern, UI-first identity and access management (IAM) platform supporting OAuth 2.0, OIDC, SAML, and WebAuthn Single Sign-On.



## Key Features


- Comprehensive Single Sign-On (SSO) support for OAuth 2.0, OIDC, SAML 2.0, CAS, and WebAuthn.

- Built-in responsive web UI for user self-registration, profile management, and multi-tenant administration.

- Pluggable integrations with major third-party identity providers (Google, GitHub, Microsoft, Apple, Okta).

- Multi-tenant RBAC and ABAC authorization powered by the Casbin access control engine.




## Use Cases

Centralized corporate SSO, developer application authentication, multi-tenant customer identity management, and API token issuance.



{{< callout title="Getting Started" type="code" >}}
Run Casdoor with Docker using docker run -p 8000:8000 casbin/casdoor:latest, and access the web UI at http://localhost:8000.
{{< /callout >}}



## Recent Updates

Recent versions introduced passkey/WebAuthn passwordless authentication improvements, localized notifications, and expanded DB backends.



{{< callout title="Did You Know?" type="info" >}}
Casdoor was created by the Casbin community to provide a full UI and authentication frontend for the Casbin authorization engine.
{{< /callout >}}



## Related Tools


- [Keycloak](/tools/keycloak/)

- [Authelia](/tools/authelia/)

- [Ory Kratos](/tools/ory_kratos/)


