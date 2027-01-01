---
title: "groldar-handbook Theme Demo"
---

## What This Demo Verifies

This `exampleSite` exercises **every** layout, shortcode, navigation control, accessibility state, and visual token provided by the theme without depending on any external study guide content:

- **Home & section listings** render Element cards, Subelement groupings, topic counts, and an intentional empty Element (`Element 9`) to test missing-content fallbacks.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-handbook Look

Unadorned engineering monograph modeled on cloth-bound university reference books. No boxed hero banner, no background patterns, no card borders, no decorative glyphs — just crisp paper, serif reading rhythm, hairline rules, and one oxblood burgundy accent.

- **Type:** serif display and prose (Iowan Old Style / Palatino / Charter / Georgia); plain sans-serif for small UI controls, table headers, and metadata.
- **Palette:** crisp paper `#fefefe` / dark stone `#151412`, printer's black `#1b1a18`, cloth oxblood `#7a2328` / `#e08e92`.
- **Signature details:** open rule-separated title page, borderless top-ruled Element index columns, sentence-case headings throughout, book-style equations and tables.
