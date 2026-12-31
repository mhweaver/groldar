# AGENTS.md — GROLDAR Authoring & Verification Playbook

This file defines the strict rules and repeatable workflow for authoring, reviewing, and validating Key Topic chapters in **GROLDAR** (FCC Commercial Radio Operator License study guide: Elements 1, 3, and 8).

## Non-Negotiable Rules

1. **Strict public-domain grounding & 100% original prose.**
   - Every explanation and diagram must be written originally for this repository.
   - Only U.S. government public-domain sources may be ingested into `sources/`, cited, or quoted verbatim:
     - Official FCC Commercial Radio Operator Question Pools (Elements 1, 3, and 8)
     - eCFR Title 47 (Parts 13, 80, and 87)
     - U.S. Navy NEETS modules (NAVEDTRA 14173–14196, especially Module 18 Radar)
     - USCG NAVCEN GMDSS documentation
   - Never consult, paraphrase, or copy copyrighted third-party study guides or proprietary mnemonics.
2. **Never retype official FCC questions or answers into Markdown.**
   - Markdown files only reference canonical question IDs via frontmatter `questions:` and inline `{{< q "ID" >}}` shortcodes.
   - End every chapter with `{{< pool-quiz >}}`, which renders the interactive quiz and answer key directly from `data/pools/element{1,3,8}.json`.
   - `scripts/verify_coverage.py` enforces this rule in CI.
3. **Original, consistent vector art.**
   - Prefer scripted SVG generators under `scripts/diagrams/` using shared helpers in `scripts/diagrams/style.py`.
   - Output SVGs into `assets/diagrams/<slug>/` and embed via `{{< diagram src="diagrams/<slug>/<name>.svg" caption="..." >}}`.
   - Use CSS custom properties (`--svg-*`) defined in `themes/groldar-classic/assets/css/main.css` (and preserved by any alternative theme) with light-mode fallbacks so diagrams automatically support both light and dark modes.
   - Always commit **both** the Python generator script and the rendered `.svg` output.
4. **Subpath-safe Hugo links, standalone themes & zero bloat.**
   - Always use `.RelPermalink` or `relURL` for internal links (GitHub Pages deploys under `/groldar/`, and theme demos under `/groldar/themes/<theme-name>/`).
   - Keep theme templates under `themes/<theme-name>/` completely site-agnostic (put site-specific copy, element metadata, and `storage_prefix` in root `hugo.toml`).
   - Whenever adding or changing a theme feature, add or update a corresponding demonstration page in `themes/<theme-name>/exampleSite/`.
   - Keep frontend dependencies minimal: plain semantic HTML, modern CSS (`color-scheme`, `light-dark()`, native Popover API + Anchor Positioning with fallbacks), and vanilla JS.

---

## Content File Location & Frontmatter Schema

One Markdown file per Key Topic:
- `content/element-1/kt-XX-<slug>.md`
- `content/element-3/kt-XX-<slug>.md`
- `content/element-8/kt-XX-<slug>.md`

Required YAML frontmatter:

```yaml
---
title: "Magnetism"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 2
weight: 2
status: "draft" # stub | draft | verified
summary: "One-sentence summary shown on Element listing pages."
questions:
  - "3-2A1"
  - "3-2A2"
sources:
  - "FCC Commercial Element 3 Question Pool (Subelement A, Key Topic 2)"
  - "U.S. Navy NEETS Module 1 (NAVEDTRA 14173), Ch. 1–2"
---
```

---

## Step-by-Step Workflow for Authoring a Key Topic

1. **Pull the exact canonical JSON slice** for the target Element & Key Topic:
   ```bash
   python3 -c '
   import json
   pool = json.load(open("data/pools/element3.json"))
   print(json.dumps([q for q in pool["questions"] if q["key_topic"] == 2], indent=2))
   '
   ```
   Confirm every question ID, stem, distractor, correct answer, and any `figure` or `cfr_citation` field.

2. **Ground technical concepts and rules in `scripts/rag/`:**
   ```bash
   python3 scripts/rag/rag.py query "<topic keywords>" --top-k 5
   python3 scripts/rag/rag.py query "<regulatory term>" --source-type ecfr --top-k 5
   ```
   Record the exact public-domain citations returned (file/page/CFR section) in the page's `sources:` frontmatter.

3. **Generate original vector diagram(s)** if the topic involves physical fields, circuits, waveforms, antennas, or block diagrams:
   - Write `scripts/diagrams/generate_e<EL>_kt<NN>_<slug>.py` importing `style.py`.
   - Run it to emit SVG(s) under `assets/diagrams/e<EL>-kt<NN>/`.

4. **Write original textbook prose** in `content/element-<EL>/kt-<NN>-<slug>.md`:
   - Teach the concepts clearly in narrative ARRL-manual style so a reader genuinely understands *why* the answer is true.
   - Weave in `{{< q "ID" >}}` badges right where each concept is taught. Every question listed in `questions:` should be referenced inline at least once.
   - Use `{{< formula label="..." note="..." >}}...{{< /formula >}}` for key equations, `{{< diagram ... >}}` for SVGs, and `{{< mermaid ... >}}` only for simple flow/state diagrams when a scripted SVG isn't better.
   - End the page with `{{< pool-quiz >}}`.

5. **Verify before committing:**
   ```bash
   python3 scripts/verify_coverage.py
   hugo --gc --minify
   ```
   Fix **all** errors and inspect warnings. Confirm there are no broken shortcodes, missing SVG assets, duplicate question IDs, or retyped FCC questions.

6. **Update `status:`** to `"draft"` once prose + diagrams + inline references + quiz are complete, and to `"verified"` only after technical/regulatory review against the cited public-domain docs.
