#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 26 (Transistors-2)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt26"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def bjt_bias_regions_and_configs() -> str:
    body = []
    body.append(s.text(440, 32, "NPN Junction Biasing Regions & Amplifier Configuration Crown Badges", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Silicon NPN turn-on: V_BE ≥ +0.7 V (3-26C5)  •  Comparing CB, CE, and CC (Emitter-Follower) strengths", size=12, fill=s.MUTED, anchor="middle"))

    # Top Row: 3 NPN Biasing States
    states = [
        (24, "1. Cutoff (3-26C2)", s.RED, "Open Switch (OFF)", "V_B = 0 V", "V_E = 0 V", "V_C = 12 V", "B–E: Off/Rev (< 0.7 V)", "C–B: Reverse", "I_CE = 0 (no E-C current)"),
        (307, "2. Class A Active (3-26C6)", s.TEAL, "Linear Amplifier", "V_B = 1.7 V", "V_E = 1.0 V", "V_C = 6.5 V", "B–E: Forward (+0.7 V)", "C–B: Reverse", "I_C = β · I_B (proportional)"),
        (590, "3. Saturation (3-26C4)", s.AMBER, "Closed Switch (ON)", "V_B = 0.8 V", "V_E = 0 V", "V_C = 0.2 V", "B–E: Forward", "C–B: Forward", "I_C = Maximum"),
    ]
    for sx, title, col, role, vb, ve, vc, be, cb, ic in states:
        body.append(s.panel(sx, 72, 266, 224, title, role))
        cx, cy = sx + 106, 178
        # Mini NPN symbol
        body.append(f'  <line x1="{cx - 40}" y1="{cy}" x2="{cx - 10}" y2="{cy}" stroke="{s.INK}" stroke-width="2"/>')
        body.append(f'  <line x1="{cx - 10}" y1="{cy - 22}" x2="{cx - 10}" y2="{cy + 22}" stroke="{col}" stroke-width="3.2"/>')
        body.append(f'  <line x1="{cx - 10}" y1="{cy - 10}" x2="{cx + 22}" y2="{cy - 30}" stroke="{s.INK}" stroke-width="2"/>')
        body.append(f'  <line x1="{cx - 10}" y1="{cy + 10}" x2="{cx + 22}" y2="{cy + 30}" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt26-arr-accent)"/>')
        body.append(s.text(cx - 56, cy + 4, vb, size=10.5, weight="700", fill=col, anchor="middle", mono=True))
        body.append(s.text(cx + 30, cy - 26, vc, size=10.5, weight="700", fill=s.INK, mono=True))
        body.append(s.text(cx + 30, cy + 34, ve, size=10.5, weight="700", fill=s.INK, mono=True))

        # Status pills
        body.append(f'  <rect x="{sx + 16}" y="220" width="234" height="62" rx="6" fill="{s.BG}" stroke="{col}" stroke-width="1.3"/>')
        body.append(s.text(sx + 133, 239, f"{be}   |   {cb}", size=9.8, weight="700", fill=col, anchor="middle"))
        body.append(s.text(sx + 133, 260, ic, size=11, weight="700", fill=s.INK, anchor="middle"))

    # Bottom Row: 3 Amplifier Configuration Cards
    body.append(s.panel(24, 312, 832, 132, "BJT Amplifier Configuration Crown Badges", "Quick comparison across the three standard amplifier topologies"))

    cards = [
        (44, "Common Base (CB)", s.ACCENT, "HIGHEST VOLTAGE GAIN (3-26C1)", "Low input Z • Current gain < 1", "No Miller C (great at VHF/UHF)"),
        (312, "Common Emitter (CE)", s.TEAL, "HIGHEST POWER GAIN", "More V-gain than CC (3-5A5)", "180° phase inversion • Workhorse"),
        (580, "Emitter Follower (CC)", s.AMBER, "HIGHEST CURRENT GAIN (3-26C3)", "High input Z → Low output Z", "Voltage gain < 1 (buffer stage)"),
    ]
    for cx, title, col, badge, line1, line2 in cards:
        body.append(f'  <rect x="{cx}" y="356" width="256" height="74" rx="7" fill="{s.BG}" stroke="{col}" stroke-width="1.5"/>')
        body.append(s.text(cx + 128, 376, title, size=12, weight="700", fill=s.INK, anchor="middle"))
        body.append(s.text(cx + 128, 394, badge, size=10.2, weight="700", fill=col, anchor="middle"))
        body.append(s.text(cx + 128, 410, line1, size=10, fill=s.MUTED, anchor="middle"))
        body.append(s.text(cx + 128, 423, line2, size=9.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "NPN Junction Biasing Regions and BJT Amplifier Configuration Comparison",
        "Three-panel diagram showing cutoff, Class A active, and saturation junction bias states with bench voltages, plus summary cards comparing CB, CE, and CC amplifiers.",
        "\n".join(body),
        marker_prefix="e3kt26",
    )


if __name__ == "__main__":
    out = OUT_DIR / "bjt-bias-regions-and-configs.svg"
    out.write_text(bjt_bias_regions_and_configs(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
