"""Generate SVG diagram for Element 3 Key Topic 88: HF Weather FAX & NAVTEX."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt88/weather-fax-and-navtex.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 410
    parts = [
        text(28, 34, "HF Weather Facsimile (WEFAX) & 518 kHz NAVTEX", size=17, weight="700"),
        text(28, 54, "Permanent paper weather charts (120 LPM, 1 kHz filter) and SITOR-B MSI filtering (3-88N1–3-88N6)", size=11.5, fill=MUTED),
        # Left panel: Weather FAX
        panel(24, 72, 396, 314, "HF Weather Facsimile (3–23 MHz)", "Prints permanent weather charts on paper (3-88N1)"),
        f'  <rect x="64" y="132" width="316" height="106" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        f'  <path d="M 92 212 Q 160 150 232 182 T 350 154" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <path d="M 92 192 Q 160 136 232 164 T 350 198" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="5,3"/>',
        text(146, 178, "H 1024", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(294, 174, "L 996", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(222, 224, "Isobar Chart — Permanent Paper Display", size=10, fill=MUTED, anchor="middle"),
        f'  <rect x="44" y="258" width="170" height="58" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(129, 281, "120 LPM", size=14, weight="700", fill=ACCENT, anchor="middle"),
        text(129, 299, "Scan Rate (3-88N2)", size=10, fill=MUTED, anchor="middle"),
        f'  <rect x="230" y="258" width="170" height="58" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(315, 281, "1 kHz @ −6 dB", size=13, weight="700", fill=TEAL, anchor="middle"),
        text(315, 299, "Crystal Filter (3-88N3)", size=10, fill=MUTED, anchor="middle"),
        text(222, 346, "Frames 800 Hz FSK shift (±400 Hz)", size=10.5, fill=MUTED, anchor="middle"),
        text(222, 366, "Receives charts & ice maps on marine HF bands", size=10.2, fill=MUTED, anchor="middle"),

        # Right panel: NAVTEX
        panel(440, 72, 396, 314, "International NAVTEX Receiver (3-88N4–N6)", "One-way MSI broadcasts in SITOR-B / FEC mode"),
        f'  <rect x="466" y="132" width="166" height="62" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(549, 158, "518 kHz", size=15, weight="700", fill=ACCENT, anchor="middle"),
        text(549, 177, "Intl Frequency (3-88N5)", size=10, fill=MUTED, anchor="middle"),
        f'  <rect x="646" y="132" width="166" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(729, 158, "SITOR-B / FEC", size=13, weight="700", fill=TEAL, anchor="middle"),
        text(729, 177, "Mode (3-88N4)", size=10, fill=MUTED, anchor="middle"),
        # Header decoder
        text(638, 224, "NAVTEX Message Header Structure", size=11.5, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="464" y="238" width="76" height="44" rx="5" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(502, 260, "ZCZC", size=12, weight="700", fill=INK, anchor="middle", mono=True),
        text(502, 274, "Start", size=9.5, fill=MUTED, anchor="middle"),
        f'  <rect x="548" y="238" width="84" height="44" rx="5" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(590, 260, "B1", size=12, weight="700", fill=INK, anchor="middle", mono=True),
        text(590, 274, "Station", size=9.5, fill=MUTED, anchor="middle"),
        f'  <rect x="640" y="238" width="96" height="44" rx="5" fill="{SURFACE}" stroke="{AMBER}" stroke-width="2"/>',
        text(688, 260, "B2", size=12, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(688, 274, "Subject Ind.", size=9.5, weight="700", fill=AMBER, anchor="middle"),
        f'  <rect x="744" y="238" width="70" height="44" rx="5" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(779, 260, "B3B4", size=11, weight="700", fill=INK, anchor="middle", mono=True),
        text(779, 274, "Serial", size=9.5, fill=MUTED, anchor="middle"),
        f'  <rect x="466" y="302" width="346" height="58" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(639, 326, "Subject Indicator controls rejection (3-88N6)", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(639, 345, "Matches operator-rejected B2 type → NOT printed", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "HF Weather FAX and 518 kHz NAVTEX",
        "Comparison of HF Weather Facsimile (120 LPM, 1 kHz filter, paper output) and international 518 kHz NAVTEX SITOR-B MSI filtering.",
        "\n".join(parts),
        marker_prefix="e3k88",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
