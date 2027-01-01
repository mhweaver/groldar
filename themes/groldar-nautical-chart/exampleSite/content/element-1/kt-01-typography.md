---
title: "Typography & Markdown Kitchen Sink"
element: 1
subelement: "A"
subelement_title: "Core Content Components"
key_topic: 1
weight: 1
status: "approved"
summary: "Tests headings, emphasis, links, nested lists, blockquotes, tables, code blocks, horizontal rules, and footnotes."
sources:
  - "groldar-nautical-chart theme stylesheet (themes/groldar-nautical-chart/assets/css/main.css)"
  - "Hugo Goldmark Markdown renderer configuration"
---

This chapter exercises the full range of standard Markdown elements inside the `.chapter-body` reading column.

## Second-Level Section Heading

Paragraph copy supports **strong emphasis**, *italic text*, ***bold italic***, ~~strikethrough~~, `inline code`, and [internal links using relref]({{< relref "/element-1/kt-02-question-badges" >}}). Footnote references appear inline like this[^demo-note] and resolve at the bottom of the article.

### Third-Level Heading

Unordered lists support nesting for hierarchical notes:

- Primary concept item
  - Supporting detail at level two
    - Edge case or caveat at level three
  - Second supporting detail
- Secondary concept item

Ordered lists render sequential procedures:

1. Define canonical questions in `data/pools/element<N>.json`.
2. Reference question IDs in chapter frontmatter and inline with the `q` shortcode.
3. End the chapter with the `pool-quiz` shortcode.

#### Fourth-Level Heading

> Blockquotes highlight concise definitions, regulatory principles, or key takeaways without competing with formula boxes or callouts.

### Tables & Data Formatting

| Shortcode | Purpose | Asset Requirement |
| :--- | :--- | :--- |
| `q` | Inline question badge with non-spoiler popover | `data/pools/element<N>.json` |
| `pool-quiz` | End-of-chapter interactive quiz & answer key | `element` + `questions` frontmatter |
| `formula` | Highlighted equation block with optional label & note | None (HTML/Unicode) |
| `diagram` | Responsive inline SVG figure with caption | SVG under `assets/` |
| `mermaid` | Client-side Mermaid diagram rendered on demand | CDN module loaded only if used |

### Code Blocks

Fenced code blocks preserve indentation and scroll horizontally on narrow viewports:

```toml
[params]
  storage_prefix = "groldar-nautical-chart-demo"
  brand_title = "groldar-nautical-chart Theme Demo"
  default_open_element = 1
```

---

A horizontal rule separates major sections cleanly before footnotes and the reference box below.

[^demo-note]: Goldmark footnotes work automatically without any extra theme shortcodes or JavaScript.
