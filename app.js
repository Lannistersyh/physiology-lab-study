/* ==========================================================================
   《生理学实验指导》主站交互逻辑 (纯原生 JS + localStorage，零依赖)
   ========================================================================== */
(function () {
  "use strict";

  const DATA = window.STUDY_DATA;
  if (!DATA) return;

  const LS = {
    theme: "physlab_theme",
    font: "physlab_font",
    status: "physlab_status",
    lastRead: "physlab_last_read"
  };

  function getJSON(key, fallback) {
    try { return JSON.parse(localStorage.getItem(key) || "") || fallback; }
    catch (_) { return fallback; }
  }
  function safeGet(key) {
    try { return localStorage.getItem(key); }
    catch (_) { return null; }
  }
  function setJSON(key, val) {
    try {
      const raw = JSON.stringify(val);
      localStorage.setItem(key, raw);
      return localStorage.getItem(key) === raw;
    } catch (_) {
      return false;
    }
  }

  /* ---------------- Theme & Font Sync ---------------- */
  function applyTheme(theme) {
    const valid = ["paper", "light", "dark"].includes(theme) ? theme : "paper";
    document.documentElement.setAttribute("data-theme", valid);
    try { localStorage.setItem(LS.theme, valid); } catch (_) {}
    document.querySelectorAll("[data-theme-btn]").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.themeBtn === valid);
      btn.setAttribute("aria-pressed", String(btn.dataset.themeBtn === valid));
    });
  }
  function applyFont(size) {
    const valid = ["16", "18", "20"].includes(String(size)) ? String(size) : "16";
    document.documentElement.setAttribute("data-font", valid);
    try { localStorage.setItem(LS.font, valid); } catch (_) {}
    document.querySelectorAll("[data-font-btn]").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.fontBtn === valid);
      btn.setAttribute("aria-pressed", String(btn.dataset.fontBtn === valid));
    });
  }
  applyTheme(safeGet(LS.theme) || "paper");
  applyFont(safeGet(LS.font) || "16");

  document.addEventListener("click", (e) => {
    const tb = e.target.closest("[data-theme-btn]");
    if (tb) { applyTheme(tb.dataset.themeBtn); return; }
    const fb = e.target.closest("[data-font-btn]");
    if (fb) { applyFont(fb.dataset.fontBtn); return; }
  });

  /* ---------------- State ---------------- */
  let statusMap = getJSON(LS.status, {});
  let activeSystem = "all";
  let activeStatus = "all";
  let activePriority = "all";
  let searchQuery = "";
  let termCat = "all";
  let termQuery = "";
  let refQuery = "";

  const expById = new Map(DATA.experiments.map(e => [e.id, e]));
  const sysById = new Map(DATA.systems.map(s => [s.id, s]));
  const termByName = new Map();
  DATA.glossary.forEach(t => {
    termByName.set(t.name, t);
    (t.aliases || []).forEach(a => termByName.set(a, t));
  });

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function highlightInlineTerms(text) {
    const safe = esc(text);
    if (!DATA.glossary || !DATA.glossary.length) return safe;
    // Link up to 3 recognized glossary terms in a single longest-first pass (prevents nested <button>)
    const names = [];
    const byName = new Map();
    for (const t of DATA.glossary) {
      const n = esc(t.name);
      if (n.length >= 2 && !byName.has(n)) {
        byName.set(n, t);
        names.push(n);
      }
    }
    if (!names.length) return safe;
    names.sort((a, b) => b.length - a.length);
    const pattern = new RegExp(names.map(s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|"), "g");
    let count = 0;
    const seen = new Set();
    return safe.replace(pattern, (match) => {
      if (count >= 3 || seen.has(match)) return match;
      const t = byName.get(match);
      if (!t) return match;
      seen.add(match);
      count++;
      return `<button type="button" class="term-inline" data-term="${esc(t.id)}">${match}</button>`;
    });
  }

  function getStatus(expId) {
    const st = statusMap[expId];
    return (st === "reading" || st === "mastered") ? st : "todo";
  }

  function setStatus(expId, st) {
    statusMap = getJSON(LS.status, statusMap || {});
    if (st === "todo") delete statusMap[expId];
    else statusMap[expId] = st;
    const saved = setJSON(LS.status, statusMap);
    if (!saved) {
      alert("当前浏览器限制了本地存储（常见于无痕模式或微信/App 内置浏览器），进度无法持久化保存。请用 Safari / Chrome 正常窗口打开，或点击进度区备份进度。");
    }
    updateProgressUI();
    document.querySelectorAll(`.exp-card[data-exp-id="${expId}"] .st-btn`).forEach(btn => {
      btn.classList.toggle("active", btn.dataset.st === st);
    });
    if (activeStatus !== "all") renderExperiments();
  }

  function reloadFromStorage() {
    statusMap = getJSON(LS.status, {});
    applyTheme(safeGet(LS.theme) || "paper");
    applyFont(safeGet(LS.font) || "16");
    updateProgressUI();
    renderExperiments();
  }

  window.addEventListener("pageshow", () => reloadFromStorage());
  window.addEventListener("storage", (ev) => {
    if (!ev.key || ev.key === LS.status || ev.key === LS.theme || ev.key === LS.font || ev.key === LS.lastRead) {
      reloadFromStorage();
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") reloadFromStorage();
  });

  /* ---------------- Progress & Hero ---------------- */
  function updateProgressUI() {
    const total = DATA.experiments.length;
    let mastered = 0, reading = 0;
    DATA.experiments.forEach(e => {
      const s = getStatus(e.id);
      if (s === "mastered") mastered++;
      else if (s === "reading") reading++;
    });
    const pct = total ? Math.round((mastered / total) * 100) : 0;
    const txtEl = document.getElementById("header-progress-text");
    if (txtEl) txtEl.textContent = `已掌握 ${mastered} / ${total}`;
    const fillEl = document.getElementById("header-progress-fill");
    if (fillEl) fillEl.style.width = `${pct}%`;

    const mMaster = document.getElementById("metric-mastered");
    if (mMaster) mMaster.textContent = `${mastered} / ${total}`;
    const mMasterSub = document.getElementById("metric-mastered-sub");
    if (mMasterSub) mMasterSub.textContent = `完成度 ${pct}% · 精读中 ${reading} 个`;

    // Update per-system card counts
    DATA.systems.forEach(sys => {
      const exps = DATA.experiments.filter(e => e.system === sys.id);
      const done = exps.filter(e => getStatus(e.id) === "mastered").length;
      const cntEl = document.querySelector(`.system-card[data-sys="${sys.id}"] .sys-count`);
      if (cntEl) cntEl.textContent = `${done}/${exps.length}`;
      const barEl = document.querySelector(`.system-card[data-sys="${sys.id}"] .sys-prog > span`);
      if (barEl) barEl.style.width = `${exps.length ? Math.round((done / exps.length) * 100) : 0}%`;
    });

    // Continue reading link
    const contBtn = document.getElementById("btn-continue-read");
    if (contBtn) {
      const last = safeGet(LS.lastRead);
      const found = last ? DATA.experiments.find(e => e.slug === last) : null;
      if (found) {
        contBtn.href = `experiments/${found.slug}/index.html`;
        contBtn.textContent = `继续精读：${found.zhNo} ${found.title}`;
      } else if (DATA.experiments[0]) {
        contBtn.href = `experiments/${DATA.experiments[0].slug}/index.html`;
        contBtn.textContent = `开始精读：${DATA.experiments[0].zhNo} ${DATA.experiments[0].title}`;
      }
    }
  }

  function renderMetrics() {
    const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
    set("metric-total-exp", DATA.experiments.length);
    set("metric-total-sys", DATA.systems.length);
    set("metric-total-terms", DATA.glossary.length);
  }

  /* ---------------- Systems Grid ---------------- */
  function renderSystems() {
    const grid = document.getElementById("system-grid");
    const tabRow = document.getElementById("system-tabs");
    if (grid) {
      grid.innerHTML = DATA.systems.map(sys => `
        <button type="button" class="system-card ${activeSystem === sys.id ? "active" : ""}"
                data-sys="${esc(sys.id)}" style="--accent:${esc(sys.color)}">
          <div class="sys-top">
            <span class="sys-ch">${esc(sys.chapterLabel)}</span>
            <span class="sys-count">0/0</span>
          </div>
          <div class="sys-name">${esc(sys.name)}</div>
          <div class="sys-desc">${esc(sys.desc)}</div>
          <div class="sys-prog"><span></span></div>
        </button>
      `).join("");
    }
    if (tabRow) {
      const tabs = [{ id: "all", name: `全部实验 (${DATA.experiments.length})` }]
        .concat(DATA.systems.map(s => {
          const n = DATA.experiments.filter(e => e.system === s.id).length;
          return { id: s.id, name: `${s.shortName || s.name} (${n})` };
        }));
      tabRow.innerHTML = tabs.map(t => `
        <button type="button" class="filter-chip ${activeSystem === t.id ? "active" : ""}" data-sys-tab="${esc(t.id)}">${esc(t.name)}</button>
      `).join("");
    }
  }

  /* ---------------- Experiments Grid ---------------- */
  function renderExperiments() {
    const grid = document.getElementById("exp-grid");
    if (!grid) return;
    const q = searchQuery.trim().toLowerCase();
    const list = DATA.experiments.filter(e => {
      if (activeSystem !== "all" && e.system !== activeSystem) return false;
      const st = getStatus(e.id);
      if (activeStatus !== "all" && st !== activeStatus) return false;
      if (activePriority !== "all" && (e.priority || "important") !== activePriority) return false;
      if (q) {
        const hay = [
          e.zhNo, e.title, e.chapter, e.bookRef, e.animal, e.priorityReason,
          e.keyReagents, e.instruments, e.summary,
          (e.terms || []).join(" "), (e.previewSteps || []).join(" ")
        ].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const sumEl = document.getElementById("filter-summary");
    if (sumEl) sumEl.textContent = `当前显示 ${list.length} / ${DATA.experiments.length} 篇`;

    if (!list.length) {
      grid.innerHTML = `<div class="empty-state">未找到匹配的实验，请尝试缩短关键词或重置筛选条件。</div>`;
      return;
    }

    grid.innerHTML = list.map(e => {
      const sys = sysById.get(e.system) || { name: e.system, color: "var(--blue)" };
      const st = getStatus(e.id);
      const stars = "★".repeat(Math.max(1, Math.min(5, e.difficulty || 3))) + "☆".repeat(Math.max(0, 5 - (e.difficulty || 3)));
      const thumb = e.hasHero
        ? `<a class="exp-thumb" href="experiments/${esc(e.slug)}/index.html" tabindex="-1" aria-hidden="true">
             <img src="experiments/${esc(e.slug)}/assets/hero.jpg" alt="${esc(e.title)}" loading="lazy">
           </a>`
        : "";
      const previewSteps = (e.previewSteps || []).slice(0, 4).map(s => `<li>${esc(s)}</li>`).join("");
      const previewExp = e.previewExpected ? `<p style="margin:8px 0 0;"><strong>预期现象：</strong>${esc(e.previewExpected)}</p>` : "";
      return `
        <article class="exp-card" id="${esc(e.id)}" data-exp-id="${esc(e.id)}">
          <div class="exp-card-head">
            <div style="min-width:0;flex:1;">
              <div class="exp-badges">
                <span class="exp-no-badge" style="color:${esc(sys.color)};background:color-mix(in srgb, ${esc(sys.color)} 12%, transparent);">${esc(e.zhNo)}</span>
                <span class="exp-sys-badge">${esc(sys.shortName || sys.name)}</span>
                ${(() => {
                  const p = e.priority || "important";
                  const lbl = p === "core" ? "⭐ 核心必做" : (p === "extended" ? "📎 拓展选修" : "📘 重要进阶");
                  return `<span class="prio-badge prio-${esc(p)}" title="${esc(e.priorityReason || "")}">${lbl}</span>`;
                })()}
                <span class="exp-page-ref">${esc(e.bookRef)}</span>
              </div>
              <h3 class="exp-title">
                <a href="experiments/${esc(e.slug)}/index.html">${esc(e.title)}</a>
              </h3>
            </div>
            ${thumb}
          </div>

          <div class="exp-tags">
            ${e.animal ? `<span class="meta-tag">对象：${esc(e.animal)}</span>` : ""}
            ${e.keyReagents ? `<span class="meta-tag">试剂：${esc(e.keyReagents.slice(0, 26))}${e.keyReagents.length > 26 ? "…" : ""}</span>` : ""}
            <span class="meta-tag stars" title="难度 ${e.difficulty || 3}/5">${stars}</span>
          </div>

          <p class="exp-purpose">${highlightInlineTerms(e.summary)}</p>

          <div class="exp-preview">
            <details>
              <summary>核心步骤与预期现象速览</summary>
              <div class="exp-preview-body">
                ${previewSteps ? `<ol>${previewSteps}</ol>` : `<p>详见精读页完整操作流程与预期波形。</p>`}
                ${previewExp}
              </div>
            </details>
          </div>

          <div class="exp-foot">
            <div class="status-toggle" role="group" aria-label="${esc(e.zhNo)}学习状态">
              <button type="button" class="st-btn ${st === "todo" ? "active" : ""}" data-st="todo" data-id="${esc(e.id)}">未学</button>
              <button type="button" class="st-btn ${st === "reading" ? "active" : ""}" data-st="reading" data-id="${esc(e.id)}">精读中</button>
              <button type="button" class="st-btn ${st === "mastered" ? "active" : ""}" data-st="mastered" data-id="${esc(e.id)}">已掌握</button>
            </div>
            <a class="enter-link" href="experiments/${esc(e.slug)}/index.html">进入深度精读页 →</a>
          </div>
        </article>
      `;
    }).join("");
  }

  /* ---------------- Quick Reference Tables ---------------- */
  function renderCell(val) {
    return esc(val).replace(/待核对原书/g, `<span class="tbd-badge">待核对原书</span>`);
  }
  function renderQuickRef() {
    const wrap = document.getElementById("quick-ref-list");
    if (!wrap || !DATA.quickRef) return;
    const q = refQuery.trim().toLowerCase();
    const items = DATA.quickRef.filter(sec => {
      if (!q) return true;
      const hay = [sec.title, sec.source, sec.note || "", (sec.headers || []).join(" "),
        (sec.rows || []).map(r => r.join(" ")).join(" ")].join(" ").toLowerCase();
      return hay.includes(q);
    });
    if (!items.length) {
      wrap.innerHTML = `<div class="empty-state">速查表中未匹配到「${esc(refQuery)}」。</div>`;
      return;
    }
    wrap.innerHTML = items.map((sec, i) => `
      <details class="ref-details" ${q || i === 0 ? "open" : ""}>
        <summary>
          <span>${esc(sec.title)}</span>
          <span class="exp-page-ref">${esc(sec.source)}</span>
        </summary>
        <div class="ref-details-body">
          <div class="data-table-wrap">
            <table class="data-table">
              <thead><tr>${sec.headers.map(h => `<th>${renderCell(h)}</th>`).join("")}</tr></thead>
              <tbody>
                ${sec.rows.map(r => {
                  if (q && !r.join(" ").toLowerCase().includes(q) && !sec.title.toLowerCase().includes(q)) return "";
                  return `<tr>${r.map(c => `<td>${renderCell(c)}</td>`).join("")}</tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>
          ${sec.note ? `<p class="ref-note">${renderCell(sec.note)}</p>` : ""}
        </div>
      </details>
    `).join("");
  }

  /* ---------------- Glossary Dictionary ---------------- */
  const CAT_LABEL = {
    mechanism: "生理机制与反射",
    anatomy: "解剖与手术操作",
    reagent: "药物与生理溶液",
    instrument: "仪器与指标波形"
  };

  function renderGlossary(forceOpen) {
    const grid = document.getElementById("glossary-grid");
    if (!grid) return;
    const q = termQuery.trim().toLowerCase();
    const list = DATA.glossary.filter(t => {
      if (termCat !== "all" && t.category !== termCat) return false;
      if (q) {
        const hay = [t.name, t.en || "", t.def || "", t.analogy || "", t.observe || "", (t.aliases || []).join(" ")].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
    const sum = document.getElementById("glossary-summary");
    if (sum) sum.textContent = `共 ${list.length} / ${DATA.glossary.length} 条词卡`;
    if (!list.length) {
      grid.innerHTML = `<div class="empty-state">未找到匹配术语。</div>`;
      return;
    }
    grid.innerHTML = list.map(t => {
      const chips = (t.expIds || []).slice(0, 6).map(id => {
        const e = expById.get(id);
        return e ? `<a class="term-exp-chip" href="experiments/${esc(e.slug)}/index.html">${esc(e.zhNo)}</a>` : "";
      }).join("");
      return `
        <details class="term-card" id="term-${esc(t.id)}" ${forceOpen || q ? "open" : ""}>
          <summary>
            <div class="term-card-top">
              <span class="term-cat-badge term-cat-${esc(t.category)}">${esc(CAT_LABEL[t.category] || t.category)}</span>
              ${t.bookRef ? `<span class="exp-page-ref">${esc(t.bookRef)}</span>` : ""}
            </div>
            <span class="term-name">${esc(t.name)}</span>
            ${t.en ? `<span class="term-en">${esc(t.en)}</span>` : ""}
          </summary>
          <div class="term-body">
            <p><strong>原书定义：</strong>${renderCell(t.def)}</p>
            ${t.analogy ? `<p><strong>直观类比：</strong>${esc(t.analogy)}</p>` : ""}
            ${t.observe ? `<p><strong>实验观察：</strong>${esc(t.observe)}</p>` : ""}
            ${chips ? `<div class="term-exp-chips">${chips}</div>` : ""}
          </div>
        </details>
      `;
    }).join("");
  }

  /* ---------------- Term Drawer ---------------- */
  const drawer = document.getElementById("term-drawer");
  function openTermDrawer(idOrName) {
    if (!drawer) return;
    const t = DATA.glossary.find(x => x.id === idOrName) || termByName.get(idOrName);
    if (!t) return;
    document.getElementById("drawer-cat").textContent = CAT_LABEL[t.category] || t.category;
    document.getElementById("drawer-cat").className = `term-cat-badge term-cat-${t.category}`;
    document.getElementById("drawer-title").textContent = t.name + (t.en ? ` · ${t.en}` : "");
    document.getElementById("drawer-body").innerHTML = `
      <p><strong>原书精准定义：</strong>${renderCell(t.def)}</p>
      ${t.analogy ? `<p><strong>直观类比：</strong>${esc(t.analogy)}</p>` : ""}
      ${t.observe ? `<p><strong>实验中的体现：</strong>${esc(t.observe)}</p>` : ""}
    `;
    const jump = document.getElementById("drawer-jump");
    jump.onclick = () => {
      closeTermDrawer();
      termCat = "all"; termQuery = "";
      document.getElementById("glossary-search").value = "";
      document.querySelectorAll("[data-term-cat]").forEach(b => b.classList.toggle("active", b.dataset.termCat === "all"));
      renderGlossary(false);
      const card = document.getElementById(`term-${t.id}`);
      if (card) {
        card.open = true;
        card.scrollIntoView({ behavior: "smooth", block: "center" });
        card.classList.add("flash-target");
        setTimeout(() => card.classList.remove("flash-target"), 2400);
      }
    };
    drawer.classList.add("open");
    drawer.setAttribute("aria-hidden", "false");
  }
  function closeTermDrawer() {
    if (!drawer) return;
    drawer.classList.remove("open");
    drawer.setAttribute("aria-hidden", "true");
  }

  /* ---------------- Event Binding ---------------- */
  document.addEventListener("click", (e) => {
    const sysCard = e.target.closest(".system-card[data-sys]");
    if (sysCard) {
      const id = sysCard.dataset.sys;
      activeSystem = (activeSystem === id) ? "all" : id;
      renderSystems(); updateProgressUI(); renderExperiments();
      document.getElementById("experiments-section")?.scrollIntoView({ behavior: "smooth" });
      return;
    }
    const sysTab = e.target.closest("[data-sys-tab]");
    if (sysTab) {
      activeSystem = sysTab.dataset.sysTab;
      renderSystems(); updateProgressUI(); renderExperiments();
      return;
    }
    const stFilter = e.target.closest("[data-status-filter]");
    if (stFilter) {
      activeStatus = stFilter.dataset.statusFilter;
      document.querySelectorAll("[data-status-filter]").forEach(b => b.classList.toggle("active", b.dataset.statusFilter === activeStatus));
      renderExperiments();
      return;
    }
    const prioBtn = e.target.closest("[data-priority-filter]");
    if (prioBtn) {
      activePriority = prioBtn.dataset.priorityFilter;
      document.querySelectorAll("[data-priority-filter]").forEach(b => b.classList.toggle("active", b.dataset.priorityFilter === activePriority));
      renderExperiments();
      return;
    }
    const stBtn = e.target.closest(".st-btn[data-id]");
    if (stBtn) {
      setStatus(stBtn.dataset.id, stBtn.dataset.st);
      return;
    }
    const tBtn = e.target.closest(".term-inline[data-term]");
    if (tBtn) {
      openTermDrawer(tBtn.dataset.term);
      return;
    }
    const catBtn = e.target.closest("[data-term-cat]");
    if (catBtn) {
      termCat = catBtn.dataset.termCat;
      document.querySelectorAll("[data-term-cat]").forEach(b => b.classList.toggle("active", b.dataset.termCat === termCat));
      renderGlossary(false);
      return;
    }
    if (e.target.closest("#drawer-close")) {
      closeTermDrawer();
      return;
    }
    if (e.target.closest("#btn-export-progress")) {
      const payload = {
        v: 1,
        exportedAt: new Date().toISOString(),
        status: getJSON(LS.status, {}),
        lastRead: safeGet(LS.lastRead) || ""
      };
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "physiology-lab-progress.json";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      return;
    }
    if (e.target.closest("#btn-import-progress")) {
      document.getElementById("input-import-progress")?.click();
      return;
    }
  });

  document.getElementById("exp-search")?.addEventListener("input", (e) => {
    searchQuery = e.target.value;
    renderExperiments();
  });
  document.getElementById("quick-ref-search")?.addEventListener("input", (e) => {
    refQuery = e.target.value;
    renderQuickRef();
  });
  document.getElementById("glossary-search")?.addEventListener("input", (e) => {
    termQuery = e.target.value;
    renderGlossary(false);
  });
  document.getElementById("btn-expand-all-terms")?.addEventListener("click", () => {
    document.querySelectorAll("#glossary-grid .term-card").forEach(d => d.open = true);
  });
  document.getElementById("btn-collapse-all-terms")?.addEventListener("click", () => {
    document.querySelectorAll("#glossary-grid .term-card").forEach(d => d.open = false);
  });
  document.getElementById("btn-expand-all-ref")?.addEventListener("click", () => {
    document.querySelectorAll("#quick-ref-list .ref-details").forEach(d => d.open = true);
  });
  document.getElementById("btn-collapse-all-ref")?.addEventListener("click", () => {
    document.querySelectorAll("#quick-ref-list .ref-details").forEach(d => d.open = false);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeTermDrawer();
    if (e.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement?.tagName)) {
      e.preventDefault();
      document.getElementById("exp-search")?.focus();
    }
  });

  /* ---------------- Hash Handling (#exp-01 or #term-xxx) ---------------- */
  function handleHash() {
    const h = window.location.hash.slice(1);
    if (!h) return;
    if (h.startsWith("exp-") || h.startsWith("ch-")) {
      activeSystem = "all"; activeStatus = "all"; activePriority = "all"; searchQuery = "";
      document.querySelectorAll("[data-priority-filter]").forEach(b => b.classList.toggle("active", b.dataset.priorityFilter === "all"));
      document.querySelectorAll("[data-status-filter]").forEach(b => b.classList.toggle("active", b.dataset.statusFilter === "all"));
      const inp = document.getElementById("exp-search"); if (inp) inp.value = "";
      renderSystems(); renderExperiments(); updateProgressUI();
      const el = document.getElementById(h);
      if (el) {
        setTimeout(() => {
          el.scrollIntoView({ behavior: "smooth", block: "center" });
          el.classList.add("flash-target");
          setTimeout(() => el.classList.remove("flash-target"), 2600);
        }, 80);
      }
    } else if (h.startsWith("term-")) {
      termCat = "all"; termQuery = "";
      renderGlossary(false);
      const el = document.getElementById(h);
      if (el) {
        el.open = true;
        setTimeout(() => {
          el.scrollIntoView({ behavior: "smooth", block: "center" });
          el.classList.add("flash-target");
          setTimeout(() => el.classList.remove("flash-target"), 2600);
        }, 80);
      }
    }
  }
  window.addEventListener("hashchange", handleHash);

  /* ---------------- Init ---------------- */
  renderMetrics();
  renderSystems();
  renderExperiments();
  renderQuickRef();
  renderGlossary(false);
  updateProgressUI();
  handleHash();
})();
