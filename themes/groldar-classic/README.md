# `groldar-classic` Hugo Theme

A standalone, zero-dependency Hugo theme for public-domain-grounded textbook study guides featuring canonical question pools, non-spoiler inline question popovers, interactive self-check quizzes, formula boxes, dark-mode-aware SVG diagrams, optional Mermaid charts, client-side progress tracking, and a print stylesheet.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-classic/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

---

## Directory Layout

```text
themes/groldar-classic/
├── theme.toml                  # Hugo theme metadata
├── hugo.toml                   # Hugo version constraint + generic fallback params
├── README.md                   # This file
├── assets/
│   ├── css/main.css            # Light/dark styles + --svg-* token contract
│   ├── css/print.css           # Print stylesheet
│   └── js/site.js              # Theme toggle, drawer, sidebar filter, studied state, quiz
├── layouts/
│   ├── _default/baseof.html    # Shell, topbar, progress pill, conditional Mermaid loader
│   ├── _default/list.html      # Section & subelement listing with prefix-order prev/next nav
│   ├── _default/single.html    # Chapter & guide reader, studied button, sources, prev/next nav
│   ├── index.html              # Hero, optional callout, element grid, prose card, prev/next nav
│   ├── partials/               # sidebar, page-nav, content-order, status-badge, review-pipeline
│   └── shortcodes/             # q, pool-quiz, formula, diagram, mermaid
├── static/
│   └── favicon.svg             # Default favicon
└── exampleSite/                # Self-contained feature showcase & visual test suite
```

---

## Data Contract (`data/pools/element<N>.json`)

Sites using `q` and `pool-quiz` must supply JSON files under `data/pools/element<N>.json` (where `<N>` matches `num` in `[[params.elements]]` and the element prefix of each question ID):

```json
{
  "element": 1,
  "title": "Element Title",
  "source": "Source description",
  "source_url": "https://example.org",
  "pool_date": "2026-12-31",
  "is_sample_fixture": false,
  "questions": [
    {
      "id": "1-1A1",
      "element": 1,
      "subelement": "A",
      "subelement_title": "Subelement Name",
      "key_topic": 1,
      "key_topic_title": "Topic Name",
      "question": "Question stem text?",
      "choices": {
        "A": "First choice.",
        "B": "Second choice.",
        "C": "Third choice.",
        "D": "Fourth choice."
      },
      "answer": "A",
      "cfr_citation": null,
      "figure": null,
      "figure_image": null
    }
  ]
}
```

- `cfr_citation`, `figure`, and `figure_image` are optional (`string` or `null`).
- `figure_image` is an `assets/`-relative path to a raster image (PNG or JPG; required because Hugo reads `.Width` and `.Height` attributes when rendering the image inside inline popovers and quiz cards).
- The theme degrades gracefully when `data/pools/` or a specific `element<N>.json` is absent (displaying `0 Qs` on element cards).

---

## Chapter Frontmatter Schema

```yaml
---
title: "Chapter Title"
element: 1
subelement: "A"
subelement_title: "Core Concepts"
key_topic: 1
weight: 1
status: "draft" # stub | draft | fact-checked | ai-reviewed | approved
summary: "One-sentence summary shown on Element listing pages."
questions:
  - "1-1A1"
sources:
  - "Reference citation 1"
---
```

Unapproved pages display a `DRAFT · <Stage>` badge (`DRAFT · Stub`, `DRAFT · Drafted`, `DRAFT · AI Fact-Checked`, `DRAFT · AI Reviewed`) and a 4-step editorial review strip (`Drafted` → `AI Fact-Checked` → `AI Reviewed` → `Human Approved`). Setting `status: "approved"` (legacy `"verified"` is normalized to `"approved"`) removes all draft indicators from the page.

Section index files (`content/element-<N>/_index.md`) accept `title`, `element`, `weight`, `status`, optional `exam_meta`, optional `summary`, and optional `sources`. Optional subelement index files (`content/element-<N>/subelement-<a>/_index.md`) accept `title`, `element`, `subelement`, `subelement_title`, `weight`, `status`, optional `summary`, and optional `sources` — when present, element pages, chapter breadcrumbs, and the sidebar automatically link to them.

Standalone guide pages (`content/<slug>.md`, without `element` and `key_topic`) render cleanly as top-level articles with `Home › <Title>` breadcrumbs, optional `kicker`, `status` badge and review pipeline, and optional `sources`. Every content page (home, guide pages, element overviews, subelement overviews, and key topics) automatically includes bottom Previous / Next pagination (`partials/page-nav.html`) following a prefix traversal of the content tree.

---

## Configuration Params (`[params]`)

All params are lowercase `snake_case` (except the legacy keys `shortTitle`, `description`, `repoURL`). Every param has a generic fallback in `themes/groldar-classic/hugo.toml`.

