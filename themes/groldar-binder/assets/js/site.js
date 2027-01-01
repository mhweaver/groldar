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

  /* Tab Finder Dialog */
  const dlg = document.getElementById("binder-find-dialog");
  const dlgOpen = document.getElementById("binder-find-open");
  const dlgClose = document.getElementById("binder-find-close");
  const dlgInput = document.getElementById("binder-search");
  const dlgGroups = document.querySelectorAll("[data-bd-group]");
  const dlgEmpty = document.getElementById("bd-no-results");
  function openDlg() { if (dlg && !dlg.open) { dlg.showModal(); if (dlgInput) dlgInput.focus(); } }
  if (dlg) {
    if (dlgOpen) dlgOpen.addEventListener("click", openDlg);
    if (dlgClose) dlgClose.addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    document.addEventListener("keydown", (e) => {
      const tag = e.target && e.target.tagName;
      const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.target.isContentEditable;
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) { e.preventDefault(); dlg.open ? dlg.close() : openDlg(); }
      else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); openDlg(); }
    });
  }
  if (dlgInput) {
    dlgInput.addEventListener("input", () => {
      const q = dlgInput.value.trim().toLowerCase();
      let total = 0;
      dlgGroups.forEach((grp) => {
        const items = grp.querySelectorAll(".bd-item");
        if (items.length === 0) { grp.hidden = Boolean(q); if (!grp.hidden) total += 1; return; }
        let gv = 0;
        items.forEach((li) => {
          const match = !q || (li.getAttribute("data-bd-search") || "").includes(q);
          li.hidden = !match;
          if (match) gv += 1;
        });
        grp.hidden = gv === 0;
        total += gv;
      });
      if (dlgEmpty) dlgEmpty.hidden = total > 0;
    });
  }

  /* Studied Progress Persistence */
  function loadStudied() { try { return JSON.parse(localStorage.getItem(STUDIED_KEY) || "{}"); } catch { return {}; } }
  function saveStudied(map) { try { localStorage.setItem(STUDIED_KEY, JSON.stringify(map)); } catch {} }
  function renderStudiedUI() {
    const studied = loadStudied();
    const countEl = document.getElementById("studied-count");
    if (countEl) countEl.textContent = String(Object.values(studied).filter(Boolean).length);
    document.querySelectorAll("[data-check-for]").forEach((el) => { el.hidden = !studied[el.getAttribute("data-check-for")]; });
    const btn = document.getElementById("studied-toggle");
    if (btn) {
      const done = Boolean(studied[btn.getAttribute("data-topic-id")]);
      btn.classList.toggle("done", done);
      btn.setAttribute("aria-pressed", String(done));
      const icon = btn.querySelector(".studied-icon");
      const label = btn.querySelector(".studied-label");
      if (icon) icon.textContent = done ? "✓" : "○";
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

  /* Dual-Mode Quiz: All Questions vs Flashcard Drill */
  let jumpToCard = null;
  document.querySelectorAll(".quiz-panel").forEach((panel) => {
    const cards = Array.from(panel.querySelectorAll(".q-card"));
    const scoreBadge = panel.querySelector(".score-badge");
    const revealBtn = panel.querySelector("[data-quiz-reveal]");
    const resetBtn = panel.querySelector("[data-quiz-reset]");
    const modeBtns = panel.querySelectorAll("[data-mode]");
    const fcBar = panel.querySelector("[data-fc-bar]");
    const fcCount = panel.querySelector("[data-fc-count]");
    const fcPrev = panel.querySelector("[data-fc-prev]");
    const fcNext = panel.querySelector("[data-fc-next]");
    const fcPips = Array.from(panel.querySelectorAll("[data-fc-jump]"));
    const answerKey = panel.querySelector("details.answer-key");
    const total = cards.length;
    const answers = new Map();
    let mode = "all";
    let fcIdx = 0;

    function syncMode() {
      const isFc = mode === "flashcard";
      panel.classList.toggle("is-flashcard", isFc);
      if (fcBar) fcBar.hidden = !isFc;
      modeBtns.forEach((b) => {
        const on = b.getAttribute("data-mode") === mode;
        b.classList.toggle("active", on);
        b.setAttribute("aria-pressed", String(on));
      });
      cards.forEach((c, i) => { c.hidden = isFc && i !== fcIdx; });
      if (fcCount) fcCount.textContent = `Card ${fcIdx + 1} of ${total}`;
      if (fcPrev) fcPrev.disabled = fcIdx <= 0;
      if (fcNext) fcNext.disabled = fcIdx >= total - 1;
      fcPips.forEach((p, i) => {
        p.classList.toggle("is-current", i === fcIdx);
        const cid = cards[i] && cards[i].id;
        p.classList.toggle("is-ok", answers.get(cid) === true);
        p.classList.toggle("is-bad", answers.get(cid) === false);
      });
    }

    jumpToCard = (card) => {
      const idx = cards.indexOf(card);
      if (idx >= 0 && mode === "flashcard") { fcIdx = idx; syncMode(); }
      card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      card.classList.remove("highlight");
      void card.offsetWidth;
      card.classList.add("highlight");
      setTimeout(() => card.classList.remove("highlight"), 2200);
    };

    modeBtns.forEach((b) => {
      b.addEventListener("click", () => { mode = b.getAttribute("data-mode") || "all"; syncMode(); });
    });
    if (fcPrev) fcPrev.addEventListener("click", () => { if (fcIdx > 0) { fcIdx -= 1; syncMode(); } });
    if (fcNext) fcNext.addEventListener("click", () => { if (fcIdx < total - 1) { fcIdx += 1; syncMode(); } });
    fcPips.forEach((p) => p.addEventListener("click", () => { fcIdx = Number(p.getAttribute("data-fc-jump")) || 0; syncMode(); }));

    function updateScore() {
      let ok = 0;
      answers.forEach((v) => { if (v) ok += 1; });
      if (scoreBadge) scoreBadge.textContent = `${ok} / ${total} correct`;
      syncMode();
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
        if (!sel) { fb.textContent = `Official answer: ${official}`; fb.className = "q-feedback ok"; }
        else if (sel === official) { fb.textContent = `Correct! (${official})`; fb.className = "q-feedback ok"; }
        else { fb.textContent = `Chose ${sel} — official answer: ${official}.`; fb.className = "q-feedback bad"; }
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
      fcIdx = 0;
      updateScore();
    });
    updateScore();
  });

  document.addEventListener("click", (e) => {
    const jump = e.target.closest(".q-jump-link");
    if (!jump) return;
    const pop = jump.closest("[popover]");
    if (pop && supportsPopover) { try { pop.hidePopover(); } catch {} }
    const href = jump.getAttribute("href");
    if (href && href.startsWith("#")) {
      const card = document.querySelector(href);
      if (card) { e.preventDefault(); if (jumpToCard) jumpToCard(card); else card.scrollIntoView({ behavior: "smooth", block: "nearest" }); }
    }
  });
})();
