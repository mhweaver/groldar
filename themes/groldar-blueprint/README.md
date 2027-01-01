# `groldar-blueprint` Hugo Theme

Engineering drafting and naval architecture cyanotype: Prussian-blue title plates, millimeter grid paper, double-ruled corner crosshairs, red-pencil callouts, and sharp monospace specs.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-blueprint/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean system sans for reading prose; monospace for headings, navigation, labels, title blocks, and engineering stamps.
- **Palette:** blueprint paper `#e8eff8` / cyanotype `#08203f`, ink `#0d2440` / `#eef6ff`, cyan line `#7ed4ff`, red-pencil `#b0262c` / `#ff9b9b`.
- **Signature details:** double-grid drafting background, concentric crosshairs and `DWG NO.` stamp on the hero plate, `§` section prefixes, `DWG ▸` captions, double-ruled frames.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-blueprint` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-blueprint

# Serve this theme's standalone demo
hugo server --source themes/groldar-blueprint/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-blueprint/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-blueprint/" \
  --destination "$PWD/public/themes/groldar-blueprint"
```

To adopt it permanently, set `theme = "groldar-blueprint"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