| Key | Default | Description |
| :--- | :--- | :--- |
| `shortTitle` | `"Study Guide"` | Badge label in topbar and mobile drawer; suffix for page `<title>` |
| `brand_title` | `"Interactive Textbook & Question Pool Guide"` | Secondary brand text in topbar |
| `description` | `""` | Meta description and home hero lead |
| `repoURL` | *(optional)* | Renders "View Source on GitHub" button on home when set |
| `storage_prefix` | `"studyguide"` | Prefixes `localStorage` keys (`<prefix>-color-scheme`, `<prefix>_studied`). Use a distinct prefix for any co-hosted site on the same origin! |
| `hero_eyebrow` | `"Open-Source Study Guide & Interactive Textbook"` | Eyebrow label above the home `<h1>` |
| `featured_page` | *(optional)* | Path passed to `site.GetPage` for the primary CTA button on home |
| `featured_label` | `"Start Reading: <Title> →"` | Label for the primary CTA button |
| `secondary_page` | *(optional)* | Path passed to `site.GetPage` for an optional secondary internal CTA button on home |
| `secondary_label` | `"<Title> →"` | Label for the secondary CTA button |
| `home_callout_title` | *(optional)* | Heading for the optional info callout on home (omitted if both title and body unset) |
| `home_callout_body` | *(optional)* | HTML body for the optional info callout (`safeHTML`) |
| `home_nav_label` | `"Overview & Study Plan"` | Label for the home link at the top of the sidebar |
| `[[params.guide_pages]]` | `[]` | Array of standalone guide links rendered beneath Home in the sidebar: `page`, optional `label` |
| `filter_placeholder` | `"Filter topic or Q-ID…"` | Placeholder text for the sidebar live filter input |
| `default_open_element` | *(unset)* | Numeric element `num` expanded by default on the home page |
| `element_grid_aria_label` | `"Study Elements"` | `aria-label` on the home element card grid |
| `question_count_label` | `"questions"` | Suffix for the header question-count badge (`N <label>`) |
| `question_aria_prefix` | `"Question"` | Prefix for inline badge `aria-label` (`<prefix> <ID>`) |
| `figure_alt_prefix` | `""` | Optional prefix prepended to `figure` in image `alt` text (`<prefix> <figure> for question <ID>`) |
| `quiz_question_label` | `"Questions"` | Suffix for the quiz panel heading (`Self-Check Quiz (N <label>)`) |
| `sources_heading` | `"Reference Sources"` | Heading for the bottom reference box |
| `sources_aria_label` | `"Reference sources"` | `aria-label` for the bottom reference box |
| `[[params.elements]]` | `[]` | Array of element tables: `num`, `section`, `short`, `title`, `exam_meta`, `desc`, `exam_topics` |

---

## Shortcodes

| Shortcode | Example | Notes |
| :--- | :--- | :--- |
| `q` | `{{< q "1-2A1" >}}` | Renders inline badge + non-spoiler native Popover tooltip with jump link to quiz card |
| `pool-quiz` | `{{< pool-quiz >}}` | Reads frontmatter `element` and `questions`; renders interactive cards, score badge, Reveal All, Reset, and collapsible answer key |
| `formula` | `{{< formula label="Ohm's Law" note="Optional *Markdown*" >}}V = I &times; R{{< /formula >}}` | Centered equation box; both `label` and `note` are optional |
| `diagram` | `{{< diagram src="diagrams/demo/sample-waveform.svg" caption="..." >}}` | Inlines an SVG from `assets/` inside a horizontally scrollable `<figure>` |
| `mermaid` | `{{< mermaid caption="..." >}}flowchart LR; A-->B{{< /mermaid >}}` | Sets `.Page.Store.Set "hasMermaid" true` so Mermaid v11 ESM loads only on pages that use it |

---

## SVG Color Token Contract (`--svg-*`)

Any alternative theme intended for GROLDAR (or compatible sites) **must define these CSS custom properties** in both light and dark color schemes so inline vector diagrams remain crisp and readable:

| Variable | Light Default | Dark Default | Role |
| :--- | :--- | :--- | :--- |
| `--svg-bg` | `#f8fafd` | `#101824` | Diagram canvas background |
| `--svg-surface` | `#ffffff` | `#151e2b` | Inner plot / card fill |
| `--svg-ink` | `#1b2430` | `#e6edf6` | Primary text and strokes |
| `--svg-muted` | `#526277` | `#9fb0c5` | Secondary labels and ticks |
| `--svg-accent` | `#0f4c81` | `#6ab0f3` | Primary signal / highlight |
| `--svg-teal` | `#0d7a6f` | `#38c9b8` | Secondary trace / highlight |
| `--svg-amber` | `#b45309` | `#fbbf24` | Warning / peak marker |
| `--svg-red` | `#b91c1c` | `#f87171` | Fault / negative peak marker |
| `--svg-grid` | `#dce4ef` | `#2a3a50` | Subtle gridlines and dividers |
| `--svg-core` | `#cbd5e1` | `#2c3e55` | Magnetic cores / solid fills |
| `--svg-core-stroke` | `#475569` | `#94a3b8` | Core outlines and axes |

Generated SVGs should pair each `var(--svg-*)` token with its light-mode fallback value so they also render cleanly standalone.

---

## Running the Demo Locally

```bash
# Serve the standalone demo with live reload
hugo server --source themes/groldar-classic/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-classic/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-classic/" \
  --destination "$PWD/public/themes/groldar-classic"

# Regenerate the demo SVG diagram (stdlib Python 3)
python3 themes/groldar-classic/exampleSite/scripts/generate_demo_diagram.py
```

---

## Creating or Trying Another Theme

1. Copy this directory to `themes/<new-theme>/` (or scaffold a fresh Hugo theme implementing the same shortcodes, data contract, and `--svg-*` CSS tokens).
2. Preview it against the main site without modifying `hugo.toml`:
   ```bash
   hugo server --theme <new-theme>
   ```
3. To switch permanently, update `theme = "<new-theme>"` in the root `hugo.toml`.
4. CI builds every `themes/*/exampleSite/` automatically and publishes it at `/groldar/themes/<new-theme>/`. Add a card for the new theme (plus light/dark thumbnails in `themes/previews/`) to the gallery landing page at `themes/index.html`.

See `groldar-field-manual`, `groldar-radar-scope`, and `groldar-signal-flag` for worked examples of fully restyled, drop-in alternatives.
