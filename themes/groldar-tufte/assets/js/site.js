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

  /* ---------------- Scroll-state header fallback ---------------- */
  if (!CSS.supports("container-type", "scroll-state")) {
    const bar = document.getElementById("topbar");
    let lastY = window.scrollY;
    window.addEventListener("scroll", () => {
      const maxY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
      const y = Math.max(0, Math.min(window.scrollY, maxY));
      if (y === lastY) return;
      if (bar) bar.classList.toggle("is-hidden", y > lastY && y > bar.offsetHeight + 20);
      lastY = y;
    }, { passive: true });
  }

  /* ---------------- Scroll progress fallback ---------------- */
  if (!CSS.supports("animation-timeline", "scroll()")) {
    const progress = document.getElementById("read-progress");
    if (progress) {
      const update = () => {
        const scrollable = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
        progress.style.transform = `scaleX(${Math.min(1, Math.max(0, window.scrollY / scrollable))})`;
      };
      window.addEventListener("scroll", update, { passive: true });
      update();
    }
  }

  /* ---------------- Modal Index Dialog ---------------- */
  const dialog = document.getElementById("site-index-dialog");
  const openBtn = document.getElementById("index-open");
  const closeBtn = document.getElementById("index-close");
  const filterInput = document.getElementById("nav-filter");
  const elTabs = document.querySelectorAll("[data-el-filter]");
  const elGroups = document.querySelectorAll("[data-el-group]");
  const noResults = document.getElementById("nav-no-results");
  let activeEl = "all";

  function openIndex() {
    if (!dialog || dialog.open) return;
    dialog.showModal();
    if (filterInput) filterInput.focus();
  }
  if (dialog) {
    if (openBtn) openBtn.addEventListener("click", openIndex);
    document.querySelectorAll("[data-open-index]").forEach((btn) => btn.addEventListener("click", openIndex));
    if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
    // Fallback backdrop click dismiss for browsers lacking closedby="any"
    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) dialog.close();
    });
    document.addEventListener("keydown", (e) => {
      const tag = e.target && e.target.tagName;
      const inField = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.target.isContentEditable;
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        dialog.open ? dialog.close() : openIndex();
      } else if (e.key === "/" && !inField && !e.metaKey && !e.ctrlKey && !e.altKey) {
        e.preventDefault();
        openIndex();
      }
    });
  }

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
      const items = group.querySelectorAll(".idx-item");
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
      group.querySelectorAll(".idx-sub").forEach((sub) => {
        const hasVisible = Array.from(sub.querySelectorAll(".idx-item")).some((li) => !li.hidden);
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

  /* ---------------- Active Heading Highlight in Margin TOC ---------------- */
  const tocLinks = Array.from(document.querySelectorAll(".margin-toc a"));
  if (tocLinks.length > 0 && "IntersectionObserver" in window) {
    const byId = new Map();
    tocLinks.forEach((a) => {
      const id = decodeURIComponent((a.getAttribute("href") || "").replace(/^#/, ""));
      if (id) byId.set(id, a);
    });
    const headings = Array.from(byId.keys()).map((id) => document.getElementById(id)).filter(Boolean);
    if (headings.length > 0) {
      const observer = new IntersectionObserver((entries) => {
        const visible = entries.filter((en) => en.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length > 0) {
          tocLinks.forEach((a) => a.classList.remove("is-active"));
          const link = byId.get(visible[0].target.id);
          if (link) link.classList.add("is-active");
        }
      }, { rootMargin: "-10% 0px -70% 0px" });
      headings.forEach((h) => observer.observe(h));
    }
  }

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
    ["studied-count", "margin-studied-count"].forEach((id) => {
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

  /* ---------------- Inline Question Popover Wiring ---------------- */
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

  /* ---------------- Interactive Problem Set Quiz ---------------- */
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
      answers.forEach((isRight) => { if (isRight) correct += 1; });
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
          feedback.textContent = `Official answer: ${official.toLowerCase()}`;
          feedback.className = "q-feedback ok";
        } else if (selectedChoice === official) {
          feedback.textContent = `Correct (${official.toLowerCase()}).`;
          feedback.className = "q-feedback ok";
        } else {
          feedback.textContent = `Selected ${selectedChoice.toLowerCase()}; official answer is ${official.toLowerCase()}.`;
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
        updateScore();
      });
    }
    updateScore();
  });
})();
