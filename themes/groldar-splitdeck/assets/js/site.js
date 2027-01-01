(() => {
  const PREFIX = document.documentElement.dataset.storagePrefix || "studyguide";
  const THEME_KEY = `${PREFIX}-color-scheme`;
  const STUDIED_KEY = `${PREFIX}_studied`;

  /* ---------------- Color Scheme Toggle ---------------- */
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
        if (target === system) {
          localStorage.removeItem(THEME_KEY);
          applyStoredTheme(null);
        } else {
          localStorage.setItem(THEME_KEY, target);
          applyStoredTheme(target);
        }
      } catch {
        applyStoredTheme(target);
      }
    });
    window.addEventListener("storage", (e) => {
      if (e.key === THEME_KEY) applyStoredTheme(e.newValue);
    });
  }

  /* ---------------- Slide-Over Syllabus Shelf ---------------- */
  const shelf = document.getElementById("syllabus-shelf");
  const shelfOpen = document.getElementById("shelf-open");
  const shelfClose = document.getElementById("shelf-close");
  const shelfFilter = document.getElementById("shelf-filter");
  const shelfChips = document.querySelectorAll("[data-shelf-el]");
  const shelfGroups = document.querySelectorAll("[data-shelf-group]");
  const shelfEmpty = document.getElementById("shelf-no-results");
  let activeShelfEl = "all";

  function openShelf() {
    if (!shelf || shelf.open) return;
    shelf.showModal();
    if (shelfFilter) shelfFilter.focus();
  }
  if (shelf) {
    if (shelfOpen) shelfOpen.addEventListener("click", openShelf);
    if (shelfClose) shelfClose.addEventListener("click", () => shelf.close());
    shelf.addEventListener("click", (e) => { if (e.target === shelf) shelf.close(); });
    document.addEventListener("keydown", (e) => {
      const tag = e.target && e.target.tagName;
      const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.target.isContentEditable;
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        shelf.open ? shelf.close() : openShelf();
      } else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) {
        e.preventDefault();
        openShelf();
      }
    });
  }

  function applyShelfFilter() {
    const q = (shelfFilter ? shelfFilter.value : "").trim().toLowerCase();
    let visible = 0;
    shelfGroups.forEach((group) => {
      const elNum = group.getAttribute("data-shelf-group");
      if (activeShelfEl !== "all" && activeShelfEl !== elNum) {
        group.hidden = true;
        return;
      }
      const items = group.querySelectorAll(".sd-tree-item");
      if (items.length === 0) {
        group.hidden = Boolean(q);
        if (!group.hidden) visible += 1;
        return;
      }
      let gv = 0;
      items.forEach((li) => {
        const match = !q || (li.getAttribute("data-search") || "").includes(q);
        li.hidden = !match;
        if (match) gv += 1;
      });
      group.querySelectorAll(".sd-tree-sub").forEach((sub) => {
        const has = Array.from(sub.querySelectorAll(".sd-tree-item")).some((li) => !li.hidden);
        sub.hidden = !has;
        if (q && has) sub.open = true;
      });
      group.hidden = gv === 0;
      if ((q || activeShelfEl === elNum) && gv > 0) group.open = true;
      visible += gv;
    });
    if (shelfEmpty) shelfEmpty.hidden = visible > 0;
  }
  if (shelfFilter) shelfFilter.addEventListener("input", applyShelfFilter);
  shelfChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      activeShelfEl = chip.getAttribute("data-shelf-el") || "all";
      shelfChips.forEach((c) => {
        const on = c === chip;
        c.classList.toggle("active", on);
        c.setAttribute("aria-pressed", String(on));
      });
      applyShelfFilter();
    });
  });

  /* ---------------- Home Workbench Tabbed Ledger & Search ---------------- */
  const homeTabs = document.querySelectorAll("[data-home-el]");
  const homeGroups = document.querySelectorAll("[data-home-group]");
  const homeSearch = document.getElementById("home-search");
  const homeEmpty = document.getElementById("home-no-results");
  let activeHomeEl = "all";

  function applyHomeFilter() {
    if (homeGroups.length === 0) return;
    const q = (homeSearch ? homeSearch.value : "").trim().toLowerCase();
    let totalVisible = 0;
    homeGroups.forEach((group) => {
      const elNum = group.getAttribute("data-home-group");
      if (activeHomeEl !== "all" && activeHomeEl !== elNum) {
        group.hidden = true;
        return;
      }
      const items = group.querySelectorAll(".sd-row-item");
      if (items.length === 0) {
        group.hidden = Boolean(q);
        if (!group.hidden) totalVisible += 1;
        return;
      }
      let gv = 0;
      items.forEach((li) => {
        const match = !q || (li.getAttribute("data-home-search") || "").includes(q);
        li.hidden = !match;
        if (match) gv += 1;
      });
      group.hidden = gv === 0;
      totalVisible += gv;
    });
    if (homeEmpty) homeEmpty.hidden = totalVisible > 0;
  }
  if (homeSearch) homeSearch.addEventListener("input", applyHomeFilter);
  homeTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      activeHomeEl = tab.getAttribute("data-home-el") || "all";
      homeTabs.forEach((t) => t.setAttribute("aria-pressed", String(t === tab)));
      applyHomeFilter();
    });
  });

  /* ---------------- Studied Progress Persistence ---------------- */
  function loadStudied() {
    try { return JSON.parse(localStorage.getItem(STUDIED_KEY) || "{}"); } catch { return {}; }
  }
  function saveStudied(map) {
    try { localStorage.setItem(STUDIED_KEY, JSON.stringify(map)); } catch {}
  }
  function renderStudiedUI() {
    const studied = loadStudied();
    const count = Object.values(studied).filter(Boolean).length;
    ["studied-count", "cockpit-studied"].forEach((id) => {
      const el = document.getElementById(id);
      if (el) el.textContent = String(count);
    });
    document.querySelectorAll("[data-check-for]").forEach((el) => {
      el.hidden = !studied[el.getAttribute("data-check-for")];
    });
    const btn = document.getElementById("studied-toggle");
    if (btn) {
      const done = Boolean(studied[btn.getAttribute("data-topic-id")]);
      btn.classList.toggle("done", done);
      btn.setAttribute("aria-pressed", String(done));
      const icon = btn.querySelector(".studied-icon");
      const label = btn.querySelector(".studied-label");
      if (icon) icon.textContent = done ? "✓" : "○";
      if (label) label.textContent = done ? "Studied" : "Mark as Studied";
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

  /* ---------------- Dockable Active Recall Companion + Card View ---------------- */
  const companionSlot = document.getElementById("companion-quiz-slot");
  const desktopDeskMql = window.matchMedia("(min-width: 1100px)");
  const quizPanel = document.querySelector(".quiz-panel");
  let quizPlaceholder = null;
  let userPrefersInline = false;

  if (quizPanel && companionSlot) {
    quizPlaceholder = document.createComment("sd-quiz-inline-anchor");
    quizPanel.parentNode.insertBefore(quizPlaceholder, quizPanel);

    const dockBtn = quizPanel.querySelector("[data-quiz-dock]");
    const syncDock = () => {
      const shouldDock = desktopDeskMql.matches && !userPrefersInline;
      if (shouldDock && quizPanel.parentNode !== companionSlot) {
        companionSlot.appendChild(quizPanel);
      } else if (!shouldDock && quizPlaceholder.parentNode && quizPanel.parentNode !== quizPlaceholder.parentNode) {
        quizPlaceholder.parentNode.insertBefore(quizPanel, quizPlaceholder.nextSibling);
      }
      if (dockBtn) {
        dockBtn.hidden = !desktopDeskMql.matches;
        dockBtn.setAttribute("aria-pressed", String(shouldDock));
        dockBtn.textContent = shouldDock ? "Inline" : "Dock Right";
      }
    };
    if (dockBtn) {
      dockBtn.addEventListener("click", () => {
        userPrefersInline = !userPrefersInline;
        syncDock();
      });
    }
    desktopDeskMql.addEventListener("change", syncDock);
    syncDock();
  }

  /* ---------------- Popover Wiring ---------------- */
  const supportsPopover = Object.hasOwn(HTMLElement.prototype, "popover");
  if (supportsPopover) {
    const probe = document.createElement("div");
    probe.popover = "hint";
    if (probe.popover !== "hint") {
      document.addEventListener("beforetoggle", (e) => {
        const target = e.target;
        if (
          e.newState === "open" &&
          target.getAttribute &&
          target.getAttribute("popover") === "hint" &&
          target.id &&
          document.querySelector(`[popovertarget="${CSS.escape(target.id)}"]`)
        ) {
          target.popover = "auto";
        }
      }, true);
    }
    document.addEventListener("toggle", (e) => {
      const target = e.target;
      if (!target || !target.id) return;
      const expanded = e.newState === "open";
      document.querySelectorAll(`[popovertarget="${CSS.escape(target.id)}"]`)
        .forEach((btn) => btn.setAttribute("aria-expanded", String(expanded)));
    }, true);
  }

  /* ---------------- Interactive Quiz + Card Deck Mode ---------------- */
  let jumpToQuizCard = null;
  document.querySelectorAll(".quiz-panel").forEach((panel) => {
    const cards = Array.from(panel.querySelectorAll(".q-card"));
    const scoreBadge = panel.querySelector(".score-badge");
    const revealBtn = panel.querySelector("[data-quiz-reveal]");
    const resetBtn = panel.querySelector("[data-quiz-reset]");
    const modeBtn = panel.querySelector("[data-quiz-mode]");
    const deckNav = panel.querySelector("[data-deck-nav]");
    const deckPos = panel.querySelector("[data-deck-pos]");
    const deckPrev = panel.querySelector("[data-deck-prev]");
    const deckNext = panel.querySelector("[data-deck-next]");
    const answerKey = panel.querySelector("details.answer-key");
    const total = cards.length;
    const answers = new Map();
    let cardMode = false;
    let deckIdx = 0;

    function syncDeck() {
      if (deckNav) deckNav.hidden = !cardMode;
      if (modeBtn) {
        modeBtn.setAttribute("aria-pressed", String(cardMode));
        modeBtn.textContent = cardMode ? "All Cards" : "Card View";
      }
      cards.forEach((c, i) => {
        c.hidden = cardMode && i !== deckIdx;
      });
      if (deckPos) deckPos.textContent = `${deckIdx + 1} / ${total}`;
      if (deckPrev) deckPrev.disabled = deckIdx <= 0;
      if (deckNext) deckNext.disabled = deckIdx >= total - 1;
    }

    jumpToQuizCard = (card) => {
      const idx = cards.indexOf(card);
      if (idx >= 0 && cardMode) {
        deckIdx = idx;
        syncDeck();
      }
      card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      card.classList.remove("highlight");
      void card.offsetWidth;
      card.classList.add("highlight");
      setTimeout(() => card.classList.remove("highlight"), 2200);
    };

    if (modeBtn) {
      modeBtn.addEventListener("click", () => { cardMode = !cardMode; syncDeck(); });
    }
    if (deckPrev) {
      deckPrev.addEventListener("click", () => { if (deckIdx > 0) { deckIdx -= 1; syncDeck(); } });
    }
    if (deckNext) {
      deckNext.addEventListener("click", () => { if (deckIdx < total - 1) { deckIdx += 1; syncDeck(); } });
    }

    function updateScore() {
      let correct = 0;
      answers.forEach((ok) => { if (ok) correct += 1; });
      if (scoreBadge) scoreBadge.textContent = `${correct} / ${total} correct`;
    }
    function revealCard(card, selectedChoice) {
      const official = card.getAttribute("data-answer");
      const feedback = card.querySelector(".q-feedback");
      card.querySelectorAll(".choice-btn").forEach((btn) => {
        const letter = btn.getAttribute("data-choice");
        btn.disabled = true;
        btn.classList.toggle("correct", letter === official);
        btn.classList.toggle("wrong", Boolean(selectedChoice && letter === selectedChoice && letter !== official));
      });
      if (feedback) {
        if (!selectedChoice) {
          feedback.textContent = `Official answer: ${official}`;
          feedback.className = "q-feedback ok";
        } else if (selectedChoice === official) {
          feedback.textContent = `Correct (${official})`;
          feedback.className = "q-feedback ok";
        } else {
          feedback.textContent = `Chose ${selectedChoice} — official answer: ${official}.`;
          feedback.className = "q-feedback bad";
        }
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
    if (revealBtn) {
      revealBtn.addEventListener("click", () => {
        cards.forEach((card) => { if (!answers.has(card.id)) revealCard(card, null); });
        if (answerKey) answerKey.open = true;
      });
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        answers.clear();
        cards.forEach((card) => {
          card.querySelectorAll(".choice-btn").forEach((btn) => {
            btn.disabled = false;
            btn.classList.remove("correct", "wrong");
          });
          const feedback = card.querySelector(".q-feedback");
          if (feedback) { feedback.textContent = ""; feedback.className = "q-feedback"; }
        });
        if (answerKey) answerKey.open = false;
        deckIdx = 0;
        syncDeck();
        updateScore();
      });
    }
    syncDeck();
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
      if (card) {
        e.preventDefault();
        if (jumpToQuizCard) jumpToQuizCard(card);
        else card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    }
  });
})();
