# `groldar-signal-flag` Hugo Theme

A loud, high-contrast look drawn from maritime signal flags: red, yellow, blue, black and white; 3px outlines with hard offset shadows; heavy uppercase headings with marker-highlight underlines; a pennant strip along the top bar and a checkerboard flag on the home hero. Dark mode swaps to deep navy with cream outlines and signal yellow accents.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-signal-flag/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** Helvetica / Arial system stacks; `Arial Black` (falling back to bold Arial) for display headings.
- **Palette:** flag red `#d1271b`, yellow `#ffcf00`, blue `#0a3ea8`, ink `#111111`; dark mode navy `#0b0f24` / cream `#f2ead0`.
- **Signature details:** press-down buttons (shadow collapses on `:active`), per-card flag-colour headers, inverted black active nav item, yellow caption bars on figures.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-signal-flag` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-signal-flag

# Serve this theme's standalone demo
hugo server --source themes/groldar-signal-flag/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-signal-flag/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-signal-flag/" \
  --destination "$PWD/public/themes/groldar-signal-flag"
```

To adopt it permanently, set `theme = "groldar-signal-flag"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
