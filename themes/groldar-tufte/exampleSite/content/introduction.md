---
title: "Introduction & Demo Guide"
kicker: "Monograph Guide"
weight: 1
status: "draft"
summary: "Demonstrates a standalone guide page in groldar-tufte with margin metadata, live outline, and folio pagination."
sources:
  - "groldar-tufte single layout (themes/groldar-tufte/layouts/_default/single.html)"
  - "groldar-tufte modal index partial (themes/groldar-tufte/layouts/partials/index-dialog.html)"
---

This standalone page demonstrates how `groldar-tufte` renders top-level guide pages (`content/<slug>.md`) outside any Element or Key Topic.

## Monograph Paradigm Differences

- **No permanent sidebar:** The page opens directly onto warm rag paper with a `64ch` reading column and a sticky right margin column for outlines, review status, and citations.
- **Auto-hiding running header:** A single `48px` bar slides quietly away as you scroll down and reappears immediately when you scroll up or focus a control inside it.
- **Keyboard-driven Index dialog:** Click **Index** or press `/` (`Ctrl+K` / `⌘K`) to summon the full searchable monograph table of contents in a native modal `<dialog>`.
- **Folio pagination:** Bottom **← Previous / Next →** links follow the exact pre-order content tree traversal automatically.
