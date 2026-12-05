---
cncf_status: graduated
date: '2026-10-04T18:37:42.713745'
description: Standardizing common eventing metadata and their location to help with
  event identification and routing.
homepage_url: https://cloudevents.io/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CloudEvents
repo_url: https://github.com/cloudevents/spec
status: completed
title: CloudEvents
---



## Overview

CloudEvents is an open-source CNCF Graduated specification that standardizes event data metadata across cloud providers and event-driven architectures.



## Key Features


- Universal specification describing event metadata (id, source, type, specversion, datacontenttype, time).

- Protocol bindings for HTTP, AMQP, MQTT, Kafka, NATS, and WebSockets.

- Binary and structured serialization modes supporting JSON, Protocol Buffers, and Avro payloads.

- Official multi-language SDKs in Go, Python, Java, C#, Rust, JavaScript, and Ruby.




## Use Cases

Decoupling serverless functions, multi-cloud event-driven architectures, asynchronous microservice messaging, and webhooks.



{{< callout title="Getting Started" type="code" >}}
Explore the spec at cloudevents.io, or install the Python SDK via pip install cloudevents to create and serialize CloudEvent objects.
{{< /callout >}}



## Recent Updates

Specification v1.0.2 stabilization, updated transport binding recommendations, and expanded SDK performance improvements.



{{< callout title="Did You Know?" type="info" >}}
CloudEvents achieved CNCF Graduated status alongside Kubernetes, Prometheus, and Envoy, confirming its status as a core Internet protocol standard.
{{< /callout >}}



## Related Tools


- [Knative Eventing](/tools/knative_eventing/)

- [CDEvents](/tools/cdevents/)

- [Apache Kafka](/tools/apache_kafka/)


