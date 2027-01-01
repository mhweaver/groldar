# `groldar-tufte` Hugo Theme

An open-page academic monograph theme inspired by classic cloth-bound reference books and margin-annotated treatises. Drop-in compatible with `groldar-classic` (identical shortcodes, frontmatter, `data/pools/`, and `--svg-*` token contract).

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-tufte/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

## Layout & Interaction Paradigm

- **No left sidebar:** Content breathes across an open rag-paper sheet with generous margins.
- **Auto-hiding editorial running header:** Compact single-row top bar with inline Part/Element links, a keyboard-triggered `Index` modal button (`/` or `⌘K` / `Ctrl+K`), and a quiet color-scheme toggle. Automatically hides on downward scroll via CSS scroll-state queries (with a passive JS fallback) and returns on upward scroll or `:focus-within`.
- **Reading progress hairline:** Subtle `2px` scroll-driven rule along the top viewport edge.
- **Native modal index (`<dialog>`):** Press `/` or `⌘K` / `Ctrl+K` (or click `Index`) to open the searchable curriculum index with Element filter pills, status markers, and live studied checkmarks.
- **Frontispiece & live Table of Contents:** Home page presents a literary serif title, italic deck, dot-leader / hairline-ruled Table of Contents grouped by Part and Subelement, and an editorial colophon in the right margin column.
- **Sticky right margin column:** Chapters place the Review Stage summary, `Mark as Studied` toggle, active-highlighted **In This Chapter** outline (`{{ .TableOfContents }}`), clickable **Pool Questions** marginalia pills, and **Reference Sources** alongside the `64ch` reading column.
- **Academic problem sets:** `pool-quiz` renders lettered `a.`–`d.` choices divided by thin horizontal rules instead of heavy stacked cards.

## Drop-In Usage

```bash
hugo server --theme groldar-tufte
hugo server --source themes/groldar-tufte/exampleSite
```
