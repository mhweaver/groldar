# `groldar-field-manual` Hugo Theme

A printed technical-manual look: warm paper, serif text, hairline rules and double-ruled title page, stamped status badges, auto-numbered sections (`1.`, `1.1`) and figures (`Fig. 1.`), booktabs-style tables, and a worksheet-style quiz. Dark mode is a lamp-lit night reading palette.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-field-manual/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** system serif stack (Iowan Old Style / Palatino / Charter / Georgia) for prose; a humanist sans for UI chrome; Courier-style mono for code and counts.
- **Palette:** parchment `#ece4cf`, ink navy `#1d3b61`, stamp red `#9c2f1c`, verdigris `#2c6a5d`.
- **Signature details:** drop cap on the first paragraph, CSS-counter section / figure numbering, rotated rubber-stamp badges, ruled-paper body background.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-field-manual` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-field-manual

# Serve this theme's standalone demo
hugo server --source themes/groldar-field-manual/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-field-manual/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-field-manual/" \
  --destination "$PWD/public/themes/groldar-field-manual"
```

To adopt it permanently, set `theme = "groldar-field-manual"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
