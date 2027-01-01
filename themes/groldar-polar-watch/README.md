# `groldar-polar-watch` Hugo Theme

High-latitude icebreaker and Arctic weather-fax theme: crisp glacial white-ice, deep fjord slate, vivid rescue-orange beacon stripes, clean geometric sans, and polar-night dark mode.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-polar-watch/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean geometric system sans for prose and bold headings; monospace for coordinates, counts, and telemetry badges.
- **Palette:** Arctic frost `#edf3f8` / polar night `#0a1521`, fjord `#0d5c85` / `#72c7f5`, rescue orange `#c23c0d` / `#ff7e47`.
- **Signature details:** rescue-orange icebreaker stripe on the hero, latitude projection arcs, `78°N ·` eyebrow coordinate marker, `WX ▸` figure captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-polar-watch` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-polar-watch

# Serve this theme's standalone demo
hugo server --source themes/groldar-polar-watch/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-polar-watch/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-polar-watch/" \
  --destination "$PWD/public/themes/groldar-polar-watch"
```

To adopt it permanently, set `theme = "groldar-polar-watch"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
