#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 19 (Photoconductive Devices)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt19"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def photoconductive_optoisolator() -> str:
    body = []
    body.append(s.text(440, 32, "Photoconductive Effect & Optoisolator / Optocoupler Architecture", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Photons boost conductivity (lowering resistance) and carry signals across complete galvanic isolation", size=12, fill=s.MUTED, anchor="middle"))

    # Left Panel: Photoconductive Effect
    body.append(s.panel(24, 72, 404, 370, "Photoconductive Effect (3-19C1, C2, C3, C5)", "Illumination creates free electron-hole pairs"))

    # Darkness box
    body.append(f'  <rect x="44" y="132" width="170" height="218" rx="8" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.3"/>')
    body.append(s.text(129, 156, "DARKNESS", size=12.5, weight="700", fill=s.MUTED, anchor="middle"))
    # Semiconductor block (dark)
    body.append(f'  <rect x="74" y="182" width="110" height="84" rx="5" fill="{s.SURFACE}" stroke="{s.CORE_STROKE}" stroke-width="1.6"/>')
    body.append(f'  <line x1="54" y1="224" x2="74" y2="224" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="184" y1="224" x2="204" y2="224" stroke="{s.INK}" stroke-width="2"/>')
    # Very few carriers
    body.append(f'  <circle cx="104" cy="212" r="4" fill="{s.MUTED}"/>')
    body.append(f'  <circle cx="152" cy="238" r="4" fill="{s.MUTED}"/>')
    body.append(s.text(129, 256, "Few free carriers", size=9.5, fill=s.MUTED, anchor="middle"))
    body.append(s.text(129, 294, "Low Conductivity", size=11.5, weight="700", fill=s.RED, anchor="middle"))
    body.append(s.text(129, 314, "High Resistance", size=11.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(129, 334, "(e.g. ~1 MΩ CdS)", size=10, fill=s.MUTED, anchor="middle", mono=True))

    # Illuminated box
    body.append(f'  <rect x="236" y="132" width="170" height="218" rx="8" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.5"/>')
    body.append(s.text(321, 156, "ILLUMINATED", size=12.5, weight="700", fill=s.TEAL, anchor="middle"))
    # Photon wavy arrows
    for px in (286, 312, 338):
        body.append(
            f'  <path d="M {px - 10} 162 q 5 4 0 8 t 0 8 l 6 5" fill="none" stroke="{s.AMBER}" stroke-width="1.8" marker-end="url(#e3kt19-arr-amber)"/>'
        )
    # Semiconductor block (lit)
    body.append(f'  <rect x="266" y="186" width="110" height="80" rx="5" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="1.8"/>')
    body.append(f'  <line x1="246" y1="226" x2="266" y2="226" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="376" y1="226" x2="396" y2="226" stroke="{s.INK}" stroke-width="2"/>')
    # Many electron-hole pairs
    for cx, cy, col in [
        (284, 206, s.ACCENT), (304, 218, s.TEAL), (324, 204, s.ACCENT), (344, 216, s.TEAL), (360, 208, s.ACCENT),
        (292, 236, s.TEAL), (316, 240, s.ACCENT), (336, 234, s.TEAL), (356, 242, s.ACCENT),
    ]:
        body.append(f'  <circle cx="{cx}" cy="{cy}" r="3.8" fill="{col}"/>')
    body.append(s.text(321, 258, "Many free e⁻/h⁺ pairs", size=9.5, fill=s.TEAL, anchor="middle"))
    body.append(s.text(321, 294, "Conductivity ↑", size=12, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(321, 314, "Resistance ↓", size=12, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(321, 334, "(e.g. ~few hundred Ω)", size=10, fill=s.MUTED, anchor="middle", mono=True))

    # Bottom takeaway note
    body.append(f'  <rect x="44" y="366" width="362" height="56" rx="6" fill="{s.SURFACE}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(225, 390, "Photoconductive ≠ Photovoltaic (Solar Cell)", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(225, 409, "Changes resistance / conductivity under light; needs external bias", size=10.5, fill=s.MUTED, anchor="middle"))

    # Right Panel: Optoisolator / Optocoupler IC
    body.append(s.panel(452, 72, 404, 370, "Optoisolator = Optocoupler (3-19C4, C6)", "LED + photosensitive device in light-tight package"))

    # Opaque package dashed boundary
    body.append(f'  <rect x="518" y="138" width="272" height="196" rx="10" fill="{s.BG}" stroke="{s.CORE_STROKE}" stroke-width="2" stroke-dasharray="6,4"/>')
    body.append(s.text(654, 158, "Light-Tight Package (2.5–5 kV Isolation)", size=11, weight="700", fill=s.INK, anchor="middle"))

    # Optical insulating barrier
    body.append(f'  <rect x="646" y="172" width="16" height="148" fill="{s.GRID}" stroke="{s.CORE_STROKE}" stroke-width="1" stroke-dasharray="3,2"/>')
    body.append(s.text(654, 349, "No copper wire crosses barrier", size=10.5, weight="600", fill=s.RED, anchor="middle"))

    # Input Pins & LED (Left)
    body.append(f'  <line x1="474" y1="196" x2="564" y2="196" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="564" y1="196" x2="564" y2="288" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="474" y1="288" x2="564" y2="288" stroke="{s.INK}" stroke-width="2"/>')
    # LED symbol (pointing down)
    body.append(f'  <polygon points="548,226 580,226 564,254" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(f'  <line x1="548" y1="254" x2="580" y2="254" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(s.text(496, 189, "Pin 1 (+)", size=10, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(496, 304, "Pin 2 (GND A)", size=10, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(564, 314, "LED Emitter", size=11, weight="700", fill=s.ACCENT, anchor="middle"))

    # Optical photon arrows across barrier
    for py in (228, 244):
        body.append(
            f'  <path d="M 588 {py} q 6 -5 12 0 t 12 0 t 12 0 l 66 0" fill="none" stroke="{s.AMBER}" stroke-width="2" marker-end="url(#e3kt19-arr-amber)"/>'
        )
    body.append(s.text(654, 212, "IR Light", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))

    # Output Pins & Phototransistor (Right)
    body.append(f'  <line x1="726" y1="214" x2="726" y2="270" stroke="{s.TEAL}" stroke-width="3"/>')
    # Collector
    body.append(f'  <line x1="726" y1="228" x2="764" y2="196" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="764" y1="196" x2="832" y2="196" stroke="{s.INK}" stroke-width="2"/>')
    # Emitter with arrow
    body.append(f'  <line x1="726" y1="256" x2="764" y2="288" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt19-arr-teal)"/>')
    body.append(f'  <line x1="764" y1="288" x2="832" y2="288" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(806, 189, "Pin 4 (C)", size=10, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(806, 304, "Pin 3 (GND B)", size=10, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(738, 314, "Photosensitive", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(738, 326, "Device", size=10, fill=s.TEAL, anchor="middle"))

    # Bottom takeaway note
    body.append(f'  <rect x="472" y="366" width="364" height="56" rx="6" fill="{s.SURFACE}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(654, 390, "NMEA 0183 Ports  •  SMPS Feedback  •  PTT Interfaces", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(654, 409, "Breaks ground loops & blocks surges between separate power rails", size=10.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Photoconductive Effect and Optoisolator / Optocoupler Architecture",
        "Comparison of a semiconductor crystal in darkness vs. illumination showing conductivity rise and resistance drop, alongside a light-tight optoisolator/optocoupler IC containing an LED and photosensitive device.",
        "\n".join(body),
        marker_prefix="e3kt19",
    )


if __name__ == "__main__":
    out = OUT_DIR / "photoconductive-optoisolator.svg"
    out.write_text(photoconductive_optoisolator(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
