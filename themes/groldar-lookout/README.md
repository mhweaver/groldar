# `groldar-lookout` Hugo Theme

USGS topographic quad map and alpine radio-relay station: soft birch canvas, forest-pine accents, terracotta elevation contours, sturdy utility styling, and fire-tower night mode.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-lookout/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** sturdy system sans for prose and headings; monospace for elevation stamps, counts, and navigation metadata.
- **Palette:** quad birch `#edf0e6` / fire tower `#111a14`, pine `#235a35` / `#80d498`, contour terracotta `#99461f` / `#f0996c`.
- **Signature details:** SVG topographic contour lines and `▲ ELEV. 4,280 FT` stamp on the hero, pine-and-terracotta rule hierarchy, `TOPO ▸` figure captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-lookout` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-lookout

# Serve this theme's standalone demo
hugo server --source themes/groldar-lookout/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-lookout/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-lookout/" \
  --destination "$PWD/public/themes/groldar-lookout"
```

To adopt it permanently, set `theme = "groldar-lookout"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
