---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.178188'
homepage_url: https://aws.amazon.com/blogs/developer/chalice-1-0-0-ga-release/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chalice
repo_url: https://github.com/aws/chalice
status: completed
title: Chalice
---



## Overview

AWS Chalice is an open-source Python serverless microframework that allows developers to quickly create and deploy applications using AWS Lambda and API Gateway.



## Key Features


- Familiar Flask-like Python decorator API for routing HTTP endpoints to AWS Lambda functions.

- Automated IAM policy generation scanning application source code to deduce required permissions.

- Native support for event sources: S3 bucket notifications, SQS queues, SNS topics, and scheduled cron events.

- Seamless local testing environment with built-in development server and packaging automation.




## Use Cases

Rapid serverless Python APIs, event-driven data pipelines on AWS, automated cloud webhook processors, and scheduled background tasks.



{{< callout title="Getting Started" type="code" >}}
Install with pip install chalice, initialize an app with chalice new-project demo, test locally with chalice local, and deploy with chalice deploy.
{{< /callout >}}



## Recent Updates

Releases adding support for modern Python runtimes, updated CloudFormation packaging, and improved CDK integration.



{{< callout title="Did You Know?" type="info" >}}
Chalice automatically inspects your Python code at packaging time and generates the exact IAM execution role required, so you don't write IAM JSON by hand.
{{< /callout >}}



## Related Tools


- [Serverless Framework](/tools/serverless_framework/)

- [SAM](/tools/sam/)

- [FastAPI](/tools/fastapi/)


