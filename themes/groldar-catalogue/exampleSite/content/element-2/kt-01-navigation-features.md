---
title: "Masthead, Matrix Filtering & Spec Column"
element: 2
subelement: "A"
subelement_title: "Navigation & Reading Flow"
key_topic: 1
weight: 1
status: "approved"
summary: "Walkthrough of the multi-cell masthead, horizontal section strip, live master index matrix, sticky left spec column, and 2-column exam sheet."
sources:
  - "groldar-catalogue client script (themes/groldar-catalogue/assets/js/site.js)"
  - "groldar-catalogue print stylesheet (themes/groldar-catalogue/assets/css/print.css)"
---

This chapter documents every architectural navigation control in `groldar-catalogue`.

## Multi-Cell Masthead & Section Strip

- **Masthead cells:** Brand identification, live `TOPICS` count, `STUDIED` counter, `INDEX /` quick-finder dialog trigger, and `DARK / LIGHT` switch are arranged in crisp `1px`-bordered cells.
- **Horizontal section strip:** Sticky navigation bar listing `00 OVERVIEW`, guide pages, and every Element configured in `[[params.elements]]`.

## Master Curriculum Matrix (Home)

The home page skips rounded hero boxes and 3-up cards entirely. Instead, it pairs a split typographic/action band directly above a dense, responsive `<table>`:

- Filter rows by Element tab (`ALL`, `E1`, `E2`, `E9`).
- Search live by topic title, subelement name, key topic code, or question ID (`1-2A1`).
- On narrow viewports (`<= 720px`), table rows automatically re-stack with inline field labels.

## Sticky Left Specification Column & 2-Column Exam Sheet

Inner chapters split into a `248px` sticky spec column (tabular metadata, `MARK STUDIED` button, section contents, sibling links) and a main reading column featuring a **2-column examination sheet** for `pool-quiz` items on wide screens.
