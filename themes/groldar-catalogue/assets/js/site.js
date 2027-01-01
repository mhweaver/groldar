(() => {
  const PREFIX = document.documentElement.dataset.storagePrefix || "studyguide";
  const THEME_KEY = `${PREFIX}-color-scheme`;
  const STUDIED_KEY = `${PREFIX}_studied`;

  /* Color Scheme Toggle */
  const metaScheme = document.querySelector('meta[name="color-scheme"]');
  const themeToggle = document.getElementById("theme-toggle");
  const darkMql = window.matchMedia("(prefers-color-scheme: dark)");
  function getRenderedScheme() {
    const content = metaScheme ? metaScheme.content : "light dark";
    if (content === "dark" || content === "light") return content;
    return darkMql.matches ? "dark" : "light";
  }
  function applyStoredTheme(value) {
    if (!metaScheme) return;
    metaScheme.content = value === "light" || value === "dark" ? value : "light dark";
  }
  if (themeToggle && metaScheme) {
    themeToggle.addEventListener("click", () => {
      const target = getRenderedScheme() === "dark" ? "light" : "dark";
      const system = darkMql.matches ? "dark" : "light";
      try {
        if (target === system) { localStorage.removeItem(THEME_KEY); applyStoredTheme(null); }
        else { localStorage.setItem(THEME_KEY, target); applyStoredTheme(target); }
      } catch { applyStoredTheme(target); }
    });
    window.addEventListener("storage", (e) => { if (e.key === THEME_KEY) applyStoredTheme(e.newValue); });
  }

  /* Quick Index Modal */
  const dlg = document.getElementById("cat-index-dialog");
  const dlgOpen = document.getElementById("cat-index-open");
  const dlgClose = document.getElementById("cat-index-close");
  const dlgSearch = document.getElementById("cat-dialog-search");
  const dlgRows = Array.from(document.querySelectorAll("[data-dlg-search]"));
  const dlgEmpty = document.getElementById("cat-dlg-empty");

  function openDlg() {
    if (!dlg || dlg.open) return;
    dlg.showModal();
    if (dlgSearch) dlgSearch.focus();
  }
  if (dlg) {
    if (dlgOpen) dlgOpen.addEventListener("click", openDlg);
    if (dlgClose) dlgClose.addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    document.addEventListener("keydown", (e) => {
      const tag = e.target && e.target.tagName;
      const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.target.isContentEditable;
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        dlg.open ? dlg.close() : openDlg();
      } else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) {
        e.preventDefault();
        openDlg();
      }
    });
  }
  if (dlgSearch) {
    dlgSearch.addEventListener("input", () => {
      const q = dlgSearch.value.trim().toLowerCase();
      let shown = 0;
      dlgRows.forEach((tr) => {
        const match = !q || (tr.getAttribute("data-dlg-search") || "").includes(q);
        tr.hidden = !match;
        if (match) shown += 1;
      });
      if (dlgEmpty) dlgEmpty.hidden = shown > 0;
    });
  }

  /* Master Curriculum Matrix Live Filtering */
  const mxSearch = document.getElementById("mx-search");
  const mxTabs = document.querySelectorAll("[data-mx-el]");
  const mxRows = Array.from(document.querySelectorAll(".cat-mx-row"));
  const mxCount = document.getElementById("mx-count");
  const mxEmpty = document.getElementById("mx-no-results");
  let activeMx = "all";

  function applyMxFilter() {
    if (mxRows.length === 0) return;
    const q = (mxSearch ? mxSearch.value : "").trim().toLowerCase();
    let shown = 0;
    mxRows.forEach((tr) => {
      const el = tr.getAttribute("data-mx-group");
      const hay = tr.getAttribute("data-mx-search") || "";
      const match = (activeMx === "all" || activeMx === el) && (!q || hay.includes(q));
      tr.hidden = !match;
      if (match) shown += 1;
    });
    if (mxCount) mxCount.textContent = `SHOWING ${shown} OF ${mxRows.length}`;
    if (mxEmpty) mxEmpty.hidden = shown > 0;
  }
  if (mxSearch) mxSearch.addEventListener("input", applyMxFilter);
  mxTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      activeMx = tab.getAttribute("data-mx-el") || "all";
      mxTabs.forEach((t) => {
        const on = t === tab;
        t.classList.toggle("active", on);
        t.setAttribute("aria-pressed", String(on));
      });
      applyMxFilter();
    });
  });

  /* Studied Progress Persistence */
  function loadStudied() { try { return JSON.parse(localStorage.getItem(STUDIED_KEY) || "{}"); } catch { return {}; } }
  function saveStudied(map) { try { localStorage.setItem(STUDIED_KEY, JSON.stringify(map)); } catch {} }
  function renderStudiedUI() {
    const studied = loadStudied();
    const countEl = document.getElementById("studied-count");
    if (countEl) countEl.textContent = String(Object.values(studied).filter(Boolean).length);
    document.querySelectorAll("[data-check-for]").forEach((el) => {
      el.hidden = !studied[el.getAttribute("data-check-for")];
    });
    document.querySelectorAll("[data-uncheck-for]").forEach((el) => {
      el.hidden = Boolean(studied[el.getAttribute("data-uncheck-for")]);
    });
    const btn = document.getElementById("studied-toggle");
    if (btn) {
      const done = Boolean(studied[btn.getAttribute("data-topic-id")]);
      btn.classList.toggle("done", done);
      btn.setAttribute("aria-pressed", String(done));
      const icon = btn.querySelector(".studied-icon");
      const label = btn.querySelector(".studied-label");
      if (icon) icon.textContent = done ? "[✓]" : "[ ]";
      if (label) label.textContent = done ? "Studied" : "Mark Studied";
    }
  }
  const studiedBtn = document.getElementById("studied-toggle");
  if (studiedBtn) {
    studiedBtn.addEventListener("click", () => {
      const tid = studiedBtn.getAttribute("data-topic-id");
      const studied = loadStudied();
      studied[tid] = !studied[tid];
      saveStudied(studied);
      renderStudiedUI();
    });
  }
  renderStudiedUI();

  /* Popover wiring */
  const supportsPopover = Object.hasOwn(HTMLElement.prototype, "popover");
  if (supportsPopover) {
    const probe = document.createElement("div");
    probe.popover = "hint";
    if (probe.popover !== "hint") {
      document.addEventListener("beforetoggle", (e) => {
        const target = e.target;
        if (e.newState === "open" && target.getAttribute && target.getAttribute("popover") === "hint" && target.id && document.querySelector(`[popovertarget="${CSS.escape(target.id)}"]`)) {
          target.popover = "auto";
        }
      }, true);
    }
    document.addEventListener("toggle", (e) => {
      const target = e.target;
      if (!target || !target.id) return;
      const expanded = e.newState === "open";
      document.querySelectorAll(`[popovertarget="${CSS.escape(target.id)}"]`).forEach((btn) => btn.setAttribute("aria-expanded", String(expanded)));
    }, true);
  }
  document.addEventListener("click", (e) => {
    const jump = e.target.closest(".q-jump-link");
    if (!jump) return;
    const pop = jump.closest("[popover]");
    if (pop && supportsPopover) { try { pop.hidePopover(); } catch {} }
    const href = jump.getAttribute("href");
    if (href && href.startsWith("#")) {
      const card = document.querySelector(href);
      if (card) {
        card.classList.remove("highlight");
        void card.offsetWidth;
        card.classList.add("highlight");
        setTimeout(() => card.classList.remove("highlight"), 2200);
      }
    }
  });

  /* Examination Sheet Quiz */
  document.querySelectorAll(".quiz-panel").forEach((panel) => {
    const cards = Array.from(panel.querySelectorAll(".q-card"));
    const scoreBadge = panel.querySelector(".score-badge");
    const revealBtn = panel.querySelector("[data-quiz-reveal]");
    const resetBtn = panel.querySelector("[data-quiz-reset]");
    const answerKey = panel.querySelector("details.answer-key");
    const total = cards.length;
    const answers = new Map();
    function updateScore() {
      let ok = 0;
      answers.forEach((v) => { if (v) ok += 1; });
      if (scoreBadge) scoreBadge.textContent = `${ok} / ${total}`;
    }
    function revealCard(card, sel) {
      const official = card.getAttribute("data-answer");
      const fb = card.querySelector(".q-feedback");
      card.querySelectorAll(".choice-btn").forEach((btn) => {
        const l = btn.getAttribute("data-choice");
        btn.disabled = true;
        btn.classList.toggle("correct", l === official);
        btn.classList.toggle("wrong", Boolean(sel && l === sel && l !== official));
      });
      if (fb) {
        if (!sel) { fb.textContent = `KEY: ${official}`; fb.className = "q-feedback ok"; }
        else if (sel === official) { fb.textContent = `PASS (${official})`; fb.className = "q-feedback ok"; }
        else { fb.textContent = `MISS: ${sel} (KEY: ${official})`; fb.className = "q-feedback bad"; }
      }
    }
    cards.forEach((card) => {
      card.querySelectorAll(".choice-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = btn.getAttribute("data-choice");
          answers.set(card.id, picked === card.getAttribute("data-answer"));
          revealCard(card, picked);
          updateScore();
        });
      });
    });
    if (revealBtn) revealBtn.addEventListener("click", () => { cards.forEach((c) => { if (!answers.has(c.id)) revealCard(c, null); }); if (answerKey) answerKey.open = true; });
    if (resetBtn) resetBtn.addEventListener("click", () => {
      answers.clear();
      cards.forEach((c) => {
        c.querySelectorAll(".choice-btn").forEach((b) => { b.disabled = false; b.classList.remove("correct", "wrong"); });
        const fb = c.querySelector(".q-feedback"); if (fb) { fb.textContent = ""; fb.className = "q-feedback"; }
      });
      if (answerKey) answerKey.open = false;
      updateScore();
    });
    updateScore();
  });
})();
