# `groldar-beacon-glass` Hugo Theme

Modern coastal documentation style: airy pearlescent cloud and midnight twilight dark modes, rounded 12px cards, translucent blurred top bar, soft indigo gradients, and mint highlights.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-beacon-glass/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean geometric system sans throughout with tight display tracking; monospace for question IDs and code.
- **Palette:** cloud `#f3f2f9` / twilight `#0c0b16`, electric indigo `#4338ca` / `#a39eff`, coastal mint `#0a7065` / `#5ee0cc`.
- **Signature details:** frosted `backdrop-filter` top bar, radial mesh-gradient rounded hero, pill-shaped buttons/tabs/badges, gentle card hover lift.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-beacon-glass` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-beacon-glass

# Serve this theme's standalone demo
hugo server --source themes/groldar-beacon-glass/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-beacon-glass/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-beacon-glass/" \
  --destination "$PWD/public/themes/groldar-beacon-glass"
```

To adopt it permanently, set `theme = "groldar-beacon-glass"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
