---
title: "Navigation, Theme & Print Features"
element: 2
subelement: "A"
subelement_title: "Navigation & Reading Flow"
key_topic: 1
weight: 1
status: "approved"
summary: "Walkthrough of sidebar search, element filter tabs, breadcrumbs, prev/next cards, dark mode, studied persistence, mobile drawer, and print CSS."
sources:
  - "groldar-nautical-chart client script (themes/groldar-nautical-chart/assets/js/site.js)"
  - "groldar-nautical-chart print stylesheet (themes/groldar-nautical-chart/assets/css/print.css)"
---

This chapter documents and lets you manually test every interactive navigation and chrome feature provided by `groldar-nautical-chart`.

## Sidebar Filter & Element Tabs

- **Live search input:** Type a word like `formula`, a subelement name, a key topic number (`kt 4`), or a question ID (`1-2A1`) in the sidebar search box. Matching elements and subelements expand automatically; non-matching items hide; clearing restores the previous state.
- **Element tabs (`All`, `E1`, `E2`, `E9`):** Generated dynamically from `[[params.elements]]`. Selecting `E9` demonstrates the empty-element fallback message (`No key topics scaffolded yet.`).

## Breadcrumbs & Previous / Next Cards

- At the top of every chapter, `.breadcrumb` links back to the home page and current section.
- At the bottom of every content page (home, guide pages, element overviews, subelement overviews, and key topic chapters), `.topic-nav` renders Previous and Next cards computed from a prefix (pre-order) traversal of the entire content tree (`partials/content-order.html` and `partials/page-nav.html`). On this chapter, **← Previous** links back to **Demo Element 2: Navigation & Progress** and **Next →** advances to **KT 2: Long-Form Chapter & Scroll Behavior**.

## Color Scheme Toggle & Persistence

Click the **Dark / Light** button in the top bar:

1. Switching away from your OS default stores `"light"` or `"dark"` in `localStorage` under `<storage_prefix>-color-scheme`.
2. An inline `<script>` in `<head>` applies the stored value before first paint to prevent a flash of the wrong theme.
3. Because this demo uses `storage_prefix = "groldar-nautical-chart-demo"`, toggling here does **not** overwrite the main GROLDAR study guide's preference on the same origin.

## Studied Progress Toggle

Click **Mark as Studied** in the chapter header to persist completion in `<storage_prefix>_studied`:

- The button flips to active state and updates `aria-pressed="true"`.
- A checkmark (`✓`) appears next to this chapter in the sidebar.
- The **Studied** counter in the top bar increments immediately across page loads.

## Mobile Drawer & Print Stylesheet

- **Narrow viewports:** Resize the window below the mobile breakpoint to test the hamburger menu button, slide-out drawer, backdrop overlay, and close button.
- **Print preview:** Open your browser's Print dialog to confirm `assets/css/print.css` hides navigation chrome and formats prose, formulas, diagrams, and quiz cards cleanly for paper or PDF output.
