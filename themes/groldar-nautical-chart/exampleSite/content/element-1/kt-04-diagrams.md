---
title: "Vector SVG & Mermaid Diagrams"
element: 1
subelement: "B"
subelement_title: "Visual & Minimal States"
key_topic: 4
weight: 4
status: "draft"
summary: "Demonstrates inline --svg-* theme-aware SVG diagrams and on-demand Mermaid flowcharts."
sources:
  - "exampleSite/scripts/generate_demo_diagram.py (stdlib Python SVG generator)"
  - "Mermaid v11 ESM module (loaded only on pages using the mermaid shortcode)"
---

The theme supports two diagram pathways: crisp, zero-JS inline SVGs via the `diagram` shortcode, and flow/state charts via the `mermaid` shortcode.

## Inline SVG Diagram (`diagram` shortcode)

Toggle between **Light** and **Dark** mode in the top bar and watch every line, surface, axis, and swatch update automatically through the `--svg-*` CSS custom property contract.

{{< diagram src="diagrams/demo/sample-waveform.svg" caption="Dual-trace waveform showing `sin(θ)` and `cos(θ)` alongside every `--svg-*` color token defined by the theme." >}}

## Mermaid Flowchart (`mermaid` shortcode)

Pages that invoke `mermaid` set `.Store.Set "hasMermaid" true`, so the Mermaid script is **only** loaded on pages that actually render a chart.

{{< mermaid caption="Build-time resolution flow from content and canonical JSON into static HTML." >}}
flowchart LR
  A["content/*.md"] --> H["Hugo Build"]
  B["data/pools/elementN.json"] --> H
  C["assets/diagrams/*.svg"] --> H
  D["themes/groldar-nautical-chart/"] --> H
  H --> O["Static HTML + CSS + JS"]
{{< /mermaid >}}
