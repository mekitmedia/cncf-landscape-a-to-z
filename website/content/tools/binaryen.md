---
cncf_status: non-cncf
date: '2026-10-04T18:37:44.489550'
homepage_url: https://github.com/WebAssembly/binaryen
layout: single
letter: B
lifecycle_stage: first_pass
project_name: Binaryen
repo_url: https://github.com/WebAssembly/binaryen
status: completed
title: Binaryen
---



## Overview

Binaryen is a compiler and toolchain infrastructure library for WebAssembly, written in C++ to make compiling to WebAssembly easy, fast, and optimal.



## Key Features


- Core wasm-opt tool optimizing WebAssembly binaries for code size and execution speed.

- C API and comprehensive internal intermediate representation (IR) designed for WebAssembly.

- Interpreter for running and debugging WebAssembly code directly.

- Translators between WebAssembly binary, WAT text format, and Emscripten tooling.




## Use Cases

Post-processing and shrinking WebAssembly modules, serving as compiler backends for languages targeting Wasm, and validating Wasm bytecode.



{{< callout title="Getting Started" type="code" >}}
Build from source with cmake or install via package managers (brew install binaryen), then run wasm-opt -O3 input.wasm -o output.wasm.
{{< /callout >}}



## Recent Updates

Release version_133 brings optimizations for WebAssembly Garbage Collection (WasmGC), enhanced SIMD vectorization, and updated command-line utilities.



{{< callout title="Did You Know?" type="info" >}}
Maintained directly under the WebAssembly GitHub organization by pioneers from Google, Mozilla, and the Bytecode Alliance.
{{< /callout >}}



## Related Tools


- [Wasmtime](/tools/wasmtime/)

- [Emscripten](/tools/emscripten/)

- [WABT](/tools/wabt/)


