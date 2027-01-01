---
title: "groldar-lookout Theme Demo"
---

## What This Demo Verifies

This `exampleSite` exercises **every** layout, shortcode, navigation control, accessibility state, and visual token provided by the theme without depending on any external study guide content:

- **Home & section listings** render Element cards, Subelement groupings, topic counts, and an intentional empty Element (`Element 9`) to test missing-content fallbacks.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-lookout Look

USGS topographic quad map and alpine radio-relay station: soft birch canvas, forest-pine accents, terracotta elevation contours, sturdy utility styling, and fire-tower night mode.

- **Type:** sturdy system sans for prose and headings; monospace for elevation stamps, counts, and navigation metadata.
- **Palette:** quad birch `#edf0e6` / fire tower `#111a14`, pine `#235a35` / `#80d498`, contour terracotta `#99461f` / `#f0996c`.
- **Signature details:** SVG topographic contour lines and `▲ ELEV. 4,280 FT` stamp on the hero, pine-and-terracotta rule hierarchy, `TOPO ▸` figure captions.
