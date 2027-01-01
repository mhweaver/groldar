# `groldar-radar-scope` Hugo Theme

A radar-console look: phosphor green on near-black with a faint plotting grid, monospaced chrome, reticle corner ticks on panels, and a home-page hero rendered as a scope with range rings and a slowly rotating sweep (static under `prefers-reduced-motion`). Light mode is a daylight chart-room (sage paper, deep-green ink); the status bar and hero scope stay dark in both modes.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-radar-scope/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** system sans for prose (readability over long chapters); monospace for headings, navigation, labels and metadata.
- **Palette:** scope `#040907`, phosphor `#46f59a`, cyan `#4fd8ea`, amber `#ffbe3d`; light mode `#dfe8e2` / `#00693c`.
- **Signature details:** conic-gradient radar sweep, `//` section prefixes, `FIG ▸` captions, bracketed brand badge, soft glow only in dark mode.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-radar-scope` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-radar-scope

# Serve this theme's standalone demo
hugo server --source themes/groldar-radar-scope/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-radar-scope/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-radar-scope/" \
  --destination "$PWD/public/themes/groldar-radar-scope"
```

To adopt it permanently, set `theme = "groldar-radar-scope"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
