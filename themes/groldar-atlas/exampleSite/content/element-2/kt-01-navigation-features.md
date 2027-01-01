---
title: "Floating Dock, Bottom Sheet & Breakout Grid"
element: 2
subelement: "A"
subelement_title: "Navigation & Reading Flow"
key_topic: 1
weight: 1
status: "approved"
summary: "Walkthrough of the zero-topbar canvas, floating frosted bottom command dock, bottom-anchored Syllabus Sheet dialog, and CSS Grid breakout layout."
sources:
  - "groldar-atlas client script (themes/groldar-atlas/assets/js/site.js)"
  - "groldar-atlas print stylesheet (themes/groldar-atlas/assets/css/print.css)"
---

This chapter documents every distraction-free interaction pattern introduced by `groldar-atlas`.

## Floating Bottom Command Dock

- Look along the bottom edge of the viewport: the frosted pill dock stays out of the reading line while keeping **Home**, **Atlas**, **← / →** page navigation, a synced **Study** button, and **Dark / Light** one click away.
- The subtle teal hairline along the top edge of the dock tracks reading scroll progress natively (with a passive JS fallback).

## Bottom-Anchored Syllabus Sheet

Click **Atlas** in the dock (or press `/` / `Ctrl+K`) to raise the native `<dialog id="atlas-sheet" closedby="any">`:

- Filter across elements with pill toggles (**All**, **E1**, **E2**, **E9**).
- Search live by title, subelement name, or question ID (`1-2A1`).

## Breakout Gallery Canvas

Visit **KT 4: Vector SVG & Mermaid Diagrams** or **KT 2: Question Badges, Popovers & Quiz** on desktop to see how figures, tables, and quizzes automatically widen beyond the `66ch` prose column into the gallery track.
