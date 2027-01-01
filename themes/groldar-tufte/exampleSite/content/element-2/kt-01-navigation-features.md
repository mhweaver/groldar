---
title: "Navigation, Modal Index & Margin Notes"
element: 2
subelement: "A"
subelement_title: "Navigation & Reading Flow"
key_topic: 1
weight: 1
status: "approved"
summary: "Walkthrough of the auto-hiding editorial header, keyboard modal index dialog, sticky margin TOC, scroll hairline, dark mode, and print styles."
sources:
  - "groldar-tufte client script (themes/groldar-tufte/assets/js/site.js)"
  - "groldar-tufte print stylesheet (themes/groldar-tufte/assets/css/print.css)"
---

This chapter documents every navigation and reading paradigm introduced by `groldar-tufte`.

## Modal Index Dialog (`/` or `⌘K`)

Instead of dedicating 300px of permanent width to a sidebar, `groldar-tufte` keeps the entire curriculum tree inside a native `<dialog id="site-index-dialog" closedby="any">`:

- Press `/` or `Ctrl+K` (`⌘K`), or click **Index** in the top running bar.
- Filter live by chapter title, subelement name, or question ID (for example `1-2A1`).
- Use the **Part** pills to restrict results to a single exam element, including **Part 9** (empty-state fallback).

## Auto-Hiding Running Bar & Scroll Progress

Scroll down through this page to watch two quiet editorial cues:

1. The `2.5px` oxblood reading-progress hairline along the top edge tracks scroll position using CSS scroll-driven animations (with a passive JS fallback).
2. The compact `48px` running header slides out of view while scrolling downward and returns the moment you scroll upward or tab into it.

## Sticky Right Margin Column

On desktop viewports (`>= 1024px`), secondary metadata shifts out of the prose flow into the right margin:

- **Status badge** and **Mark as Studied** toggle (`localStorage` isolated via `storage_prefix`).
- **In This Chapter** outline rendered from `{{ .TableOfContents }}` with live `IntersectionObserver` highlighting.
- **Pool Questions** jump pills and **Reference Sources** bibliography.

## Print Stylesheet

Open Print Preview to verify `assets/css/print.css` hides the header, modal, progress hairline, and interactive controls while flowing margin citations cleanly below the prose on crisp white paper.
