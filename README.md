# GROLDAR — FCC Commercial Radio Study Guide

An open-source, textbook-style study guide and interactive quiz trainer for the **FCC Commercial Radio Operator License** written exams:

- **Element 1** — Marine Radio Operator Permit (MROP)
- **Element 3** — General Radiotelephone Operator License (GROL)
- **Element 8** — Ship Radar Endorsement

Built with **Hugo**, **zero-dependency CSS/JS**, scripted **original vector SVG diagrams**, a **zero-cost offline SQLite FTS5 RAG layer**, and automated coverage/copyright QA.

---

## Quick Start

### Prerequisites
- **Hugo Extended** (`0.173.2` or compatible)
- **Python 3.12+** (stdlib only — no `pip install` required)
- **poppler-utils** (`pdftotext`) for parsing FCC pool PDFs and NEETS modules

### Local Build & Preview

```bash
python3 scripts/verify_coverage.py
hugo --gc --minify
hugo server -D
```

---

## Loading the Full Official FCC Question Pools

This repository ships with the **full canonical FCC Commercial Radio Operator Question Pools** under `data/pools/` (`"is_sample_fixture": false`: 144 Element 1 + 600 Element 3 + 300 Element 8 = **1,044 questions**) so the site and CI build immediately. To re-import updated official PDFs in the future:

1. Download the official PDFs from the FCC (see [`sources/MANIFEST.md`](sources/MANIFEST.md)) into `sources/pools/` (gitignored):
   - `sources/pools/element1.pdf`
   - `sources/pools/element3.pdf`
   - `sources/pools/element8.pdf`
2. Run the canonical pool importer:
   ```bash
   python3 scripts/import_pools.py
   ```
3. Verify the parser anytime with its built-in self-test:
   ```bash
   python3 scripts/import_pools.py --self-test
   ```

---

## Grounding / RAG Layer (`scripts/rag/`)

Keep downloaded U.S. government public-domain references under `sources/` (gitignored) and index them offline into SQLite FTS5 (BM25):

```bash
# Download Title 47 eCFR XML (Parts 13, 80, and 87)
python3 scripts/rag/rag.py fetch-ecfr --parts 13 80 87

# Index all PDFs, XML, Markdown, and HTML under sources/
python3 scripts/rag/rag.py index

# Query with file / page / CFR section citations
python3 scripts/rag/rag.py query "Element 3 General Radiotelephone" --top-k 5
```

An optional Gemini API File Search backend adapter is available at `scripts/rag/backends/gemini_file_search.py` when `GEMINI_API_KEY` and `GEMINI_RAG_STORE` are configured.

---

## Themes

The site layout lives in standalone Hugo themes under `themes/`, each with zero external build dependencies and a self-contained `exampleSite/` demo showcasing every component, shortcode, diagram token, and empty state. The main site currently uses [`groldar-tufte`](themes/groldar-tufte/README.md), one of five bespoke layout-paradigm themes (alongside 17 classic-layout variations in the [gallery](https://mhweaver.github.io/groldar/themes/)):

| Theme | Paradigm / Look | Demo |
| :--- | :--- | :--- |
| [`groldar-tufte`](themes/groldar-tufte/README.md) | Open-page academic monograph with margin TOC & `⌘K` modal index *(live site)* | [demo](https://mhweaver.github.io/groldar/themes/groldar-tufte/) |
| [`groldar-splitdeck`](themes/groldar-splitdeck/README.md) | Dual-pane active-recall desk with vertical rail & docked quiz companion | [demo](https://mhweaver.github.io/groldar/themes/groldar-splitdeck/) |
| [`groldar-catalogue`](themes/groldar-catalogue/README.md) | Full-bleed Swiss spec sheet with live master index matrix & 2-col quiz | [demo](https://mhweaver.github.io/groldar/themes/groldar-catalogue/) |
| [`groldar-binder`](themes/groldar-binder/README.md) | Loose-leaf ring-binder with folder divider tabs & Flashcard Drill quiz | [demo](https://mhweaver.github.io/groldar/themes/groldar-binder/) |
| [`groldar-atlas`](themes/groldar-atlas/README.md) | Zero-topbar exhibition reader with floating bottom dock & breakout grid | [demo](https://mhweaver.github.io/groldar/themes/groldar-atlas/) |
| [`groldar-classic`](themes/groldar-classic/README.md) | Original neutral blue/teal sidebar baseline theme | [demo](https://mhweaver.github.io/groldar/themes/groldar-classic/) |

- **Theme Gallery (all demos side by side):** <https://mhweaver.github.io/groldar/themes/> (source: [`themes/index.html`](themes/index.html))
- **Run a Demo Locally:** `hugo server --source themes/<theme-name>/exampleSite`
- **Preview a Theme on the Real Guide:** `hugo server --theme <theme-name>`
- **Add a Theme:** copy an existing `themes/<name>/`, restyle it, and CI automatically builds its demo to `/themes/<name>/`; add a card for it to `themes/index.html` (and thumbnails under `themes/previews/`).

---

## Authoring Workflow & Copyright Hygiene

See [`AGENTS.md`](AGENTS.md) for the full authoring playbook. All prose and vector art must be **100% original** and grounded solely in U.S. government public-domain sources. Never retype official FCC questions into Markdown—reference question IDs with `{{< q "ID" >}}` and end chapters with `{{< pool-quiz >}}`.

## License & Public-Domain Notice

- Official FCC question pools, eCFR Title 47, U.S. Navy NEETS modules, and USCG NAVCEN documentation are U.S. government works in the public domain.
- Original GROLDAR prose, diagrams, scripts, and templates are intended for open-source educational use.
