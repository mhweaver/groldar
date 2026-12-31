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

  /* ---------------- Responsive Sidebar Drawer ---------------- */
  const drawer = document.getElementById("sidebar-drawer");
  const openBtn = document.getElementById("drawer-open");
  const closeBtn = document.getElementById("drawer-close");
  const backdrop = document.getElementById("drawer-backdrop");
  const topbar = document.getElementById("topbar");
  const mainContent = document.getElementById("main-content");
  const mobileMql = window.matchMedia("(max-width: 899px)");
  const supportsPopover = Object.hasOwn(HTMLElement.prototype, "popover");

  let drawerOpen = false;

  function syncDrawerMode() {
    if (!drawer) return;
    if (mobileMql.matches) {
      drawer.setAttribute("role", "dialog");
      drawer.setAttribute("aria-label", "Navigation menu");
      if (supportsPopover) {
        drawer.setAttribute("popover", "manual");
      }
    } else {
      closeDrawer(false);
      drawer.removeAttribute("role");
      drawer.removeAttribute("aria-modal");
      drawer.removeAttribute("popover");
      drawer.setAttribute("aria-label", "Study Guide Navigation");
    }
  }

  function openDrawer() {
    if (!drawer || !mobileMql.matches || drawerOpen) return;
    drawerOpen = true;
    if (supportsPopover && drawer.hasAttribute("popover")) {
      drawer.showPopover();
    } else {
      drawer.classList.add("is-open");
      if (backdrop) backdrop.hidden = false;
    }
    drawer.setAttribute("aria-modal", "true");
    if (mainContent) mainContent.inert = true;
    if (topbar) topbar.inert = true;
    if (openBtn) openBtn.setAttribute("aria-expanded", "true");
    if (closeBtn) closeBtn.focus({ preventScroll: true });
  }

  function closeDrawer(restoreFocus = true) {
    if (!drawer || !drawerOpen) return;
    drawerOpen = false;
    if (supportsPopover && drawer.hasAttribute("popover")) {
      try { drawer.hidePopover(); } catch {}
    }
    drawer.classList.remove("is-open");
    if (backdrop) backdrop.hidden = true;
    drawer.removeAttribute("aria-modal");
    if (mainContent) mainContent.inert = false;
    if (topbar) topbar.inert = false;
    if (openBtn) {
      openBtn.setAttribute("aria-expanded", "false");
      if (restoreFocus) openBtn.focus({ preventScroll: true });
    }
  }

  if (drawer) {
    syncDrawerMode();
    mobileMql.addEventListener("change", syncDrawerMode);
    if (openBtn) openBtn.addEventListener("click", openDrawer);
    if (closeBtn) closeBtn.addEventListener("click", () => closeDrawer(true));
    if (backdrop) backdrop.addEventListener("click", () => closeDrawer(true));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && drawerOpen) closeDrawer(true);
    });
    drawer.addEventListener("click", (e) => {
      if (e.target.closest("a") && mobileMql.matches) closeDrawer(false);
    });
  }

  /* ---------------- Sidebar Filter & Element Tabs ---------------- */
  const filterInput = document.getElementById("nav-filter");
  const elTabs = document.querySelectorAll("[data-el-filter]");
  const elGroups = document.querySelectorAll("[data-el-group]");
  const noResults = document.getElementById("nav-no-results");
  let activeEl = "all";

  function applyNavFilter() {
    const q = (filterInput ? filterInput.value : "").trim().toLowerCase();
    let totalVisible = 0;

    elGroups.forEach((group) => {
      const elNum = group.getAttribute("data-el-group");
      const elMatch = activeEl === "all" || activeEl === elNum;
      if (!elMatch) {
        group.hidden = true;
        return;
      }

      const items = group.querySelectorAll(".nav-topic-item");
      if (items.length === 0) {
        group.hidden = Boolean(q);
        if (!group.hidden) totalVisible += 1;
        return;
      }

      let groupVisible = 0;
      items.forEach((li) => {
        const hay = li.getAttribute("data-search") || "";
        const match = !q || hay.includes(q);
        li.hidden = !match;
        if (match) groupVisible += 1;
      });

      group.querySelectorAll(".nav-sub").forEach((sub) => {
        const hasVisible = Array.from(sub.querySelectorAll(".nav-topic-item")).some((li) => !li.hidden);
        sub.hidden = !hasVisible;
        if (q && hasVisible) sub.open = true;
      });

      group.hidden = groupVisible === 0;
      if ((q || activeEl === elNum) && groupVisible > 0) group.open = true;
      totalVisible += groupVisible;
    });

    if (noResults) noResults.hidden = totalVisible > 0;
  }

  if (filterInput) filterInput.addEventListener("input", applyNavFilter);
  elTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      activeEl = tab.getAttribute("data-el-filter") || "all";
      elTabs.forEach((t) => {
        const isOn = t === tab;
        t.classList.toggle("active", isOn);
        t.setAttribute("aria-pressed", String(isOn));
      });
      applyNavFilter();
    });
  });

  /* ---------------- Studied Progress Persistence ---------------- */
  function loadStudied() {
    try {
      return JSON.parse(localStorage.getItem(STUDIED_KEY) || "{}");
    } catch {
      return {};
    }
  }

  function saveStudied(map) {
    try {
      localStorage.setItem(STUDIED_KEY, JSON.stringify(map));
    } catch {}
  }

  function renderStudiedUI() {
    const studied = loadStudied();
    const studiedCountEl = document.getElementById("studied-count");
    const count = Object.values(studied).filter(Boolean).length;
    if (studiedCountEl) studiedCountEl.textContent = String(count);

    document.querySelectorAll("[data-check-for]").forEach((el) => {
      const tid = el.getAttribute("data-check-for");
      el.hidden = !studied[tid];
    });

    const btn = document.getElementById("studied-toggle");
    if (btn) {
      const tid = btn.getAttribute("data-topic-id");
      const done = Boolean(studied[tid]);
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

  /* ---------------- Inline Question Popover Wiring ---------------- */
  if (supportsPopover) {
    const probe = document.createElement("div");
    probe.popover = "hint";
    if (probe.popover !== "hint") {
      document.addEventListener(
        "beforetoggle",
        (e) => {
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
        },
        true
      );
    }

    document.addEventListener(
      "toggle",
      (e) => {
        const target = e.target;
        if (!target || !target.id) return;
        const expanded = e.newState === "open";
        document
          .querySelectorAll(`[popovertarget="${CSS.escape(target.id)}"]`)
          .forEach((btn) => btn.setAttribute("aria-expanded", String(expanded)));
      },
      true
    );
  }

  document.addEventListener("click", (e) => {
    const jump = e.target.closest(".q-jump-link");
    if (!jump) return;
    const pop = jump.closest("[popover]");
    if (pop && supportsPopover) {
      try { pop.hidePopover(); } catch {}
    }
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

  /* ---------------- Interactive Pool Quiz ---------------- */
  document.querySelectorAll(".quiz-panel").forEach((panel) => {
    const cards = Array.from(panel.querySelectorAll(".q-card"));
    const scoreBadge = panel.querySelector(".score-badge");
    const revealBtn = panel.querySelector("[data-quiz-reveal]");
    const resetBtn = panel.querySelector("[data-quiz-reset]");
    const answerKey = panel.querySelector("details.answer-key");
    const total = cards.length;
    const answers = new Map();

    function updateScore() {
      let correct = 0;
      answers.forEach((isRight) => {
        if (isRight) correct += 1;
      });
      if (scoreBadge) {
        scoreBadge.textContent = `${correct} / ${total} correct`;
      }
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
          feedback.textContent = `Correct! (${official})`;
          feedback.className = "q-feedback ok";
        } else {
          feedback.textContent = `Not quite — you chose ${selectedChoice}. Official answer: ${official}.`;
          feedback.className = "q-feedback bad";
        }
      }
    }

    cards.forEach((card) => {
      const qid = card.id;
      card.querySelectorAll(".choice-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = btn.getAttribute("data-choice");
          const official = card.getAttribute("data-answer");
          answers.set(qid, picked === official);
          revealCard(card, picked);
          updateScore();
        });
      });
    });

    if (revealBtn) {
      revealBtn.addEventListener("click", () => {
        cards.forEach((card) => {
          if (!answers.has(card.id)) revealCard(card, null);
        });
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
          if (feedback) {
            feedback.textContent = "";
            feedback.className = "q-feedback";
          }
        });
        if (answerKey) answerKey.open = false;
        updateScore();
      });
    }

    updateScore();
  });
})();
