"""Generate SVG diagram for Element 3 Key Topic 53: FM Bandwidth & SSB Generation."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt53" / "fm-bandwidth-and-ssb-generation.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "FM Modulation Index, Carson's Bandwidth Rule & Filter-Method SSB Generation", size=17, weight="700"),
        text(24, 54, "FM index scales deviation by audio frequency; balanced modulators cancel the carrier so a crystal filter isolates one sideband.", size=12, fill=MUTED),

        # Top panel: FM Modulation Index & Carson's Rule
        panel(24, 72, 872, 168, "1. FM Modulation Index & Carson's Bandwidth Rule (3-53G1–3-53G4)", "m = Δf / f_m   |   BW = 2 × (Δf + f_m)"),

        # Left equation card
        f'  <rect x="44" y="124" width="380" height="98" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(234, 148, "Modulation Index:  m = Δf / f_m", size=13.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(234, 170, "3 kHz / 1 kHz = 3   (3-53G1)   |   6 kHz / 2 kHz = 3   (3-53G2)", size=11, fill=INK, anchor="middle", mono=True),
        text(234, 192, "PM Modulation Index: Independent of", size=11, fill=MUTED, anchor="middle"),
        text(234, 208, "RF carrier frequency (3-53G4)", size=11, weight="600", fill=TEAL, anchor="middle"),

        # Right FM spectrum plot
        f'  <rect x="446" y="124" width="428" height="98" rx="7" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <line x1="470" y1="194" x2="850" y2="194" stroke="{MUTED}" stroke-width="1.5"/>',
        # Carrier and sideband spikes
        f'  <line x1="660" y1="194" x2="660" y2="140" stroke="{ACCENT}" stroke-width="3"/>',
        text(660, 136, "fc", size=10, weight="700", fill=ACCENT, anchor="middle", mono=True),
    ]

    for dx, ht in [(32, 34), (64, 46), (96, 26), (128, 14), (-32, 34), (-64, 46), (-96, 26), (-128, 14)]:
        parts.append(f'  <line x1="{660 + dx}" y1="194" x2="{660 + dx}" y2="{194 - ht}" stroke="{TEAL}" stroke-width="2.2"/>')

    parts.extend([
        f'  <line x1="532" y1="208" x2="788" y2="208" stroke="{AMBER}" stroke-width="2" marker-start="url(#e3k53-arr-amber)" marker-end="url(#e3k53-arr-amber)"/>',
        text(660, 219, "BW = 2 × (5 kHz + 3 kHz) = 16 kHz  (3-53G3)", size=10.5, weight="700", fill=AMBER, anchor="middle", mono=True),

        # Bottom panel: Filter-Method SSB Generator
        panel(24, 256, 872, 166, "2. Filter-Method SSB Generator (3-53G5 & 3-53G6)", "Balanced modulator cancels the carrier; crystal filter keeps only one sideband"),

        # Audio + Carrier inputs
        f'  <rect x="44" y="314" width="122" height="36" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(105, 336, "Audio Voice", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <rect x="44" y="362" width="122" height="36" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(105, 384, "Carrier Osc.", size=11.5, weight="700", fill=ACCENT, anchor="middle"),

        f'  <line x1="166" y1="332" x2="202" y2="346" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k53-arr-teal)"/>',
        f'  <line x1="166" y1="380" x2="202" y2="366" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k53-arr-accent)"/>',

        # Balanced Modulator
        f'  <rect x="206" y="318" width="150" height="76" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(281, 344, "Balanced", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(281, 362, "Modulator", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(281, 381, "Cancels Carrier", size=10, fill=MUTED, anchor="middle"),

        # Mini DSB-SC spectrum above arrow
        f'  <line x1="356" y1="356" x2="466" y2="356" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k53-arr-accent)"/>',
        f'  <line x1="376" y1="344" x2="446" y2="344" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <polygon points="380,344 404,322 404,344" fill="{AMBER}" fill-opacity="0.45" stroke="{AMBER}" stroke-width="1.2"/>',
        f'  <line x1="411" y1="344" x2="411" y2="320" stroke="{RED}" stroke-width="1.4" stroke-dasharray="3,2"/>',
        f'  <polygon points="418,344 418,322 442,344" fill="{TEAL}" fill-opacity="0.45" stroke="{TEAL}" stroke-width="1.2"/>',
        text(411, 314, "DSB-SC (3-53G5)", size=9.5, weight="700", fill=INK, anchor="middle"),
        text(411, 374, "LSB + USB", size=9.5, fill=MUTED, anchor="middle"),

        # Crystal Sideband Filter
        f'  <rect x="470" y="318" width="150" height="76" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(545, 344, "Crystal", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(545, 362, "Sideband Filter", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(545, 381, "Removes LSB", size=10, fill=MUTED, anchor="middle"),

        # Mini SSB spectrum above arrow
        f'  <line x1="620" y1="356" x2="726" y2="356" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k53-arr-teal)"/>',
        f'  <line x1="640" y1="344" x2="706" y2="344" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <polygon points="673,344 673,322 699,344" fill="{TEAL}" fill-opacity="0.55" stroke="{TEAL}" stroke-width="1.4"/>',
        text(673, 314, "SSB (3-53G6)", size=9.5, weight="700", fill=TEAL, anchor="middle"),
        text(673, 374, "USB Only", size=9.5, fill=MUTED, anchor="middle"),

        # Mixer & Linear PA
        f'  <rect x="730" y="318" width="144" height="76" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(802, 348, "Mixer &", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(802, 366, "Linear PA", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(802, 384, "to antenna", size=10, fill=MUTED, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "FM Modulation Index, Carson's Rule, and Filter-Method SSB Generation",
        "Diagram showing FM modulation index examples, Carson's 16 kHz bandwidth formula, and filter-method SSB transmitter block flow.",
        "\n".join(parts),
        marker_prefix="e3k53",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
