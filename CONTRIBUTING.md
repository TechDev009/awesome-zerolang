# Contributing to Awesome Zerolang

Thanks for helping curate the best projects, routines, examples, benchmarks, and docs built for **[zerolang](https://github.com/vercel-labs/zerolang)** — Vercel Labs' toolchain for agent-written machine code (`zero`).

## What belongs here?

- Open-source tools, WebAssembly/ELF64 apps, MCP servers, benchmarks, skills, verified routines, and learning resources built with or specifically for **`vercel-labs/zerolang`** (`zerolang.ai`).
- Unrelated projects named "zerolang" (such as esolangs or separate languages) are excluded.
- Active or notable repos with a clear factual description and verifiable GitHub link.

## How to add a repository

1. **Open an issue** using the [Submit a Zerolang Project](.github/ISSUE_TEMPLATE/submit-project.yml) template, or open a pull request.
2. Add the `zerolang` topic to your GitHub repository for automatic daily discovery.
3. To rebuild `data/repos.json`, `data/featured.json`, `site/data.json`, and `README.md` locally:

```sh
python3 scripts/build_data.py
```

(Or pass `--from-cache` to reuse cached JSON snapshots from your system temp directory.)

## Categories

- **Official & Core** — `vercel-labs/zerolang`, verifier, dual decoders, AArch64/WASM engines, `guest-exec` sandbox, MCP & LSP servers
- **Community Projects** — Verified open-source repos built by the community for `vercel-labs/zerolang`
- **Catalog Routines** — 168 verified reusable machine-code routines across 25 domains in `catalog/`
- **Examples & Coreutils** — 27 standalone `.hex` programs including `ocean`, `ocean-wasm`, `render3d`, `pingpong`, and POSIX coreutils
- **Benchmarks & Evals** — Official and community benchmarks comparing hand-written machine code vs C, Rust, WASM, and LLM agent evals
- **Skills & Tooling** — Agent pattern skills, `zerolang-test`, `zl-emu`, coverage, fuzzing, and formal proof tooling
- **Docs & References** — Official `zerolang.ai/docs` guides covering program format, verifier, runtime, WASM, proofs, and CLI/MCP

## Local Website Preview

```sh
python3 -m http.server 8080 --directory site
# open http://localhost:8080
```
