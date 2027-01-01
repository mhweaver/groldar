# `groldar-graphite` Hugo Theme

Utilitarian stationery and industrial-design notebook: soft stone-ash paper, medium-weight typography with generous whitespace, whisper-thin rules, monochrome tonal chips, and zero bright brand colors.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-graphite/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean system sans at 15.5px with calm medium (`500`) headings and generous `1.72` line height.
- **Palette:** stone-ash `#efefec` / matte graphite `#181816`, pencil ink `#242421`, subtle drafting-slate `#2e4a59` / `#9eb8c7`.
- **Signature details:** seamless sidebar and open title page directly on the uncoated canvas, sentence-case UI labels, quiet flat monochrome controls.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-graphite` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-graphite

# Serve this theme's standalone demo
hugo server --source themes/groldar-graphite/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-graphite/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-graphite/" \
  --destination "$PWD/public/themes/groldar-graphite"
```

To adopt it permanently, set `theme = "groldar-graphite"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
