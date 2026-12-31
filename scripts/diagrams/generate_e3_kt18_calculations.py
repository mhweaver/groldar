#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 18 (Calculations)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt18"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def zener_transformer_regulation() -> str:
    body = []
    body.append(s.text(440, 32, "Bench Calculation Toolkit: Zener, Transformer, & Regulation", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Key Element 3 design formulas for biasing, impedance matching, voltage regulation, and conductance", size=12, fill=s.MUTED, anchor="middle"))

    # Panel 1: Zener Midpoint Biasing (3-18B2)
    body.append(s.panel(24, 72, 266, 370, "Zener Biasing (3-18B2)", "I_mid = (5 + 95) / 2 = 50 mA"))
    # Supply to R_S to Zener to GND
    body.append(s.text(42, 164, "20 V", size=12, weight="700", fill=s.INK, mono=True))
    body.append(f'  <line x1="80" y1="160" x2="104" y2="160" stroke="{s.INK}" stroke-width="2"/>')
    # Resistor R_S
    body.append(f'  <polyline points="104,160 112,150 122,170 132,150 142,170 152,150 160,160" fill="none" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    body.append(s.text(132, 141, "R_S = 200 Ω", size=11, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(132, 184, "Drops 10 V", size=10, fill=s.TEAL, anchor="middle"))
    # Wire to Zener
    body.append(f'  <line x1="160" y1="160" x2="216" y2="160" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="216" y1="160" x2="216" y2="254" stroke="{s.INK}" stroke-width="2"/>')
    # Zener diode symbol (cathode UP)
    body.append(f'  <polygon points="204,222 228,222 216,200" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="2.3"/>')
    body.append(f'  <polyline points="200,196 205,200 227,200 232,204" fill="none" stroke="{s.AMBER}" stroke-width="2.3"/>')
    body.append(s.text(236, 214, "10 V", size=11, weight="700", fill=s.AMBER, mono=True))
    body.append(s.text(236, 228, "Zener", size=10, fill=s.MUTED))
    # Ground
    body.append(f'  <line x1="202" y1="254" x2="230" y2="254" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="208" y1="260" x2="224" y2="260" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="213" y1="266" x2="219" y2="266" stroke="{s.INK}" stroke-width="2"/>')
    # Formula card
    body.append(f'  <rect x="42" y="294" width="230" height="126" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(157, 318, "R_S = (V_in − V_Z) / I_mid", size=11.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(157, 344, "= (20 V − 10 V) / 0.050 A", size=11, fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(157, 370, "= 200 Ω", size=14, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(157, 398, "Centers Zener current at 50 mA", size=10.5, fill=s.MUTED, anchor="middle"))

    # Panel 2: Impedance-Matching Transformer (3-18B4)
    body.append(s.panel(307, 72, 266, 370, "Matching Transformer (3-18B4)", "Turns ratio = √(Z_p / Z_s)"))
    # Primary coil
    body.append(f'  <path d="M 380 166 C 398 166 398 186 380 186 C 398 186 398 206 380 206 C 398 206 398 226 380 226 C 398 226 398 246 380 246" fill="none" stroke="{s.ACCENT}" stroke-width="2.6"/>')
    body.append(f'  <line x1="350" y1="166" x2="380" y2="166" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="350" y1="246" x2="380" y2="246" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(350, 202, "Z_p", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(350, 218, "500 Ω", size=11.5, weight="700", fill=s.INK, anchor="middle", mono=True))
    # Iron core lines
    body.append(f'  <line x1="406" y1="164" x2="406" y2="248" stroke="{s.CORE_STROKE}" stroke-width="2.5"/>')
    body.append(f'  <line x1="414" y1="164" x2="414" y2="248" stroke="{s.CORE_STROKE}" stroke-width="2.5"/>')
    # Secondary coil
    body.append(f'  <path d="M 440 176 C 422 176 422 196 440 196 C 422 196 422 216 440 216 C 422 216 422 236 440 236" fill="none" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="440" y1="176" x2="474" y2="176" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="440" y1="236" x2="474" y2="236" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(476, 202, "Z_s", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(476, 218, "10 Ω", size=11.5, weight="700", fill=s.INK, anchor="middle", mono=True))
    # Badge above core
    body.append(f'  <rect x="366" y="132" width="148" height="24" rx="12" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.3"/>')
    body.append(s.text(440, 148, "N_p : N_s = 7.1 : 1", size=11, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    # Formula card
    body.append(f'  <rect x="325" y="294" width="230" height="126" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(440, 318, "N_p / N_s = √(Z_p / Z_s)", size=11.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(440, 344, "= √(500 Ω / 10 Ω) = √50", size=11, fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(440, 370, "≈ 7.07 : 1  (7.1 : 1)", size=13, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(440, 398, "Impedance scales with turns²", size=10.5, fill=s.MUTED, anchor="middle"))

    # Panel 3: Voltage Regulation & Conductance (3-18B3, B5, B6)
    body.append(s.panel(590, 72, 266, 370, "Regulation & Conductance", "Always divide by Full-Load V_FL!"))
    # Open / Closed switch boxes
    body.append(f'  <rect x="610" y="138" width="106" height="58" rx="6" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.4"/>')
    body.append(s.text(663, 159, "No Load", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(663, 180, "V_NL = 12 V", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))

    body.append(f'  <rect x="732" y="138" width="106" height="58" rx="6" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.4"/>')
    body.append(s.text(785, 159, "Full Load", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(785, 180, "V_FL = 10 V", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))

    # Formula card
    body.append(f'  <rect x="608" y="216" width="230" height="122" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(723, 240, "%Reg = (V_NL − V_FL) / V_FL", size=11.2, weight="700", fill=s.AMBER, anchor="middle", mono=True))
    body.append(s.text(723, 264, "= (12 − 10) / 10 × 100%", size=11, fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(723, 290, "= 20%", size=15, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(723, 316, "Trap: dividing by 12 V gives 16.7%", size=10.2, fill=s.RED, anchor="middle"))

    # Conductance pill
    body.append(f'  <rect x="608" y="358" width="230" height="62" rx="7" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="1.5"/>')
    body.append(s.text(723, 382, "Conductance  G = 1 / R = I / E", size=11.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(723, 404, "Unit: Siemens (S)  •  formerly mho", size=10.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Bench Calculation Toolkit: Zener, Transformer, and Voltage Regulation",
        "Three-panel toolkit covering Zener midpoint biasing (200 ohms), impedance-matching transformer turns ratio (7.1:1), voltage regulation (20%), and conductance G = I/E.",
        "\n".join(body),
        marker_prefix="e3kt18",
    )


if __name__ == "__main__":
    out = OUT_DIR / "zener-transformer-regulation.svg"
    out.write_text(zener_transformer_regulation(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
