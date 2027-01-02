"""Generate SVG diagram for Element 3 Key Topic 87: Survival Craft SART & EPIRB."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt87/sart-and-epirb-gmdss.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 420
    parts = [
        text(28, 34, "GMDSS Survival Craft Locating: 9 GHz SART & 406 MHz EPIRB", size=17, weight="700"),
        text(28, 54, "Radar-interrogated 12-dot SART return vs. satellite-relayed unique Hex ID EPIRB beacon (3-87N1–3-87N6)", size=11.5, fill=MUTED),
        # Left panel: SART
        panel(24, 72, 396, 322, "9 GHz X-Band SART (3-87N1–N3)", "Standby until interrogated by a ship/aircraft 9 GHz radar"),
        # PPI circle
        f'  <circle cx="176" cy="240" r="108" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <circle cx="176" cy="240" r="72" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="176" cy="240" r="36" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <line x1="68" y1="240" x2="284" y2="240" stroke="{GRID}" stroke-width="1"/>',
        f'  <line x1="176" y1="132" x2="176" y2="348" stroke="{GRID}" stroke-width="1"/>',
    ]
    # 12 equally spaced dots along 45 deg radial
    for i in range(12):
        r = 16 + i * 7.8
        dx = 176 + r * 0.707
        dy = 240 - r * 0.707
        col = RED if i == 0 else TEAL
        parts.append(f'  <circle cx="{dx:.1f}" cy="{dy:.1f}" r="3.2" fill="{col}"/>')
    parts += [
        text(344, 182, "12 Equally", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(344, 198, "Spaced Dots", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(344, 212, "(3-87N2)", size=9.5, fill=TEAL, anchor="middle", mono=True),
        text(344, 228, "Extending", size=10.5, fill=MUTED, anchor="middle"),
        text(344, 242, "outward from", size=10.5, fill=MUTED, anchor="middle"),
        text(344, 256, "liferaft target", size=10.5, fill=MUTED, anchor="middle"),
        text(222, 374, "Responds ONLY to 9 GHz X-band RADAR (3-87N1, N3)", size=10.5, weight="600", fill=INK, anchor="middle"),

        # Right panel: EPIRB
        panel(440, 72, 396, 322, "406 MHz Satellite EPIRB (3-87N4–N6)", "Primary GMDSS locating source with unique Hex ID"),
        # Satellite at top
        f'  <rect x="602" y="136" width="72" height="28" rx="5" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <rect x="562" y="141" width="36" height="18" rx="2" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.2"/>',
        f'  <rect x="678" y="141" width="36" height="18" rx="2" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(638, 154, "SARSAT", size=10, weight="700", fill=ACCENT, anchor="middle"),
        # EPIRB beacon bottom left
        f'  <rect x="492" y="276" width="112" height="58" rx="8" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(548, 300, "406 MHz", size=12, weight="700", fill=AMBER, anchor="middle"),
        text(548, 318, "EPIRB Beacon", size=10.5, fill=INK, anchor="middle"),
        # Arrow up to sat
        f'  <line x1="560" y1="274" x2="622" y2="168" stroke="{RED}" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#e3k87-arr-red)"/>',
        text(548, 212, "Unique Hex ID", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(548, 226, "Digital Burst (N6)", size=9.5, fill=MUTED, anchor="middle"),
        # Arrow down to RCC
        f'  <line x1="656" y1="168" x2="720" y2="274" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k87-arr-accent)"/>',
        f'  <rect x="676" y="276" width="128" height="58" rx="8" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(740, 300, "LUT → RCC", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(740, 318, "ID + Position", size=10.5, fill=MUTED, anchor="middle"),
        text(638, 374, "Identifies vessel & determines beacon position (3-87N5)", size=10.5, weight="600", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "9 GHz SART and 406 MHz EPIRB",
        "Comparison of a 9 GHz X-band SART producing 12 equally spaced dots on radar and a 406 MHz satellite EPIRB transmitting a unique hexadecimal ID.",
        "\n".join(parts),
        marker_prefix="e3k87",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
