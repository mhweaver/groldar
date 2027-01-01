# `groldar-nautical-chart` Hugo Theme

Coastal Admiralty hydrographic atlas: warm chart vellum, bathymetric aqua tints, serif chart headings, beacon-magenta radio aids, alternating latitude/longitude neatlines, and dusk chartroom dark mode.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-nautical-chart/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** serif display stack (Iowan Old Style / Palatino / Charter / Georgia) for titles and headings; clean sans for body prose; monospace for bearings, counts, and labels.
- **Palette:** chart vellum `#f2ede0` / chartroom `#0e1b22`, Admiralty slate `#132c3d`, radio-beacon magenta `#942668` / `#f294ca`, buoy sea-teal `#15626a` / `#72d4d0`.
- **Signature details:** alternating lat/lon neatline borders, concentric compass-rose hero plate, pill-shaped radio-aid badges, `CHART NOTE ·` captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-nautical-chart` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-nautical-chart

# Serve this theme's standalone demo
hugo server --source themes/groldar-nautical-chart/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-nautical-chart/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-nautical-chart/" \
  --destination "$PWD/public/themes/groldar-nautical-chart"
```

To adopt it permanently, set `theme = "groldar-nautical-chart"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
