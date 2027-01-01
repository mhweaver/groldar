# `groldar-swiss-press` Hugo Theme

International Typographic Style reference edition: crisp gallery white and carbon dark modes, zero shadows, flat hairline grid rules, tight neo-grotesque display type, and a single iconic vermilion signal accent.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-swiss-press/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** Helvetica Neue / Arial neo-grotesque throughout with tight negative display tracking; monospace for question IDs and numeric counters.
- **Palette:** gallery white `#ffffff` / carbon `#101010`, ink `#111111` / `#f2f2ee`, Swiss vermilion `#c82317` / `#ff5b4f`.
- **Signature details:** vermilion top bar accent and geometric poster disc on the hero, shadow-free flat rules, top-ruled cards and section headers, `FIG.` uppercase captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-swiss-press` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-swiss-press

# Serve this theme's standalone demo
hugo server --source themes/groldar-swiss-press/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-swiss-press/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-swiss-press/" \
  --destination "$PWD/public/themes/groldar-swiss-press"
```

To adopt it permanently, set `theme = "groldar-swiss-press"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
