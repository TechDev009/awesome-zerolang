#!/usr/bin/env python3
"""
Build the curated Awesome Zerolang dataset, README.md, and site/data.json
from live (or cached) Vercel Labs zerolang GitHub API data:
  - vercel-labs/zerolang metadata, latest release, and git tree
  - Verified community repositories targeting vercel-labs/zerolang / zerolang.ai
  - GitHub Search API for topic:zerolang (filtered against unrelated projects)

Run:
  python3 scripts/build_data.py                 # fetches live data via curl
  python3 scripts/build_data.py --from-cache    # reuses cached JSON snapshots
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SITE_DIR = ROOT / "site"
CACHE_DIR = Path(tempfile.gettempdir())

SITE_URL = "https://zerolang.ai"
REPO_URL = "https://github.com/vercel-labs/zerolang"
AWESOME_REPO_URL = "https://github.com/TechDev009/awesome-zerolang"
AWESOME_SITE_URL = "https://techdev009.github.io/awesome-zerolang/"

CATEGORY_ORDER = [
    "Official & Core",
    "Community Projects",
    "Catalog Routines",
    "Examples & Coreutils",
    "Benchmarks & Evals",
    "Skills & Tooling",
    "Docs & References",
]

# Hand-verified community repos specifically for vercel-labs/zerolang
VERIFIED_COMMUNITY: dict[str, dict[str, Any]] = {
    "techdev009/zero-regex": {
        "category": "Community Projects",
        "tags": ["wasm", "regex", "redos", "simd", "verified", "community"],
        "featured": True,
    },
    "techdev009/zero-csv": {
        "category": "Community Projects",
        "tags": ["wasm", "csv", "simd", "security", "verified", "community"],
        "featured": True,
    },
    "techdev009/zero-url": {
        "category": "Community Projects",
        "tags": ["wasm", "url", "ssrf", "security", "verified", "community"],
        "featured": True,
    },
    "techdev009/zero-jwt": {
        "category": "Community Projects",
        "tags": ["wasm", "jwt", "hmac", "sha256", "security", "verified", "community"],
        "featured": True,
    },
    "techdev009/zero-verify-action": {
        "category": "Skills & Tooling",
        "tags": ["github-action", "ci", "verification", "receipt", "community"],
        "featured": True,
    },
    "bedda-tech/zero-guard": {
        "category": "Community Projects",
        "tags": ["wasm", "validators", "security", "community"],
        "featured": True,
    },
    "hktitan/zero-skills": {
        "category": "Skills & Tooling",
        "tags": ["skills", "agents", "patterns", "community"],
        "featured": True,
    },
    "hktitan/zero-agent-bench": {
        "category": "Benchmarks & Evals",
        "tags": ["benchmarks", "llm", "evals", "community"],
        "featured": True,
    },
    "quimbf/zerolang-benchmark": {
        "category": "Benchmarks & Evals",
        "tags": ["benchmarks", "x86-64", "c-vs-zero", "community"],
        "featured": True,
    },
    "pandelisz/zerolang-examples": {
        "category": "Examples & Coreutils",
        "tags": ["cli", "coreutils", "corpus", "community"],
        "featured": True,
    },
    "richardanaya/zerolang-coreutils": {
        "category": "Examples & Coreutils",
        "tags": ["coreutils", "posix", "x86-64", "community"],
        "featured": True,
    },
    "menny1337/zerolang-wasm-bench": {
        "category": "Benchmarks & Evals",
        "tags": ["wasm", "benchmarks", "browser", "community"],
        "featured": True,
    },
    "narmi924/zerolang-demos": {
        "category": "Community Projects",
        "tags": ["wasm", "demos", "interactive", "community"],
        "featured": True,
    },
    "richardanaya/zerolang-mcp-server": {
        "category": "Community Projects",
        "tags": ["mcp", "x86-64", "agents", "community"],
        "featured": True,
    },
    "0sa0sa/zerolang-api-server": {
        "category": "Community Projects",
        "tags": ["http", "api", "server", "community"],
        "featured": False,
    },
}

# Explicit false positives (unrelated "zerolang" repos)
EXCLUDED_EXACT = {
    "mescam/zerolang",
    "zhaoguoweidiyi/zerolang",
    "project-zero-git/zerolang",
    "ai-zerokost/zerolangt",
    "sergioaugrod/zerolang",
    "prashastp25/zerolang",
    "xero-team/czc",
    "es-3581100/zerolang",
    "nktkt/zerolang",
    "technobok/zerolang",
}

CATALOG_META: dict[str, tuple[str, list[str], bool]] = {
    "sys": ("Linux x86-64 syscall wrappers and OS interface routines (19 verified entries).", ["x86-64", "syscalls", "linux"], True),
    "core": ("Fundamental scalar, bitwise, comparison, and control-flow machine-code routines.", ["core", "hex"], True),
    "arena": ("Bump-arena allocator routines (`init`, `alloc`, `reset`) with checked bounds.", ["memory", "arena"], False),
    "json": ("Verified JSON scanning, tokenizing, and parsing routines in raw machine code.", ["json", "parsing"], True),
    "codec": ("Binary and text encoding/decoding routines for structured payloads.", ["codec", "encoding"], False),
    "utf8": ("UTF-8 validation, codepoint counting, and boundary scanning routines.", ["utf8", "text"], True),
    "compress": ("Low-level compression and decompression routines verified against test fixtures.", ["compression", "bytes"], True),
    "math": ("Integer, fixed-point, and floating-point arithmetic routines across targets.", ["math", "numerics"], False),
    "http": ("Verified HTTP request/response scanning and header parsing routines.", ["http", "net"], True),
    "time": ("Monotonic timestamp and duration calculation routines.", ["time", "syscalls"], False),
    "img": ("Image buffer, pixel format, and raster manipulation routines.", ["image", "graphics"], False),
    "geom": ("Geometry primitives, vectors, and intersection routines for 2D/3D rendering.", ["geometry", "graphics"], False),
    "shade": ("Pixel/surface shading routines powering software rendering demos.", ["shaders", "graphics"], False),
    "wasm": ("Verified WebAssembly helper routines targeting wasm32/wasm64 profiles.", ["wasm", "bytes"], True),
    "cli": ("CLI argument scanning, option splitting, and flag classification routines.", ["cli", "args"], False),
    "sys-arm64": ("Linux AArch64 (`svc #0`) syscall interface routines (18 verified entries).", ["arm64", "syscalls", "linux"], True),
    "str": ("Zero-dependency string scanning, matching, and comparison routines.", ["strings", "bytes"], False),
    "crypto": ("Verified hashing, constant-time compare, and cryptographic primitives.", ["crypto", "security"], True),
    "path": ("POSIX path normalization, splitting, and component extraction routines.", ["path", "posix"], False),
    "net": ("Socket and low-level networking byte helpers.", ["networking", "syscalls"], False),
    "rng": ("Deterministic pseudo-random number generators in verified hex.", ["rng", "deterministic"], False),
    "rast": ("Triangle and span rasterization routines in raw machine code.", ["raster", "graphics"], False),
    "buf": ("Bitset (`popcount`, `first_set`) and bounded buffer manipulation routines.", ["buffers", "bitwise"], False),
    "mem": ("Checked memory copy, fill, and compare routines with alignment guards.", ["memory", "bytes"], False),
    "sort": ("In-place bounded sorting routines verified for termination and bounds.", ["sorting", "algorithms"], False),
}

EXAMPLE_HIGHLIGHTS: dict[str, tuple[str, list[str], bool]] = {
    "ocean": ("Real-time procedural ocean renderer authored directly as Linux x86-64 static PIE ELF64 hex.", ["graphics", "x86-64", "demo"], True),
    "ocean-wasm": ("Browser-runnable procedural ocean demo authored directly as verified WebAssembly bytes.", ["graphics", "wasm", "demo"], True),
    "render3d": ("Minimal 3D software renderer written directly in instruction-framed machine-code hex.", ["3d", "graphics", "demo"], True),
    "pingpong": ("Interactive ping-pong example demonstrating state updates and harness integration.", ["game", "demo"], False),
    "dirname": ("586-byte static PIE ELF64 `dirname` (176 B header + 410 B x86-64 code) with zero compiler.", ["posix", "x86-64", "586b"], True),
    "cat": ("Verified raw-hex implementation of POSIX `cat` matching GNU coreutils behavior.", ["posix", "x86-64"], False),
    "wc": ("Word/line/byte counter implemented as standalone static PIE x86-64 machine code.", ["posix", "x86-64"], False),
    "sort": ("Standalone line-sorting utility written directly in x86-64 hex.", ["posix", "x86-64"], False),
    "ls": ("Directory listing utility using direct Linux syscalls in verified hex.", ["posix", "x86-64"], False),
    "cut": ("Column/delimiter slicer matching GNU coreutils differential tests.", ["posix", "x86-64"], False),
    "tr": ("Character transliteration filter in standalone ELF64 hex.", ["posix", "x86-64"], False),
    "uniq": ("Adjacent duplicate-line filter authored directly as machine code.", ["posix", "x86-64"], False),
    "tee": ("Dual stdout/file stream tee implemented in raw x86-64 hex.", ["posix", "x86-64"], False),
    "mkdir": ("Directory creation utility with direct Linux syscalls.", ["posix", "x86-64"], False),
    "nl": ("Line numbering filter in standalone static PIE hex.", ["posix", "x86-64"], False),
    "seq": ("Numeric sequence generator authored in instruction-framed hex.", ["posix", "x86-64"], False),
    "rev": ("Line-reversing utility verified against GNU coreutils.", ["posix", "x86-64"], False),
    "tac": ("Reverse-order line emitter authored directly in hex.", ["posix", "x86-64"], False),
    "ln": ("Hard/symbolic link utility using direct Linux syscalls.", ["posix", "x86-64"], False),
    "rm": ("File removal utility matching differential CLI tests.", ["posix", "x86-64"], False),
    "touch": ("Timestamp/file-touch utility in verified raw hex.", ["posix", "x86-64"], False),
    "echo": ("Minimal static PIE `echo` matching POSIX output flags.", ["posix", "x86-64"], False),
    "printenv": ("Environment variable printer reading raw stack `envp`.", ["posix", "x86-64"], False),
    "sleep": ("Direct `nanosleep` syscall CLI utility in raw hex.", ["posix", "x86-64"], False),
    "uname": ("System information printer via direct `uname` syscall.", ["posix", "x86-64"], False),
    "whoami": ("Effective user lookup utility in standalone hex.", ["posix", "x86-64"], False),
    "yes": ("High-throughput repeated-line emitter in minimal ELF64 hex.", ["posix", "x86-64"], False),
}

CORE_MODULES: list[dict[str, Any]] = [
    {"id": "zero/src/verify", "name": "src/verify (Dual-Decoder Verifier)", "path": "src/verify", "cat": "Official & Core", "desc": "Fail-closed CFG, dominators, loop termination, stack/register invariants, memory bounds, alignment, and syscall allowlist verification.", "tags": ["verifier", "dual-decoder", "cfg"], "featured": True},
    {"id": "zero/src/arm64", "name": "src/arm64 (AArch64 Verifier & Emu)", "path": "src/arm64", "cat": "Official & Core", "desc": "Built-in AArch64 decoder, verifier (NEON, BTI/PAC, x18 ban), and cross-platform static ELF64 emulator.", "tags": ["arm64", "emulator", "neon"], "featured": False},
    {"id": "zero/src/wasm", "name": "src/wasm (WASM Verifier & Interp)", "path": "src/wasm", "cat": "Official & Core", "desc": "Verifier and interpreter supporting 9 WebAssembly targets (wasm32/64 core, WASI, browser, and Threads).", "tags": ["wasm", "wasi", "interpreter"], "featured": True},
    {"id": "zero/src/mcp", "name": "src/mcp (7-Tool MCP Server)", "path": "src/mcp", "cat": "Official & Core", "desc": "Read-only stdio JSON-RPC MCP server exposing zero_verify, zero_prove, zero_test, zero_lint, zero_offset_propose, and hex index tools.", "tags": ["mcp", "agents", "json-rpc"], "featured": True},
    {"id": "zero/src/lsp", "name": "src/lsp (Language Server)", "path": "src/lsp", "cat": "Skills & Tooling", "desc": "LSP diagnostics and navigation support for instruction-framed .hex machine-code files.", "tags": ["lsp", "ide", "hex"], "featured": False},
    {"id": "zero/src/fuzz", "name": "src/fuzz (Deterministic Fuzzer)", "path": "src/fuzz", "cat": "Skills & Tooling", "desc": "Seeded deterministic fuzzing for ELF64, projects, and WASM modules with fault shrinking and --source mapping.", "tags": ["fuzzing", "security", "testing"], "featured": False},
    {"id": "zero/src/coverage", "name": "src/coverage (Machine Coverage)", "path": "src/coverage", "cat": "Skills & Tooling", "desc": "Experimental out-of-band machine-code coverage with LCOV/JSON export and annotated hex listings.", "tags": ["coverage", "lcov", "testing"], "featured": False},
    {"id": "zero/src/experimental", "name": "src/experimental (Formal Prove)", "path": "src/experimental", "cat": "Official & Core", "desc": "Experimental spec-check, spec-eval, and parallel SMT proof runner with deterministic --rlimit and crosscheck solver.", "tags": ["proofs", "smt", "formal"], "featured": False},
    {"id": "zero/native", "name": "native/guest-exec & xoracle", "path": "native", "cat": "Official & Core", "desc": "Linux namespace + Landlock + seccomp-bpf + ptrace sandbox runner (guest-exec) and differential execution oracle.", "tags": ["sandbox", "seccomp", "landlock", "c"], "featured": True},
    {"id": "zero/packages/zerolang-test", "name": "packages/zerolang-test", "path": "packages/zerolang-test", "cat": "Skills & Tooling", "desc": "Reusable test runner package for validating zerolang projects and differential CLI suites.", "tags": ["testing", "package", "ts"], "featured": False},
    {"id": "zero/packages/zl-emu", "name": "packages/zl-emu", "path": "packages/zl-emu", "cat": "Skills & Tooling", "desc": "Standalone emulator package used for cross-platform machine-code execution.", "tags": ["emulator", "package", "ts"], "featured": False},
    {"id": "zero/skills/zerolang", "name": "skills/zerolang (Official Skill)", "path": "skills/zerolang", "cat": "Skills & Tooling", "desc": "Official agent skill teaching LLMs how to author, pack, verify, and debug raw machine code with zero.", "tags": ["skills", "agents", "llm"], "featured": True},
    {"id": "zero/bench/catalog-stdlib", "name": "bench/catalog-stdlib", "path": "bench/catalog-stdlib", "cat": "Benchmarks & Evals", "desc": "Reference benchmark evaluating agent retrieval and authoring against the zerolang catalog stdlib.", "tags": ["benchmarks", "catalog", "agents"], "featured": False},
    {"id": "zero/bench/gate-eval", "name": "bench/gate-eval", "path": "bench/gate-eval", "cat": "Benchmarks & Evals", "desc": "Gate-evaluation and ablation harness measuring verifier oracles and agent cost/accuracy.", "tags": ["benchmarks", "ablation", "oracles"], "featured": False},
]

DOC_ENTRIES: list[dict[str, Any]] = [
    {"id": "zero/docs/getting-started", "name": "Getting Started", "url": "https://zerolang.ai/docs/getting-started", "path": "docs/content/docs/getting-started.mdx", "desc": "Official quickstart introducing intent.md, agent-authored hex bytes, and zero verification.", "tags": ["docs", "quickstart"]},
    {"id": "zero/docs/writing-a-program", "name": "Write a Program", "url": "https://zerolang.ai/docs/writing-a-program", "path": "docs/content/docs/writing-a-program.mdx", "desc": "Step-by-step guide to creating, verifying, testing, and shipping a zerolang project.", "tags": ["docs", "guide"]},
    {"id": "zero/docs/verifier", "name": "Verifier Reference", "url": "https://zerolang.ai/docs/verifier", "path": "docs/content/docs/verifier", "desc": "Deep dive into dual-decoder agreement, CFG/dominator checks, bounds, alignment, and syscall policies.", "tags": ["docs", "verifier"]},
    {"id": "zero/docs/runtime", "name": "Runtime & Sandbox", "url": "https://zerolang.ai/docs/runtime", "path": "docs/content/docs/runtime", "desc": "guest-exec isolation (namespaces, Landlock, seccomp-bpf, ptrace), emulator, tracing, and hw watchpoints.", "tags": ["docs", "runtime", "sandbox"]},
    {"id": "zero/docs/wasm", "name": "WebAssembly Targets", "url": "https://zerolang.ai/docs/wasm", "path": "docs/content/docs/wasm", "desc": "All nine wasm32/wasm64 profiles, reference types, memory effects, and built-in interpreter docs.", "tags": ["docs", "wasm"]},
    {"id": "zero/docs/prove", "name": "Formal Proofs (--experimental=prove)", "url": "https://zerolang.ai/docs/prove", "path": "docs/content/docs/prove.mdx", "desc": "Using formal specs, parallel solver pools, deterministic rlimits, and proof caching.", "tags": ["docs", "proofs", "smt"]},
    {"id": "zero/docs/cli-mcp", "name": "CLI & MCP Server Reference", "url": "https://zerolang.ai/docs/cli/mcp", "path": "docs/content/docs/cli", "desc": "Complete command reference for zero plus schemas for the 7 read-only MCP tools.", "tags": ["docs", "cli", "mcp"]},
    {"id": "zero/docs/benchmarks", "name": "Official Benchmarks Doc", "url": "https://zerolang.ai/docs/benchmarks", "path": "docs/content/docs/benchmarks.mdx", "desc": "Benchmark methodology and published results for zerolang verification and execution.", "tags": ["docs", "benchmarks"]},
]


def curl_json(url: str) -> Any:
    cmd = ["curl", "-sL", "-H", "User-Agent: awesome-zerolang-builder", "-H", "Accept: application/vnd.github+json"]
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}"]
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    try:
        return json.loads(r.stdout)
    except Exception:
        return None


def prefix_stats(blobs: list[dict[str, Any]], prefix: str) -> dict[str, int]:
    sub = [b for b in blobs if b["path"] == prefix or b["path"].startswith(prefix.rstrip("/") + "/")]
    hex_sub = [b for b in sub if b["path"].endswith(".hex")]
    return {
        "files": len(sub),
        "hexFiles": len(hex_sub),
        "bytes": sum(int(b.get("size") or 0) for b in sub),
        "hexBytes": sum(int(b.get("size") or 0) for b in hex_sub),
    }


def fmt_num(n: int) -> str:
    return f"{n:,}"


def fmt_bytes(b: int) -> str:
    if b >= 1_048_576:
        return f"{b / 1_048_576:.1f} MB"
    if b >= 1024:
        return f"{b / 1024:.1f} KB"
    return f"{b} B"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-cache", action="store_true", help="Reuse cached JSON snapshots")
    args = ap.parse_args()

    core_cache = CACHE_DIR / "zerolang_core.json"
    rel_cache = CACHE_DIR / "zerolang_release.json"
    tree_cache = CACHE_DIR / "zerolang_tree.json"
    comm_cache = CACHE_DIR / "zerolang_community.json"

    if not args.from_cache:
        print("Fetching vercel-labs/zerolang metadata...", file=sys.stderr)
        core = curl_json("https://api.github.com/repos/vercel-labs/zerolang")
        if isinstance(core, dict) and core.get("full_name"):
            core_cache.write_text(json.dumps(core), encoding="utf-8")

        rel = curl_json("https://api.github.com/repos/vercel-labs/zerolang/releases/latest")
        if isinstance(rel, dict) and rel.get("tag_name"):
            rel_cache.write_text(json.dumps(rel), encoding="utf-8")

        print("Fetching vercel-labs/zerolang git tree...", file=sys.stderr)
        tree = curl_json("https://api.github.com/repos/vercel-labs/zerolang/git/trees/main?recursive=1")
        if isinstance(tree, dict) and tree.get("tree"):
            tree_cache.write_text(json.dumps(tree), encoding="utf-8")

        print("Fetching verified community repos + topic:zerolang...", file=sys.stderr)
        found: dict[str, dict[str, Any]] = {}
        for slug in VERIFIED_COMMUNITY:
            r = curl_json(f"https://api.github.com/repos/{slug}")
            if isinstance(r, dict) and r.get("full_name"):
                found[r["full_name"].lower()] = r
        srch = curl_json("https://api.github.com/search/repositories?q=topic:zerolang&sort=stars&order=desc&per_page=50")
        if isinstance(srch, dict) and isinstance(srch.get("items"), list):
            for r in srch["items"]:
                fn = (r.get("full_name") or "").lower()
                if fn and fn not in EXCLUDED_EXACT and fn != "vercel-labs/zerolang":
                    found.setdefault(fn, r)
        comm_cache.write_text(json.dumps(list(found.values())), encoding="utf-8")

    core = json.loads(core_cache.read_text(encoding="utf-8")) if core_cache.exists() else {}
    rel = json.loads(rel_cache.read_text(encoding="utf-8")) if rel_cache.exists() else {}
    tree = json.loads(tree_cache.read_text(encoding="utf-8")) if tree_cache.exists() else {"tree": []}
    comm_list = json.loads(comm_cache.read_text(encoding="utf-8")) if comm_cache.exists() else []

    blobs = [x for x in tree.get("tree", []) if x.get("type") == "blob"]
    core_stars = int(core.get("stargazers_count") or 0)
    core_forks = int(core.get("forks_count") or 0)
    core_release = rel.get("tag_name") or "v0.18.0"
    core_pushed = core.get("pushed_at") or ""
    total_hex_files = sum(1 for b in blobs if b["path"].endswith(".hex"))
    total_hex_bytes = sum(int(b.get("size") or 0) for b in blobs if b["path"].endswith(".hex"))

    items: list[dict[str, Any]] = []

    # 1. Official core repo
    items.append({
        "id": "vercel-labs/zerolang",
        "name": "zerolang",
        "repo": "vercel-labs/zerolang",
        "owner": "vercel-labs",
        "kind": "repo",
        "url": "https://github.com/vercel-labs/zerolang",
        "githubUrl": "https://github.com/vercel-labs/zerolang",
        "homepage": SITE_URL,
        "description": "The toolchain for agent-written machine code — write x86-64, AArch64, or WebAssembly bytes directly and verify them without compiling or assembling.",
        "category": "Official & Core",
        "tags": ["official", "verifier", "x86-64", "arm64", "wasm"],
        "stars": core_stars,
        "forks": core_forks,
        "files": len(blobs),
        "hexFiles": total_hex_files,
        "routines": 0,
        "bytes": sum(int(b.get("size") or 0) for b in blobs),
        "language": "TypeScript",
        "license": "Apache-2.0",
        "createdAt": core.get("created_at") or "",
        "pushedAt": core_pushed,
        "official": True,
        "featured": True,
        "installCmd": "curl -fsSL https://zerolang.ai/install.sh | sh",
        "cloneCmd": "git clone https://github.com/vercel-labs/zerolang.git",
    })

    # 2. Verified community repos
    for r in comm_list:
        fn = r.get("full_name", "")
        key = fn.lower()
        if not fn or key in EXCLUDED_EXACT or key == "vercel-labs/zerolang":
            continue
        meta_ov = VERIFIED_COMMUNITY.get(key, {})
        lic = (r.get("license") or {}).get("spdx_id") if isinstance(r.get("license"), dict) else ""
        if lic in ("NOASSERTION", "Other", None):
            lic = ""
        items.append({
            "id": fn,
            "name": r.get("name") or fn.split("/")[-1],
            "repo": fn,
            "owner": (r.get("owner") or {}).get("login") or fn.split("/")[0],
            "kind": "repo",
            "url": r.get("html_url") or f"https://github.com/{fn}",
            "githubUrl": r.get("html_url") or f"https://github.com/{fn}",
            "homepage": r.get("homepage") or "",
            "description": (r.get("description") or "Community project built for Vercel Labs' zerolang.").strip(),
            "category": meta_ov.get("category") or "Community Projects",
            "tags": meta_ov.get("tags") or ["community", "zerolang"],
            "stars": int(r.get("stargazers_count") or 0),
            "forks": int(r.get("forks_count") or 0),
            "files": 0,
            "hexFiles": 0,
            "routines": 0,
            "bytes": 0,
            "language": r.get("language") or "Hex",
            "license": lic,
            "createdAt": r.get("created_at") or "",
            "pushedAt": r.get("pushed_at") or "",
            "official": False,
            "featured": bool(meta_ov.get("featured")),
            "installCmd": "",
            "cloneCmd": f"git clone https://github.com/{fn}.git",
        })

    # 3. Core toolchain modules
    for m in CORE_MODULES:
        st = prefix_stats(blobs, m["path"])
        if st["files"] == 0:
            continue
        items.append({
            "id": m["id"],
            "name": m["name"],
            "repo": "vercel-labs/zerolang",
            "owner": "zerolang",
            "kind": "module",
            "url": f"https://github.com/vercel-labs/zerolang/tree/main/{m['path']}",
            "githubUrl": f"https://github.com/vercel-labs/zerolang/tree/main/{m['path']}",
            "homepage": "",
            "description": m["desc"],
            "category": m["cat"],
            "tags": m["tags"],
            "stars": core_stars,
            "forks": 0,
            "files": st["files"],
            "hexFiles": st["hexFiles"],
            "routines": 0,
            "bytes": st["bytes"],
            "language": "C" if m["path"] == "native" else ("Markdown" if m["path"].startswith("skills/") else "TypeScript"),
            "license": "Apache-2.0",
            "createdAt": core.get("created_at") or "",
            "pushedAt": core_pushed,
            "official": True,
            "featured": bool(m.get("featured")),
            "installCmd": "zero mcp" if "mcp" in m["id"] else "",
            "cloneCmd": f"git clone https://github.com/vercel-labs/zerolang.git && ls zerolang/{m['path']}",
        })

    # 4. Catalog domains (25 domains, 168 routines)
    total_routines = 0
    for dom, (desc, tags, feat) in CATALOG_META.items():
        path = f"catalog/{dom}"
        st = prefix_stats(blobs, path)
        if st["files"] == 0:
            continue
        rnames = {b["path"].split("/")[2].split("@")[0] for b in blobs if b["path"].startswith(path + "/") and len(b["path"].split("/")) > 2 and "@" in b["path"].split("/")[2]}
        rcount = len(rnames)
        total_routines += rcount
        items.append({
            "id": f"zero/catalog/{dom}",
            "name": f"catalog/{dom}",
            "repo": "vercel-labs/zerolang",
            "owner": "catalog",
            "kind": "catalog",
            "url": f"https://github.com/vercel-labs/zerolang/tree/main/{path}",
            "githubUrl": f"https://github.com/vercel-labs/zerolang/tree/main/{path}",
            "homepage": f"https://zerolang.ai/docs/catalog",
            "description": desc,
            "category": "Catalog Routines",
            "tags": tags,
            "stars": core_stars,
            "forks": 0,
            "files": st["files"],
            "hexFiles": st["hexFiles"],
            "routines": rcount,
            "bytes": st["bytes"],
            "language": "Hex",
            "license": "Apache-2.0",
            "createdAt": core.get("created_at") or "",
            "pushedAt": core_pushed,
            "official": True,
            "featured": feat,
            "installCmd": "",
            "cloneCmd": f"git clone https://github.com/vercel-labs/zerolang.git && ls zerolang/{path}",
        })

    # 5. Examples (27 standalone .hex programs)
    for ex, (desc, tags, feat) in EXAMPLE_HIGHLIGHTS.items():
        path = f"examples/{ex}"
        st = prefix_stats(blobs, path)
        if st["files"] == 0:
            continue
        items.append({
            "id": f"zero/examples/{ex}",
            "name": f"examples/{ex}",
            "repo": "vercel-labs/zerolang",
            "owner": "examples",
            "kind": "example",
            "url": f"https://github.com/vercel-labs/zerolang/tree/main/{path}",
            "githubUrl": f"https://github.com/vercel-labs/zerolang/tree/main/{path}",
            "homepage": "https://zerolang.ai/docs/examples",
            "description": desc,
            "category": "Examples & Coreutils",
            "tags": tags,
            "stars": core_stars,
            "forks": 0,
            "files": st["files"],
            "hexFiles": st["hexFiles"],
            "routines": 0,
            "bytes": st["bytes"],
            "language": "Hex",
            "license": "Apache-2.0",
            "createdAt": core.get("created_at") or "",
            "pushedAt": core_pushed,
            "official": True,
            "featured": feat,
            "installCmd": f"zero pack --file examples/dirname/src/x86_64/dirname.hex --out ./dirname --executable" if ex == "dirname" else "",
            "cloneCmd": f"git clone https://github.com/vercel-labs/zerolang.git && ls zerolang/{path}",
        })

    # 6. Official Documentation
    for d in DOC_ENTRIES:
        gh_kind = "blob" if d["path"].endswith(".mdx") else "tree"
        st = prefix_stats(blobs, d["path"])
        items.append({
            "id": d["id"],
            "name": d["name"],
            "repo": "vercel-labs/zerolang",
            "owner": "docs",
            "kind": "docs",
            "url": d["url"],
            "githubUrl": f"https://github.com/vercel-labs/zerolang/{gh_kind}/main/{d['path']}",
            "homepage": d["url"],
            "description": d["desc"],
            "category": "Docs & References",
            "tags": d["tags"],
            "stars": core_stars,
            "forks": 0,
            "files": st["files"],
            "hexFiles": 0,
            "routines": 0,
            "bytes": st["bytes"],
            "language": "MDX",
            "license": "Apache-2.0",
            "createdAt": core.get("created_at") or "",
            "pushedAt": core_pushed,
            "official": True,
            "featured": False,
            "installCmd": "",
            "cloneCmd": "",
        })

    # Charts data
    subsystem_sizes = [
        {"label": "Core Toolchain (src/)", "bytes": prefix_stats(blobs, "src")["bytes"], "files": prefix_stats(blobs, "src")["files"]},
        {"label": "Verified Catalog (catalog/)", "bytes": prefix_stats(blobs, "catalog")["bytes"], "files": prefix_stats(blobs, "catalog")["files"]},
        {"label": "Docs Site (docs/)", "bytes": prefix_stats(blobs, "docs")["bytes"], "files": prefix_stats(blobs, "docs")["files"]},
        {"label": "Example Programs (examples/)", "bytes": prefix_stats(blobs, "examples")["bytes"], "files": prefix_stats(blobs, "examples")["files"]},
        {"label": "Native Sandbox (native/)", "bytes": prefix_stats(blobs, "native")["bytes"], "files": prefix_stats(blobs, "native")["files"]},
        {"label": "Benchmarks (bench/)", "bytes": prefix_stats(blobs, "bench")["bytes"], "files": prefix_stats(blobs, "bench")["files"]},
        {"label": "Packages (packages/)", "bytes": prefix_stats(blobs, "packages")["bytes"], "files": prefix_stats(blobs, "packages")["files"]},
        {"label": "Official Skills (skills/)", "bytes": prefix_stats(blobs, "skills")["bytes"], "files": prefix_stats(blobs, "skills")["files"]},
    ]

    top_catalog = sorted(
        [
            {
                "label": dom,
                "routines": len({b["path"].split("/")[2].split("@")[0] for b in blobs if b["path"].startswith(f"catalog/{dom}/") and len(b["path"].split("/")) > 2 and "@" in b["path"].split("/")[2]}),
                "bytes": prefix_stats(blobs, f"catalog/{dom}")["bytes"],
            }
            for dom in CATALOG_META
        ],
        key=lambda x: (-x["routines"], -x["bytes"]),
    )[:10]

    cat_counts = Counter(x["category"] for x in items)
    repo_count = sum(1 for x in items if x["kind"] == "repo")
    community_count = sum(1 for x in items if x["kind"] == "repo" and not x["official"])

    # Sort items nicely
    items.sort(key=lambda x: (
        0 if x["id"] == "vercel-labs/zerolang" else 1,
        0 if x["kind"] == "repo" else 1,
        0 if x["featured"] else 1,
        -x["stars"],
        -x["routines"],
        -x["hexFiles"],
        x["name"].lower(),
    ))

    meta = {
        "updatedAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "coreRelease": core_release,
        "coreStars": core_stars,
        "coreForks": core_forks,
        "totalRepos": repo_count,
        "communityRepos": community_count,
        "totalEntries": len(items),
        "featuredCount": sum(1 for x in items if x["featured"]),
        "totalHexFiles": total_hex_files,
        "totalHexBytes": total_hex_bytes,
        "totalCatalogRoutines": total_routines,
        "catalogDomains": len(CATALOG_META),
        "examplePrograms": len(EXAMPLE_HIGHLIGHTS),
        "categories": [{"name": c, "count": cat_counts[c]} for c in CATEGORY_ORDER if cat_counts[c] > 0],
        "subsystemSizes": subsystem_sizes,
        "topCatalog": top_catalog,
    }

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    SITE_DIR.mkdir(parents=True, exist_ok=True)

    featured = [x for x in items if x["featured"]]
    payload = {"meta": meta, "items": items}
    (DATA_DIR / "repos.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    (DATA_DIR / "featured.json").write_text(json.dumps(featured, indent=2), encoding="utf-8")
    (SITE_DIR / "data.json").write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    (ROOT / "README.md").write_text(generate_readme(meta, items, featured), encoding="utf-8")

    print(
        f"Built Awesome Zerolang: {len(items)} entries ({repo_count} repos, {community_count} community), "
        f"{total_hex_files} .hex files ({fmt_bytes(total_hex_bytes)}), {total_routines} catalog routines, "
        f"{len(EXAMPLE_HIGHLIGHTS)} examples, core {core_release} ({core_stars:,} stars).",
        file=sys.stderr,
    )


def generate_readme(meta: dict[str, Any], items: list[dict[str, Any]], featured: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    lines.append('<div align="center">')
    lines.append("")
    lines.append('<img src="site/favicon.svg" alt="Awesome Zerolang" width="88" height="88">')
    lines.append("")
    lines.append('# Awesome Zerolang [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)')
    lines.append("")
    lines.append('**A curated index and interactive website for [zerolang](https://github.com/vercel-labs/zerolang) by Vercel Labs**<br><sub>The toolchain for agent-written machine code — x86-64, AArch64, and WebAssembly bytes verified directly without compiling or assembling.</sub>')
    lines.append("")
    lines.append(
        f'[![Live Website](https://img.shields.io/badge/Live%20Website-Explore%20Directory-059669?style=for-the-badge&logo=githubpages&logoColor=white)]({AWESOME_SITE_URL}) '
        f'[![Submit a Repo](https://img.shields.io/badge/Submit%20a%20Repo-Get%20Listed-09090b?style=for-the-badge&logo=github&logoColor=white)]({AWESOME_REPO_URL}/issues/new?template=submit-project.yml)'
    )
    lines.append("")
    lines.append(
        f'![Core Stars](https://img.shields.io/badge/core%20stars-{fmt_num(meta["coreStars"])}-059669?style=flat-square) '
        f'![Community Repos](https://img.shields.io/badge/community%20repos-{meta["communityRepos"]}-10b981?style=flat-square) '
        f'![Catalog Routines](https://img.shields.io/badge/catalog-{meta["totalCatalogRoutines"]}-18181b?style=flat-square) '
        f'![Hex Files](https://img.shields.io/badge/.hex%20files-{meta["totalHexFiles"]}-27272a?style=flat-square) '
        f'![Release](https://img.shields.io/badge/release-{meta["coreRelease"]}-3f3f46?style=flat-square) '
        f'![License](https://img.shields.io/badge/license-MIT-52525b?style=flat-square)'
    )
    lines.append("")
    lines.append(
        f'[**Browse Website**]({AWESOME_SITE_URL}) · '
        '[Featured](#featured-spotlight) · '
        '[Categories](#contents) · '
        '[Install](#installation) · '
        f'[Official Docs]({SITE_URL}/docs) · '
        f'[Core Repo]({REPO_URL})'
    )
    lines.append("")
    lines.append("</div>")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Ecosystem Snapshot")
    lines.append("")
    lines.append(
        "> **zerolang** is a toolchain and set of conventions for **agent-written machine code**, not a programming language. "
        "Describe behavior in `intent.md`, author x86-64, AArch64, or WebAssembly bytes directly in `.hex`, and let `zero` verify them with dual in-process decoders, CFG/bounds/syscall checks, sandboxed execution (`guest-exec`), fuzzing, and 7 read-only MCP tools."
    )
    lines.append("")
    lines.append("| Core Stars | Verified Repos | Catalog Routines | `.hex` Files | Examples | Release |")
    lines.append("|:---:|:---:|:---:|:---:|:---:|:---:|")
    lines.append(
        f'| **{fmt_num(meta["coreStars"])}** | **{meta["totalRepos"]}** | **{meta["totalCatalogRoutines"]}** '
        f'| **{meta["totalHexFiles"]}** | **{meta["examplePrograms"]}** | **`{meta["coreRelease"]}`** |'
    )
    lines.append("")
    lines.append("## Installation")
    lines.append("")
    lines.append("```sh")
    lines.append("curl -fsSL https://zerolang.ai/install.sh | sh")
    lines.append("zero pack --file examples/dirname/src/x86_64/dirname.hex --out ./dirname --executable")
    lines.append("./dirname a/b/c   # -> a/b")
    lines.append("```")
    lines.append("")
    lines.append("## Featured Spotlight")
    lines.append("")
    lines.append("| Project / Module | Category | Kind | Metric | Description |")
    lines.append("|---|---|---|---:|---|")
    for x in featured[:18]:
        badge = " `official`" if x["official"] else ""
        metric = (
            f"★ {fmt_num(x['stars'])}" if x["kind"] == "repo"
            else (f"{x['routines']} routines" if x["routines"] > 0
                  else (f"{x['hexFiles']} `.hex`" if x["hexFiles"] > 0 else f"{x['files']} {'file' if x['files'] == 1 else 'files'}"))
        )
        lines.append(f'| **[{x["name"]}]({x["url"]})**{badge} | {x["category"]} | `{x["kind"]}` | {metric} | {x["description"]} |')
    lines.append("")
    lines.append("## Contents")
    lines.append("")
    toc = []
    for c in meta["categories"]:
        slug = re.sub(r"[^a-z0-9]+", "-", c["name"].lower()).strip("-")
        toc.append(f'[{c["name"]}](#{slug}) ({c["count"]})')
    lines.append(" · ".join(toc))
    lines.append("")

    for c in meta["categories"]:
        cname = c["name"]
        cat_items = [x for x in items if x["category"] == cname]
        lines.append(f"## {cname}")
        lines.append("")
        for x in cat_items:
            off = " `official`" if x["official"] else ""
            bits = []
            if x["kind"] == "repo" and x["stars"] > 0:
                bits.append(f"★ {fmt_num(x['stars'])}")
            if x["routines"] > 0:
                bits.append(f"`{x['routines']} routines`")
            if x["hexFiles"] > 0:
                bits.append(f"`{x['hexFiles']} .hex`")
            elif x["files"] > 0 and x["kind"] != "repo":
                bits.append(f"`{x['files']} {'file' if x['files'] == 1 else 'files'}`")
            suffix = (" · " + " · ".join(bits)) if bits else ""
            lines.append(f'- **[{x["name"]}]({x["url"]})**{off} — {x["description"]}{suffix}')
        lines.append("")

    lines.append("## How to Get Your Repo Added")
    lines.append("")
    lines.append("1. Add the **`zerolang`** topic to your public GitHub repository for automatic daily discovery (`06:00 UTC`).")
    lines.append(f"2. Or [open a submission issue]({AWESOME_REPO_URL}/issues/new?template=submit-project.yml) to be listed and reviewed for Featured Spotlight.")
    lines.append("")
    lines.append("## License")
    lines.append("")
    lines.append("[MIT](LICENSE) — Independent community index, not affiliated with Vercel Labs.")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
