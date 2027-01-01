# `groldar-catalogue` Hugo Theme

A full-bleed Swiss architectural specification sheet and master curriculum catalogue. Zero sidebar, zero rounded corners, zero shadows — every region is divided by crisp `1px` grid rules with Braun signal-orange strictly for active state and focus.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-catalogue/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

## Layout & Interaction Paradigm

- **Multi-cell architectural masthead:** Divides brand identity, `TOPICS`, `STUDIED`, `INDEX` quick-finder dialog trigger, and Light/Dark switch into bordered cells.
- **Horizontal section strip:** Sticky full-width navigation strip (`00 OVERVIEW | GUIDE | E1 | E2 | E9…`) replacing the classic left sidebar.
- **Master Curriculum Index Matrix (Home):** Opens with a split typographic/action band directly above a live, filterable semantic `<table>` listing every chapter across all Elements (`CODE`, `SUBELEMENT`, `TOPIC & SUMMARY`, `POOL`, `STAGE`, `DONE`).
- **Sticky left specification column:** Chapters display structured document metadata, `MARK AS STUDIED`, section contents, and same-subelement sibling links alongside the prose.
- **2-column examination sheet:** Wide screens arrange each `pool-quiz` item with ID and stem on the left and lettered `A`–`D` choices on the right.

## Drop-In Usage

```bash
hugo server --theme groldar-catalogue
hugo server --source themes/groldar-catalogue/exampleSite
```
