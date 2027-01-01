# `groldar-handbook` Hugo Theme

Unadorned engineering monograph modeled on cloth-bound university reference books: pure white page, oxblood burgundy accents, open typographic title page without a boxed hero, serif prose, and borderless rule-divided index columns.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-handbook/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** serif display and prose (Iowan Old Style / Palatino / Charter / Georgia); plain sans-serif for small UI controls, table headers, and metadata.
- **Palette:** crisp paper `#fefefe` / dark stone `#151412`, printer's black `#1b1a18`, cloth oxblood `#7a2328` / `#e08e92`.
- **Signature details:** open rule-separated title page, borderless top-ruled Element index columns, sentence-case headings throughout, book-style equations and tables.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-handbook` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-handbook

# Serve this theme's standalone demo
hugo server --source themes/groldar-handbook/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-handbook/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-handbook/" \
  --destination "$PWD/public/themes/groldar-handbook"
```

To adopt it permanently, set `theme = "groldar-handbook"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
