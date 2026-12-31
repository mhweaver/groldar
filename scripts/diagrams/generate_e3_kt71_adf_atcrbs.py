"""Generate SVG diagram for Element 3 Key Topic 71: ADF Night Effect & ATCRBS."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt71" / "adf-night-effect-and-atcrbs.svg"


def build() -> str:
    w, h = 920, 390
    parts = [
        text(24, 34, "ADF / NDB Groundwave & Night Effect vs. ATCRBS Mode C / Mode S", size=17, weight="700"),
        text(24, 54, "LF/MF over-the-horizon navigation alongside 1030/1090 MHz PPM transponders and TCAS collision avoidance (3-71K1–3-71K6).", size=12, fill=MUTED),

        # Left panel: ADF / NDB
        panel(24, 72, 428, 294, "1. ADF / NDB — 190 to 1750 kHz (3-71K1, K2, K6)", "Groundwave follows Earth; skywave causes Night Effect"),
        # Night ionosphere arc
        f'  <path d="M 52 152 Q 238 118 424 152" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="6,4"/>',
        text(238, 128, "Night Ionosphere (Skywave Bounce)", size=10, weight="700", fill=AMBER, anchor="middle"),
        # Earth curvature arc
        f'  <path d="M 48 316 Q 238 242 428 316" fill="none" stroke="{INK}" stroke-width="2.5"/>',
        # NDB tower left
        f'  <line x1="90" y1="298" x2="90" y2="254" stroke="{TEAL}" stroke-width="2.5"/>',
        text(90, 326, "NDB", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        # Aircraft right
        f'  <circle cx="384" cy="236" r="6" fill="{ACCENT}"/>',
        text(384, 256, "Aircraft", size=10, weight="700", fill=ACCENT, anchor="middle"),
        # Groundwave hugging earth (Teal)
        f'  <path d="M 94 256 Q 238 228 378 238" fill="none" stroke="{TEAL}" stroke-width="2.6" marker-end="url(#e3k71-arr-teal)"/>',
        text(238, 274, "Groundwave follows Earth curvature", size=10, weight="700", fill=TEAL, anchor="middle"),
        text(238, 288, "(over-the-horizon, hundreds of miles)", size=9.4, fill=MUTED, anchor="middle"),
        # Skywave jagged bounce (Amber)
        f'  <polyline points="94,254 238,142 378,232" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k71-arr-amber)"/>',
        text(238, 198, "Night Effect: erratic bearing", size=10, weight="700", fill=AMBER, anchor="middle"),
        f'  <rect x="44" y="334" width="388" height="22" rx="4" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(238, 349, "ADF receives 190–1750 kHz; skywave arrives from any direction", size=9.6, fill=INK, anchor="middle"),

        # Right panel: ATCRBS Mode C & S
        panel(468, 72, 428, 294, "2. ATCRBS Mode C & Mode S (3-71K3, K4, K5)", "1030 MHz interrogation, 1090 MHz PPM reply, collision avoidance"),
        # Ground ATC radar
        f'  <rect x="524" y="294" width="110" height="32" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(579, 314, "ATC Radar", size=11, weight="700", fill=ACCENT, anchor="middle"),
        # Primary Aircraft
        f'  <rect x="514" y="142" width="130" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(579, 161, "Aircraft (TX/RX)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(579, 177, "Mode C / Mode S", size=9.6, fill=MUTED, anchor="middle"),
        # Up arrow 1030 MHz
        f'  <line x1="556" y1="292" x2="556" y2="190" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k71-arr-accent)"/>',
        text(546, 238, "1030 MHz", size=10.5, weight="700", fill=ACCENT, anchor="end", mono=True),
        text(546, 252, "Interrogate", size=9.2, fill=MUTED, anchor="end"),
        # Down arrow 1090 MHz
        f'  <line x1="602" y1="190" x2="602" y2="292" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k71-arr-teal)"/>',
        text(612, 238, "1090 MHz", size=10.5, weight="700", fill=TEAL, anchor="start", mono=True),
        text(612, 252, "Reply (PPM)", size=9.2, fill=MUTED, anchor="start"),

        # Second aircraft for Mode S / TCAS
        f'  <rect x="734" y="142" width="138" height="44" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(803, 161, "Nearby Aircraft", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(803, 177, "Mode S / TCAS", size=9.6, fill=MUTED, anchor="middle"),
        f'  <line x1="646" y1="164" x2="730" y2="164" stroke="{AMBER}" stroke-width="2" marker-start="url(#e3k71-arr-amber)" marker-end="url(#e3k71-arr-amber)"/>',
        text(688, 154, "Alerts", size=9.6, weight="700", fill=AMBER, anchor="middle"),

        # Summary boxes
        f'  <rect x="488" y="334" width="388" height="22" rx="4" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(682, 349, "Mode C = PPM encoding (3-71K5) | Mode S = collision avoidance (3-71K4)", size=9.6, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "ADF Groundwave and Night Effect vs ATCRBS Mode C and Mode S",
        "Comparison of LF/MF ADF groundwave and ionospheric night effect propagation against ATCRBS 1030/1090 MHz PPM transponders and Mode S collision avoidance.",
        "\n".join(parts),
        marker_prefix="e3k71",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
