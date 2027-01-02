# AGENTS.md — GROLDAR Authoring & Verification Playbook

This file defines the strict rules and repeatable workflow for authoring, reviewing, and validating Element, Subelement, and Key Topic chapters in **GROLDAR** (FCC Commercial Radio Operator License study guide: Elements 1, 3, and 8).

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
   - End every Key Topic chapter with `{{< pool-quiz >}}`, which renders the interactive quiz and answer key directly from `data/pools/element{1,3,8}.json`.
   - `scripts/verify_coverage.py` enforces this rule in CI.
3. **Original, consistent vector art.**
   - Prefer scripted SVG generators under `scripts/diagrams/` using shared helpers in `scripts/diagrams/style.py`.
   - Output SVGs into `assets/diagrams/<slug>/` and embed via `{{< diagram src="diagrams/<slug>/<name>.svg" caption="..." >}}`.
   - Use CSS custom properties (`--svg-*`) defined in `themes/groldar-classic/assets/css/main.css` (and preserved by the active `themes/groldar-tufte/` theme and any alternative theme) with light-mode fallbacks so diagrams automatically support both light and dark modes.
   - Always commit **both** the Python generator script and the rendered `.svg` output.
4. **Subpath-safe Hugo links, standalone themes & zero bloat.**
   - Always use `.RelPermalink` or `relURL` for internal links (GitHub Pages deploys under `/groldar/`, and theme demos under `/groldar/themes/<theme-name>/`).
   - Keep theme templates under `themes/<theme-name>/` completely site-agnostic (put site-specific copy, element metadata, and `storage_prefix` in root `hugo.toml`).
   - Whenever adding or changing a theme feature, add or update a corresponding demonstration page in `themes/<theme-name>/exampleSite/`.
   - Keep frontend dependencies minimal: plain semantic HTML, modern CSS (`color-scheme`, `light-dark()`, native Popover API + Anchor Positioning with fallbacks), and vanilla JS.

---

## Editorial Review Lifecycle (5 Ordered Stages)

Every **Element** (`content/element-<EL>/_index.md`), **Subelement** (`content/element-<EL>/subelement-<a>/_index.md`), and **Key Topic** (`content/element-<EL>/kt-<NN>-<slug>.md`) page tracks its exact stage in YAML frontmatter `status:`:

| Order | `status:` | Page Badge | Meaning |
| ---: | :--- | :--- | :--- |
| 0 | `stub` | `DRAFT · Stub` | Placeholder page; needs original prose drafted |
| 1 | `draft` | `DRAFT · Drafted` | Prose drafted; needs AI fact-check against public-domain sources |
| 2 | `fact-checked` | `DRAFT · AI Fact-Checked` | AI fact-checked; needs AI editorial/readability review |
| 3 | `ai-reviewed` | `DRAFT · AI Reviewed` | AI reviewed; needs human review and approval |
| 4 | `approved` | *(removed)* | Human reviewed & approved — all `DRAFT` indicators removed |

Every unapproved page also renders a 4-step editorial pipeline strip (`Drafted` → `AI Fact-Checked` → `AI Reviewed` → `Human Approved`). Only human approval sets `status: "approved"` and removes the draft badge and strip.

Progress across all 205 pages (1 Introduction guide page + 3 Elements + 27 Subelements + 174 Key Topics) is tracked in [`PROGRESS.md`](PROGRESS.md), generated deterministically by `scripts/progress.py`:

```bash
# Show the next Element 1 page(s) ready to draft
python3 scripts/progress.py --element 1 --stage draft --next --limit 5

# Show pages ready for AI fact-check, AI review, or human approval
python3 scripts/progress.py --element 1 --stage fact-checked --next --limit 5
python3 scripts/progress.py --element 1 --stage ai-reviewed --next --limit 5
python3 scripts/progress.py --element 1 --stage approved --next --limit 5

# Regenerate / verify PROGRESS.md after changing frontmatter
python3 scripts/progress.py --write
python3 scripts/progress.py --check
```

---

## Content File Location & Frontmatter Schema

Three page kinds under `content/element-{1,3,8}/`:
- Element overview: `content/element-<EL>/_index.md` (`title`, `element`, `weight`, `status`, `exam_meta`, `summary`, `sources`)
- Subelement overview: `content/element-<EL>/subelement-<a>/_index.md` (`title`, `element`, `subelement`, `subelement_title`, `weight`, `status`, `summary`, `sources`)
- Key Topic chapter: `content/element-<EL>/kt-<NN>-<slug>.md`

Required Key Topic YAML frontmatter:

```yaml
---
title: "Magnetism"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 2
weight: 2
status: "draft" # stub | draft | fact-checked | ai-reviewed | approved
summary: "One-sentence summary shown on Element and Subelement listing pages."
questions:
  - "3-2A1"
  - "3-2A2"
sources:
  - "FCC Commercial Element 3 Question Pool (Subelement A, Key Topic 2)"
  - "U.S. Navy NEETS Module 1 (NAVEDTRA 14173), Ch. 1–2"
---
```

---

## Step-by-Step Workflow for Authoring (1 Commit per Page / Key Topic)

Commit work in stages — **1 commit per page / Key Topic** — so any future run can pick up immediately from `PROGRESS.md` / `python3 scripts/progress.py --next`.

1. **Pull the exact canonical JSON slice** for the target Element & Key Topic:
   ```bash
   python3 -c '
   import json
   pool = json.load(open("data/pools/element3.json"))
   print(json.dumps([q for q in pool["questions"] if q["key_topic"] == 2], indent=2))
   '
   ```
   Confirm every question ID, stem, distractor, correct answer, and any `figure` or `cfr_citation` field.

2. **Ground technical concepts and rules in public-domain sources** (`scripts/rag/` when local docs are indexed, or official `.gov` sources such as eCFR Title 47, FCC, and USCG NAVCEN). Record the exact citations in `sources:`.

3. **Generate original vector diagram(s)** if the topic involves physical fields, circuits, waveforms, antennas, operating procedures, or block diagrams:
   - Write `scripts/diagrams/generate_e<EL>_kt<NN>_<slug>.py` importing `style.py`.
   - Run it to emit SVG(s) under `assets/diagrams/e<EL>-kt<NN>/`.

4. **Write original textbook prose** in the target `.md` file:
   - Teach the concepts clearly in narrative ARRL-manual style so a reader genuinely understands *why* the answer is true.
   - For Key Topics, weave in `{{< q "ID" >}}` badges right where each concept is taught (every question in `questions:` referenced inline at least once), include a Quick Exam Checkpoints table, and end with `{{< pool-quiz >}}`.
   - Use display `$$...$$` and inline `$...$` LaTeX (rendered to zero-JS MathML at build time via Hugo passthrough) for equations, `{{< diagram ... >}}` for SVGs, and `{{< mermaid ... >}}` only for simple flow/state diagrams when a scripted SVG isn't better.

5. **Update `status:` to `"draft"`**, regenerate `PROGRESS.md`, and verify before committing:
   ```bash
   python3 scripts/progress.py --write
   python3 scripts/verify_coverage.py
   hugo --gc --minify
   ```
   Fix **all** errors and inspect warnings. Confirm there are no broken shortcodes, missing SVG assets, duplicate question IDs, or retyped FCC questions.

6. **Commit that single page immediately** (along with its diagram script/SVG if any and the updated `PROGRESS.md`) before moving on to the next page.
   - Advance stages strictly in order: `stub` → `draft` → `fact-checked` → `ai-reviewed` → `approved` (human approval only).
