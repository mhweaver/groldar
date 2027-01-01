---
title: "Rail Navigation, Docked Quiz & Card Deck"
element: 2
subelement: "A"
subelement_title: "Navigation & Reading Flow"
key_topic: 1
weight: 1
status: "approved"
summary: "Walkthrough of the slim vertical element rail, slide-over syllabus shelf, tabbed home workbench, docked quiz companion, and Card View mode."
sources:
  - "groldar-splitdeck client script (themes/groldar-splitdeck/assets/js/site.js)"
  - "groldar-splitdeck print stylesheet (themes/groldar-splitdeck/assets/css/print.css)"
---

This chapter documents every workspace interaction provided by `groldar-splitdeck`.

## Vertical Element Rail & Syllabus Shelf

On desktop (`>= 840px`), navigation occupies a single `64px` dark slate rail instead of a horizontal navbar and wide sidebar:

- Click **E1**, **E2**, or **E9** directly to switch elements.
- Click **Find** or press `/` (`Ctrl+K` / `⌘K`) to open the slide-over **Syllabus Shelf** and filter live by title or Q-ID (`1-2A1`).
- On narrow screens (`< 840px`), the rail pivots cleanly into a compact horizontal top bar.

## Side-by-Side Docked Quiz Companion

Open **KT 2: Question Badges, Popovers & Quiz** or **KT 2: Long-Form Chapter** on a wide desktop window (`>= 1100px`):

1. The `.quiz-panel` docks automatically into the sticky right companion pane so prose and questions sit side by side.
2. Click **Inline / Dock Right** in the quiz header to toggle between side-by-side and traditional bottom-of-chapter placement.
3. Click **Card View / All Cards** to step through one question card at a time.
4. Click any inline `q` badge jump link to highlight and reveal that card inside the companion deck.

## Tabbed Home Workbench

Return to the home page to filter the live syllabus ledger directly via the **All / E1 / E2 / E9** tabs or the right-hand **Quick Jump Search** box alongside live progress bars.
