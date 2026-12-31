"""Generate SVG diagram for Element 3 Key Topic 57: Direct FM & Deviation Ratio."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt57" / "fm-deviation-ratio-and-direct-fm.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Direct FM Generation & Modulation Index vs. Deviation Ratio", size=17, weight="700"),
        text(24, 54, "Direct FM feeds audio straight into the RF oscillator; deviation ratio uses maximum deviation and highest audio frequency.", size=12, fill=MUTED),

        # Top panel: Direct FM Block Diagram
        panel(24, 72, 872, 168, "1. Direct FM Transmitter Block (3-57H4)", "Audio directly varies the oscillator frequency via a varactor diode"),

        f'  <rect x="44" y="138" width="126" height="58" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        text(107, 163, "Mic / Audio", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(107, 181, "Input Signal", size=10.5, fill=MUTED, anchor="middle"),

        f'  <line x1="170" y1="167" x2="210" y2="167" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k57-arr-teal)"/>',

        f'  <rect x="214" y="134" width="184" height="66" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>',
        text(306, 158, "RF Oscillator / VCO", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(306, 175, "(Varactor Tank)", size=10.5, fill=INK, anchor="middle"),
        text(306, 191, "Audio drives osc. directly", size=9.5, fill=TEAL, anchor="middle", weight="600"),

        f'  <line x1="398" y1="167" x2="438" y2="167" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k57-arr-accent)"/>',

        f'  <rect x="442" y="138" width="166" height="58" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        text(525, 163, "Class C Multipliers", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(525, 181, "& Power Amplifier", size=10.5, fill=MUTED, anchor="middle"),

        f'  <line x1="608" y1="167" x2="646" y2="167" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k57-arr-amber)"/>',

        # FM output wave box
        f'  <rect x="650" y="132" width="224" height="70" rx="7" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>',
        text(762, 148, "FM Output (Const. Amplitude)", size=9.5, weight="700", fill=INK, anchor="middle"),
    ]

    pts = []
    for i in range(180):
        u = i / 179
        px = 662 + 200 * u
        phase = 2 * math.pi * (8 * u + 1.8 * math.sin(2 * math.pi * u))
        py = 174 - 16 * math.sin(phase)
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{ACCENT}" stroke-width="2"/>')

    # Bottom side-by-side comparison cards
    parts.extend([
        panel(24, 256, 428, 146, "2. Modulation Index (3-57H5)", "Any instantaneous modulating frequency"),
        f'  <rect x="44" y="308" width="388" height="74" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(238, 336, "m = Δf / f_m", size=17, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(238, 360, "Instantaneous Carrier Deviation ÷ Modulating Freq", size=11, fill=INK, anchor="middle"),
        text(238, 375, "Changes whenever audio frequency or loudness changes", size=10, fill=MUTED, anchor="middle"),

        panel(468, 256, 428, 146, "3. Deviation Ratio (3-57H1, H2, H3, H6)", "Worst-case FM system design ratio"),
        f'  <rect x="488" y="308" width="388" height="74" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(682, 334, "D = Δf_max / f_m(max)", size=16, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(682, 357, "5 kHz / 3 kHz = 1.66   (3-57H1, H3)", size=11.5, weight="600", fill=INK, anchor="middle", mono=True),
        text(682, 374, "7.5 kHz / 3.5 kHz = 2.14   (3-57H2)", size=11.5, weight="600", fill=INK, anchor="middle", mono=True),
    ])

    return svg_doc(
        w, h,
        "Direct FM Generation and Modulation Index vs. Deviation Ratio",
        "Block diagram of direct FM generation and comparison cards for modulation index and deviation ratio with worked examples.",
        "\n".join(parts),
        marker_prefix="e3k57",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
