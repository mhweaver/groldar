# `groldar-morse-tape` Hugo Theme

Historic wireless telegraph station: warm cream ticker-tape paper, espresso walnut ink, burnished brass rules, perforated dot-row borders, and typewriter headings with Morse dot-dash accents.

- **Live Demo:** <https://mhweaver.github.io/groldar/themes/groldar-morse-tape/>
- **All GROLDAR themes:** <https://mhweaver.github.io/groldar/themes/>
- **Status:** proposed alternative to [`groldar-classic`](../groldar-classic/README.md); the main site still uses `groldar-classic`.

## Design notes

- **Type:** crisp system sans for reading prose; Courier-style typewriter mono for headings, navigation, log entries, and badges.
- **Palette:** ticker buff `#f2e8d4` / wireless shack `#17110c`, walnut `#281b10`, burnished brass `#855907` / `#e6b84c`, telegraph crimson `#992921`.
- **Signature details:** perforated dot-row tape strip along the top bar and hero margin, Morse `CQ DE` footer mark, `· —` section prefixes, `LOG ▸` captions.

Like every GROLDAR theme, it is zero-dependency (system fonts only, vanilla CSS/JS) and dark-mode aware through `color-scheme` + `light-dark()`. Diagrams keep working because the stylesheet defines the full `--svg-*` token contract in both schemes.

## Compatibility

`groldar-morse-tape` is a drop-in replacement for `groldar-classic`: same layouts, shortcodes (`q`, `pool-quiz`, `formula`, `diagram`, `mermaid`), data contract (`data/pools/element<N>.json`), frontmatter schema and `[params]` keys. Only `assets/css/main.css` (palette, type, shape) and `static/favicon.svg` differ in a visible way. See the [`groldar-classic` README](../groldar-classic/README.md) for the full params, shortcode and frontmatter reference.

## Try it

```bash
# Preview against the real study guide without touching hugo.toml
hugo server --theme groldar-morse-tape

# Serve this theme's standalone demo
hugo server --source themes/groldar-morse-tape/exampleSite

# Build the demo for a nested subpath (mirrors GitHub Pages CI)
hugo --source themes/groldar-morse-tape/exampleSite \
  --gc --minify \
  --baseURL "https://mhweaver.github.io/groldar/themes/groldar-morse-tape/" \
  --destination "$PWD/public/themes/groldar-morse-tape"
```

To adopt it permanently, set `theme = "groldar-morse-tape"` in the root `hugo.toml`.

## Customising

The top of `assets/css/main.css` holds the palette (`--*-light` / `--*-dark` pairs), fonts, radius and layout sizes; everything after the `skin layer` comment at the bottom of the file restyles components on top of the shared structural CSS.
