# `groldar-splitdeck` Hugo Theme

A dual-pane active-recall study desk with a slim dark vertical navigation rail and no horizontal desktop navbar. Drop-in compatible with `groldar-classic`.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-splitdeck/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

## Layout & Interaction Paradigm

- **No horizontal top bar on desktop:** A sticky `64px` ink-slate left rail holds the monogram home link, Guide link, vertical Element selectors (`E1`, `E2`, `E9`…), the slide-over Syllabus Shelf button, and the Light/Dark toggle. Collapses into a compact top strip on mobile (`< 840px`).
- **Dual-pane Home Workbench:** Left pane shows a live tabbed Syllabus Ledger (`All`, `E1`, `E2`, `E9`…); right sticky pane holds the Study Cockpit (progress meter, live search filtering the left ledger immediately, quick-launch links, and scope callout).
- **Side-by-Side Active Recall Desk:** On desktop chapters (`>= 1100px`), `site.js` progressively docks `.quiz-panel` into the sticky right-hand companion pane so learners read prose on the left and answer questions simultaneously on the right. Includes **Dock Right / Inline** and **All / Card Deck** mode switches.
- **No-quiz fallback companion:** Pages without a quiz display their section outline, sibling chapters in the same subelement, and reference sources in the right pane.

## Drop-In Usage

```bash
hugo server --theme groldar-splitdeck
hugo server --source themes/groldar-splitdeck/exampleSite
```
