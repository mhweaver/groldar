# `groldar-atlas` Hugo Theme

A serene, distraction-free exhibition reader with zero sticky top bar and zero left sidebar. Drop-in compatible with `groldar-classic`.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-atlas/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

## Layout & Interaction Paradigm

- **Zero sticky top bar & zero sidebar:** A quiet hairline colophon at the top scrolls immediately out of view so the entire viewport belongs to the lesson.
- **Floating frosted bottom command dock:** Centered bottom pill carrying `Home`, `Atlas` (opens a bottom-anchored searchable Syllabus Sheet `<dialog>`), `← / →` pre-order navigation arrows, a synced `Studied` toggle on chapter pages, and the Dark/Light switch, with an embedded scroll-progress hairline along the top rim.
- **Exhibition spread Home:** Asymmetric title + frameless Visual Study Atlas map above the fold, followed by spacious full-width numbered exhibition bands (`01`, `02`, `09`…).
- **Full-bleed CSS Grid breakout reader:** Prose rests calmly in a centered `66ch` track while diagrams, tables, and self-check quizzes expand smoothly into the wider gallery track.

## Drop-In Usage

```bash
hugo server --theme groldar-atlas
hugo server --source themes/groldar-atlas/exampleSite
```
