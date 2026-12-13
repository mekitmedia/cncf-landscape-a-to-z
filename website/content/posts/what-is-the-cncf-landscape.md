---
title: "What Is the CNCF Landscape? How It Differs from the CNCF, Non-CNCF Tools, and Project Maturity Stages"
date: 2026-12-07T22:45:00Z
draft: false
letter: "Meta"
author: "CNCF Landscape A-to-Z"
description: "A comprehensive guide to the CNCF Landscape: how it differs from the CNCF itself, why non-CNCF open-source and commercial tools appear on it, how projects get listed, how to donate a project to the CNCF, and what Sandbox, Incubating, Graduated, and Archived stages mean."
image: "/images/cncf-landscape-overview.jpg"
image_alt: "Screenshot of the Cloud Native Interactive Landscape showing CNCF Graduated, Incubating, and non-CNCF projects"
---

The [CNCF Landscape](https://landscape.cncf.io/) has been for me the guiding map to shop and research solutions to a given problem. Knowing the leading projects in different areas is incredibly valuable. You want to know the best and most popular projects before investing in a tool. That is not always a gauge of quality, unlike true CNCF projects that have a governance lifecycle, but still, submitting a project to the CNCF Landscape is, I think, a sign of commitment and the will to step forward in the open-source world.

So there is an important nuance between a CNCF project and the CNCF Landscape. Do not get misled by the landscape—read it properly. Knowing what a CNCF project and a non-CNCF project are is essential to better assess a project.

---

## What Is the CNCF Landscape?

The [CNCF Interactive Landscape](https://landscape.cncf.io/) is a searchable, filterable directory of the broader cloud-native ecosystem. Rather than listing only projects hosted by the CNCF, it maps open-source projects, commercial platforms, and supporting organizations side by side.

Under the hood, the landscape is driven by structured YAML data (`landscape.yml`) maintained openly in the [`cncf/landscape`](https://github.com/cncf/landscape) GitHub repository and rendered with the open-source [`cncf/landscape2`](https://github.com/cncf/landscape2) generator. For practitioners looking for a recommended adoption sequence rather than a full catalog, the CNCF also publishes the [Cloud Native Trail Map](https://github.com/cncf/trailmap) alongside the TOC's [Cloud Native Definition](https://github.com/cncf/toc/blob/main/DEFINITION.md).

### Reading Visual Cues on the Map

Because the landscape mixes different kinds of software and organizations, the interface uses visual distinctions and filters to help readers tell them apart:

- **CNCF-Hosted Projects**: Tagged explicitly with their CNCF maturity tier (**Sandbox**, **Incubating**, or **Graduated**).
- **Non-CNCF Open-Source Projects**: Displayed with a white background and open-source licensing metadata, without a CNCF maturity badge.
- **Closed-Source / Commercial Products**: Displayed with a **grey** background to signal that the product is proprietary rather than open source.
- **Member Landscape View**: Highlights [CNCF Member organizations](https://www.cncf.io/about/members/)—the cloud providers, vendors, and end-user enterprises that financially support the foundation.

---

## CNCF vs. the CNCF Landscape: What's the Difference?

The [Cloud Native Computing Foundation (CNCF)](https://www.cncf.io/) is a vendor-neutral open-source foundation under [The Linux Foundation](https://www.linuxfoundation.org/). Founded in 2015 starting with Kubernetes, the CNCF serves as the neutral home for critical cloud-native infrastructure—providing legal stewardship, trademark governance, infrastructure, security audits, and event support under the [CNCF Charter](https://github.com/cncf/foundation/blob/main/charter.md) and its [Technical Oversight Committee (TOC)](https://github.com/cncf/toc). You can read more about its mission on the [CNCF Who We Are](https://www.cncf.io/about/who-we-are/) page.

The **CNCF Landscape**, by contrast, is an informational index maintained by the CNCF to catalog the surrounding ecosystem—including technologies the CNCF does not own, govern, or endorse as hosted projects.

![CNCF vs. the CNCF Landscape](/images/cncf-vs-landscape.png)

| Dimension | The CNCF (Foundation) | The CNCF Landscape (Ecosystem Map) |
| :--- | :--- | :--- |
| **Role** | Vendor-neutral open-source foundation under [The Linux Foundation](https://www.linuxfoundation.org/) | Searchable, filterable ecosystem directory at [landscape.cncf.io](https://landscape.cncf.io/) |
| **Scope** | Officially accepted cloud-native projects ([Graduated & Incubating](https://www.cncf.io/projects/), [Sandbox](https://www.cncf.io/sandbox-projects/), [Archived](https://www.cncf.io/archived-projects/)) and [Members](https://www.cncf.io/about/members/) | CNCF projects plus non-CNCF open-source projects, commercial platforms, and member companies |
| **Governance & IP Ownership** | Governed by the [TOC](https://github.com/cncf/toc); requires Apache 2.0 licensing, [CNCF IP Policy](https://github.com/cncf/foundation/blob/main/intellectual-property-policy.md) compliance, and trademark transfer to The Linux Foundation | No IP transfer, no CNCF governance oversight, and no foundation endorsement implied by listing |
| **Entry Mechanism** | Formal application via [`cncf/sandbox`](https://github.com/cncf/sandbox) or [`cncf/toc`](https://github.com/cncf/toc), due diligence, and TOC approval | Pull Request adding metadata to `landscape.yml` in [`cncf/landscape`](https://github.com/cncf/landscape) |
| **Official URLs** | [cncf.io](https://www.cncf.io/) / [cncf.io/projects](https://www.cncf.io/projects/) | [landscape.cncf.io](https://landscape.cncf.io/) / [github.com/cncf/landscape](https://github.com/cncf/landscape) |

> Being listed on the CNCF Landscape means a tool is recognized as a relevant part of the cloud-native ecosystem. Becoming a CNCF project means passing formal TOC review and placing the project's governance and trademarks in a neutral foundation.

---

## Why Are Non-CNCF Projects and Commercial Products on the Landscape?

Real-world production stacks rarely consist solely of CNCF-hosted projects. Teams routinely pair Kubernetes, Prometheus, or Envoy with tools maintained by the Apache Software Foundation (such as Apache Kafka, Apache Spark, or Apache Flink), standalone Linux Foundation projects, independent open-source tools, and commercial SaaS or enterprise offerings.

Including non-CNCF tools and commercial products makes the [CNCF Landscape](https://landscape.cncf.io/) useful as an architectural map rather than a closed foundation catalog:

1. **Ecosystem Completeness**: Architects evaluating a category—such as databases, messaging, or CI/CD—can compare CNCF projects alongside established alternatives in one view.
2. **Recognizing Adjacent Foundations & Independent OSS**: High-impact open-source projects outside the CNCF still shape cloud-native architectures and integrate tightly with CNCF standards.
3. **Highlighting Members & Conformance**: Organizations that fund the CNCF via [membership](https://www.cncf.io/about/members/) or deliver [Certified Kubernetes](https://www.cncf.io/certification/software-conformance/) conformance are visible in context alongside the open-source ecosystem they support.

---

## How Can a Tool Be on the Landscape Without Being a CNCF Project?

Because the landscape is an open community map rather than a gated membership club, external projects and products can be added by meeting the inclusion criteria documented in [`cncf/landscape`](https://github.com/cncf/landscape):

- **Open-Source GitHub Star Threshold**: Non-CNCF cloud-native open-source projects generally require **at least 300 GitHub stars** and must fit cleanly into an existing category on the landscape (the CNCF avoids creating new categories just to accommodate an individual product).
- **Closed-Source & Commercial Products**: Proprietary offerings must link to a clear, public product description—stealth-mode companies and unlaunched products are not accepted. Standalone commercial versions of existing open-source software are generally excluded, though explicit exceptions exist such as [Certified Kubernetes](https://www.cncf.io/certification/software-conformance/) implementations (distributions, hosted platforms, and installers).
- **Single-Box Placement**: Companies are typically limited to **one product or offering in a single box** representing their primary or best-known tool, with rare exceptions for very large organizations.
- **Organization & Trademark Transparency**: The Crunchbase organization referenced in the entry must match the company or entity that controls the software and trademark.

### How Entries Are Submitted

Additions and updates are proposed via a standard GitHub workflow against [`github.com/cncf/landscape`](https://github.com/cncf/landscape):

1. **Edit `landscape.yml`**: Add the project or product entry in strict alphabetical order under the single category and subcategory where it fits best.
2. **Add an SVG Logo**: Place the project or company logo in the `hosted_logos/` directory as an SVG and reference it from `landscape.yml`.
3. **Open a Pull Request**: Submit the PR against the repository's default branch for maintainer review.

Merging that PR places the logo on [landscape.cncf.io](https://landscape.cncf.io/). It does **not** transfer intellectual property, apply the CNCF Code of Conduct to the project's repository, or grant Sandbox, Incubating, or Graduated status.

---

## How Does a Project Become an Official CNCF Project?

Joining the CNCF as an official hosted project is a formal governance and legal milestone overseen by the [Technical Oversight Committee (TOC)](https://github.com/cncf/toc) and outlined in the [TOC Project Lifecycle Process](https://github.com/cncf/toc/blob/main/process/README.md).

Most projects enter at the **Sandbox** level, while established projects with substantial production adoption may apply directly to **Incubating**. Across entry tiers, applicant projects must meet several core prerequisites:

1. **Formal Application**: Early-stage projects apply by opening an application issue in [`cncf/sandbox`](https://github.com/cncf/sandbox). Projects applying directly for Incubation or Graduation follow the TOC's due diligence workflow in [`cncf/toc`](https://github.com/cncf/toc).
2. **License Compliance (Apache 2.0)**: Inbound projects must be licensed under **Apache 2.0** *prior* to acceptance—promises to relicense after acceptance are not accepted. Source-available or copyleft licenses such as BSL or GPL-family licenses are generally ineligible unless a rare exception is granted by the CNCF Governing Board. Project dependencies must also comply with the [CNCF IP Policy](https://github.com/cncf/foundation/blob/main/intellectual-property-policy.md).
3. **IP & Trademark Transfer**: After TOC approval, maintainers execute a Project Contribution Agreement and transfer existing project trademarks, domains, and logo assets to [The Linux Foundation](https://www.linuxfoundation.org/) during onboarding.
4. **Open Governance & Community Standards**: Projects must establish a documented `MAINTAINERS` list, adopt the [CNCF Code of Conduct](https://github.com/cncf/foundation/blob/main/code-of-conduct.md), demonstrate alignment with the [Cloud Native Definition](https://github.com/cncf/toc/blob/main/DEFINITION.md), and commit to vendor-neutral decision making.

---

## The CNCF Project Maturity Stages

Once accepted into the CNCF, a project's maturity tier signals its adoption, stability, security posture, and governance health to adopters. As documented in the [TOC Project Lifecycle Process](https://github.com/cncf/toc/blob/main/process/README.md), the CNCF defines three active maturity stages plus an Archived state:

![How a Project Joins and Matures in the CNCF](/images/cncf-project-lifecycle.png)

| Stage | Purpose | Production Readiness | Key TOC Requirements | Official Directory |
| :--- | :--- | :--- | :--- | :--- |
| **Sandbox** | Entry point for early-stage, experimental, and leading-edge projects | Experimental; APIs and scope may change rapidly | Apache 2.0 license, `MAINTAINERS` file, cloud-native ecosystem fit; no formal adopter interviews or security audit | [cncf.io/sandbox-projects](https://www.cncf.io/sandbox-projects/) |
| **Incubating** | Growing projects with proven, active production usage | Used in production by independent adopters; stabilizing APIs | TOC sponsor & due diligence, independent production adopter interviews, documented governance, security self-assessment, passing [OpenSSF Best Practices](https://www.bestpractices.dev/) badge, **2/3 TOC supermajority vote** | [cncf.io/projects](https://www.cncf.io/projects/) |
| **Graduated** | Mature, widely adopted cloud-native industry standards | Production-ready at enterprise scale with high stability | Broad independent production adoption, multi-organization maintainer diversity, **independent third-party security audit**, **2/3 TOC supermajority vote** | [cncf.io/projects](https://www.cncf.io/projects/) |
| **Archived** | Historical home for inactive or superseded projects | Not recommended for new production deployments | TOC review moving inactive/superseded projects out of active promotion; trademarks and code remain preserved | [cncf.io/archived-projects](https://www.cncf.io/archived-projects/) |

> Rather than keeping static checklists in a single document, the TOC maintains the exact, current evaluation criteria directly inside the Incubation and Graduation application templates in [`cncf/toc`](https://github.com/cncf/toc).

### 1. Sandbox

[CNCF Sandbox projects](https://www.cncf.io/sandbox-projects/) are early-stage or experimental technologies exploring emerging cloud-native patterns. Sandbox status lowers the barrier to neutral hosting so maintainers can build community visibility, collaborate across ecosystems, and test integrations before locking down long-term APIs. Because breaking changes are common and formal adopter verification has not yet occurred, teams adopting Sandbox tools typically treat them as evolving technologies.

### 2. Incubating

Moving to **Incubating** signals that a project has moved beyond experimentation into verified production use. A TOC member sponsors the application and conducts due diligence—which includes interviewing independent end-user adopters, reviewing documented governance, verifying a security self-assessment, and confirming a passing [OpenSSF Best Practices](https://www.bestpractices.dev/) badge. Approval requires a **2/3 supermajority vote** of the TOC.

### 3. Graduated

**Graduated** projects represent the CNCF's highest tier of maturity—foundational tools such as Kubernetes, Prometheus, Helm, Argo, Envoy, and OpenTelemetry listed on the [CNCF Projects page](https://www.cncf.io/projects/). Graduation requires:

- **Widespread Production Adoption**: Proven operation across multiple independent organizations.
- **Multi-Organization Maintainer Diversity**: Governance and committers distributed across organizations so no single vendor controls the project's direction.
- **Independent Third-Party Security Audit**: Completion of an external security audit overseen in coordination with the CNCF.
- **2/3 Supermajority TOC Vote**: Following formal due diligence (`template-dd-pr-graduation.md` in [`cncf/toc`](https://github.com/cncf/toc)), the TOC votes on graduation (observing scheduled calendar freezes around major events like KubeCon + CloudNativeCon).

### 4. Archived

When a project becomes inactive, lacks active maintainers, or is superseded by newer ecosystem standards—such as OpenTracing merging with OpenCensus into OpenTelemetry—the TOC can move it to [Archived status](https://www.cncf.io/archived-projects/). Archived projects no longer receive active CNCF marketing or service desk support, but their source repositories and trademarks remain preserved under [The Linux Foundation](https://www.linuxfoundation.org/), and a project can apply to return to active status if community momentum returns.

---

## Official CNCF Resources & Further Reading

- **Ecosystem Maps & Guides**
  - [CNCF Interactive Landscape](https://landscape.cncf.io/) — Live filterable map of CNCF projects, open-source tools, commercial products, and members.
  - [CNCF Landscape Repository (`cncf/landscape`)](https://github.com/cncf/landscape) — Source `landscape.yml`, inclusion criteria, and PR submission instructions.
  - [Landscape2 Generator (`cncf/landscape2`)](https://github.com/cncf/landscape2) — Open-source tooling that builds the interactive landscape site.
  - [Cloud Native Trail Map (`cncf/trailmap`)](https://github.com/cncf/trailmap) — Recommended adoption path through cloud-native capabilities.
  - [Cloud Native Definition (`DEFINITION.md`)](https://github.com/cncf/toc/blob/main/DEFINITION.md) — The TOC's official definition of cloud-native computing.

- **Foundation Governance & Project Lifecycle**
  - [Cloud Native Computing Foundation (`cncf.io`)](https://www.cncf.io/) — Official homepage.
  - [Who We Are](https://www.cncf.io/about/who-we-are/) & [CNCF Charter](https://github.com/cncf/foundation/blob/main/charter.md) — Foundation mission, governance, and TOC mandate.
  - [CNCF Technical Oversight Committee (`cncf/toc`)](https://github.com/cncf/toc) — Application templates, due diligence reports, and [Project Lifecycle Process](https://github.com/cncf/toc/blob/main/process/README.md).
  - [CNCF Sandbox Applications (`cncf/sandbox`)](https://github.com/cncf/sandbox) — Entry point for projects applying to join the CNCF Sandbox.
  - [CNCF IP Policy](https://github.com/cncf/foundation/blob/main/intellectual-property-policy.md) & [Code of Conduct](https://github.com/cncf/foundation/blob/main/code-of-conduct.md) — Licensing, trademark, and community standards.

- **Project Directories, Membership & Conformance**
  - [Graduated & Incubating Projects](https://www.cncf.io/projects/)
  - [Sandbox Projects](https://www.cncf.io/sandbox-projects/)
  - [Archived Projects](https://www.cncf.io/archived-projects/)
  - [Certified Kubernetes Conformance](https://www.cncf.io/certification/software-conformance/)
  - [CNCF Members](https://www.cncf.io/about/members/) & [Join the CNCF](https://www.cncf.io/about/join/)
  - [OpenSSF Best Practices Badge Program](https://www.bestpractices.dev/)
