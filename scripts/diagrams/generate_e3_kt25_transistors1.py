#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 25 (Transistors-1)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt25"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def bjt_alpha_beta_ujt() -> str:
    body = []
    body.append(s.text(440, 32, "BJT Terminals, Alpha vs. Beta, Cutoff Frequency & UJT", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Current ratios α and β, the −3 dB (0.707) beta cutoff frequency, saturation, and UJT terminals", size=12, fill=s.MUTED, anchor="middle"))

    # Left Panel: BJT Terminals & Gain Ratios
    body.append(s.panel(24, 72, 266, 370, "BJT & Gain Ratios (3-25C1–C3, C6)", "Terminals: Base, Collector, Emitter"))
    # NPN symbol
    body.append(f'  <circle cx="154" cy="186" r="46" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.6"/>')
    body.append(f'  <line x1="100" y1="186" x2="138" y2="186" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="138" y1="160" x2="138" y2="212" stroke="{s.ACCENT}" stroke-width="3.5"/>')
    body.append(f'  <line x1="138" y1="172" x2="176" y2="146" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="176" y1="146" x2="176" y2="124" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="138" y1="200" x2="176" y2="226" stroke="{s.INK}" stroke-width="2.2" marker-end="url(#e3kt25-arr-accent)"/>')
    body.append(f'  <line x1="176" y1="226" x2="176" y2="246" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(72, 182, "Base (B)", size=10.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(176, 118, "Collector (C)", size=10.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(176, 260, "Emitter (E)", size=10.5, weight="700", fill=s.INK, anchor="middle"))

    # Alpha & Beta pills
    body.append(f'  <rect x="42" y="276" width="230" height="44" rx="6" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.3"/>')
    body.append(s.text(157, 295, "α = ΔI_C / ΔI_E   (< 1)", size=11.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(157, 311, "Collector w.r.t. Emitter (3-25C1)", size=9.8, fill=s.MUTED, anchor="middle"))

    body.append(f'  <rect x="42" y="330" width="230" height="44" rx="6" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.3"/>')
    body.append(s.text(157, 349, "β = ΔI_C / ΔI_B   (Big)", size=11.5, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(157, 365, "Collector w.r.t. Base (3-25C3)", size=9.8, fill=s.MUTED, anchor="middle"))

    # Saturation badge
    body.append(f'  <rect x="42" y="384" width="230" height="40" rx="6" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.4"/>')
    body.append(s.text(157, 402, "Fully Saturated (3-25C6)", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(157, 417, "I_C at maximum value", size=10.5, fill=s.INK, anchor="middle"))

    # Center Panel: Beta Cutoff Frequency
    body.append(s.panel(307, 72, 266, 370, "Beta Cutoff f_β (3-25C5)", "Gain drops to 0.707 of maximum (−3 dB)"))
    # Axes
    body.append(f'  <line x1="344" y1="348" x2="554" y2="348" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(f'  <line x1="344" y1="154" x2="344" y2="348" stroke="{s.INK}" stroke-width="1.8"/>')
    body.append(s.text(338, 178, "β_max", size=10, weight="700", fill=s.INK, anchor="end", mono=True))
    body.append(s.text(338, 232, "0.707", size=10, weight="700", fill=s.AMBER, anchor="end", mono=True))
    body.append(s.text(338, 244, "×β_max", size=9, fill=s.AMBER, anchor="end", mono=True))
    body.append(s.text(552, 368, "Frequency (log) →", size=10, fill=s.INK, anchor="end"))

    # Reference dashed lines
    body.append(f'  <line x1="344" y1="230" x2="462" y2="230" stroke="{s.AMBER}" stroke-width="1.4" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="462" y1="230" x2="462" y2="348" stroke="{s.AMBER}" stroke-width="1.4" stroke-dasharray="4,3"/>')

    # Roll-off curve
    body.append(f'  <path d="M 344 176 L 414 176 C 438 176, 452 206, 462 230 C 482 276, 514 316, 548 338" fill="none" stroke="{s.ACCENT}" stroke-width="3"/>')
    body.append(f'  <circle cx="462" cy="230" r="5.5" fill="{s.AMBER}" stroke="{s.SURFACE}" stroke-width="1.8"/>')
    body.append(s.text(462, 366, "f_β", size=12, weight="700", fill=s.AMBER, anchor="middle", mono=True))
    body.append(s.text(494, 218, "−3 dB point", size=10.5, weight="700", fill=s.AMBER, anchor="middle"))

    body.append(f'  <rect x="327" y="384" width="226" height="40" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(440, 402, "Decreased to 0.707 of maximum", size=10.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(440, 417, "FCC shorthand: common-emitter gain", size=9.8, fill=s.MUTED, anchor="middle"))

    # Right Panel: Unijunction Transistor (UJT)
    body.append(s.panel(590, 72, 266, 370, "Unijunction Transistor (3-25C4)", "Only one P-N junction (NO gate!)"))
    # UJT symbol
    body.append(f'  <circle cx="723" cy="204" r="54" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.6"/>')
    # Vertical silicon bar
    body.append(f'  <line x1="728" y1="168" x2="728" y2="240" stroke="{s.TEAL}" stroke-width="4.5"/>')
    # Base 2 (top)
    body.append(f'  <polyline points="728,176 754,176 754,132" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')
    # Base 1 (bottom)
    body.append(f'  <polyline points="728,232 754,232 754,274" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')
    # Emitter (slanted arrow into bar)
    body.append(f'  <polyline points="658,188 688,188 725,208" fill="none" stroke="{s.ACCENT}" stroke-width="2.2" marker-end="url(#e3kt25-arr-accent)"/>')

    body.append(s.text(754, 126, "Base 2 (B2)", size=11, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(754, 290, "Base 1 (B1)", size=11, weight="700", fill=s.INK, anchor="middle"))
    body.append(s.text(644, 184, "Emitter", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(644, 198, "(E)", size=10, fill=s.ACCENT, anchor="middle"))

    body.append(f'  <rect x="610" y="314" width="226" height="110" rx="7" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.3"/>')
    body.append(s.text(723, 338, "3 Elements of a UJT:", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(723, 360, "Base 1  •  Base 2  •  Emitter", size=11, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(723, 388, "Used in relaxation oscillators", size=10.5, fill=s.MUTED, anchor="middle"))
    body.append(s.text(723, 405, "& SCR gate trigger generators", size=10.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "BJT Terminals, Alpha vs. Beta, Beta Cutoff Frequency, and UJT Terminals",
        "Three-panel diagram comparing BJT terminals and alpha/beta ratios, the -3 dB (0.707) beta cutoff roll-off curve, and UJT Base 1, Base 2, and Emitter terminals.",
        "\n".join(body),
        marker_prefix="e3kt25",
    )


if __name__ == "__main__":
    out = OUT_DIR / "bjt-alpha-beta-ujt.svg"
    out.write_text(bjt_alpha_beta_ujt(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
