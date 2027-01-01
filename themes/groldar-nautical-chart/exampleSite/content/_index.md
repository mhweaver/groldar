---
title: "groldar-nautical-chart Theme Demo"
---

## What This Demo Verifies

This `exampleSite` exercises **every** layout, shortcode, navigation control, accessibility state, and visual token provided by the theme without depending on any external study guide content:

- **Home & section listings** render Element cards, Subelement groupings, topic counts, and an intentional empty Element (`Element 9`) to test missing-content fallbacks.
- **Top bar & sidebar** display site-defined branding, drafted/total progress, live topic/Q-ID filtering, element filter tabs, and a light/dark mode toggle backed by `localStorage` under an isolated `storage_prefix`.
- **Every chapter page** exercises a distinct theme feature: prose typography, inline `q` popovers, interactive `pool-quiz`, `formula` boxes, `--svg-*` vector diagrams, Mermaid charts, stub layout, and long-form reading.

## About the groldar-nautical-chart Look

Coastal Admiralty hydrographic atlas: warm chart vellum, seafoam bathymetric tints, serif chart headings, beacon-magenta radio aids, alternating latitude/longitude neatlines, and a dusk chartroom dark mode.

- **Type:** serif display stack (Iowan Old Style / Palatino / Charter / Georgia) for titles and headings; clean sans for body prose; monospace for bearings, counts, and labels.
- **Palette:** chart vellum `#f2ede0` / chartroom `#0e1b22`, Admiralty slate `#132c3d`, radio-beacon magenta `#942668` / `#f294ca`, buoy sea-teal `#15626a` / `#72d4d0`.
- **Signature details:** alternating lat/lon neatline borders, concentric compass-rose hero plate, pill-shaped radio-aid badges, `CHART NOTE ·` captions.
