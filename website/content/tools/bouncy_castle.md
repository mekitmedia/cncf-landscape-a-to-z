---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.465272'
description: Bouncy Castle is one of the most widely used FIPS-certified open-source
  cryptographic APIs for Java and C#, allowing developers to easily integrate  PKI
  security into their applications.
homepage_url: https://www.bouncycastle.org/
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Bouncy Castle
repo_url: https://github.com/bcgit/bc-java
status: completed
title: Bouncy Castle
---



## Overview

Bouncy Castle is one of the most widely used open-source cryptographic APIs and providers for Java and C#, providing extensive PKI, TLS, CMS, and post-quantum cryptographic implementations.



## Key Features


- Complete Java Cryptography Extension (JCE) and Java Cryptography Architecture (JCA) provider.

- Light-weight low-level API suitable for embedded and restricted environments without full JCE availability.

- Comprehensive support for X.509 certificates, PKCS standards, CMS, S/MIME, OpenPGP, and TLS protocols.

- Post-Quantum Cryptography (PQC) algorithm implementations including ML-KEM and ML-DSA.




## Use Cases

Digital signature verification, TLS certificate issuance, cloud encryption providers, secure identity tokens, and enterprise PKI infrastructure.



{{< callout title="Getting Started" type="code" >}}
Add org.bouncycastle:bcprov-jdk18on to your Maven or Gradle build file and register the provider via Security.addProvider(new BouncyCastleProvider()).
{{< /callout >}}



## Recent Updates

Recent updates include NIST-standardized Post-Quantum Cryptography algorithms, FIPS 140-3 validation updates, and Java 21 LTS compatibility.



{{< callout title="Did You Know?" type="info" >}}
Named humorously after an inflatable bouncy castle, the project has protected mission-critical Internet banking and telecommunications infrastructure for over two decades.
{{< /callout >}}



## Related Tools


- [OpenSSL](/tools/openssl/)

- [Conscrypt](/tools/conscrypt/)

- [Spiffe](/tools/spiffe/)


