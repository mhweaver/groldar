---
title: "groldar-field-manual Theme Demo"
---

## What This Demo Verifies

This prose card is rendered from `exampleSite/content/_index.md` using the optional `{{ with .Content }}` block on the home page template.

- **Element cards above** pull stats dynamically from `[[params.elements]]`, section content counts, and `data/pools/element<N>.json` — including **Element 9**, which intentionally has no content directory and no pool file to test empty-state rendering.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-field-manual Look

A printed technical-manual look: warm paper, serif text, hairline rules and double-ruled title page, stamped status badges, auto-numbered sections (`1.`, `1.1`) and figures (`Fig. 1.`), booktabs-style tables, and a worksheet-style quiz. Dark mode is a lamp-lit night reading palette.

- **Type:** system serif stack (Iowan Old Style / Palatino / Charter / Georgia) for prose; a humanist sans for UI chrome; Courier-style mono for code and counts.
- **Palette:** parchment `#ece4cf`, ink navy `#1d3b61`, stamp red `#9c2f1c`, verdigris `#2c6a5d`.
- **Signature details:** drop cap on the first paragraph, CSS-counter section / figure numbering, rotated rubber-stamp badges, ruled-paper body background.
