---
title: "Question Badges & Interactive Quiz"
element: 1
subelement: "A"
subelement_title: "Core Content Components"
key_topic: 2
weight: 2
status: "ai-reviewed"
summary: "Demonstrates inline q popover badges (plain, citation, figure) and the interactive pool-quiz panel."
questions:
  - "1-2A1"
  - "1-2A2"
  - "1-2A3"
  - "1-2A4"
sources:
  - "Synthetic demo pool (exampleSite/data/pools/element1.json)"
  - "Native HTML Popover API & CSS Anchor Positioning specification"
---

This chapter tests inline question reference badges rendered with the `q` shortcode alongside the full `pool-quiz` trainer at the bottom of the page.

## Inline Badge Variants

Click or hover any badge below to inspect the question stem and four choices inside a non-spoiler popover:

- **Plain question (no citation or figure):** The end-of-chapter quiz is generated automatically from frontmatter and canonical JSON {{< q "1-2A1" >}}.
- **Question with `cfr_citation` metadata:** Inline popovers intentionally omit the correct answer so readers can test recall later {{< q "1-2A2" >}}.
- **Question with `figure` + `figure_image` metadata:** Shows a figure label and inline figure image above the question text inside both the popover and the quiz card below; site diagrams use CSS custom properties with light-mode fallbacks to adapt to dark mode automatically {{< q "1-2A3" >}}.
- **Question with `cfr_citation` metadata:** Setting a separate `storage_prefix` keeps the demo site's saved progress isolated from the main site {{< q "1-2A4" >}}.

Each popover includes a **Practice in quiz ↓** anchor that scrolls directly to the corresponding card below.

## Interactive Quiz Controls

In the panel below, try:

1. Selecting an incorrect option, then selecting the correct option to verify feedback and live score updates.
2. Clicking **Reveal All** to highlight every correct choice and answer key.
3. Clicking **Reset** to clear all selections and reset the score counter.
4. Expanding **Official Answer Key** for quick review.

{{< pool-quiz >}}
