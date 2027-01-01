---
title: "groldar-radar-scope Theme Demo"
---

## What This Demo Verifies

This prose card is rendered from `exampleSite/content/_index.md` using the optional `{{ with .Content }}` block on the home page template.

- **Element cards above** pull stats dynamically from `[[params.elements]]`, section content counts, and `data/pools/element<N>.json` — including **Element 9**, which intentionally has no content directory and no pool file to test empty-state rendering.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-radar-scope Look

A radar-console look: phosphor green on near-black with a faint plotting grid, monospaced chrome, reticle corner ticks on panels, and a home-page hero rendered as a scope with range rings and a slowly rotating sweep (static under `prefers-reduced-motion`). Light mode is a daylight chart-room (sage paper, deep-green ink); the status bar and hero scope stay dark in both modes.

- **Type:** system sans for prose (readability over long chapters); monospace for headings, navigation, labels and metadata.
- **Palette:** scope `#040907`, phosphor `#46f59a`, cyan `#4fd8ea`, amber `#ffbe3d`; light mode `#dfe8e2` / `#00693c`.
- **Signature details:** conic-gradient radar sweep, `//` section prefixes, `FIG ▸` captions, bracketed brand badge, soft glow only in dark mode.
