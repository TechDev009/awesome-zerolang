<div align="center">

<img src="site/favicon.svg" alt="Awesome Zerolang" width="88" height="88">

# Awesome Zerolang [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**A curated index and interactive website for [zerolang](https://github.com/vercel-labs/zerolang) by Vercel Labs**<br><sub>The toolchain for agent-written machine code — x86-64, AArch64, and WebAssembly bytes verified directly without compiling or assembling.</sub>

[![Live Website](https://img.shields.io/badge/Live%20Website-Explore%20Directory-059669?style=for-the-badge&logo=githubpages&logoColor=white)](https://techdev009.github.io/awesome-zerolang/) [![Submit a Repo](https://img.shields.io/badge/Submit%20a%20Repo-Get%20Listed-09090b?style=for-the-badge&logo=github&logoColor=white)](https://github.com/TechDev009/awesome-zerolang/issues/new?template=submit-project.yml)

![Core Stars](https://img.shields.io/badge/core%20stars-6,137-059669?style=flat-square) ![Community Repos](https://img.shields.io/badge/community%20repos-20-10b981?style=flat-square) ![Catalog Routines](https://img.shields.io/badge/catalog-503-18181b?style=flat-square) ![Hex Files](https://img.shields.io/badge/.hex%20files-2288-27272a?style=flat-square) ![Release](https://img.shields.io/badge/release-v0.20.0-3f3f46?style=flat-square) ![License](https://img.shields.io/badge/license-MIT-52525b?style=flat-square)

[**Browse Website**](https://techdev009.github.io/awesome-zerolang/) · [Featured](#featured-spotlight) · [Categories](#contents) · [Install](#installation) · [Official Docs](https://zerolang.ai/docs) · [Core Repo](https://github.com/vercel-labs/zerolang)

</div>

---

## Ecosystem Snapshot

> **zerolang** is a toolchain and set of conventions for **agent-written machine code**, not a programming language. Describe behavior in `intent.md`, author x86-64, AArch64, or WebAssembly bytes directly in `.hex`, and let `zero` verify them with dual in-process decoders, CFG/bounds/syscall checks, sandboxed execution (`guest-exec`), fuzzing, and 7 read-only MCP tools.

| Core Stars | Verified Repos | Catalog Routines | `.hex` Files | Examples | Release |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **6,137** | **21** | **503** | **2288** | **27** | **`v0.20.0`** |

## Installation

```sh
curl -fsSL https://zerolang.ai/install.sh | sh
zero pack --file examples/dirname/src/x86_64/dirname.hex --out ./dirname --executable
./dirname a/b/c   # -> a/b
```

## Featured Spotlight

| Project / Module | Category | Kind | Metric | Description |
|---|---|---|---:|---|
| **[zerolang](https://github.com/vercel-labs/zerolang)** `official` | Official & Core | `repo` | ★ 6,137 | The toolchain for agent-written machine code — write x86-64, AArch64, or WebAssembly bytes directly and verify them without compiling or assembling. |
| **[zero-guard](https://github.com/bedda-tech/zero-guard)** | Community Projects | `repo` | ★ 2 | Input validators that cannot hang your server: verified WebAssembly written by an agent with zerolang |
| **[zero-csv](https://github.com/TechDev009/zero-csv)** | Community Projects | `repo` | ★ 1 | 64B v128 SIMD RFC 4180 CSV parser in verified zerolang WebAssembly (2.3 KB, zero imports, 456 MB/s, formula-injection guard) |
| **[zero-regex](https://github.com/TechDev009/zero-regex)** | Community Projects | `repo` | ★ 1 | Guaranteed-linear, ReDoS-proof 2.8 KB WebAssembly regex engine with 64B v128 SIMD + interior anchors, verified by zerolang (4.7x-136x faster than JS on 156 KB full scans) |
| **[zero-skills](https://github.com/HKTITAN/zero-skills)** | Skills & Tooling | `repo` | ★ 1 | Community agent pattern skills for Zero (zerolang.ai) — CLI, file I/O, fix-loop, shapes, errors. Evaluated with zero-agent-bench. |
| **[zero-url](https://github.com/TechDev009/zero-url)** | Community Projects | `repo` | ★ 1 | Hardened anti-SSRF RFC 3986 URL parser & IPv4/IPv6 classifier in verified zerolang WebAssembly (3.1 KB, zero imports, 1.4x faster than new URL()) |
| **[zero-verify-action](https://github.com/TechDev009/zero-verify-action)** | Skills & Tooling | `repo` | ★ 1 | Reusable GitHub Action enforcing all 6 zerolang WebAssembly verification gates and emitting machine-readable receipt.json |
| **[zero-agent-bench](https://github.com/HKTITAN/zero-agent-bench)** | Benchmarks & Evals | `repo` | ★ 0 | Benchmark frontier LLMs on Zero (zerolang.ai) vs Python — pass rate, fix-loop attempts, diagnostic codes. |
| **[zero-jwt](https://github.com/TechDev009/zero-jwt)** | Community Projects | `repo` | ★ 0 | Pure verified zerolang WebAssembly HS256 JWT verifier & HMAC-SHA256 (3.1 KB, zero imports, constant-time, 208k tokens/s) |
| **[zerolang-benchmark](https://github.com/QuimBF/zerolang-benchmark)** | Benchmarks & Evals | `repo` | ★ 0 | Test of the zerolang toolchain (Vercel Labs) with a benchmark: graph and sort algorithms in C vs hand-written x86-64 bytes |
| **[zerolang-coreutils](https://github.com/richardanaya/zerolang-coreutils)** | Examples & Coreutils | `repo` | ★ 0 | GNU/POSIX coreutils implemented in ZeroLang, verified against official coreutils test suites and benchmarked against GNU coreutils and Rust uutils/coreutils. |
| **[zerolang-demos](https://github.com/narmi924/zerolang-demos)** | Community Projects | `repo` | ★ 0 | Interactive experiments with hand-written WebAssembly, verified with Zerolang. |
| **[zerolang-examples](https://github.com/PandelisZ/zerolang-examples)** | Examples & Coreutils | `repo` | ★ 0 | Ten medium-complexity CLI tools written in zerolang (grep, wc, bc, sort, cut, tr, base, factor, uniq, stats) — a corpus for LLM code-editing experiments. |
| **[zerolang-mcp-server](https://github.com/richardanaya/zerolang-mcp-server)** | Community Projects | `repo` | ★ 0 | MCP server built strictly with ZeroLang tooling (Linux x86_64) — bottleneck discovery experiment |
| **[zerolang-wasm-bench](https://github.com/Menny1337/zerolang-wasm-bench)** | Benchmarks & Evals | `repo` | ★ 0 | Standalone browser benchmark: TypeScript vs Rust WASM vs Zerolang v0.18.0 |
| **[catalog/compress](https://github.com/vercel-labs/zerolang/tree/main/catalog/compress)** `official` | Catalog Routines | `catalog` | 22 routines | Low-level compression and decompression routines verified against test fixtures. |
| **[catalog/core](https://github.com/vercel-labs/zerolang/tree/main/catalog/core)** `official` | Catalog Routines | `catalog` | 22 routines | Fundamental scalar, bitwise, comparison, and control-flow machine-code routines. |
| **[catalog/crypto](https://github.com/vercel-labs/zerolang/tree/main/catalog/crypto)** `official` | Catalog Routines | `catalog` | 22 routines | Verified hashing, constant-time compare, and cryptographic primitives. |

## Contents

[Official & Core](#official-core) (7) · [Community Projects](#community-projects) (13) · [Catalog Routines](#catalog-routines) (25) · [Examples & Coreutils](#examples-coreutils) (29) · [Benchmarks & Evals](#benchmarks-evals) (5) · [Skills & Tooling](#skills-tooling) (8) · [Docs & References](#docs-references) (8)

## Official & Core

- **[zerolang](https://github.com/vercel-labs/zerolang)** `official` — The toolchain for agent-written machine code — write x86-64, AArch64, or WebAssembly bytes directly and verify them without compiling or assembling. · ★ 6,137 · `2288 .hex`
- **[native/guest-exec & xoracle](https://github.com/vercel-labs/zerolang/tree/main/native)** `official` — Linux namespace + Landlock + seccomp-bpf + ptrace sandbox runner (guest-exec) and differential execution oracle. · `18 files`
- **[src/mcp (7-Tool MCP Server)](https://github.com/vercel-labs/zerolang/tree/main/src/mcp)** `official` — Read-only stdio JSON-RPC MCP server exposing zero_verify, zero_prove, zero_test, zero_lint, zero_offset_propose, and hex index tools. · `3 files`
- **[src/verify (Dual-Decoder Verifier)](https://github.com/vercel-labs/zerolang/tree/main/src/verify)** `official` — Fail-closed CFG, dominators, loop termination, stack/register invariants, memory bounds, alignment, and syscall allowlist verification. · `68 files`
- **[src/wasm (WASM Verifier & Interp)](https://github.com/vercel-labs/zerolang/tree/main/src/wasm)** `official` — Verifier and interpreter supporting 9 WebAssembly targets (wasm32/64 core, WASI, browser, and Threads). · `40 files`
- **[src/arm64 (AArch64 Verifier & Emu)](https://github.com/vercel-labs/zerolang/tree/main/src/arm64)** `official` — Built-in AArch64 decoder, verifier (NEON, BTI/PAC, x18 ban), and cross-platform static ELF64 emulator. · `9 files`
- **[src/experimental (Formal Prove)](https://github.com/vercel-labs/zerolang/tree/main/src/experimental)** `official` — Experimental spec-check, spec-eval, and parallel SMT proof runner with deterministic --rlimit and crosscheck solver. · `53 files`

## Community Projects

- **[zero-guard](https://github.com/bedda-tech/zero-guard)** — Input validators that cannot hang your server: verified WebAssembly written by an agent with zerolang · ★ 2
- **[zero-csv](https://github.com/TechDev009/zero-csv)** — 64B v128 SIMD RFC 4180 CSV parser in verified zerolang WebAssembly (2.3 KB, zero imports, 456 MB/s, formula-injection guard) · ★ 1
- **[zero-regex](https://github.com/TechDev009/zero-regex)** — Guaranteed-linear, ReDoS-proof 2.8 KB WebAssembly regex engine with 64B v128 SIMD + interior anchors, verified by zerolang (4.7x-136x faster than JS on 156 KB full scans) · ★ 1
- **[zero-url](https://github.com/TechDev009/zero-url)** — Hardened anti-SSRF RFC 3986 URL parser & IPv4/IPv6 classifier in verified zerolang WebAssembly (3.1 KB, zero imports, 1.4x faster than new URL()) · ★ 1
- **[zero-jwt](https://github.com/TechDev009/zero-jwt)** — Pure verified zerolang WebAssembly HS256 JWT verifier & HMAC-SHA256 (3.1 KB, zero imports, constant-time, 208k tokens/s)
- **[zerolang-demos](https://github.com/narmi924/zerolang-demos)** — Interactive experiments with hand-written WebAssembly, verified with Zerolang.
- **[zerolang-mcp-server](https://github.com/richardanaya/zerolang-mcp-server)** — MCP server built strictly with ZeroLang tooling (Linux x86_64) — bottleneck discovery experiment
- **[grove](https://github.com/AgentsORG/grove)** — Source control for people and agents, with one graph underneath. Git-compatible. Built on Zero. · ★ 6
- **[awesome-zerolang](https://github.com/TechDev009/awesome-zerolang)** — A curated index and interactive website for Vercel Labs' zerolang — the toolchain for agent-written machine code
- **[phases-of-zero](https://github.com/HKTITAN/phases-of-zero)** — Phases of Compiler Design — a review paper measured against Zero (zerolang). BTech CSE coursework, 5th semester / 3rd year.
- **[zero-structured-log](https://github.com/tkm1988/zero-structured-log)** — Structured JSON Lines logger and request IDs for zerolang.
- **[zerolang-agent-compiler-mcp-mcp](https://github.com/clauxel/zerolang-agent-compiler-mcp-mcp)** — ZeroLang Agent Compiler MCP public documentation modeled after the MiroFish docs pattern.
- **[zerolang-api-server](https://github.com/0sa0sa/zerolang-api-server)** — Todo BE: a Zerolang (zero 0.3.4) std.http read backend + external writer sidecar for full CRUD

## Catalog Routines

- **[catalog/compress](https://github.com/vercel-labs/zerolang/tree/main/catalog/compress)** `official` — Low-level compression and decompression routines verified against test fixtures. · `22 routines` · `22 .hex`
- **[catalog/core](https://github.com/vercel-labs/zerolang/tree/main/catalog/core)** `official` — Fundamental scalar, bitwise, comparison, and control-flow machine-code routines. · `22 routines` · `22 .hex`
- **[catalog/crypto](https://github.com/vercel-labs/zerolang/tree/main/catalog/crypto)** `official` — Verified hashing, constant-time compare, and cryptographic primitives. · `22 routines` · `22 .hex`
- **[catalog/wasm](https://github.com/vercel-labs/zerolang/tree/main/catalog/wasm)** `official` — Verified WebAssembly helper routines targeting wasm32/wasm64 profiles. · `21 routines` · `21 .hex`
- **[catalog/sys](https://github.com/vercel-labs/zerolang/tree/main/catalog/sys)** `official` — Linux x86-64 syscall wrappers and OS interface routines (19 verified entries). · `19 routines` · `19 .hex`
- **[catalog/sys-arm64](https://github.com/vercel-labs/zerolang/tree/main/catalog/sys-arm64)** `official` — Linux AArch64 (`svc #0`) syscall interface routines (18 verified entries). · `18 routines` · `18 .hex`
- **[catalog/http](https://github.com/vercel-labs/zerolang/tree/main/catalog/http)** `official` — Verified HTTP request/response scanning and header parsing routines. · `17 routines` · `17 .hex`
- **[catalog/json](https://github.com/vercel-labs/zerolang/tree/main/catalog/json)** `official` — Verified JSON scanning, tokenizing, and parsing routines in raw machine code. · `15 routines` · `15 .hex`
- **[catalog/utf8](https://github.com/vercel-labs/zerolang/tree/main/catalog/utf8)** `official` — UTF-8 validation, codepoint counting, and boundary scanning routines. · `15 routines` · `15 .hex`
- **[catalog/math](https://github.com/vercel-labs/zerolang/tree/main/catalog/math)** `official` — Integer, fixed-point, and floating-point arithmetic routines across targets. · `41 routines` · `43 .hex`
- **[catalog/cli](https://github.com/vercel-labs/zerolang/tree/main/catalog/cli)** `official` — CLI argument scanning, option splitting, and flag classification routines. · `34 routines` · `34 .hex`
- **[catalog/codec](https://github.com/vercel-labs/zerolang/tree/main/catalog/codec)** `official` — Binary and text encoding/decoding routines for structured payloads. · `33 routines` · `33 .hex`
- **[catalog/path](https://github.com/vercel-labs/zerolang/tree/main/catalog/path)** `official` — POSIX path normalization, splitting, and component extraction routines. · `33 routines` · `33 .hex`
- **[catalog/time](https://github.com/vercel-labs/zerolang/tree/main/catalog/time)** `official` — Monotonic timestamp and duration calculation routines. · `31 routines` · `31 .hex`
- **[catalog/img](https://github.com/vercel-labs/zerolang/tree/main/catalog/img)** `official` — Image buffer, pixel format, and raster manipulation routines. · `30 routines` · `33 .hex`
- **[catalog/buf](https://github.com/vercel-labs/zerolang/tree/main/catalog/buf)** `official` — Bitset (`popcount`, `first_set`) and bounded buffer manipulation routines. · `23 routines` · `23 .hex`
- **[catalog/str](https://github.com/vercel-labs/zerolang/tree/main/catalog/str)** `official` — Zero-dependency string scanning, matching, and comparison routines. · `21 routines` · `21 .hex`
- **[catalog/sort](https://github.com/vercel-labs/zerolang/tree/main/catalog/sort)** `official` — In-place bounded sorting routines verified for termination and bounds. · `17 routines` · `17 .hex`
- **[catalog/net](https://github.com/vercel-labs/zerolang/tree/main/catalog/net)** `official` — Socket and low-level networking byte helpers. · `14 routines` · `14 .hex`
- **[catalog/rng](https://github.com/vercel-labs/zerolang/tree/main/catalog/rng)** `official` — Deterministic pseudo-random number generators in verified hex. · `11 routines` · `14 .hex`
- **[catalog/shade](https://github.com/vercel-labs/zerolang/tree/main/catalog/shade)** `official` — Pixel/surface shading routines powering software rendering demos. · `11 routines` · `12 .hex`
- **[catalog/arena](https://github.com/vercel-labs/zerolang/tree/main/catalog/arena)** `official` — Bump-arena allocator routines (`init`, `alloc`, `reset`) with checked bounds. · `11 routines` · `11 .hex`
- **[catalog/mem](https://github.com/vercel-labs/zerolang/tree/main/catalog/mem)** `official` — Checked memory copy, fill, and compare routines with alignment guards. · `10 routines` · `10 .hex`
- **[catalog/geom](https://github.com/vercel-labs/zerolang/tree/main/catalog/geom)** `official` — Geometry primitives, vectors, and intersection routines for 2D/3D rendering. · `9 routines` · `9 .hex`
- **[catalog/rast](https://github.com/vercel-labs/zerolang/tree/main/catalog/rast)** `official` — Triangle and span rasterization routines in raw machine code. · `3 routines` · `3 .hex`

## Examples & Coreutils

- **[zerolang-coreutils](https://github.com/richardanaya/zerolang-coreutils)** — GNU/POSIX coreutils implemented in ZeroLang, verified against official coreutils test suites and benchmarked against GNU coreutils and Rust uutils/coreutils.
- **[zerolang-examples](https://github.com/PandelisZ/zerolang-examples)** — Ten medium-complexity CLI tools written in zerolang (grep, wc, bc, sort, cut, tr, base, factor, uniq, stats) — a corpus for LLM code-editing experiments.
- **[examples/ocean-wasm](https://github.com/vercel-labs/zerolang/tree/main/examples/ocean-wasm)** `official` — Browser-runnable procedural ocean demo authored directly as verified WebAssembly bytes. · `2 .hex`
- **[examples/dirname](https://github.com/vercel-labs/zerolang/tree/main/examples/dirname)** `official` — 586-byte static PIE ELF64 `dirname` (176 B header + 410 B x86-64 code) with zero compiler. · `1 .hex`
- **[examples/ocean](https://github.com/vercel-labs/zerolang/tree/main/examples/ocean)** `official` — Real-time procedural ocean renderer authored directly as Linux x86-64 static PIE ELF64 hex. · `1 .hex`
- **[examples/render3d](https://github.com/vercel-labs/zerolang/tree/main/examples/render3d)** `official` — Minimal 3D software renderer written directly in instruction-framed machine-code hex. · `1 .hex`
- **[examples/cat](https://github.com/vercel-labs/zerolang/tree/main/examples/cat)** `official` — Verified raw-hex implementation of POSIX `cat` matching GNU coreutils behavior. · `1 .hex`
- **[examples/cut](https://github.com/vercel-labs/zerolang/tree/main/examples/cut)** `official` — Column/delimiter slicer matching GNU coreutils differential tests. · `1 .hex`
- **[examples/echo](https://github.com/vercel-labs/zerolang/tree/main/examples/echo)** `official` — Minimal static PIE `echo` matching POSIX output flags. · `1 .hex`
- **[examples/ln](https://github.com/vercel-labs/zerolang/tree/main/examples/ln)** `official` — Hard/symbolic link utility using direct Linux syscalls. · `1 .hex`
- **[examples/ls](https://github.com/vercel-labs/zerolang/tree/main/examples/ls)** `official` — Directory listing utility using direct Linux syscalls in verified hex. · `1 .hex`
- **[examples/mkdir](https://github.com/vercel-labs/zerolang/tree/main/examples/mkdir)** `official` — Directory creation utility with direct Linux syscalls. · `1 .hex`
- **[examples/nl](https://github.com/vercel-labs/zerolang/tree/main/examples/nl)** `official` — Line numbering filter in standalone static PIE hex. · `1 .hex`
- **[examples/pingpong](https://github.com/vercel-labs/zerolang/tree/main/examples/pingpong)** `official` — Interactive ping-pong example demonstrating state updates and harness integration. · `1 .hex`
- **[examples/printenv](https://github.com/vercel-labs/zerolang/tree/main/examples/printenv)** `official` — Environment variable printer reading raw stack `envp`. · `1 .hex`
- **[examples/rev](https://github.com/vercel-labs/zerolang/tree/main/examples/rev)** `official` — Line-reversing utility verified against GNU coreutils. · `1 .hex`
- **[examples/rm](https://github.com/vercel-labs/zerolang/tree/main/examples/rm)** `official` — File removal utility matching differential CLI tests. · `1 .hex`
- **[examples/seq](https://github.com/vercel-labs/zerolang/tree/main/examples/seq)** `official` — Numeric sequence generator authored in instruction-framed hex. · `1 .hex`
- **[examples/sleep](https://github.com/vercel-labs/zerolang/tree/main/examples/sleep)** `official` — Direct `nanosleep` syscall CLI utility in raw hex. · `1 .hex`
- **[examples/sort](https://github.com/vercel-labs/zerolang/tree/main/examples/sort)** `official` — Standalone line-sorting utility written directly in x86-64 hex. · `1 .hex`
- **[examples/tac](https://github.com/vercel-labs/zerolang/tree/main/examples/tac)** `official` — Reverse-order line emitter authored directly in hex. · `1 .hex`
- **[examples/tee](https://github.com/vercel-labs/zerolang/tree/main/examples/tee)** `official` — Dual stdout/file stream tee implemented in raw x86-64 hex. · `1 .hex`
- **[examples/touch](https://github.com/vercel-labs/zerolang/tree/main/examples/touch)** `official` — Timestamp/file-touch utility in verified raw hex. · `1 .hex`
- **[examples/tr](https://github.com/vercel-labs/zerolang/tree/main/examples/tr)** `official` — Character transliteration filter in standalone ELF64 hex. · `1 .hex`
- **[examples/uname](https://github.com/vercel-labs/zerolang/tree/main/examples/uname)** `official` — System information printer via direct `uname` syscall. · `1 .hex`
- **[examples/uniq](https://github.com/vercel-labs/zerolang/tree/main/examples/uniq)** `official` — Adjacent duplicate-line filter authored directly as machine code. · `1 .hex`
- **[examples/wc](https://github.com/vercel-labs/zerolang/tree/main/examples/wc)** `official` — Word/line/byte counter implemented as standalone static PIE x86-64 machine code. · `1 .hex`
- **[examples/whoami](https://github.com/vercel-labs/zerolang/tree/main/examples/whoami)** `official` — Effective user lookup utility in standalone hex. · `1 .hex`
- **[examples/yes](https://github.com/vercel-labs/zerolang/tree/main/examples/yes)** `official` — High-throughput repeated-line emitter in minimal ELF64 hex. · `1 .hex`

## Benchmarks & Evals

- **[zero-agent-bench](https://github.com/HKTITAN/zero-agent-bench)** — Benchmark frontier LLMs on Zero (zerolang.ai) vs Python — pass rate, fix-loop attempts, diagnostic codes.
- **[zerolang-benchmark](https://github.com/QuimBF/zerolang-benchmark)** — Test of the zerolang toolchain (Vercel Labs) with a benchmark: graph and sort algorithms in C vs hand-written x86-64 bytes
- **[zerolang-wasm-bench](https://github.com/Menny1337/zerolang-wasm-bench)** — Standalone browser benchmark: TypeScript vs Rust WASM vs Zerolang v0.18.0
- **[bench/catalog-stdlib](https://github.com/vercel-labs/zerolang/tree/main/bench/catalog-stdlib)** `official` — Reference benchmark evaluating agent retrieval and authoring against the zerolang catalog stdlib. · `6 .hex`
- **[bench/gate-eval](https://github.com/vercel-labs/zerolang/tree/main/bench/gate-eval)** `official` — Gate-evaluation and ablation harness measuring verifier oracles and agent cost/accuracy. · `16 files`

## Skills & Tooling

- **[zero-skills](https://github.com/HKTITAN/zero-skills)** — Community agent pattern skills for Zero (zerolang.ai) — CLI, file I/O, fix-loop, shapes, errors. Evaluated with zero-agent-bench. · ★ 1
- **[zero-verify-action](https://github.com/TechDev009/zero-verify-action)** — Reusable GitHub Action enforcing all 6 zerolang WebAssembly verification gates and emitting machine-readable receipt.json · ★ 1
- **[skills/zerolang (Official Skill)](https://github.com/vercel-labs/zerolang/tree/main/skills/zerolang)** `official` — Official agent skill teaching LLMs how to author, pack, verify, and debug raw machine code with zero. · `10 files`
- **[packages/zerolang-test](https://github.com/vercel-labs/zerolang/tree/main/packages/zerolang-test)** `official` — Reusable test runner package for validating zerolang projects and differential CLI suites. · `3 files`
- **[packages/zl-emu](https://github.com/vercel-labs/zerolang/tree/main/packages/zl-emu)** `official` — Standalone emulator package used for cross-platform machine-code execution. · `14 files`
- **[src/coverage (Machine Coverage)](https://github.com/vercel-labs/zerolang/tree/main/src/coverage)** `official` — Experimental out-of-band machine-code coverage with LCOV/JSON export and annotated hex listings. · `14 files`
- **[src/fuzz (Deterministic Fuzzer)](https://github.com/vercel-labs/zerolang/tree/main/src/fuzz)** `official` — Seeded deterministic fuzzing for ELF64, projects, and WASM modules with fault shrinking and --source mapping. · `3 files`
- **[src/lsp (Language Server)](https://github.com/vercel-labs/zerolang/tree/main/src/lsp)** `official` — LSP diagnostics and navigation support for instruction-framed .hex machine-code files. · `4 files`

## Docs & References

- **[CLI & MCP Server Reference](https://zerolang.ai/docs/cli/mcp)** `official` — Complete command reference for zero plus schemas for the 7 read-only MCP tools. · `9 files`
- **[Formal Proofs (--experimental=prove)](https://zerolang.ai/docs/prove)** `official` — Using formal specs, parallel solver pools, deterministic rlimits, and proof caching. · `1 file`
- **[Getting Started](https://zerolang.ai/docs/getting-started)** `official` — Official quickstart introducing intent.md, agent-authored hex bytes, and zero verification. · `1 file`
- **[Official Benchmarks Doc](https://zerolang.ai/docs/benchmarks)** `official` — Benchmark methodology and published results for zerolang verification and execution. · `1 file`
- **[Runtime & Sandbox](https://zerolang.ai/docs/runtime)** `official` — guest-exec isolation (namespaces, Landlock, seccomp-bpf, ptrace), emulator, tracing, and hw watchpoints. · `5 files`
- **[Verifier Reference](https://zerolang.ai/docs/verifier)** `official` — Deep dive into dual-decoder agreement, CFG/dominator checks, bounds, alignment, and syscall policies. · `6 files`
- **[WebAssembly Targets](https://zerolang.ai/docs/wasm)** `official` — All nine wasm32/wasm64 profiles, reference types, memory effects, and built-in interpreter docs. · `4 files`
- **[Write a Program](https://zerolang.ai/docs/writing-a-program)** `official` — Step-by-step guide to creating, verifying, testing, and shipping a zerolang project. · `1 file`

## How to Get Your Repo Added

1. Add the **`zerolang`** topic to your public GitHub repository for automatic daily discovery (`06:00 UTC`).
2. Or [open a submission issue](https://github.com/TechDev009/awesome-zerolang/issues/new?template=submit-project.yml) to be listed and reviewed for Featured Spotlight.

## License

[MIT](LICENSE) — Independent community index, not affiliated with Vercel Labs.
