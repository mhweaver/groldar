# `groldar-binder` Hugo Theme

A tactile loose-leaf study binder resting on a warm desk backdrop. No left sidebar — navigation happens through overlapping color-coded folder divider tabs along the top edge of the active paper sheet, plus a quick-finder `<dialog>`.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-binder/>
- **Minimum Hugo Version:** `0.173.0` (`extended = false`)

## Layout & Interaction Paradigm

- **Overlapping folder divider tabs:** Rounded-top archival tabs (`Cover`, `Guide`, `Element 1`, `Element 2`, `Element 9`…) each carry a muted color band along their top edge; the active tab merges seamlessly into the sheet below.
- **Ruled 3×5 index card & stacked dossiers (Home):** The inside cover pairs editorial typography with a lined library index card (`home_callout`) above full-width color-spined Element dossiers listing clickable subelement links.
- **Cornell loose-leaf margin:** Chapters sit on warm archival paper with a subtle crimson left margin rule and compact subelement chapter strip along the top.
- **Dual-mode Flashcard Drill quiz:** Switch any `pool-quiz` between **All Questions** and **Flashcard Drill** to review one 3×5 index card at a time with clickable status pips and prev/next navigation.

## Drop-In Usage

```bash
hugo server --theme groldar-binder
hugo server --source themes/groldar-binder/exampleSite
```
