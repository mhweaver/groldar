"""Generate SVG diagram for Element 3 Key Topic 77: Specialized Instruments."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt77" / "spectrum-tdr-fdr-servicemonitor.svg"


def build() -> str:
    w, h = 920, 480
    parts = [
        text(24, 34, "Specialized RF Bench Suite: Spectrum Analyzer, TDR, FDR & Service Monitor", size=17, weight="700"),
        text(24, 54, "Four essential RF diagnostic instruments covered in Key Topic 77 (3-77L1–3-77L6).", size=12, fill=MUTED),
    ]

    # Top-Left: Spectrum Analyzer (3-77L2, L3, L5)
    parts.append(panel(24, 72, 428, 184, "1. Spectrum Analyzer (3-77L2, L3, L5)", "Horizontal = Frequency • Vertical = Amplitude (spurs)"))
    parts.append(f'  <rect x="48" y="128" width="380" height="90" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>')
    parts.append(f'  <path d="M 60 206 L 130 206 L 134 186 L 138 206 L 210 206 L 214 140 L 218 206 L 296 206 L 300 176 L 304 206 L 364 206 L 368 188 L 372 206 L 416 206" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>')
    parts.append(f'  <circle cx="300" cy="176" r="4.5" fill="{RED}"/>')
    parts.append(text(214, 137, "Fundamental", size=9.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(300, 166, "Spur / Harm.", size=9.5, weight="700", fill=RED, anchor="middle"))
    parts.append(text(56, 142, "dBm", size=9.5, fill=MUTED))
    parts.append(text(420, 213, "MHz", size=9.5, fill=MUTED, anchor="end"))
    parts.append(text(238, 240, "Displays spurious signals & harmonics across frequency", size=11, fill=MUTED, anchor="middle"))

    # Top-Right: TDR (3-77L1)
    parts.append(panel(468, 72, 428, 184, "2. Time Domain Reflectometer — TDR (3-77L1)", "Oscilloscope + pulse generator finds cable faults"))
    parts.append(f'  <rect x="492" y="132" width="118" height="46" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(551, 152, "Pulse Gen", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(551, 168, "(Fast step)", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <rect x="492" y="188" width="118" height="46" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(551, 208, "Oscilloscope", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(551, 224, "(Reads echo)", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <path d="M 610 155 L 650 155 L 650 211 L 610 211" fill="none" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'  <line x1="650" y1="183" x2="824" y2="183" stroke="{AMBER}" stroke-width="3"/>')
    parts.append(f'  <circle cx="824" cy="183" r="6" fill="{RED}"/>')
    parts.append(text(738, 172, "Coax Feedline", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(824, 164, "Fault", size=10, weight="700", fill=RED, anchor="middle"))
    parts.append(text(738, 204, "← Reflection (d = v·t/2)", size=10, fill=RED, anchor="middle"))

    # Bottom-Left: FDR (3-77L4)
    parts.append(panel(24, 272, 428, 184, "3. Frequency Domain Reflectometer — FDR (3-77L4)", "Most accurate at the antenna's operating frequency"))
    parts.append(f'  <rect x="52" y="346" width="142" height="62" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(123, 372, "FDR Site Analyzer", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(123, 389, "Sweeps f_operating", size=10, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="194" y1="377" x2="274" y2="377" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#e3k77-arr-teal)"/>')
    parts.append(f'  <rect x="280" y="346" width="144" height="62" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(352, 372, "Coax + Antenna", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(352, 389, "VSWR / Return Loss", size=10, fill=MUTED, anchor="middle"))
    parts.append(text(238, 434, "Tests feedline & antenna across exact operating band", size=11, fill=MUTED, anchor="middle"))

    # Bottom-Right: Service Monitor (3-77L6)
    parts.append(panel(468, 272, 428, 184, "4. Communications Service Monitor (3-77L6)", "All-in-one multifunction bench instrument"))
    items = [
        (492, 336, "✓ Frequency monitor & counter"),
        (492, 360, "✓ Modulation & FM deviation"),
        (492, 384, "✓ Receiver sensitivity / SINAD"),
        (696, 336, "✓ Audio distortion meter"),
        (696, 360, "✓ Audio tone generator"),
        (696, 384, "✓ RF signal generator"),
    ]
    for ix, iy, lbl in items:
        parts.append(text(ix, iy, lbl, size=10.5, weight="700", fill=ACCENT))
    parts.append(f'  <rect x="492" y="400" width="380" height="36" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>')
    parts.append(text(682, 423, "Replaces a rack of standalone test boxes in the field", size=11, weight="700", fill=TEAL, anchor="middle"))

    return svg_doc(
        w, h,
        "Specialized RF Bench Suite: Spectrum Analyzer, TDR, FDR and Service Monitor",
        "2x2 diagram showing spectrum analyzer axes and spurs, TDR pulse generator plus oscilloscope, FDR operating-frequency sweep, and communications service monitor functions.",
        "\n".join(parts),
        marker_prefix="e3k77",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
