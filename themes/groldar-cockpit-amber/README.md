# `groldar-cockpit-amber` Hugo Theme

Night-watch avionics and vintage amber-phosphor CRT console: low-fatigue warm amber on matte espresso-black in dark mode, sunlit parchment instrument charts in light mode, rivet-corner bezels, and pitch-ladder hero.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-cockpit-amber/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean system sans for reading prose; monospace for headings, instrument labels, buttons, navigation, and telemetry badges.
- **Palette:** flight paper `#efe8da` / cockpit `#0d0804`, amber `#9c4400` / phosphor `#ffb224`, cream `#ffe9c4`, avionics teal `#78d9b8`.
- **Signature details:** matte bezel top bar, corner bezel screws and artificial-horizon pitch ladder on the hero, dashed calibration formula boxes, `IND ▸` captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-cockpit-amber` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-cockpit-amber

# Serve this theme's standalone demo
hugo server --source themes/groldar-cockpit-amber/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-cockpit-amber/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-cockpit-amber/" \
  --destination "$PWD/public/themes/groldar-cockpit-amber"
```

To adopt it permanently, set `theme = "groldar-cockpit-amber"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
