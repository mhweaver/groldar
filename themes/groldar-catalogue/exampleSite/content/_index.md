---
title: "groldar-catalogue Theme Demo"
---

## What This Demo Verifies

This prose card is rendered from `exampleSite/content/_index.md` using the optional `{{ with .Content }}` block on the home page template.

- **Element cards above** pull stats dynamically from `[[params.elements]]`, section content counts, and `data/pools/element<N>.json` — including **Element 9**, which intentionally has no content directory and no pool file to test empty-state rendering.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.
