---
title: "groldar-signal-flag Theme Demo"
---

## What This Demo Verifies

This prose card is rendered from `exampleSite/content/_index.md` using the optional `{{ with .Content }}` block on the home page template.

- **Element cards above** pull stats dynamically from `[[params.elements]]`, section content counts, and `data/pools/element<N>.json` — including **Element 9**, which intentionally has no content directory and no pool file to test empty-state rendering.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-signal-flag Look

A loud, high-contrast look drawn from maritime signal flags: red, yellow, blue, black and white; 3px outlines with hard offset shadows; heavy uppercase headings with marker-highlight underlines; a pennant strip along the top bar and a checkerboard flag on the home hero. Dark mode swaps to deep navy with cream outlines and signal yellow accents.

- **Type:** Helvetica / Arial system stacks; `Arial Black` (falling back to bold Arial) for display headings.
- **Palette:** flag red `#d1271b`, yellow `#ffcf00`, blue `#0a3ea8`, ink `#111111`; dark mode navy `#0b0f24` / cream `#f2ead0`.
- **Signature details:** press-down buttons (shadow collapses on `:active`), per-card flag-colour headers, inverted black active nav item, yellow caption bars on figures.
