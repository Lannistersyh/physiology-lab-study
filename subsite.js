/* ==========================================================================
   《生理学实验指导》实验精读子站交互逻辑 (纯原生 JS + localStorage)
   ========================================================================== */
(function () {
  "use strict";

  const PAGE = window.EXP_PAGE || {};
  const DATA = window.STUDY_DATA || { glossary: [] };
  const slug = PAGE.slug || "";
  const expId = PAGE.id || "";

  const LS = {
    theme: "physlab_theme",
    font: "physlab_font",
    status: "physlab_status",
    lastRead: "physlab_last_read",
    focus: "physlab_focus",
    chkPrefix: "physlab_chk_"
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

  /* Record last-read experiment */
  if (slug) {
    try { localStorage.setItem(LS.lastRead, slug); } catch (_) {}
  }

  /* Theme & Font Sync */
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

  /* Focus Mode */
  function applyFocus(on) {
    document.body.classList.toggle("focus-mode", !!on);
    try { localStorage.setItem(LS.focus, on ? "1" : "0"); } catch (_) {}
    document.querySelectorAll("[data-focus-toggle]").forEach(btn => {
      btn.textContent = on ? "退出专注" : "专注模式";
      btn.classList.toggle("active", !!on);
    });
  }
  applyFocus(safeGet(LS.focus) === "1");

  /* Mastery Status Sync */
  function syncStatusUI() {
    const map = getJSON(LS.status, {});
    const st = map[expId] === "mastered" ? "mastered" : (map[expId] === "reading" ? "reading" : "todo");
    document.querySelectorAll(".reader-status-row .st-btn").forEach(b => {
      b.classList.toggle("active", b.dataset.st === st);
    });
    const total = (DATA.experiments || []).length;
    if (total) {
      const done = (DATA.experiments || []).filter(e => map[e.id] === "mastered").length;
      const el = document.getElementById("header-progress-text");
      if (el) el.textContent = `已掌握 ${done} / ${total}`;
      const bar = document.getElementById("header-progress-fill");
      if (bar) bar.style.width = `${Math.round((done / total) * 100)}%`;
    }
  }
  syncStatusUI();

  /* Interactive Checklists */
  const chkKey = LS.chkPrefix + slug;
  const chkState = getJSON(chkKey, {});
  function updateChecklistCounts() {
    document.querySelectorAll(".checklist-box").forEach(box => {
      const inputs = box.querySelectorAll('input[type="checkbox"]');
      const checked = [...inputs].filter(i => i.checked).length;
      const lbl = box.querySelector(".chk-count");
      if (lbl) lbl.textContent = `已完成 ${checked} / ${inputs.length} 步`;
    });
  }
  document.querySelectorAll('.checklist-box input[type="checkbox"]').forEach(inp => {
    const id = inp.dataset.chk;
    if (chkState[id]) {
      inp.checked = true;
      inp.closest(".chk-item")?.classList.add("checked");
    }
    inp.addEventListener("change", () => {
      chkState[id] = inp.checked;
      setJSON(chkKey, chkState);
      inp.closest(".chk-item")?.classList.toggle("checked", inp.checked);
      updateChecklistCounts();
    });
  });
  updateChecklistCounts();

  /* Reading Progress Bar & ScrollSpy TOC */
  const progFill = document.getElementById("read-progress-fill");
  const tocLinks = [...document.querySelectorAll(".toc-list a[href^='#']")];
  const headings = tocLinks.map(a => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);

  function onScroll() {
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const pct = Math.min(100, Math.max(0, (window.scrollY / maxScroll) * 100));
    if (progFill) progFill.style.width = `${pct.toFixed(1)}%`;

    if (headings.length) {
      let current = headings[0].id;
      const offset = 130;
      for (const h of headings) {
        if (h.getBoundingClientRect().top <= offset) current = h.id;
      }
      tocLinks.forEach(a => a.classList.toggle("active", a.getAttribute("href") === `#${current}`));
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Term Drawer */
  const CAT_LABEL = {
    mechanism: "生理机制与反射",
    anatomy: "解剖与手术操作",
    reagent: "药物与生理溶液",
    instrument: "仪器与指标波形"
  };
  const termById = new Map((DATA.glossary || []).map(t => [t.id, t]));
  const termByName = new Map();
  (DATA.glossary || []).forEach(t => {
    termByName.set(t.name, t);
    (t.aliases || []).forEach(a => termByName.set(a, t));
  });
  const drawer = document.getElementById("term-drawer");

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function renderCell(val) {
    return esc(val).replace(/待核对原书/g, `<span class="tbd-badge">待核对原书</span>`);
  }

  function openTermDrawer(key, fallbackDef) {
    if (!drawer) return;
    const t = termById.get(key) || termByName.get(key);
    const catEl = document.getElementById("drawer-cat");
    const titleEl = document.getElementById("drawer-title");
    const bodyEl = document.getElementById("drawer-body");
    const jumpEl = document.getElementById("drawer-jump");
    if (t) {
      catEl.textContent = CAT_LABEL[t.category] || t.category;
      catEl.className = `term-cat-badge term-cat-${t.category}`;
      titleEl.textContent = t.name + (t.en ? ` · ${t.en}` : "");
      bodyEl.innerHTML = `
        <p><strong>原书定义：</strong>${renderCell(t.def)}</p>
        ${t.analogy ? `<p><strong>直观类比：</strong>${esc(t.analogy)}</p>` : ""}
        ${t.observe ? `<p><strong>实验观察：</strong>${esc(t.observe)}</p>` : ""}
        ${t.bookRef ? `<p style="font-size:0.78rem;color:var(--text-subtle);">溯源：${esc(t.bookRef)}</p>` : ""}
      `;
      jumpEl.href = `../../index.html#term-${t.id}`;
      jumpEl.style.display = "inline-flex";
    } else {
      catEl.textContent = "本实验注释";
      catEl.className = "term-cat-badge term-cat-mechanism";
      titleEl.textContent = key;
      bodyEl.innerHTML = `<p>${renderCell(fallbackDef || "详见文末注释。")}</p>`;
      jumpEl.href = "../../index.html#glossary-section";
    }
    drawer.classList.add("open");
    drawer.setAttribute("aria-hidden", "false");
  }
  function closeTermDrawer() {
    if (!drawer) return;
    drawer.classList.remove("open");
    drawer.setAttribute("aria-hidden", "true");
  }

  /* Figure Lightbox */
  const lb = document.getElementById("fig-lightbox");
  const lbImg = document.getElementById("lightbox-img");
  const lbCap = document.getElementById("lightbox-cap");
  function openLightbox(src, cap) {
    if (!lb || !lbImg) return;
    lbImg.src = src;
    lbImg.alt = cap || "";
    if (lbCap) lbCap.textContent = cap || "";
    lb.classList.add("open");
    lb.setAttribute("aria-hidden", "false");
  }
  function closeLightbox() {
    if (!lb) return;
    lb.classList.remove("open");
    lb.setAttribute("aria-hidden", "true");
  }

  /* Delegated Events */
  document.addEventListener("click", (e) => {
    const tb = e.target.closest("[data-theme-btn]");
    if (tb) { applyTheme(tb.dataset.themeBtn); return; }
    const fb = e.target.closest("[data-font-btn]");
    if (fb) { applyFont(fb.dataset.fontBtn); return; }
    if (e.target.closest("[data-focus-toggle]")) {
      applyFocus(!document.body.classList.contains("focus-mode"));
      return;
    }
    const mobToc = e.target.closest("#mobile-toc-btn");
    if (mobToc) {
      document.getElementById("mobile-toc-panel")?.classList.toggle("open");
      return;
    }
    if (e.target.closest("#mobile-toc-panel a")) {
      document.getElementById("mobile-toc-panel")?.classList.remove("open");
    }
    const stBtn = e.target.closest(".reader-status-row .st-btn");
    if (stBtn && expId) {
      const map = getJSON(LS.status, {});
      if (stBtn.dataset.st === "todo") delete map[expId];
      else map[expId] = stBtn.dataset.st;
      const saved = setJSON(LS.status, map);
      if (!saved) {
        alert("当前浏览器限制了本地存储（常见于无痕模式或内置浏览器），进度无法持久化保存。请用 Safari / Chrome 正常窗口打开。");
      }
      syncStatusUI();
      return;
    }
    const rstChk = e.target.closest(".checklist-reset");
    if (rstChk) {
      const box = rstChk.closest(".checklist-box");
      box?.querySelectorAll('input[type="checkbox"]').forEach(inp => {
        inp.checked = false;
        delete chkState[inp.dataset.chk];
        inp.closest(".chk-item")?.classList.remove("checked");
      });
      setJSON(chkKey, chkState);
      updateChecklistCounts();
      return;
    }
    const chip = e.target.closest(".term-chip[data-term]");
    if (chip) {
      openTermDrawer(chip.dataset.term, chip.dataset.def || "");
      return;
    }
    if (e.target.closest("#drawer-close")) {
      closeTermDrawer();
      return;
    }
    const figImg = e.target.closest(".hero-figure img, .content-figure img");
    if (figImg) {
      const cap = figImg.closest("figure")?.querySelector("figcaption")?.textContent?.trim() || figImg.alt;
      openLightbox(figImg.src, cap);
      return;
    }
    if (e.target.closest("#lightbox-close") || e.target === lb) {
      closeLightbox();
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { closeTermDrawer(); closeLightbox(); }
  });

  window.addEventListener("pageshow", () => {
    applyTheme(safeGet(LS.theme) || "paper");
    applyFont(safeGet(LS.font) || "16");
    syncStatusUI();
  });
  window.addEventListener("storage", (ev) => {
    if (!ev.key || ev.key === LS.status || ev.key === LS.theme || ev.key === LS.font) {
      applyTheme(safeGet(LS.theme) || "paper");
      applyFont(safeGet(LS.font) || "16");
      syncStatusUI();
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") syncStatusUI();
  });
})();
