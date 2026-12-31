#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 21 (Transformers)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt21"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def transformer_turns_and_rectifier() -> str:
    body = []
    body.append(s.text(440, 32, "Transformers: Turns Ratio, Winding Resistance & 2:1 Rectifier Ripple", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Voltage scales directly with turns ratio; full-wave rectification doubles ripple frequency", size=12, fill=s.MUTED, anchor="middle"))

    # Top-left Panel: Step-Up / Step-Down
    body.append(s.panel(24, 72, 412, 180, "Turns Ratio & Primary PF Cap (3-21C1, C2, C3, C6)", "E_s / E_p = N_s / N_p"))
    # Series PF cap on primary
    body.append(f'  <line x1="56" y1="154" x2="94" y2="154" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="94" y1="140" x2="94" y2="168" stroke="{s.AMBER}" stroke-width="2.6"/>')
    body.append(f'  <line x1="104" y1="140" x2="104" y2="168" stroke="{s.AMBER}" stroke-width="2.6"/>')
    body.append(f'  <line x1="104" y1="154" x2="154" y2="154" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(99, 132, "PF Cap", size=10, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(f'  <line x1="56" y1="214" x2="154" y2="214" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(72, 188, "20 VAC", size=11, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(72, 202, "N_p = 200", size=10, fill=s.MUTED, anchor="middle", mono=True))
    # Primary coil
    body.append(f'  <path d="M 154 154 C 170 154 170 174 154 174 C 170 174 170 194 154 194 C 170 194 170 214 154 214" fill="none" stroke="{s.ACCENT}" stroke-width="2.5"/>')
    # Core
    body.append(f'  <line x1="184" y1="144" x2="184" y2="224" stroke="{s.CORE_STROKE}" stroke-width="2.4"/>')
    body.append(f'  <line x1="192" y1="144" x2="192" y2="224" stroke="{s.CORE_STROKE}" stroke-width="2.4"/>')
    # Secondary coil (more turns)
    body.append(f'  <path d="M 222 142 C 206 142 206 159 222 159 C 206 159 206 176 222 176 C 206 176 206 193 222 193 C 206 193 206 210 222 210 C 206 210 206 227 222 227" fill="none" stroke="{s.TEAL}" stroke-width="2.5"/>')
    body.append(f'  <line x1="222" y1="142" x2="264" y2="142" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="222" y1="227" x2="264" y2="227" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(276, 178, "50 VAC", size=12, weight="700", fill=s.TEAL, mono=True))
    body.append(s.text(276, 194, "N_s = 500", size=10.5, fill=s.MUTED, mono=True))
    body.append(s.text(276, 214, "Step-Up:", size=10.5, weight="700", fill=s.ACCENT))
    body.append(s.text(276, 229, "N_s > N_p", size=10.5, fill=s.ACCENT, mono=True))
    body.append(s.text(350, 150, "200→500", size=10.5, weight="600", fill=s.MUTED, mono=True))
    body.append(s.text(350, 166, "20V→50V", size=10.5, weight="600", fill=s.TEAL, mono=True))

    # Bottom-left Panel: Multi-Secondary Winding Resistance
    body.append(s.panel(24, 266, 412, 176, "Multi-Secondary Ohmmeter Test (3-21C5)", "More voltage = more turns = longer wire = higher DC R"))
    rows = [
        (332, "5.0 V", 96, s.TEAL, "Fewest turns → Lowest R"),
        (370, "12.6 V", 150, s.ACCENT, "Medium turns → Medium R"),
        (408, "150 V", 240, s.RED, "Most turns → Highest DC R"),
    ]
    for ry, volt, bw, col, note in rows:
        body.append(s.text(46, ry + 5, volt, size=11.5, weight="700", fill=s.INK, mono=True))
        body.append(f'  <rect x="108" y="{ry - 10}" width="{bw}" height="22" rx="4" fill="{col}" opacity="0.85"/>')
        body.append(s.text(108 + bw + 10 if bw < 200 else 116, ry + 5, note, size=10.5, weight="600", fill=s.SURFACE if bw >= 200 else col))

    # Right Panel: Full-Wave Rectifier 2:1 Frequency
    body.append(s.panel(456, 72, 400, 370, "Single-Phase Full-Wave Rectifier (3-21C4)", "Output ripple frequency : Input frequency = 2 : 1"))

    # Input sine wave (1 cycle)
    body.append(s.text(476, 146, "Input AC  (f_in = 60 Hz — 1 full cycle)", size=11.5, weight="700", fill=s.ACCENT))
    body.append(f'  <line x1="476" y1="196" x2="834" y2="196" stroke="{s.GRID}" stroke-width="1.5"/>')
    body.append(f'  <path d="M 484 196 C 534 118, 608 118, 658 196 C 708 274, 782 274, 832 196" fill="none" stroke="{s.ACCENT}" stroke-width="2.8"/>')
    body.append(s.text(571, 166, "+ half", size=10.5, weight="600", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(745, 240, "− half", size=10.5, weight="600", fill=s.RED, anchor="middle"))

    # Downward arrow through bridge box
    body.append(f'  <line x1="658" y1="226" x2="658" y2="256" stroke="{s.AMBER}" stroke-width="2.2" marker-end="url(#e3kt21-arr-amber)"/>')
    body.append(f'  <rect x="576" y="258" width="164" height="28" rx="6" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="1.5"/>')
    body.append(s.text(658, 276, "Full-Wave Bridge", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(f'  <line x1="658" y1="286" x2="658" y2="310" stroke="{s.TEAL}" stroke-width="2.2" marker-end="url(#e3kt21-arr-teal)"/>')

    # Output pulsating DC (2 positive humps in same span)
    body.append(s.text(476, 326, "Output DC Ripple  (f_out = 120 Hz — 2 pulses)", size=11.5, weight="700", fill=s.TEAL))
    body.append(f'  <line x1="476" y1="388" x2="834" y2="388" stroke="{s.GRID}" stroke-width="1.5"/>')
    body.append(f'  <path d="M 484 388 C 534 316, 608 316, 658 388 C 708 316, 782 316, 832 388" fill="none" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(s.text(571, 368, "Pulse 1", size=10.5, weight="600", fill=s.TEAL, anchor="middle"))
    body.append(s.text(745, 368, "Pulse 2", size=10.5, weight="600", fill=s.TEAL, anchor="middle"))

    # Ratio badge
    body.append(f'  <rect x="538" y="399" width="240" height="30" rx="15" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="1.6"/>')
    body.append(s.text(658, 419, "f_out : f_in  =  2 : 1", size=12, weight="700", fill=s.TEAL, anchor="middle", mono=True))

    return s.svg_doc(
        880,
        466,
        "Transformers: Turns Ratio, Winding Resistance, and Full-Wave 2:1 Ripple Frequency",
        "Transformer step-up schematic with primary PF capacitor, multi-secondary DC resistance bar comparison, and single-phase full-wave rectifier 2:1 frequency doubling.",
        "\n".join(body),
        marker_prefix="e3kt21",
    )


if __name__ == "__main__":
    out = OUT_DIR / "transformer-turns-and-rectifier.svg"
    out.write_text(transformer_turns_and_rectifier(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
