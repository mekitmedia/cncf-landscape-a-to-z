---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.690452'
description: Caddy is a powerful, enterprise-ready, open source web server with automatic
  HTTPS written in Go
homepage_url: https://caddyserver.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Caddy
repo_url: https://github.com/caddyserver/caddy
status: completed
title: Caddy
---



## Overview

Caddy is a powerful, enterprise-ready open-source web server written in Go with automatic HTTPS and dynamic configuration.



## Key Features


- Automatic zero-touch TLS certificate provisioning and renewal via Let's Encrypt and ZeroSSL.

- Flexible declarative configuration via Caddyfile alongside a dynamic runtime JSON REST API.

- Production HTTP/1.1, HTTP/2, and HTTP/3 (QUIC) support out of the box.

- Extensible modular plugin architecture for rate limiting, auth, reverse proxying, and caching.




## Use Cases

Edge reverse proxying, automatic HTTPS termination, ingress routing, static asset serving, and microservice gateway routing.



{{< callout title="Getting Started" type="code" >}}
Run caddy file-server --browse to serve static files locally, or create a simple Caddyfile and execute caddy run.
{{< /callout >}}



## Recent Updates

Continuous releases adding HTTP/3 performance boosts, fine-grained reverse proxy retry policies, and expanded ACME automation features.



{{< callout title="Did You Know?" type="info" >}}
Caddy was the first web server in the world to automatically obtain and renew TLS certificates by default.
{{< /callout >}}



## Related Tools


- [Nginx](/tools/nginx/)

- [Traefik](/tools/traefik/)

- [Envoy](/tools/envoy/)


