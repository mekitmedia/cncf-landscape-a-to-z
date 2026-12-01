---
cncf_status: non-cncf
date: '2026-10-04T18:37:43.448342'
homepage_url: https://cosmwasm.com/
layout: single
letter: C
lifecycle_stage: first_pass
project_name: CosmWasm
repo_url: https://github.com/CosmWasm/cosmwasm
status: completed
title: CosmWasm
---



## Overview

CosmWasm is a secure WebAssembly smart contract engine enabling multi-chain decentralized applications across the Cosmos ecosystem and beyond.



## Key Features


- WebAssembly-native smart contract execution written in Rust and executed inside a secure Wasmer VM.

- Actor model architecture preventing common smart contract vulnerabilities such as reentrancy attacks.

- Inter-Blockchain Communication (IBC) native support for trustless cross-chain contract calls.

- Modular integration as a Cosmos SDK module enabling any chain to plug in Wasm execution.




## Use Cases

Cross-chain decentralized finance (DeFi), multi-chain governance, digital asset settlement, and secure smart contract logic.



{{< callout title="Getting Started" type="code" >}}
Install cargo-generate, initialize a contract template with cargo generate --git https://github.com/CosmWasm/cw-template.git, and compile to Wasm.
{{< /callout >}}



## Recent Updates

Recent versions bring CosmWasm 2.0 release enhancements, updated Wasmer runtime integrations, and improved gas metering.



{{< callout title="Did You Know?" type="info" >}}
CosmWasm was specifically designed around the Actor model so that contracts cannot directly call each other synchronously, making reentrancy impossible.
{{< /callout >}}



## Related Tools


- [Casper](/tools/casper/)

- [Wasmtime](/tools/wasmtime/)

- [Near](/tools/near/)


