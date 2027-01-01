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

  /* Scroll progress fallback embedded on dock rim */
  if (!CSS.supports("animation-timeline", "scroll()")) {
    const progress = document.getElementById("dock-progress");
    if (progress) {
      const update = () => {
        const scrollable = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
        progress.style.transform = `scaleX(${Math.min(1, Math.max(0, window.scrollY / scrollable))})`;
      };
      window.addEventListener("scroll", update, { passive: true });
      update();
    }
  }

  /* Bottom-Anchored Syllabus Sheet Dialog */
  const sheet = document.getElementById("atlas-sheet");
  const openBtn = document.getElementById("atlas-open");
  const closeBtn = document.getElementById("atlas-close");
  const filterInput = document.getElementById("atlas-filter");
  const pills = document.querySelectorAll("[data-as-el]");
  const groups = document.querySelectorAll("[data-as-group]");
  const empty = document.getElementById("as-no-results");
  let activeEl = "all";

  function openSheet() { if (sheet && !sheet.open) { sheet.showModal(); if (filterInput) filterInput.focus(); } }
  if (sheet) {
    if (openBtn) openBtn.addEventListener("click", openSheet);
    if (closeBtn) closeBtn.addEventListener("click", () => sheet.close());
    sheet.addEventListener("click", (e) => { if (e.target === sheet) sheet.close(); });
    document.addEventListener("keydown", (e) => {
      const tag = e.target && e.target.tagName;
      const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.target.isContentEditable;
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) { e.preventDefault(); sheet.open ? sheet.close() : openSheet(); }
      else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); openSheet(); }
    });
  }
  function applyFilter() {
    const q = (filterInput ? filterInput.value : "").trim().toLowerCase();
    let total = 0;
    groups.forEach((grp) => {
      const el = grp.getAttribute("data-as-group");
      if (activeEl !== "all" && activeEl !== el) { grp.hidden = true; return; }
      const items = grp.querySelectorAll(".as-item");
      if (items.length === 0) { grp.hidden = Boolean(q); if (!grp.hidden) total += 1; return; }
      let gv = 0;
      items.forEach((li) => {
        const match = !q || (li.getAttribute("data-as-search") || "").includes(q);
        li.hidden = !match;
        if (match) gv += 1;
      });
      grp.querySelectorAll(".as-sub").forEach((sub) => {
        const has = Array.from(sub.querySelectorAll(".as-item")).some((li) => !li.hidden);
        sub.hidden = !has;
        if (q && has) sub.open = true;
      });
      grp.hidden = gv === 0;
      if ((q || activeEl === el) && gv > 0) grp.open = true;
      total += gv;
    });
    if (empty) empty.hidden = total > 0;
  }
  if (filterInput) filterInput.addEventListener("input", applyFilter);
  pills.forEach((pill) => {
    pill.addEventListener("click", () => {
      activeEl = pill.getAttribute("data-as-el") || "all";
      pills.forEach((p) => { const on = p === pill; p.classList.toggle("active", on); p.setAttribute("aria-pressed", String(on)); });
      applyFilter();
    });
  });

  /* Synced Studied Progress Persistence (header button + floating dock button) */
  function loadStudied() { try { return JSON.parse(localStorage.getItem(STUDIED_KEY) || "{}"); } catch { return {}; } }
  function saveStudied(map) { try { localStorage.setItem(STUDIED_KEY, JSON.stringify(map)); } catch {} }
  function renderStudiedUI() {
    const studied = loadStudied();
    const countEl = document.getElementById("studied-count");
    if (countEl) countEl.textContent = String(Object.values(studied).filter(Boolean).length);
    document.querySelectorAll("[data-check-for]").forEach((el) => { el.hidden = !studied[el.getAttribute("data-check-for")]; });
    const headerBtn = document.getElementById("studied-toggle");
    if (headerBtn) {
      const done = Boolean(studied[headerBtn.getAttribute("data-topic-id")]);
      headerBtn.classList.toggle("done", done);
      headerBtn.setAttribute("aria-pressed", String(done));
      const icon = headerBtn.querySelector(".studied-icon");
      const lbl = headerBtn.querySelector(".studied-label");
      if (icon) icon.textContent = done ? "✓" : "○";
      if (lbl) lbl.textContent = done ? "Studied" : "Mark as Studied";
    }
    const dockBtn = document.getElementById("dock-studied-toggle");
    if (dockBtn) {
      const done = Boolean(studied[dockBtn.getAttribute("data-topic-id")]);
      dockBtn.classList.toggle("done", done);
      dockBtn.setAttribute("aria-pressed", String(done));
      const icon = dockBtn.querySelector(".dock-check");
      const lbl = dockBtn.querySelector(".dock-studied-lbl");
      if (icon) icon.textContent = done ? "✓" : "○";
      if (lbl) lbl.textContent = done ? "Done" : "Study";
    }
  }
  ["studied-toggle", "dock-studied-toggle"].forEach((id) => {
    const btn = document.getElementById(id);
    if (!btn) return;
    btn.addEventListener("click", () => {
      const tid = btn.getAttribute("data-topic-id");
      const studied = loadStudied();
      studied[tid] = !studied[tid];
      saveStudied(studied);
      renderStudiedUI();
    });
  });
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
      if (card) { card.classList.remove("highlight"); void card.offsetWidth; card.classList.add("highlight"); setTimeout(() => card.classList.remove("highlight"), 2200); }
    }
  });

  /* Quiz interaction */
  document.querySelectorAll(".quiz-panel").forEach((panel) => {
    const cards = Array.from(panel.querySelectorAll(".q-card"));
    const scoreBadge = panel.querySelector(".score-badge");
    const revealBtn = panel.querySelector("[data-quiz-reveal]");
    const resetBtn = panel.querySelector("[data-quiz-reset]");
    const answerKey = panel.querySelector("details.answer-key");
    const total = cards.length;
    const answers = new Map();
    function updateScore() { let ok = 0; answers.forEach((v) => { if (v) ok += 1; }); if (scoreBadge) scoreBadge.textContent = `${ok} / ${total} correct`; }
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
      updateScore();
    });
    updateScore();
  });
})();
