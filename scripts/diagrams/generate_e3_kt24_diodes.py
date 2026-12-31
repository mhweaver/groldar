#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 24 (Diodes)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt24"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def specialty_rf_diodes() -> str:
    body = []
    body.append(s.text(440, 32, "Specialty RF Diodes: PIN, Hot-Carrier (Schottky), Varactor & Tunnel", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Two structural categories: Junction & Point Contact (3-24C3)  •  Four key RF device families", size=12, fill=s.MUTED, anchor="middle"))

    # Top-Left: PIN Diode
    body.append(s.panel(24, 72, 404, 178, "1. PIN Diode — RF Switch (3-24C1)", "Wide undoped Intrinsic (I) layer between P and N"))
    # P-I-N block
    body.append(f'  <rect x="52" y="138" width="54" height="46" rx="4" fill="{s.ACCENT}" opacity="0.2" stroke="{s.ACCENT}" stroke-width="1.6"/>')
    body.append(f'  <rect x="106" y="138" width="96" height="46" rx="0" fill="{s.BG}" stroke="{s.CORE_STROKE}" stroke-width="1.6" stroke-dasharray="4,3"/>')
    body.append(f'  <rect x="202" y="138" width="54" height="46" rx="4" fill="{s.TEAL}" opacity="0.2" stroke="{s.TEAL}" stroke-width="1.6"/>')
    body.append(s.text(79, 166, "P", size=15, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(154, 166, "Intrinsic (I)", size=11.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(229, 166, "N", size=15, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(f'  <line x1="36" y1="161" x2="52" y2="161" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="256" y1="161" x2="272" y2="161" stroke="{s.INK}" stroke-width="2"/>')
    # Notes right
    body.append(s.text(288, 146, "DC Forward Bias:", size=10.5, weight="700", fill=s.TEAL))
    body.append(s.text(288, 161, "Low-R RF Switch", size=10.5, fill=s.INK))
    body.append(s.text(288, 181, "Reverse Bias:", size=10.5, weight="700", fill=s.RED))
    body.append(s.text(288, 196, "Open (Low C)", size=10.5, fill=s.INK))
    body.append(s.text(226, 232, "Does NOT rectify RF — acts as silent T/R switch or attenuator", size=10.5, fill=s.MUTED, anchor="middle"))

    # Top-Right: Hot-Carrier (Schottky)
    body.append(s.panel(452, 72, 404, 178, "2. Hot-Carrier / Schottky (3-24C2)", "VHF & UHF mixers and detectors"))
    # Schottky symbol
    body.append(f'  <line x1="478" y1="161" x2="516" y2="161" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <polygon points="516,141 516,181 552,161" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(f'  <polyline points="544,136 544,142 552,142 552,180 560,180 560,186" fill="none" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    body.append(f'  <line x1="552" y1="161" x2="590" y2="161" stroke="{s.INK}" stroke-width="2"/>')
    # Metal | N-Si block
    body.append(f'  <rect x="614" y="138" width="90" height="46" rx="4" fill="{s.CORE}" opacity="0.55" stroke="{s.CORE_STROKE}" stroke-width="1.5"/>')
    body.append(f'  <rect x="704" y="138" width="118" height="46" rx="4" fill="{s.TEAL}" opacity="0.18" stroke="{s.TEAL}" stroke-width="1.5"/>')
    body.append(s.text(659, 165, "Metal", size=12.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(763, 165, "N-Silicon", size=12.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(654, 212, "No minority-carrier storage → ultra-fast switching", size=10.5, weight="600", fill=s.TEAL, anchor="middle"))
    body.append(s.text(654, 232, "Low forward drop (~0.2–0.3 V), low noise RF mixing", size=10.5, fill=s.MUTED, anchor="middle"))

    # Bottom-Left: Varactor Diode
    body.append(s.panel(24, 266, 404, 178, "3. Varactor / Varicap Diode (3-24C5)", "Voltage-controlled capacitance (VCOs, PLLs, AFC)"))
    # Varactor symbol
    body.append(f'  <line x1="46" y1="366" x2="78" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <polygon points="78,348 78,384 110,366" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="2.2"/>')
    body.append(f'  <line x1="110" y1="348" x2="110" y2="384" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="119" y1="348" x2="119" y2="384" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="119" y1="366" x2="152" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(99, 408, "Varactor Symbol", size=10, fill=s.MUTED, anchor="middle"))

    # C vs V_R curve
    body.append(f'  <line x1="186" y1="406" x2="394" y2="406" stroke="{s.INK}" stroke-width="1.6"/>')
    body.append(f'  <line x1="186" y1="322" x2="186" y2="406" stroke="{s.INK}" stroke-width="1.6"/>')
    body.append(f'  <path d="M 196 330 Q 230 378 386 398" fill="none" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(s.text(178, 330, "C", size=11, weight="700", fill=s.TEAL, anchor="end", mono=True))
    body.append(s.text(394, 422, "Reverse Voltage V_R →", size=10, fill=s.INK, anchor="end"))
    body.append(s.text(294, 344, "Higher V_R → Wider Gap", size=10.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(294, 360, "→ Lower Capacitance (C)", size=10.5, fill=s.MUTED, anchor="middle"))

    # Bottom-Right: Tunnel Diode
    body.append(s.panel(452, 266, 404, 178, "4. Tunnel (Esaki) Diode (3-24C4, C6)", "Negative resistance → Amplification & Oscillation"))
    # Tunnel diode symbol
    body.append(f'  <line x1="474" y1="366" x2="504" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <polygon points="504,348 504,384 536,366" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="2.2"/>')
    body.append(f'  <polyline points="528,346 536,346 536,386 528,386" fill="none" stroke="{s.AMBER}" stroke-width="2.4"/>')
    body.append(f'  <line x1="536" y1="366" x2="566" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(520, 408, "Tunnel Symbol", size=10, fill=s.MUTED, anchor="middle"))

    # N-shaped I-V curve
    body.append(f'  <line x1="598" y1="406" x2="824" y2="406" stroke="{s.INK}" stroke-width="1.6"/>')
    body.append(f'  <line x1="598" y1="318" x2="598" y2="406" stroke="{s.INK}" stroke-width="1.6"/>')
    # Highlighted negative resistance region
    body.append(f'  <rect x="646" y="324" width="76" height="82" fill="{s.AMBER}" opacity="0.14"/>')
    body.append(f'  <path d="M 598 406 C 618 320, 636 320, 646 332" fill="none" stroke="{s.ACCENT}" stroke-width="2.5"/>')
    body.append(f'  <path d="M 646 332 C 674 360, 696 382, 722 386" fill="none" stroke="{s.RED}" stroke-width="3.2"/>')
    body.append(f'  <path d="M 722 386 C 752 388, 782 356, 808 322" fill="none" stroke="{s.ACCENT}" stroke-width="2.5"/>')
    body.append(s.text(684, 336, "Neg. R", size=10.5, weight="700", fill=s.RED, anchor="middle"))
    body.append(s.text(684, 350, "V↑ → I↓", size=9.5, weight="700", fill=s.RED, anchor="middle", mono=True))
    body.append(s.text(590, 326, "I", size=11, weight="700", fill=s.INK, anchor="end", mono=True))
    body.append(s.text(824, 422, "Forward Voltage V →", size=10, fill=s.INK, anchor="end"))
    body.append(s.text(744, 436, "Amp & Oscillator (UHF/μW)", size=9.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Specialty RF Diodes: PIN, Hot-Carrier (Schottky), Varactor, and Tunnel",
        "Four-quadrant datasheet diagram covering PIN RF switch, hot-carrier/Schottky mixer/detector, varactor voltage-variable capacitor, and tunnel diode negative resistance curve.",
        "\n".join(body),
        marker_prefix="e3kt24",
    )


if __name__ == "__main__":
    out = OUT_DIR / "specialty-rf-diodes.svg"
    out.write_text(specialty_rf_diodes(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
