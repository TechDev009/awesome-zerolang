(() => {
  "use strict";

  const PAGE_SIZE = 48;

  const SNIPPETS = {
    dirname: {
      caption: "Static PIE ELF64 · 176 B header + 410 B x86-64 code · zero compiler (examples/dirname/src/x86_64/dirname.hex)",
      url: "https://github.com/vercel-labs/zerolang/blob/main/examples/dirname/src/x86_64/dirname.hex",
      raw: `; dirname — strip last component from file name (586 bytes total)
0000: 7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00  ; e_ident: ELF64 LSB v1
0010: 03 00 3e 00 01 00 00 00                          ; ET_DYN, EM_X86_64
0018: b0 00 00 00 00 00 00 00                          ; e_entry = 0x00b0
0040: 01 00 00 00 05 00 00 00                          ; PT_LOAD (PF_R | PF_X)
0078: 51 e5 74 64 06 00 00 00                          ; PT_GNU_STACK (PF_R | PF_W)
; === Code (entry 0x00b0) ===
00b0: 5b                            ; pop rbx          ; argc
00b1: 4c 8d 64 24 08                ; lea r12, [rsp+8] ; &argv[1]
00b6: 48 83 ec 40                   ; sub rsp, 64
00ba: 49 89 e7                      ; mov r15, rsp
00bd: 41 c6 07 0a                   ; mov byte [r15], '\\n'
00c1: 41 c6 47 01 2e                ; mov byte [r15+1], '.'`,
    },
    workflow: {
      caption: "Install zero, pack & verify static PIE binaries, fuzz deterministically",
      url: "https://github.com/vercel-labs/zerolang#run-a-program",
      raw: `# Install signed zero binary
curl -fsSL https://zerolang.ai/install.sh | sh

# Pack 586-byte dirname.hex directly into an ELF64 executable
out=$(mktemp -d)
zero pack --file examples/dirname/src/x86_64/dirname.hex --out "$out/dirname" --executable
"$out/dirname" a/b/c   # -> a/b

# Verify whole project (dual decoders, CFG, bounds, syscall policy) & fuzz
zero verify --project examples/dirname
zero fuzz --project examples/dirname`,
    },
    mcp: {
      caption: "Read-only stdio JSON-RPC MCP server exposing 7 tools to coding agents",
      url: "https://zerolang.ai/docs/cli/mcp",
      raw: `{
  "mcpServers": {
    "zero": {
      "command": "zero",
      "args": ["mcp"]
    }
  }
}
// Exposes: zero_verify, zero_prove, zero_test, zero_lint,
//          zero_offset_propose, zero_hex_index_search, zero_hex_index_slice`,
    },
  };

  const state = {
    meta: null,
    items: [],
    scope: "all",
    category: "All",
    quick: "all",
    query: "",
    sort: "relevance",
    view: "grid",
    limit: PAGE_SIZE,
    snippet: "dirname",
    persona: "sharer",
    activeItem: null,
    filtered: [],
  };

  const els = {
    statStars: document.getElementById("stat-stars"),
    statForks: document.getElementById("stat-forks"),
    statRepos: document.getElementById("stat-repos"),
    statCommunity: document.getElementById("stat-community"),
    statRoutines: document.getElementById("stat-routines"),
    statDomains: document.getElementById("stat-domains"),
    statHex: document.getElementById("stat-hex"),
    statExamples: document.getElementById("stat-examples"),
    heroRelease: document.getElementById("hero-release"),
    codeSnippet: document.getElementById("code-snippet"),
    codeCaption: document.getElementById("code-caption"),
    codeSourceLink: document.getElementById("code-source-link"),
    copySnippetBtn: document.getElementById("copy-snippet-btn"),
    spotlightGrid: document.getElementById("spotlight-grid"),
    reposGrid: document.getElementById("repos-grid"),
    breakdownSubsystems: document.getElementById("breakdown-subsystems"),
    chartSubsystemsTotal: document.getElementById("chart-subsystems-total"),
    chartTopCatalog: document.getElementById("chart-top-catalog"),
    breakdownCats: document.getElementById("breakdown-categories"),
    scopeAllCount: document.getElementById("scope-all-count"),
    searchInput: document.getElementById("search-input"),
    searchClear: document.getElementById("search-clear"),
    sortSelect: document.getElementById("sort-select"),
    categoryPills: document.getElementById("category-pills"),
    surpriseBtn: document.getElementById("surprise-btn"),
    resultsCount: document.getElementById("results-count"),
    resetFilters: document.getElementById("reset-filters"),
    emptyReset: document.getElementById("empty-reset"),
    emptyState: document.getElementById("empty-state"),
    repoGrid: document.getElementById("repo-grid"),
    repoTableWrap: document.getElementById("repo-table-wrap"),
    repoTableBody: document.getElementById("repo-table-body"),
    loadMoreWrap: document.getElementById("load-more-wrap"),
    loadMoreBtn: document.getElementById("load-more-btn"),
    dialog: document.getElementById("repo-dialog"),
    dialogOwner: document.getElementById("dialog-owner"),
    dialogTitle: document.getElementById("dialog-title"),
    dialogDesc: document.getElementById("dialog-desc"),
    dialogBadges: document.getElementById("dialog-badges"),
    dialogMetrics: document.getElementById("dialog-metrics"),
    dialogCmdBox: document.getElementById("dialog-cmd-box"),
    dialogCmdLabel: document.getElementById("dialog-cmd-label"),
    dialogCmd: document.getElementById("dialog-cmd"),
    dialogCopyCmd: document.getElementById("dialog-copy-cmd"),
    dialogGhLink: document.getElementById("dialog-gh-link"),
    dialogHomeLink: document.getElementById("dialog-home-link"),
    shareCanvas: document.getElementById("share-canvas"),
    shareText: document.getElementById("share-text"),
    shareXBtn: document.getElementById("share-x-btn"),
    shareCopyImg: document.getElementById("share-copy-img"),
    shareDlImg: document.getElementById("share-dl-img"),
    shareCopyLink: document.getElementById("share-copy-link"),
    themeToggle: document.getElementById("theme-toggle"),
    toast: document.getElementById("toast"),
  };

  const fmtNum = (n) => new Intl.NumberFormat("en-US").format(n || 0);
  const fmtBytes = (b) => {
    if (!b) return "—";
    if (b >= 1_048_576) return `${(b / 1_048_576).toFixed(1)} MB`;
    if (b >= 1024) return `${(b / 1024).toFixed(1)} KB`;
    return `${b} B`;
  };
  const esc = (s) => {
    const div = document.createElement("div");
    div.textContent = s == null ? "" : String(s);
    return div.innerHTML;
  };

  let toastTimer = null;
  function showToast(msg) {
    els.toast.textContent = msg;
    els.toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { els.toast.hidden = true; }, 1900);
  }

  async function copyText(text, label = "Copied to clipboard") {
    try {
      await navigator.clipboard.writeText(text);
      showToast(label);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.append(ta); ta.select(); document.execCommand("copy"); ta.remove();
      showToast(label);
    }
  }

  function highlightHex(raw) {
    return raw
      .split("\n")
      .map((line) => {
        const s = esc(line);
        const trimmed = s.trimStart();
        if (trimmed.startsWith(";") || trimmed.startsWith("# ") || trimmed.startsWith("//")) {
          return `<span class="tok-com">${s}</span>`;
        }
        const semi = s.indexOf(";");
        if (semi > 0) {
          const left = s.slice(0, semi).replace(/^([0-9a-f]{4}:)/, '<span class="tok-addr">$1</span>');
          const right = `<span class="tok-com">${s.slice(semi)}</span>`;
          return left + right;
        }
        return s.replace(/("[^"]*")/g, '<span class="tok-str">$1</span>').replace(/\b(zero|curl|pack|verify|fuzz)\b/g, '<span class="tok-kw">$1</span>');
      })
      .join("\n");
  }

  function renderSnippet(key) {
    const s = SNIPPETS[key] || SNIPPETS.dirname;
    state.snippet = key;
    els.codeSnippet.innerHTML = highlightHex(s.raw);
    els.codeCaption.textContent = s.caption;
    els.codeSourceLink.href = s.url;
    document.querySelectorAll(".code-tab").forEach((btn) => {
      const active = btn.dataset.snippet === key;
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-selected", String(active));
    });
  }

  // Theme toggle (two-state per Modern Web Guidance)
  const themeMeta = document.querySelector('meta[name="color-scheme"]');
  const sysDarkMQ = window.matchMedia("(prefers-color-scheme: dark)");
  const getRenderedScheme = () => (themeMeta.content === "light" || themeMeta.content === "dark" ? themeMeta.content : sysDarkMQ.matches ? "dark" : "light");

  els.themeToggle.addEventListener("click", () => {
    const target = getRenderedScheme() === "dark" ? "light" : "dark";
    const sys = sysDarkMQ.matches ? "dark" : "light";
    try {
      if (target === sys) { localStorage.removeItem("color-scheme"); themeMeta.content = "light dark"; }
      else { localStorage.setItem("color-scheme", target); themeMeta.content = target; }
    } catch { themeMeta.content = target === sys ? "light dark" : target; }
  });
  window.addEventListener("storage", (e) => {
    if (e.key === "color-scheme") themeMeta.content = e.newValue === "light" || e.newValue === "dark" ? e.newValue : "light dark";
  });

  // Safari fallback for <dialog closedby="any">
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    els.dialog.addEventListener("click", (event) => {
      if (event.target !== els.dialog) return;
      const r = els.dialog.getBoundingClientRect();
      if (!(r.top <= event.clientY && event.clientY <= r.top + r.height && r.left <= event.clientX && event.clientX <= r.left + r.width)) {
        els.dialog.close();
      }
    });
  }

  // Charts
  function renderSubsystemBars(subsystems) {
    const maxB = Math.max(...subsystems.map((d) => d.bytes), 1);
    const totalB = subsystems.reduce((s, d) => s + d.bytes, 0);
    els.chartSubsystemsTotal.textContent = `${fmtBytes(totalB)} tracked`;
    els.breakdownSubsystems.innerHTML = subsystems.map((d) => `
      <div class="bar-row">
        <span class="bar-label">${esc(d.label)}</span>
        <span class="bar-val">${fmtBytes(d.bytes)} · ${fmtNum(d.files)} ${d.files === 1 ? "file" : "files"}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${Math.max(2, (d.bytes / maxB) * 100).toFixed(1)}%"></div></div>
      </div>`).join("");
  }

  function renderTopCatalogChart(domains) {
    const width = 540, height = 225, padL = 10, padR = 10, padT = 22, padB = 42;
    const innerW = width - padL - padR, innerH = height - padT - padB;
    const maxV = Math.max(...domains.map((d) => d.routines), 1);
    const gap = 8, barW = innerW / domains.length - gap;
    const bars = domains.map((d, i) => {
      const h = Math.max(8, (d.routines / maxV) * innerH);
      const x = padL + i * (innerW / domains.length) + gap / 2;
      const y = padT + innerH - h;
      return `<g>
        <rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${barW.toFixed(1)}" height="${h.toFixed(1)}" rx="5" fill="url(#cat-bar-grad)" opacity="${(0.55 + (1 - i / domains.length) * 0.45).toFixed(2)}">
          <title>catalog/${esc(d.label)}: ${d.routines} routines (${fmtBytes(d.bytes)})</title>
        </rect>
        <text x="${(x + barW / 2).toFixed(1)}" y="${(y - 6).toFixed(1)}" text-anchor="middle" font-size="10" fill="var(--muted)" font-family="var(--font-mono)">${d.routines}</text>
        <text x="${(x + barW / 2).toFixed(1)}" y="${height - 20}" text-anchor="middle" font-size="9.5" fill="var(--ink)" font-family="var(--font-mono)">${esc(d.label.slice(0, 7))}</text>
      </g>`;
    }).join("");
    els.chartTopCatalog.innerHTML = `<svg viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" aria-hidden="true">
      <defs><linearGradient id="cat-bar-grad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--accent)"/><stop offset="100%" stop-color="var(--accent-2)"/></linearGradient></defs>
      <line x1="${padL}" y1="${padT + innerH}" x2="${width - padR}" y2="${padT + innerH}" stroke="var(--line-strong)" stroke-width="1"/>
      ${bars}
    </svg>`;
  }

  function renderCategoryBars(cats) {
    const maxC = Math.max(...cats.map((c) => c.count), 1);
    els.breakdownCats.innerHTML = cats.map((c) => `
      <button type="button" class="bar-row" data-jump-cat="${esc(c.name)}">
        <span class="bar-label">${esc(c.name)}</span>
        <span class="bar-val">${c.count}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${Math.max(4, (c.count / maxC) * 100).toFixed(1)}%"></div></div>
      </button>`).join("");
  }

  function starSvg() {
    return `<svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>`;
  }

  function createCard(x) {
    const art = document.createElement("article");
    art.className = `repo-card${x.featured ? " is-featured" : ""}`;
    const offTag = x.official ? `<span class="badge badge-official">official</span>` : "";
    const kindTag = `<span class="badge badge-kind">${esc(x.kind)}</span>`;
    const extraTags = (x.tags || []).filter((t) => t !== "official" && t !== x.kind).slice(0, 2).map((t) => `<span class="badge">#${esc(t)}</span>`).join("");
    const metricBadge = x.kind === "repo"
      ? `<span class="card-stars" aria-label="${fmtNum(x.stars)} stars">${starSvg()}${fmtNum(x.stars)}</span>`
      : `<span class="badge">${esc(x.language)}</span>`;
    const footRight = x.routines > 0
      ? `${x.routines} routines`
      : x.hexFiles > 0
        ? `${x.hexFiles} .hex`
        : x.files > 0
          ? `${x.files} ${x.files === 1 ? "file" : "files"}`
          : esc(x.license || "Community");

    art.innerHTML = `
      <div class="card-head">
        <div class="card-title-wrap">
          <span class="card-owner">${esc(x.owner)}/</span>
          <h3 class="card-title"><button type="button" class="card-open" data-open="${esc(x.id)}">${esc(x.name)}</button></h3>
        </div>
        ${metricBadge}
      </div>
      <p class="card-desc">${esc(x.description)}</p>
      <div class="card-tags">${offTag}${kindTag}${extraTags}</div>
      <div class="card-foot">
        <span>${esc(x.category)}</span>
        <span>${footRight}</span>
      </div>`;
    return art;
  }

  function renderTableRow(x) {
    const tr = document.createElement("tr");
    const metric = x.routines > 0 ? `${x.routines} routines` : x.hexFiles > 0 ? `${x.hexFiles} .hex` : x.files > 0 ? `${x.files} ${x.files === 1 ? "file" : "files"}` : "—";
    tr.innerHTML = `
      <td><button type="button" class="card-open" data-open="${esc(x.id)}"><strong>${esc(x.name)}</strong></button><div class="card-owner">${esc(x.owner)}</div></td>
      <td><span class="badge badge-kind">${esc(x.kind)}</span></td>
      <td>${esc(x.category)}</td>
      <td class="num">${metric}</td>
      <td class="num">${fmtBytes(x.bytes)}</td>
      <td class="num">${x.kind === "repo" ? fmtNum(x.stars) : "—"}</td>`;
    return tr;
  }

  function applyFilters() {
    const q = state.query.trim().toLowerCase();
    const list = state.items.filter((x) => {
      if (state.scope === "repo" && x.kind !== "repo") return false;
      if (state.scope === "catalog" && x.kind !== "catalog") return false;
      if (state.scope === "example" && x.kind !== "example") return false;
      if (state.category !== "All" && x.category !== state.category) return false;
      if (state.quick === "featured" && !x.featured) return false;
      if (state.quick === "community" && x.official) return false;
      if (state.quick === "wasm" && !`${x.name} ${x.description} ${(x.tags || []).join(" ")}`.toLowerCase().includes("wasm")) return false;
      if (q) {
        const hay = `${x.name} ${x.owner} ${x.id} ${x.description} ${x.category} ${(x.tags || []).join(" ")}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    list.sort((a, b) => {
      switch (state.sort) {
        case "stars": return (b.stars || 0) - (a.stars || 0) || a.name.localeCompare(b.name);
        case "routines": return (b.routines || 0) - (a.routines || 0) || (b.hexFiles || 0) - (a.hexFiles || 0);
        case "bytes": return (b.bytes || 0) - (a.bytes || 0) || a.name.localeCompare(b.name);
        case "name": return a.name.localeCompare(b.name);
        default:
          return (
            (a.id === "vercel-labs/zerolang" ? 0 : 1) - (b.id === "vercel-labs/zerolang" ? 0 : 1) ||
            (a.kind === "repo" ? 0 : 1) - (b.kind === "repo" ? 0 : 1) ||
            (a.featured ? 0 : 1) - (b.featured ? 0 : 1) ||
            (b.stars || 0) - (a.stars || 0) ||
            (b.routines || 0) - (a.routines || 0) ||
            a.name.localeCompare(b.name)
          );
      }
    });

    state.filtered = list;
    renderDirectory();
  }

  function renderDirectory() {
    const list = state.filtered;
    const shown = list.slice(0, state.limit);
    const hasFilters = state.scope !== "all" || state.category !== "All" || state.quick !== "all" || state.query.trim() !== "";
    els.resetFilters.hidden = !hasFilters;
    els.resultsCount.textContent = `Showing ${shown.length} of ${list.length} entries`;

    if (list.length === 0) {
      els.repoGrid.hidden = true; els.repoTableWrap.hidden = true;
      els.emptyState.hidden = false; els.loadMoreWrap.hidden = true;
      return;
    }
    els.emptyState.hidden = true;
    els.loadMoreWrap.hidden = shown.length >= list.length;

    if (state.view === "table") {
      els.repoGrid.hidden = true; els.repoTableWrap.hidden = false;
      els.repoTableBody.replaceChildren(...shown.map(renderTableRow));
    } else {
      els.repoTableWrap.hidden = true; els.repoGrid.hidden = false;
      els.repoGrid.replaceChildren(...shown.map(createCard));
    }
  }

  function syncControlStates() {
    document.querySelectorAll(".seg-btn").forEach((b) => { const a = b.dataset.scope === state.scope; b.classList.toggle("active", a); b.setAttribute("aria-pressed", String(a)); });
    document.querySelectorAll(".cat-pill").forEach((b) => { const a = b.dataset.cat === state.category; b.classList.toggle("active", a); b.setAttribute("aria-pressed", String(a)); });
    document.querySelectorAll(".q-pill").forEach((b) => { const a = b.dataset.quick === state.quick; b.classList.toggle("active", a); b.setAttribute("aria-pressed", String(a)); });
  }

  function resetAllFilters() {
    state.scope = "all"; state.category = "All"; state.quick = "all"; state.query = ""; state.limit = PAGE_SIZE;
    els.searchInput.value = ""; els.searchClear.hidden = true;
    syncControlStates(); applyFilters();
  }

  // Share Card Canvas
  function drawShareCard(x) {
    const ctx = els.shareCanvas.getContext("2d");
    const W = 1200, H = 630;
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#050708"); bg.addColorStop(0.6, "#090d0c"); bg.addColorStop(1, "#0b1a16");
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    const g1 = ctx.createRadialGradient(220, 120, 20, 220, 120, 460);
    g1.addColorStop(0, "rgba(52, 211, 153, 0.22)"); g1.addColorStop(1, "rgba(52, 211, 153, 0)");
    ctx.fillStyle = g1; ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(52, 211, 153, 0.35)"; ctx.lineWidth = 3; ctx.strokeRect(28, 28, W - 56, H - 56);
    ctx.fillStyle = "#34d399"; ctx.font = '600 22px "JetBrains Mono", monospace';
    ctx.fillText("AWESOME ZEROLANG  ·  VERCEL LABS ECOSYSTEM", 72, 92);
    ctx.fillStyle = "#2dd4bf"; ctx.font = '600 20px "JetBrains Mono", monospace';
    ctx.fillText("zerolang.ai", W - 205, 92);

    const badge = (x.official ? "OFFICIAL " : "COMMUNITY ") + x.kind.toUpperCase();
    ctx.fillStyle = "rgba(52, 211, 153, 0.14)";
    ctx.fillRect(72, 120, Math.max(170, badge.length * 13.5 + 34), 38);
    ctx.fillStyle = "#d1fae5"; ctx.font = '600 18px "JetBrains Mono", monospace';
    ctx.fillText(badge, 89, 146);

    ctx.fillStyle = "#f8faf9"; ctx.font = '700 58px "Space Grotesk", sans-serif';
    ctx.fillText(x.name.slice(0, 28), 72, 232);
    ctx.fillStyle = "#8e9a95"; ctx.font = '500 24px "JetBrains Mono", monospace';
    ctx.fillText(`${x.owner}  ·  ${x.category}`, 72, 276);

    ctx.fillStyle = "#cbd5d1"; ctx.font = '400 27px "Instrument Sans", sans-serif';
    const words = x.description.split(/\s+/);
    let line = "", y = 344, n = 0;
    for (const w of words) {
      const t = line ? `${line} ${w}` : w;
      if (ctx.measureText(t).width > W - 150) { ctx.fillText(line, 72, y); line = w; y += 38; if (++n >= 3) break; }
      else line = t;
    }
    if (line && n < 3) ctx.fillText(line, 72, y);

    const stats = [];
    if (x.kind === "repo") stats.push(["STARS", fmtNum(x.stars)]);
    if (x.routines > 0) stats.push(["ROUTINES", String(x.routines)]);
    if (x.hexFiles > 0) stats.push([".HEX FILES", fmtNum(x.hexFiles)]);
    if (x.bytes > 0) stats.push(["SIZE", fmtBytes(x.bytes)]);
    stats.push(["LICENSE", x.license || "Apache-2.0"]);

    let sx = 72;
    for (const [lbl, val] of stats.slice(0, 4)) {
      ctx.fillStyle = "rgba(15, 19, 22, 0.9)"; ctx.fillRect(sx, 496, 210, 74);
      ctx.strokeStyle = "rgba(148, 163, 158, 0.25)"; ctx.lineWidth = 1.5; ctx.strokeRect(sx, 496, 210, 74);
      ctx.fillStyle = "#8e9a95"; ctx.font = '600 14px "JetBrains Mono", monospace'; ctx.fillText(lbl, sx + 18, 524);
      ctx.fillStyle = "#34d399"; ctx.font = '700 28px "Space Grotesk", sans-serif'; ctx.fillText(val, sx + 18, 556);
      sx += 230;
    }
  }

  function updateShareText() {
    const x = state.activeItem; if (!x) return;
    const msg = state.persona === "creator"
      ? `I built ${x.name} for zerolang (Vercel Labs) — ${x.description}\n\n${x.url}`
      : `Exploring ${x.name} in the zerolang ecosystem (agent-written machine code) — ${x.description}\n\n${x.url}`;
    els.shareText.value = msg;
    els.shareXBtn.href = `https://twitter.com/intent/tweet?text=${encodeURIComponent(msg)}`;
  }

  function openDialog(id) {
    const x = state.items.find((it) => it.id === id); if (!x) return;
    state.activeItem = x;
    els.dialogOwner.textContent = `${x.owner} / ${x.repo}`;
    els.dialogTitle.textContent = x.name;
    els.dialogDesc.textContent = x.description;

    const badges = [];
    if (x.official) badges.push(`<span class="badge badge-official">official</span>`);
    badges.push(`<span class="badge badge-kind">${esc(x.kind)}</span>`);
    badges.push(`<span class="badge">${esc(x.category)}</span>`);
    (x.tags || []).slice(0, 4).forEach((t) => badges.push(`<span class="badge">#${esc(t)}</span>`));
    els.dialogBadges.innerHTML = badges.join("");

    const metrics = [["Language", x.language || "Hex"], ["License", x.license || "—"]];
    if (x.kind === "repo") { metrics.push(["Stars", fmtNum(x.stars)]); metrics.push(["Forks", fmtNum(x.forks)]); }
    if (x.routines > 0) metrics.push(["Routines", String(x.routines)]);
    if (x.hexFiles > 0) metrics.push([".hex Files", fmtNum(x.hexFiles)]);
    if (x.bytes > 0) metrics.push(["Size", fmtBytes(x.bytes)]);
    els.dialogMetrics.innerHTML = metrics.slice(0, 4).map(([k, v]) => `<div class="metric-item"><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("");

    const cmd = x.installCmd || x.cloneCmd || "";
    if (cmd) { els.dialogCmdBox.hidden = false; els.dialogCmdLabel.textContent = x.installCmd ? "Install / run" : "Inspect source"; els.dialogCmd.textContent = cmd; }
    else els.dialogCmdBox.hidden = true;

    els.dialogGhLink.href = x.githubUrl || x.url;
    if (x.homepage && x.homepage !== x.githubUrl) { els.dialogHomeLink.hidden = false; els.dialogHomeLink.href = x.homepage; }
    else els.dialogHomeLink.hidden = true;

    drawShareCard(x); updateShareText(); els.dialog.showModal();
  }

  // Events
  document.querySelectorAll(".code-tab").forEach((b) => b.addEventListener("click", () => renderSnippet(b.dataset.snippet)));
  els.copySnippetBtn.addEventListener("click", () => copyText(SNIPPETS[state.snippet].raw, "Snippet copied"));
  document.addEventListener("click", (e) => {
    const ob = e.target.closest("[data-open]"); if (ob) return openDialog(ob.dataset.open);
    const cb = e.target.closest(".copy-btn"); if (cb) return copyText(cb.dataset.copy, "Copied command");
    const jc = e.target.closest("[data-jump-cat]");
    if (jc) {
      state.category = jc.dataset.jumpCat; state.scope = "all"; state.limit = PAGE_SIZE;
      syncControlStates(); applyFilters();
      document.getElementById("directory").scrollIntoView({ behavior: "smooth" });
    }
  });
  els.searchInput.addEventListener("input", (e) => { state.query = e.target.value; state.limit = PAGE_SIZE; els.searchClear.hidden = !state.query; applyFilters(); });
  els.searchClear.addEventListener("click", () => { state.query = ""; els.searchInput.value = ""; els.searchClear.hidden = true; applyFilters(); });
  document.addEventListener("keydown", (e) => { if (e.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) { e.preventDefault(); els.searchInput.focus(); } });
  document.querySelectorAll(".seg-btn").forEach((b) => b.addEventListener("click", () => { state.scope = b.dataset.scope; state.limit = PAGE_SIZE; syncControlStates(); applyFilters(); }));
  document.querySelectorAll(".q-pill").forEach((b) => b.addEventListener("click", () => { state.quick = b.dataset.quick; state.limit = PAGE_SIZE; syncControlStates(); applyFilters(); }));
  els.sortSelect.addEventListener("change", (e) => { state.sort = e.target.value; applyFilters(); });
  document.querySelectorAll(".view-btn").forEach((b) => b.addEventListener("click", () => {
    state.view = b.dataset.view;
    document.querySelectorAll(".view-btn").forEach((x) => { const a = x === b; x.classList.toggle("active", a); x.setAttribute("aria-pressed", String(a)); });
    renderDirectory();
  }));
  els.resetFilters.addEventListener("click", resetAllFilters);
  els.emptyReset.addEventListener("click", resetAllFilters);
  els.loadMoreBtn.addEventListener("click", () => { state.limit += PAGE_SIZE; renderDirectory(); });
  els.surpriseBtn.addEventListener("click", () => { if (state.items.length) openDialog(state.items[Math.floor(Math.random() * state.items.length)].id); });
  document.querySelectorAll(".persona-btn").forEach((b) => b.addEventListener("click", () => {
    state.persona = b.dataset.persona;
    document.querySelectorAll(".persona-btn").forEach((x) => { const a = x === b; x.classList.toggle("active", a); x.setAttribute("aria-pressed", String(a)); });
    updateShareText();
  }));
  els.shareText.addEventListener("input", () => { els.shareXBtn.href = `https://twitter.com/intent/tweet?text=${encodeURIComponent(els.shareText.value)}`; });
  els.dialogCopyCmd.addEventListener("click", () => copyText(els.dialogCmd.textContent, "Copied command"));
  els.shareCopyLink.addEventListener("click", () => { if (state.activeItem) copyText(state.activeItem.url, "Copied link"); });
  els.shareDlImg.addEventListener("click", () => {
    if (!state.activeItem) return;
    const a = document.createElement("a");
    a.download = `awesome-zerolang-${state.activeItem.name.toLowerCase().replace(/[^a-z0-9]+/g, "-")}.png`;
    a.href = els.shareCanvas.toDataURL("image/png"); a.click(); showToast("Saved PNG card");
  });
  els.shareCopyImg.addEventListener("click", async () => {
    try { const blob = await new Promise((res) => els.shareCanvas.toBlob(res, "image/png")); await navigator.clipboard.write([new ClipboardItem({ "image/png": blob })]); showToast("Copied card image"); }
    catch { showToast("Use Save PNG on this browser"); }
  });

  async function init() {
    renderSnippet("dirname");
    try {
      const resp = await fetch("data.json");
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      state.meta = data.meta; state.items = data.items || [];
      const m = state.meta;
      els.heroRelease.textContent = m.coreRelease;
      els.statStars.textContent = fmtNum(m.coreStars);
      els.statForks.textContent = `${fmtNum(m.coreForks)} forks · Apache-2.0`;
      els.statRepos.textContent = fmtNum(m.totalRepos);
      els.statCommunity.textContent = `${m.communityRepos} community repos`;
      els.statRoutines.textContent = fmtNum(m.totalCatalogRoutines);
      els.statDomains.textContent = `across ${m.catalogDomains} domains`;
      els.statHex.textContent = fmtNum(m.totalHexFiles);
      els.statExamples.textContent = `${m.examplePrograms} standalone examples`;
      els.scopeAllCount.textContent = String(m.totalEntries);

      els.spotlightGrid.replaceChildren(...state.items.filter((x) => x.featured).slice(0, 12).map(createCard));
      els.reposGrid.replaceChildren(...state.items.filter((x) => x.kind === "repo").map(createCard));
      renderSubsystemBars(m.subsystemSizes);
      renderTopCatalogChart(m.topCatalog);
      renderCategoryBars(m.categories);

      const allCats = [{ name: "All", count: m.totalEntries }, ...m.categories];
      els.categoryPills.innerHTML = allCats.map((c) => `<button type="button" class="cat-pill${c.name === "All" ? " active" : ""}" data-cat="${esc(c.name)}" aria-pressed="${c.name === "All"}">${esc(c.name)} <span class="seg-count">${c.count}</span></button>`).join("");
      els.categoryPills.querySelectorAll(".cat-pill").forEach((b) => b.addEventListener("click", () => { state.category = b.dataset.cat; state.limit = PAGE_SIZE; syncControlStates(); applyFilters(); }));

      applyFilters();
    } catch (err) {
      els.resultsCount.textContent = `Failed to load data.json (${err.message}).`;
    }
  }

  init();
})();
