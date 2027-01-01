# `groldar-oscilloscope` Hugo Theme

Dual-trace bench oscilloscope console: deep slate cathode tube with glowing cyan CH1 and yellow CH2 waveforms over a crisp subdivided graticule, paired with a brushed-aluminum light mode.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-oscilloscope/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean system sans for reading prose; monospace for instrument headings, channel telemetry, badges, and navigation.
- **Palette:** lab slate `#e8eef2` / cathode `#07111a`, CH1 cyan `#006982` / `#44e5ff`, CH2 yellow `#8c6100` / `#ffe047`.
- **Signature details:** subtle graticule grid canvas, dual-trace sine & square vector hero with timebase readout, `〜` section markers, `CH1 ▸` figure captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-oscilloscope` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-oscilloscope

# Serve this theme's standalone demo
hugo server --source themes/groldar-oscilloscope/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-oscilloscope/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-oscilloscope/" \
  --destination "$PWD/public/themes/groldar-oscilloscope"
```

To adopt it permanently, set `theme = "groldar-oscilloscope"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
