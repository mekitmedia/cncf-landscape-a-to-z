---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.430881'
description: BunkerWeb is a next-generation, open-source Web Application Firewall
  (WAF/WAAP), reverse proxy, ingress controller, and API gateway controller.
homepage_url: https://www.bunkerweb.io/
layout: single
letter: B
lifecycle_stage: first_pass
project_name: BunkerWeb
repo_url: https://github.com/bunkerity/bunkerweb
status: completed
title: BunkerWeb
---



## Overview

BunkerWeb is an open-source next-generation Web Application Firewall (WAF/WAAP), reverse proxy, ingress controller, and API gateway designed to make web security accessible and robust by default.



## Key Features


- Next-Generation Web Application Firewall (WAF) protecting against OWASP Top 10, bots, and zero-day vulnerabilities.

- Versatile deployment models as a standalone Linux service, Docker container, Swarm service, or Kubernetes Ingress Controller.

- Automated SSL/TLS certificate management via Let's Encrypt integration.

- Extensive security integrations including ModSecurity, Coraza, CrowdSec, bad bot detection, and anti-DDoS mitigations.




## Use Cases

Securing public web applications and APIs, replacing legacy WAF appliances with cloud-native containers, automated bot mitigation, and SSL termination.



{{< callout title="Getting Started" type="code" >}}
Deploy BunkerWeb using Docker via docker run -d --name bunkerweb -p 80:80 -p 443:443 bunkerity/bunkerweb:latest or deploy via Helm on Kubernetes.
{{< /callout >}}



## Recent Updates

Release v1.6.18 brings updated security rule sets, performance tuning in the Coraza WAF engine, and enhanced Kubernetes ingress controller compatibility.



{{< callout title="Did You Know?" type="info" >}}
The project champions the motto 'Make security by default great again!' and integrates seamlessly with both ModSecurity and the Coraza Go WAF engine.
{{< /callout >}}



## Related Tools


- [Coraza](/tools/coraza/)

- [ModSecurity](/tools/modsecurity/)

- [Traefik](/tools/traefik/)


