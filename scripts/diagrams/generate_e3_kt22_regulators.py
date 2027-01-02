#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 22 (Voltage Regulators, Zener Diodes)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt22"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def linear_vs_switching_regulator() -> str:
    body = []
    body.append(s.text(440, 32, "Linear (3-Terminal IC) vs. Switching Voltage Regulators", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Proportional series-pass conduction with Zener reference vs. hard ON/OFF PWM duty-cycle control", size=12, fill=s.MUTED, anchor="middle"))

    # Top Panel: Linear / 3-Terminal IC Regulator
    body.append(s.panel(24, 72, 832, 184, "Linear / 3-Terminal IC Regulator (3-22C1, C3, C4, C5, C6)", "Pass element conduction varied continuously in direct proportion to line/load"))

    # IC dashed boundary
    body.append(f'  <rect x="112" y="118" width="656" height="120" rx="8" fill="{s.BG}" stroke="{s.CORE_STROKE}" stroke-width="1.8" stroke-dasharray="6,4"/>')
    body.append(s.text(124, 134, "3-Terminal IC (e.g. LM7812 / LM317)", size=10.5, weight="700", fill=s.MUTED))

    # IN pin -> Pass element -> OUT pin
    body.append(f'  <line x1="56" y1="158" x2="290" y2="158" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(80, 150, "IN", size=11, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(f'  <rect x="290" y="140" width="150" height="36" rx="6" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2"/>')
    body.append(s.text(365, 162, "Series Pass Element", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(f'  <line x1="440" y1="158" x2="824" y2="158" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(800, 150, "OUT", size=11, weight="700", fill=s.TEAL, anchor="middle", mono=True))

    # Sensing resistors divider on output
    body.append(f'  <circle cx="670" cy="158" r="3" fill="{s.INK}"/>')
    body.append(f'  <line x1="670" y1="158" x2="670" y2="174" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(f'  <rect x="612" y="174" width="116" height="44" rx="5" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="1.5"/>')
    body.append(s.text(670, 193, "Sensing Resistors", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(670, 209, "& Transistors", size=9.5, fill=s.MUTED, anchor="middle"))

    # Error Amp (pointing left: inputs on right flat side, control output on left tip)
    body.append(f'  <polygon points="544,180 544,226 476,203" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="1.8"/>')
    body.append(s.text(520, 207, "Err", size=10, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(f'  <line x1="612" y1="194" x2="546" y2="194" stroke="{s.TEAL}" stroke-width="1.8" marker-end="url(#e3kt22-arr-teal)"/>')
    # Error amp output to Pass element
    body.append(f'  <polyline points="476,203 365,203 365,176" fill="none" stroke="{s.ACCENT}" stroke-width="1.8" marker-end="url(#e3kt22-arr-accent)"/>')

    # Zener Reference (routed underneath into the right-hand input side of Err amp)
    body.append(f'  <rect x="160" y="182" width="168" height="46" rx="6" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.6"/>')
    body.append(s.text(244, 201, "Zener Reference", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(244, 217, "Discrete: 2.4–200 V+", size=9.5, fill=s.INK, anchor="middle", mono=True))
    body.append(f'  <polyline points="328,218 352,218 352,232 568,232 568,214 546,214" fill="none" stroke="{s.AMBER}" stroke-width="1.8" marker-end="url(#e3kt22-arr-amber)"/>')

    # GND pin
    body.append(f'  <line x1="440" y1="238" x2="440" y2="250" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(460, 249, "GND / ADJ", size=9.5, fill=s.MUTED, mono=True))

    # Bottom Panel: Switching Regulator (Buck)
    body.append(s.panel(24, 270, 832, 174, "Switching Regulator — Buck Topology (3-22C2)", "Switches control device completely ON or OFF; duty cycle varies with line/load (80–95% eff.)"))

    body.append(s.text(72, 344, "V_in", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(f'  <line x1="94" y1="340" x2="188" y2="340" stroke="{s.INK}" stroke-width="2.2"/>')
    # Switch box
    body.append(f'  <rect x="188" y="318" width="146" height="44" rx="6" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="2"/>')
    body.append(s.text(261, 338, "ON / OFF Switch", size=11.5, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(261, 353, "Transistor", size=10, fill=s.MUTED, anchor="middle"))
    body.append(f'  <line x1="334" y1="340" x2="424" y2="340" stroke="{s.INK}" stroke-width="2.2"/>')

    # Catch diode to GND (clear of PWM Controller box below)
    body.append(f'  <circle cx="386" cy="340" r="3" fill="{s.INK}"/>')
    body.append(f'  <line x1="386" y1="340" x2="386" y2="382" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(f'  <polygon points="376,370 396,370 386,354" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="1.8"/>')
    body.append(f'  <line x1="376" y1="354" x2="396" y2="354" stroke="{s.ACCENT}" stroke-width="1.8"/>')
    body.append(f'  <line x1="374" y1="382" x2="398" y2="382" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="378" y1="386" x2="394" y2="386" stroke="{s.INK}" stroke-width="1.6"/>')

    # Inductor L
    body.append(f'  <path d="M 424 340 C 430 322 446 322 452 340 C 458 322 474 322 480 340 C 486 322 502 322 508 340 C 514 322 530 322 536 340" fill="none" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(s.text(480, 318, "Inductor (L)", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(f'  <line x1="536" y1="340" x2="680" y2="340" stroke="{s.INK}" stroke-width="2.2"/>')

    # Shunt Capacitor C
    body.append(f'  <circle cx="596" cy="340" r="3" fill="{s.INK}"/>')
    body.append(f'  <line x1="596" y1="340" x2="596" y2="356" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(f'  <line x1="580" y1="356" x2="612" y2="356" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="580" y1="366" x2="612" y2="366" stroke="{s.TEAL}" stroke-width="2.6"/>')
    body.append(f'  <line x1="596" y1="366" x2="596" y2="382" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(f'  <line x1="584" y1="382" x2="608" y2="382" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="588" y1="386" x2="604" y2="386" stroke="{s.INK}" stroke-width="1.6"/>')
    body.append(s.text(622, 366, "C", size=11, weight="700", fill=s.TEAL, mono=True))

    body.append(s.text(712, 344, "V_out", size=12, weight="700", fill=s.TEAL, anchor="middle", mono=True))

    # PWM Feedback Controller block
    body.append(f'  <rect x="280" y="396" width="224" height="36" rx="6" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.5"/>')
    body.append(s.text(392, 418, "PWM Controller (Duty Cycle)", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(f'  <polyline points="646,340 646,414 504,414" fill="none" stroke="{s.MUTED}" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#e3kt22-arr-amber)"/>')
    body.append(f'  <polyline points="280,414 261,414 261,362" fill="none" stroke="{s.AMBER}" stroke-width="1.8" marker-end="url(#e3kt22-arr-amber)"/>')

    # Mini PWM square wave on right
    body.append(f'  <path d="M 738 416 L 738 394 L 758 394 L 758 416 L 774 416 L 774 394 L 804 394 L 804 416 L 826 416" fill="none" stroke="{s.AMBER}" stroke-width="2.2"/>')
    body.append(s.text(782, 384, "Variable Duty Cycle", size=10, weight="700", fill=s.AMBER, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Linear Series-Pass Regulator vs. PWM Switching Regulator",
        "Block diagram comparison of a three-terminal linear IC regulator containing Zener reference, error amp, sensing resistors, and pass element vs. a PWM buck switching regulator.",
        "\n".join(body),
        marker_prefix="e3kt22",
    )


if __name__ == "__main__":
    out = OUT_DIR / "linear-vs-switching-regulator.svg"
    out.write_text(linear_vs_switching_regulator(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
