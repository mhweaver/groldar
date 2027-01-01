# `groldar-workbench` Hugo Theme

Electronics lab bench and matte solder-mask PCB: crisp fiberglass green, ENIG gold corner mounting pads, copper-trace accents, silkscreen uppercase legends, and clean white-sage lab notebook light mode.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-workbench/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** clean system sans for prose; monospace for silkscreen headings, component tags, navigation, and badges.
- **Palette:** lab notebook `#edf2ec` / solder mask `#091c13`, ENIG gold `#ecc04a`, copper `#9c4d14` / `#f29a5e`, mask green `#12613a`.
- **Signature details:** dot-grid lab canvas, gold-plated mounting-hole pads and diagonal PCB bus traces on the hero, `[U]` section markers, `SCH ▸` figure captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-workbench` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-workbench

# Serve this theme's standalone demo
hugo server --source themes/groldar-workbench/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-workbench/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-workbench/" \
  --destination "$PWD/public/themes/groldar-workbench"
```

To adopt it permanently, set `theme = "groldar-workbench"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
