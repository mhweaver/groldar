---
title: "Introduction & Demo Guide"
kicker: "Guide Overview"
weight: 1
status: "draft"
summary: "Demonstrates a standalone guide page separate from the home page, with its own breadcrumb, review strip, sources box, and bottom navigation."
sources:
  - "groldar-nautical-chart single layout (themes/groldar-nautical-chart/layouts/_default/single.html)"
  - "groldar-nautical-chart sidebar partial (themes/groldar-nautical-chart/layouts/partials/sidebar.html)"
---

This standalone page demonstrates how `groldar-nautical-chart` renders top-level guide pages (`content/<slug>.md`) that do not belong to a specific Element or Key Topic.

## What Changes on a Standalone Guide Page

- The breadcrumb reads **Home › Introduction & Demo Guide** without Element, Subelement, or Key Topic segments.
- Optional `kicker`, `status`, and `review-pipeline` display cleanly at the top while question-count badges and the **Mark as Studied** button are omitted.
- Sidebar links configured via `[[params.guide_pages]]` appear directly beneath the Home link with a live status dot reflecting the page's editorial stage.
- Bottom navigation follows the site-wide prefix traversal of the content tree automatically, linking **← Previous** back to **Theme Overview** and **Next →** forward to **Demo Element 1: Content Features**.
