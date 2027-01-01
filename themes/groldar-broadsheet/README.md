# `groldar-broadsheet` Hugo Theme

Printed daily newspaper edition inspired by salmon-newsprint journals: warm blush stock, double-rule masthead, vertical column dividers instead of cards, dramatic tight serif headlines, and claret editorial accents.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-broadsheet/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** classic Georgia serif for display headlines, decks, and body prose; plain sans-serif for small masthead tags, tables, and buttons.
- **Palette:** salmon-blush stock `#f8efe4` / evening charcoal `#1b1815`, soot `#1a1613`, editorial claret `#8c1d40`, slate teal `#0f5257`.
- **Signature details:** double-rule masthead, unboxed front-page headline with italic deck, vertical hairline dividers between Element columns.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-broadsheet` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-broadsheet

# Serve this theme's standalone demo
hugo server --source themes/groldar-broadsheet/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-broadsheet/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-broadsheet/" \
  --destination "$PWD/public/themes/groldar-broadsheet"
```

To adopt it permanently, set `theme = "groldar-broadsheet"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
