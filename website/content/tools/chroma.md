---
cncf_status: non-cncf
date: '2026-10-04T18:37:42.982504'
description: The AI-native open-source embedding database.
homepage_url: https://github.com/chroma-core/chroma
layout: single
letter: C
lifecycle_stage: first_pass
project_name: Chroma
repo_url: https://github.com/chroma-core/chroma
status: completed
title: Chroma
---



## Overview

Chroma is the AI-native, open-source embedding database designed to make it simple to build LLM applications with pluggable memory and retrieval.



## Key Features


- Python and JavaScript first-class client SDKs designed specifically for rapid AI application prototyping.

- Built-in embedding generation supporting OpenAI, Hugging Face, Cohere, and local sentence transformers.

- Full semantic search with metadata filtering, document storage, and approximate nearest neighbor (ANN) indexes.

- Dual deployment flexibility: runs fully embedded in-memory/on-disk or as a scalable distributed client-server cluster.




## Use Cases

Retrieval-Augmented Generation (RAG), LLM conversational memory, semantic document search, and multimodal embedding indexing.



{{< callout title="Getting Started" type="code" >}}
Install with pip install chromadb, import chromadb, create a collection with client.create_collection('docs'), and add text documents directly.
{{< /callout >}}



## Recent Updates

Recent versions bring distributed Chroma clustering on Kubernetes, updated Rust-based execution internals, and enhanced indexing throughput.



{{< callout title="Did You Know?" type="info" >}}
Chroma was engineered with the philosophy of 'batteries included'—it automatically computes embeddings for your raw text if you don't provide an embedding model.
{{< /callout >}}



## Related Tools


- [Qdrant](/tools/qdrant/)

- [Milvus](/tools/milvus/)

- [Weaviate](/tools/weaviate/)


