#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 28 (Devices)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt28"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def piezo_relay_pierce() -> str:
    body = []
    body.append(s.text(440, 32, "Essential Devices: Diode Impedance, CMOS ESD, Relay, Piezo & Pierce", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Forward-biased diode, CMOS acronym/ESD care, electromechanical relay, quartz crystal & Pierce oscillator", size=12, fill=s.MUTED, anchor="middle"))

    # Top-Left: Forward-Biased Diode & CMOS ESD
    body.append(s.panel(24, 72, 404, 178, "1. Diode Impedance & CMOS (3-28C1–C3)", "Forward-biased = Low Z  •  Protect FET/CMOS from ESD"))
    # Forward-biased diode
    body.append(f'  <line x1="48" y1="158" x2="82" y2="158" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <polygon points="82,140 82,176 116,158" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="2.4"/>')
    body.append(f'  <line x1="116" y1="140" x2="116" y2="176" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="116" y1="158" x2="152" y2="158" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(64, 146, "+", size=12, weight="700", fill=s.RED, anchor="middle"))
    body.append(s.text(138, 146, "−", size=12, weight="700", fill=s.MUTED, anchor="middle"))
    body.append(s.text(100, 198, "Low Impedance", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(100, 213, "(Conducts Readily)", size=9.8, fill=s.MUTED, anchor="middle"))

    # CMOS ESD warning box
    body.append(f'  <rect x="174" y="128" width="234" height="102" rx="7" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="1.5"/>')
    body.append(s.text(291, 150, "CMOS", size=14, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(291, 168, "Complementary Metal-Oxide", size=10.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(291, 182, "Semiconductor (3-28C3)", size=10.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(291, 204, "⚠ Susceptible to static charges", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(291, 219, "Use ESD wrist strap & mat (3-28C2)", size=9.8, fill=s.MUTED, anchor="middle"))

    # Top-Right: Electrical Relay
    body.append(s.panel(452, 72, 404, 178, "2. Electrical Relay (3-28C5)", "Remotely controlled switching device"))
    # Control coil
    body.append(f'  <line x1="496" y1="142" x2="532" y2="142" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="496" y1="202" x2="532" y2="202" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <path d="M 532 142 C 550 142 550 157 532 157 C 550 157 550 172 532 172 C 550 172 550 187 532 187 C 550 187 550 202 532 202" fill="none" stroke="{s.ACCENT}" stroke-width="2.5"/>')
    body.append(s.text(508, 176, "Coil", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    # Dashed mechanical linkage
    body.append(f'  <line x1="556" y1="172" x2="660" y2="172" stroke="{s.AMBER}" stroke-width="2" stroke-dasharray="5,4"/>')
    body.append(s.text(608, 162, "Magnetic pull", size=9.8, fill=s.AMBER, anchor="middle"))
    # Switch contacts
    body.append(f'  <circle cx="670" cy="196" r="4" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <circle cx="744" cy="148" r="4" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(f'  <circle cx="744" cy="196" r="4" fill="{s.SURFACE}" stroke="{s.MUTED}" stroke-width="2"/>')
    body.append(f'  <line x1="673" y1="194" x2="732" y2="156" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(s.text(670, 214, "COM", size=9.8, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(776, 152, "NO", size=10, weight="700", fill=s.TEAL, mono=True))
    body.append(s.text(776, 200, "NC", size=10, weight="700", fill=s.MUTED, mono=True))
    body.append(s.text(654, 232, "Small control current commands isolated high-current / RF contacts", size=10.2, fill=s.MUTED, anchor="middle"))

    # Bottom-Left: Piezoelectric Effect
    body.append(s.panel(24, 266, 404, 178, "3. Piezoelectric Effect (3-28C4)", "Mechanical vibration of a crystal by applied voltage"))
    # Metal electrodes + quartz crystal
    body.append(f'  <line x1="112" y1="362" x2="154" y2="362" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="154" y1="334" x2="154" y2="390" stroke="{s.ACCENT}" stroke-width="3.5"/>')
    body.append(f'  <rect x="164" y="330" width="44" height="64" rx="4" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="2.4"/>')
    body.append(s.text(186, 366, "SiO₂", size=11, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(f'  <line x1="218" y1="334" x2="218" y2="390" stroke="{s.ACCENT}" stroke-width="3.5"/>')
    body.append(f'  <line x1="218" y1="362" x2="260" y2="362" stroke="{s.INK}" stroke-width="2"/>')
    # Vibration arrows
    body.append(f'  <line x1="164" y1="318" x2="208" y2="318" stroke="{s.AMBER}" stroke-width="2" marker-start="url(#e3kt28-arr-amber)" marker-end="url(#e3kt28-arr-amber)"/>')
    body.append(s.text(186, 414, "AC Voltage ↔ Crystal Vibration", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(340, 356, "High-Q Quartz", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(340, 372, "Q ≈ 10,000–100,000+", size=10, fill=s.MUTED, anchor="middle"))
    body.append(s.text(340, 390, "Ultra-stable f_0", size=10, fill=s.ACCENT, anchor="middle"))

    # Bottom-Right: Pierce Crystal Oscillator
    body.append(s.panel(452, 266, 404, 178, "4. Pierce Crystal Oscillator (3-28C6)", "Quartz crystal oscillator circuit (no inductor needed)"))
    # Inverter gate
    body.append(f'  <line x1="566" y1="366" x2="624" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <polygon points="624,344 624,388 668,366" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(f'  <circle cx="673" cy="366" r="5" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2"/>')
    body.append(f'  <line x1="678" y1="366" x2="736" y2="366" stroke="{s.INK}" stroke-width="2"/>')
    # Crystal feedback bridge across inverter
    body.append(f'  <polyline points="590,366 590,328 634,328" fill="none" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(f'  <line x1="634" y1="316" x2="634" y2="340" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <rect x="640" y="315" width="16" height="26" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(f'  <line x1="662" y1="316" x2="662" y2="340" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <polyline points="662,328 712,328 712,366" fill="none" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(s.text(648, 309, "XTAL (Quartz)", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))

    # Shunt load caps C1 & C2
    for cx, label in ((590, "C1"), (712, "C2")):
        body.append(f'  <circle cx="{cx}" cy="366" r="3" fill="{s.INK}"/>')
        body.append(f'  <line x1="{cx}" y1="366" x2="{cx}" y2="386" stroke="{s.INK}" stroke-width="1.8"/>')
        body.append(f'  <line x1="{cx - 12}" y1="386" x2="{cx + 12}" y2="386" stroke="{s.ACCENT}" stroke-width="2.4"/>')
        body.append(f'  <line x1="{cx - 12}" y1="394" x2="{cx + 12}" y2="394" stroke="{s.ACCENT}" stroke-width="2.4"/>')
        body.append(f'  <line x1="{cx}" y1="394" x2="{cx}" y2="412" stroke="{s.INK}" stroke-width="1.8"/>')
        body.append(f'  <line x1="{cx - 10}" y1="412" x2="{cx + 10}" y2="412" stroke="{s.INK}" stroke-width="2"/>')
        body.append(s.text(cx - 20, 394, label, size=9.8, weight="700", fill=s.ACCENT, anchor="end", mono=True))

    body.append(s.text(776, 369, "f_out", size=11, weight="700", fill=s.TEAL, mono=True))
    body.append(s.text(654, 434, "Pierce = classic quartz crystal oscillator (vs. Hartley / Colpitts LC)", size=9.8, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Forward-Biased Diode, CMOS ESD, Electrical Relay, Piezoelectric Crystal, and Pierce Oscillator",
        "Four-panel schematic showing forward-biased low-impedance diode, CMOS acronym and ESD handling, electromechanical relay, piezoelectric effect, and Pierce crystal oscillator.",
        "\n".join(body),
        marker_prefix="e3kt28",
    )


if __name__ == "__main__":
    out = OUT_DIR / "piezo-relay-pierce.svg"
    out.write_text(piezo_relay_pierce(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
