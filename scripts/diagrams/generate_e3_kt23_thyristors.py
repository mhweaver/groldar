#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 23 (SCRs, Triacs)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt23"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def scr_and_triac_architecture() -> str:
    body = []
    body.append(s.text(440, 32, "SCR vs. TRIAC: Terminals, Inverse-Parallel Pair & AC Phase Control", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "SCRs control one half-cycle; inverse-parallel SCRs or a single TRIAC control full-wave AC", size=12, fill=s.MUTED, anchor="middle"))

    # Left Panel: Single SCR
    body.append(s.panel(24, 72, 266, 370, "Single SCR (3-23C2, C6)", "Unidirectional latch (light dimmer)"))
    body.append(f'  <line x1="157" y1="138" x2="157" y2="236" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <polygon points="135,172 179,172 157,204" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    body.append(f'  <line x1="135" y1="204" x2="179" y2="204" stroke="{s.ACCENT}" stroke-width="2.6"/>')
    # Gate lead
    body.append(f'  <polyline points="170,204 196,222 222,222" fill="none" stroke="{s.AMBER}" stroke-width="2.2"/>')
    body.append(s.text(170, 146, "Anode (A)", size=11.5, weight="700", fill=s.INK))
    body.append(s.text(170, 238, "Cathode (K)", size=11.5, weight="700", fill=s.INK))
    body.append(s.text(224, 226, "Gate (G)", size=11, weight="700", fill=s.AMBER))

    # Half-wave phase-chopped waveform
    body.append(f'  <rect x="44" y="274" width="226" height="142" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(157, 296, "Positive Half-Cycle Only", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(f'  <line x1="60" y1="358" x2="254" y2="358" stroke="{s.GRID}" stroke-width="1.5"/>')
    # Dim dashed full sine
    body.append(f'  <path d="M 64 358 Q 110 296 156 358 Q 202 412 248 358" fill="none" stroke="{s.CORE}" stroke-width="1.6" stroke-dasharray="3,3"/>')
    # Active chopped positive lobe
    body.append(f'  <path d="M 110 358 L 110 327 Q 134 328 156 358 L 248 358" fill="none" stroke="{s.ACCENT}" stroke-width="2.8"/>')
    body.append(s.text(157, 400, "Anode • Cathode • Gate", size=10.5, weight="700", fill=s.INK, anchor="middle", mono=True))

    # Center Panel: Two SCRs in Parallel, Reverse Polarity
    body.append(s.panel(307, 72, 266, 370, "Inverse-Parallel SCRs (3-23C1)", "Safely distributes AC power load"))
    body.append(f'  <line x1="440" y1="138" x2="440" y2="158" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="392" y1="158" x2="488" y2="158" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="392" y1="158" x2="392" y2="258" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="488" y1="158" x2="488" y2="258" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="392" y1="258" x2="488" y2="258" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="440" y1="258" x2="440" y2="274" stroke="{s.INK}" stroke-width="2.2"/>')
    # SCR 1 (pointing down)
    body.append(f'  <polygon points="374,192 410,192 392,222" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(f'  <line x1="374" y1="222" x2="410" y2="222" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    body.append(s.text(354, 210, "SCR 1", size=10.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(354, 224, "(+ half)", size=9.5, fill=s.MUTED, anchor="middle"))
    # SCR 2 (pointing up)
    body.append(f'  <polygon points="470,222 506,222 488,192" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="2.2"/>')
    body.append(f'  <line x1="470" y1="192" x2="506" y2="192" stroke="{s.TEAL}" stroke-width="2.4"/>')
    body.append(s.text(530, 210, "SCR 2", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(530, 224, "(− half)", size=9.5, fill=s.MUTED, anchor="middle"))

    body.append(f'  <rect x="327" y="278" width="226" height="138" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(440, 304, "Parallel, Reverse Polarity", size=12, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(440, 330, "• SCR 1 conducts + half-cycle", size=11, fill=s.INK, anchor="middle"))
    body.append(s.text(440, 352, "• SCR 2 conducts − half-cycle", size=11, fill=s.INK, anchor="middle"))
    body.append(s.text(440, 376, "• Each carries 50% of AC load", size=11, weight="600", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(440, 400, "No current hogging!", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))

    # Right Panel: TRIAC
    body.append(s.panel(590, 72, 266, 370, "TRIAC (3-23C3, C4, C5)", "2 opposing SCRs, 1 common gate"))
    body.append(f'  <line x1="723" y1="138" x2="723" y2="236" stroke="{s.INK}" stroke-width="2.2"/>')
    # Left triangle down + right triangle up
    body.append(f'  <polygon points="695,172 729,172 712,204" fill="{s.SURFACE}" stroke="{s.ACCENT}" stroke-width="2"/>')
    body.append(f'  <polygon points="717,204 751,204 734,172" fill="{s.SURFACE}" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(f'  <line x1="695" y1="172" x2="751" y2="172" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="695" y1="204" x2="751" y2="204" stroke="{s.INK}" stroke-width="2"/>')
    # Shared gate
    body.append(f'  <polyline points="738,204 762,222 786,222" fill="none" stroke="{s.AMBER}" stroke-width="2.2"/>')
    body.append(s.text(736, 146, "Anode 2 (MT2)", size=11, weight="700", fill=s.INK))
    body.append(s.text(736, 238, "Anode 1 (MT1)", size=11, weight="700", fill=s.INK))
    body.append(s.text(788, 226, "Gate", size=11, weight="700", fill=s.AMBER))

    # Full-wave phase-chopped waveform
    body.append(f'  <rect x="610" y="274" width="226" height="142" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(723, 296, "Both AC Half-Cycles Controlled", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(f'  <line x1="626" y1="358" x2="820" y2="358" stroke="{s.GRID}" stroke-width="1.5"/>')
    body.append(f'  <path d="M 630 358 Q 676 296 722 358 Q 768 418 814 358" fill="none" stroke="{s.CORE}" stroke-width="1.6" stroke-dasharray="3,3"/>')
    body.append(f'  <path d="M 676 358 L 676 327 Q 700 328 722 358 M 768 358 L 768 389 Q 792 388 814 358" fill="none" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(s.text(723, 404, "Gate • Anode 1 • Anode 2", size=10.5, weight="700", fill=s.INK, anchor="middle", mono=True))

    return s.svg_doc(
        880,
        466,
        "SCR vs. TRIAC Architecture and AC Phase Control",
        "Comparison of a single SCR, two SCRs in inverse-parallel sharing an AC load, and a TRIAC equivalent with Gate, Anode 1, and Anode 2.",
        "\n".join(body),
        marker_prefix="e3kt23",
    )


if __name__ == "__main__":
    out = OUT_DIR / "scr-and-triac-architecture.svg"
    out.write_text(scr_and_triac_architecture(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
