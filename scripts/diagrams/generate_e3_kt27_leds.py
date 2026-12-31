#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 27 (Light Emitting Diodes)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt27"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def led_circuit_and_color_bandgap() -> str:
    body = []
    body.append(s.text(440, 32, "Forward-Biased LED Circuit & Semiconductor Bandgap Color Scale", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Forward bias + series resistor keeps standard LED current at ~20 mA; material sets emitted color", size=12, fill=s.MUTED, anchor="middle"))

    # Left Panel: Protected LED Circuit
    body.append(s.panel(24, 72, 404, 370, "Protected LED Circuit (3-27C1, C3, C4, C6)", "Series current-limiting resistor prevents thermal destruction"))

    # Battery / DC source
    body.append(f'  <line x1="88" y1="168" x2="88" y2="210" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="72" y1="210" x2="104" y2="210" stroke="{s.INK}" stroke-width="2.8"/>')
    body.append(f'  <line x1="79" y1="220" x2="97" y2="220" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="88" y1="220" x2="88" y2="296" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(56, 218, "12 V", size=11.5, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(56, 232, "DC", size=10, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(106, 204, "+", size=12, weight="700", fill=s.RED))
    body.append(s.text(106, 234, "−", size=12, weight="700", fill=s.MUTED))

    # Top rail + Series Resistor
    body.append(f'  <line x1="88" y1="168" x2="156" y2="168" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <polyline points="156,168 164,156 176,180 188,156 200,180 212,156 220,168" fill="none" stroke="{s.ACCENT}" stroke-width="2.6"/>')
    body.append(s.text(188, 145, "Series Resistor", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(188, 198, "R = 500 Ω (≥ 510 Ω)", size=10, weight="600", fill=s.INK, anchor="middle", mono=True))
    body.append(f'  <line x1="220" y1="168" x2="318" y2="168" stroke="{s.INK}" stroke-width="2.2"/>')

    # Forward-biased LED (anode top, cathode bottom)
    body.append(f'  <line x1="318" y1="168" x2="318" y2="212" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <polygon points="296,212 340,212 318,244" fill="{s.SURFACE}" stroke="{s.RED}" stroke-width="2.4"/>')
    body.append(f'  <line x1="296" y1="244" x2="340" y2="244" stroke="{s.RED}" stroke-width="2.8"/>')
    body.append(f'  <line x1="318" y1="244" x2="318" y2="296" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(302, 204, "A (+)", size=10, weight="700", fill=s.RED, anchor="end"))
    body.append(s.text(302, 260, "K (−)", size=10, weight="700", fill=s.MUTED, anchor="end"))

    # Light photon arrows leaving LED
    body.append(f'  <line x1="346" y1="216" x2="376" y2="196" stroke="{s.AMBER}" stroke-width="2.2" marker-end="url(#e3kt27-arr-amber)"/>')
    body.append(f'  <line x1="350" y1="232" x2="380" y2="212" stroke="{s.AMBER}" stroke-width="2.2" marker-end="url(#e3kt27-arr-amber)"/>')
    body.append(s.text(378, 240, "Light", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))

    # Bottom return line
    body.append(f'  <line x1="88" y1="296" x2="318" y2="296" stroke="{s.INK}" stroke-width="2.2"/>')

    # Formula & current card
    body.append(f'  <rect x="44" y="318" width="364" height="106" rx="7" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.3"/>')
    body.append(s.text(226, 344, "R_series = (V_supply − V_F) / I_F", size=12, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(226, 368, "= (12 V − 2.0 V) / 0.020 A = 500 Ω", size=11, fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(226, 394, "Operating & Safe Max Current = 20 mA", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(226, 412, "Requires Forward Bias for luminescence (3-27C1)", size=10, fill=s.MUTED, anchor="middle"))

    # Right Panel: Bandgap Color Scale & Optoisolator
    body.append(s.panel(452, 72, 404, 370, "Semiconductor Material Sets Color (3-27C2)", "Bandgap energy determines emitted photon wavelength"))

    bands = [
        (148, "GaAs", "Infrared (850–940 nm)", "Invisible • Optoisolators", s.CORE_STROKE),
        (206, "GaAsP / AlGaAs", "Red / Orange / Yellow", "V_F ≈ 1.8 – 2.1 V", s.RED),
        (264, "GaP / InGaN", "Green / Blue / UV", "V_F ≈ 2.2 – 3.5 V", s.TEAL),
    ]
    for by, mat, color_label, note, col in bands:
        body.append(f'  <rect x="476" y="{by}" width="356" height="46" rx="6" fill="{s.BG}" stroke="{col}" stroke-width="1.5"/>')
        body.append(f'  <rect x="476" y="{by}" width="12" height="46" rx="3" fill="{col}"/>')
        body.append(s.text(500, by + 20, mat, size=12, weight="700", fill=col, mono=True))
        body.append(s.text(500, by + 37, note, size=10, fill=s.MUTED))
        body.append(s.text(816, by + 27, color_label, size=11.5, weight="700", fill=s.INK, anchor="end"))

    body.append(s.text(654, 336, "Color is NOT set by lens tint, voltage, or current!", size=11, weight="700", fill=s.ACCENT, anchor="middle"))

    # Optoisolator badge
    body.append(f'  <rect x="476" y="356" width="356" height="68" rx="7" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="1.6"/>')
    body.append(s.text(654, 381, "LED + Photodiode in Light-Tight Enclosure", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(654, 404, "= Optoisolator (3-27C5)", size=13, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(654, 418, "(Not optointerrupter — which has an open slot)", size=9.8, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Forward-Biased LED Circuit and Semiconductor Bandgap Color Scale",
        "Schematic of a 12 V DC LED circuit with 500-ohm series current-limiting resistor for 20 mA, paired with semiconductor bandgap color table and optoisolator summary.",
        "\n".join(body),
        marker_prefix="e3kt27",
    )


if __name__ == "__main__":
    out = OUT_DIR / "led-circuit-and-color-bandgap.svg"
    out.write_text(led_circuit_and_color_bandgap(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
