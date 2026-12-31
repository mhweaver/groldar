#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 5: Semi-conductors.

Outputs:
  - assets/diagrams/e3-kt05/diode-ratings-mosfet-gate.svg
  - assets/diagrams/e3-kt05/bjt-vs-fet-comparison.svg
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_diode_mosfet_svg() -> str:
    w, h = 760, 350
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Junction Diode Ratings (PIV & Max I_F) and MOSFET Gate Protection",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Safe diode operating envelope and built-in back-to-back Zener ESD clamping (3-5A1, 3-5A2, 3-5A3)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel: Junction Diode I-V Curve
    parts.append(s.panel(20, 62, 360, 268, "Junction Diode I–V Curve", "Limits set by breakdown voltage and junction heat"))

    # Axes origin (ox, oy)
    ox, oy = 216, 224
    parts.append(f'  <line x1="48" y1="{oy}" x2="358" y2="{oy}" stroke="{s.MUTED}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{ox}" y1="118" x2="{ox}" y2="312" stroke="{s.MUTED}" stroke-width="1.6"/>')
    parts.append(s.text(358, oy + 15, "+V", size=11, weight="700", fill=s.MUTED, anchor="end", mono=True))
    parts.append(s.text(48, oy + 15, "−V", size=11, weight="700", fill=s.MUTED, mono=True))
    parts.append(s.text(ox + 6, 128, "+I (Forward)", size=10.5, weight="700", fill=s.MUTED))
    parts.append(s.text(ox + 6, 308, "−I (Reverse)", size=10.5, weight="700", fill=s.MUTED))

    # Max forward current ceiling
    parts.append(f'  <line x1="216" y1="146" x2="354" y2="146" stroke="{s.RED}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    parts.append(s.text(286, 140, "Max Forward Current", size=10.3, weight="700", fill=s.RED, anchor="middle"))
    parts.append(s.text(294, 160, "(Junction temp limit)", size=10, fill=s.MUTED, anchor="middle"))

    # PIV vertical dashed line
    piv_x = 92
    parts.append(f'  <line x1="{piv_x}" y1="196" x2="{piv_x}" y2="306" stroke="{s.RED}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    parts.append(s.text(piv_x + 4, 290, "PIV Breakdown Limit", size=10.5, weight="700", fill=s.RED))
    parts.append(s.text(piv_x + 4, 303, "(Peak Inverse Voltage)", size=10, fill=s.MUTED))

    # Curve: reverse flat line + steep cliff + forward turn-on past ~0.7 V
    curve = (
        f"M {piv_x - 8} 304 L {piv_x} 230 "
        f"Q {piv_x + 2} 225 {piv_x + 12} 225 "
        f"L {ox} {oy} L 238 223 "
        f"Q 250 222 254 198 L 260 146"
    )
    parts.append(f'  <path d="{curve}" fill="none" stroke="{s.ACCENT}" stroke-width="3" stroke-linecap="round"/>')
    parts.append(s.text(248, 239, "0.7 V", size=10.3, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    parts.append(s.text(152, 214, "Reverse Bias", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(308, 210, "Forward Bias", size=10.5, weight="600", fill=s.TEAL, anchor="middle"))

    # Right panel: Protected N-Channel MOSFET
    parts.append(s.panel(396, 62, 344, 268, "Protected N-Channel MOSFET", "Internal Zener diodes guard thin gate oxide"))

    # Internal dashed package box
    parts.append(f'  <rect x="462" y="128" width="212" height="162" rx="10" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    parts.append(s.text(568, 306, "Built-in Zener Gate Protection (Clamps ESD)", size=10.8, weight="700", fill=s.TEAL, anchor="middle"))

    # Gate lead & vertical insulated gate plate
    parts.append(f'  <line x1="422" y1="226" x2="558" y2="226" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(s.text(420, 216, "Gate (G)", size=11, weight="700", fill=s.INK))
    parts.append(f'  <line x1="558" y1="184" x2="558" y2="246" stroke="{s.ACCENT}" stroke-width="3"/>')
    # Oxide dielectric label arrow
    parts.append(s.text(564, 174, "Gate Oxide", size=10.2, weight="600", fill=s.AMBER, anchor="middle"))

    # Channel dashed bar (enhancement-mode segments)
    for y1, y2 in ((184, 198), (208, 222), (232, 246)):
        parts.append(f'  <line x1="572" y1="{y1}" x2="572" y2="{y2}" stroke="{s.INK}" stroke-width="3"/>')

    # Drain lead (top right)
    parts.append(f'  <polyline points="572,190 618,190 618,144 654,144" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(s.text(658, 148, "Drain (D)", size=11, weight="700", fill=s.INK))

    # Source lead (bottom right) + substrate arrow
    parts.append(f'  <polyline points="572,240 618,240 618,274 654,274" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(f'  <line x1="574" y1="215" x2="618" y2="215" stroke="{s.INK}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="618" y1="215" x2="618" y2="240" stroke="{s.INK}" stroke-width="1.8"/>')
    parts.append(f'  <polygon points="574,215 586,209 586,221" fill="{s.INK}"/>')
    parts.append(s.text(658, 278, "Source (S)", size=11, weight="700", fill=s.INK))

    # Back-to-back Zener diodes between Gate (512, 226) and Source rail (512, 274 -> 618, 274)
    zx = 508
    parts.append(f'  <circle cx="{zx}" cy="226" r="3" fill="{s.TEAL}"/>')
    parts.append(f'  <line x1="{zx}" y1="226" x2="{zx}" y2="236" stroke="{s.TEAL}" stroke-width="1.8"/>')
    # Top Zener triangle pointing down
    parts.append(f'  <polygon points="{zx - 8},236 {zx + 8},236 {zx},248" fill="{s.TEAL}"/>')
    parts.append(f'  <polyline points="{zx - 10},245 {zx - 8},248 {zx + 8},248 {zx + 10},251" fill="none" stroke="{s.TEAL}" stroke-width="1.6"/>')
    # Bottom Zener triangle pointing up
    parts.append(f'  <polygon points="{zx - 8},262 {zx + 8},262 {zx},250" fill="{s.TEAL}"/>')
    parts.append(f'  <line x1="{zx}" y1="262" x2="{zx}" y2="274" stroke="{s.TEAL}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="{zx}" y1="274" x2="618" y2="274" stroke="{s.TEAL}" stroke-width="1.8"/>')
    parts.append(f'  <circle cx="618" cy="274" r="3" fill="{s.TEAL}"/>')
    parts.append(s.text(zx - 14, 253, "Zeners", size=10, weight="700", fill=s.TEAL, anchor="end"))

    return s.svg_doc(
        w,
        h,
        "Junction diode ratings and MOSFET internal Zener gate protection",
        "Left panel plots a junction diode I-V curve showing max forward current limited by junction temperature and reverse PIV breakdown voltage. Right panel shows an N-channel MOSFET with built-in back-to-back Zener diodes protecting the gate oxide from static overvoltage.",
        "\n".join(parts),
        marker_prefix="dm",
    )


def build_bjt_vs_fet_svg() -> str:
    w, h = 760, 390
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "BJT Common-Emitter vs. Common-Collector & FET Comparison",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Comparing voltage/current gain topologies, input impedance, and JFET symbols (3-5A4, 3-5A5, 3-5A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Top-left: Common-Emitter (CE)
    parts.append(s.panel(20, 62, 352, 184, "Common Emitter (CE)", "Input: Base · Output: Collector · Emitter grounded"))
    cx, cy = 190, 156
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="22" fill="{s.BG}" stroke="{s.INK}" stroke-width="1.6"/>')
    # Base bar
    parts.append(f'  <line x1="{cx - 7}" y1="{cy - 12}" x2="{cx - 7}" y2="{cy + 12}" stroke="{s.INK}" stroke-width="2.6"/>')
    parts.append(f'  <line x1="120" y1="{cy}" x2="{cx - 7}" y2="{cy}" stroke="{s.ACCENT}" stroke-width="2"/>')
    parts.append(s.text(114, cy + 4, "In (B)", size=11, weight="700", fill=s.ACCENT, anchor="end"))
    # Collector
    parts.append(f'  <polyline points="{cx - 7},{cy - 6} {cx + 10},{cy - 16} {cx + 10},122 256,122" fill="none" stroke="{s.TEAL}" stroke-width="2"/>')
    parts.append(s.text(262, 126, "Out (C)", size=11, weight="700", fill=s.TEAL))
    # Emitter to ground
    parts.append(f'  <polyline points="{cx - 7},{cy + 6} {cx + 10},{cy + 16} {cx + 10},192" fill="none" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(f'  <line x1="{cx - 2}" y1="192" x2="{cx + 22}" y2="192" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(f'  <line x1="{cx + 3}" y1="198" x2="{cx + 17}" y2="198" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(s.text(cx + 24, 195, "E (GND)", size=10.5, fill=s.MUTED))
    # Badge
    parts.append(f'  <rect x="44" y="210" width="304" height="24" rx="5" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.2"/>')
    parts.append(s.text(196, 226, "High Voltage Gain + High Current Gain", size=11.2, weight="700", fill=s.TEAL, anchor="middle"))

    # Top-right: Common-Collector (CC)
    parts.append(s.panel(388, 62, 352, 184, "Common Collector (CC) / Emitter Follower", "Input: Base · Output: Emitter · Collector at AC GND"))
    cx2, cy2 = 558, 156
    parts.append(f'  <circle cx="{cx2}" cy="{cy2}" r="22" fill="{s.BG}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{cx2 - 7}" y1="{cy2 - 12}" x2="{cx2 - 7}" y2="{cy2 + 12}" stroke="{s.INK}" stroke-width="2.6"/>')
    parts.append(f'  <line x1="488" y1="{cy2}" x2="{cx2 - 7}" y2="{cy2}" stroke="{s.ACCENT}" stroke-width="2"/>')
    parts.append(s.text(482, cy2 + 4, "In (B)", size=11, weight="700", fill=s.ACCENT, anchor="end"))
    # Collector to AC GND
    parts.append(f'  <polyline points="{cx2 - 7},{cy2 - 6} {cx2 + 10},{cy2 - 16} {cx2 + 10},122 618,122" fill="none" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(s.text(624, 126, "C (AC GND)", size=10.5, fill=s.MUTED))
    # Emitter output
    parts.append(f'  <polyline points="{cx2 - 7},{cy2 + 6} {cx2 + 10},{cy2 + 16} {cx2 + 10},184 624,184" fill="none" stroke="{s.AMBER}" stroke-width="2"/>')
    parts.append(s.text(630, 188, "Out (E)", size=11, weight="700", fill=s.AMBER))
    # Badge
    parts.append(f'  <rect x="412" y="210" width="304" height="24" rx="5" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="1.2"/>')
    parts.append(s.text(564, 226, "Voltage Gain < 1 · High Current Gain", size=11.2, weight="700", fill=s.AMBER, anchor="middle"))

    # Bottom panel: Input impedance bars + N/P JFET symbols
    parts.append(s.panel(20, 260, 720, 110, "Input Impedance Comparison & JFET Symbols", "FETs use electric field (voltage control) · BJTs draw base current"))

    # Comparison bars
    parts.append(s.text(40, 322, "FET (High Input Z)", size=11.5, weight="700", fill=s.TEAL))
    parts.append(f'  <rect x="174" y="310" width="210" height="16" rx="4" fill="{s.TEAL}"/>')
    parts.append(s.text(392, 322, "MΩ–GΩ (Voltage-controlled)", size=10.5, fill=s.MUTED))

    parts.append(s.text(40, 348, "BJT (Low Input Z)", size=11.5, weight="700", fill=s.AMBER))
    parts.append(f'  <rect x="174" y="336" width="54" height="16" rx="4" fill="{s.AMBER}"/>')
    parts.append(s.text(236, 348, "Hundreds Ω–kΩ (Current-controlled)", size=10.5, fill=s.MUTED))

    # Mini N-Channel JFET symbol (arrow points IN)
    jx1, jy = 568, 330
    parts.append(f'  <circle cx="{jx1}" cy="{jy}" r="20" fill="{s.BG}" stroke="{s.INK}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{jx1 + 3}" y1="{jy - 12}" x2="{jx1 + 3}" y2="{jy + 12}" stroke="{s.INK}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{jx1 - 24}" y1="{jy}" x2="{jx1 + 2}" y2="{jy}" stroke="{s.ACCENT}" stroke-width="1.8"/>')
    parts.append(f'  <polygon points="{jx1 + 2},{jy} {jx1 - 7},{jy - 4} {jx1 - 7},{jy + 4}" fill="{s.ACCENT}"/>')
    parts.append(f'  <polyline points="{jx1 + 3},{jy - 9} {jx1 + 10},{jy - 9} {jx1 + 10},{jy - 24}" fill="none" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <polyline points="{jx1 + 3},{jy + 9} {jx1 + 10},{jy + 9} {jx1 + 10},{jy + 24}" fill="none" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(s.text(jx1, jy + 35, "N-Channel JFET", size=10, weight="700", fill=s.ACCENT, anchor="middle"))

    # Mini P-Channel JFET symbol (arrow points OUT)
    jx2 = 678
    parts.append(f'  <circle cx="{jx2}" cy="{jy}" r="20" fill="{s.BG}" stroke="{s.INK}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{jx2 + 3}" y1="{jy - 12}" x2="{jx2 + 3}" y2="{jy + 12}" stroke="{s.INK}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{jx2 - 24}" y1="{jy}" x2="{jx2 + 2}" y2="{jy}" stroke="{s.TEAL}" stroke-width="1.8"/>')
    parts.append(f'  <polygon points="{jx2 - 9},{jy} {jx2},{jy - 4} {jx2},{jy + 4}" fill="{s.TEAL}"/>')
    parts.append(f'  <polyline points="{jx2 + 3},{jy - 9} {jx2 + 10},{jy - 9} {jx2 + 10},{jy - 24}" fill="none" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <polyline points="{jx2 + 3},{jy + 9} {jx2 + 10},{jy + 9} {jx2 + 10},{jy + 24}" fill="none" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(s.text(jx2, jy + 35, "P-Channel JFET", size=10, weight="700", fill=s.TEAL, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "BJT common-emitter versus common-collector and FET input impedance comparison",
        "Top panels compare common-emitter and common-collector BJT schematics and gain badges. Bottom panel compares high input impedance FETs against low input impedance BJTs alongside N-channel and P-channel JFET symbols.",
        "\n".join(parts),
        marker_prefix="bf",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt05"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "diode-ratings-mosfet-gate.svg": build_diode_mosfet_svg(),
        out_dir / "bjt-vs-fet-comparison.svg": build_bjt_vs_fet_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
