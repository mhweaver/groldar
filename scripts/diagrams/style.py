"""Shared SVG styling and primitive helpers for GROLDAR technical diagrams.

All generated SVGs use CSS custom properties defined in
`themes/groldar-classic/assets/css/main.css` with explicit light-mode fallback
values so they render crisply both inline (light & dark mode) and when opened
standalone in a viewer.
"""

from __future__ import annotations

from html import escape

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

# CSS-var tokens paired with light-mode fallbacks
BG = "var(--svg-bg, #f8fafd)"
SURFACE = "var(--svg-surface, #ffffff)"
INK = "var(--svg-ink, #1b2430)"
MUTED = "var(--svg-muted, #526277)"
ACCENT = "var(--svg-accent, #0f4c81)"
TEAL = "var(--svg-teal, #0d7a6f)"
AMBER = "var(--svg-amber, #b45309)"
RED = "var(--svg-red, #b91c1c)"
GRID = "var(--svg-grid, #dce4ef)"
CORE = "var(--svg-core, #cbd5e1)"
CORE_STROKE = "var(--svg-core-stroke, #475569)"


def arrow_markers(prefix: str = "") -> str:
    p = f"{prefix}-" if prefix else ""
    return f"""
  <defs>
    <marker id="{p}arr-accent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="{ACCENT}"/>
    </marker>
    <marker id="{p}arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="{TEAL}"/>
    </marker>
    <marker id="{p}arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="{AMBER}"/>
    </marker>
    <marker id="{p}arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="{RED}"/>
    </marker>
  </defs>"""


def svg_doc(
    width: int,
    height: int,
    title: str,
    desc: str,
    body: str,
    extra_defs: str = "",
    marker_prefix: str = "",
) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        f'aria-label="{escape(title)}" font-family="{FONT_SANS}">\n'
        f"  <title>{escape(title)}</title>\n"
        f"  <desc>{escape(desc)}</desc>\n"
        f"{arrow_markers(marker_prefix)}{extra_defs}\n"
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="10" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>\n'
        f"{body}\n"
        "</svg>\n"
    )


def panel(x: float, y: float, w: float, h: float, title: str, subtitle: str = "") -> str:
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <text x="{x + 16}" y="{y + 24}" font-size="13.5" font-weight="700" fill="{INK}">{escape(title)}</text>',
    ]
    if subtitle:
        parts.append(
            f'  <text x="{x + 16}" y="{y + 41}" font-size="11.5" fill="{MUTED}">{escape(subtitle)}</text>'
        )
    return "\n".join(parts)


def text(
    x: float,
    y: float,
    label: str,
    *,
    size: float = 12,
    weight: str = "400",
    fill: str = INK,
    anchor: str = "start",
    mono: bool = False,
) -> str:
    font_attr = f' font-family="{FONT_MONO}"' if mono else ""
    return (
        f'  <text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{font_attr}>{escape(label)}</text>'
    )
