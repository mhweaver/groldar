"""Generate SVG diagram for Element 8 Key Topic 32: Fixed Range Markers."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt32/fixed-range-ring-oscillator.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 400
    parts = [
        text(28, 34, "Fixed Range Ring Generator & Ring-Spacing Math", size=17, weight="700"),
        text(28, 54, "Gated LC oscillator + blocking oscillator pulse shaper controlled by Timer, with f(kHz) ≈ 81 ÷ NM (8-32D1–D6)", size=10.4, fill=MUTED),

        # Top signal chain panel
        panel(24, 72, 852, 168, "Signal Generation Chain (8-32D1, D2)", "Timer gates the oscillator at pulse start; blocking oscillator narrows ticks into crisp concentric rings"),

        # Block 1: Timer
        f'  <rect x="44" y="136" width="142" height="74" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(115, 161, "Timer", size=11.5, weight="700", fill=INK, anchor="middle"),
        text(115, 179, "Determines range", size=9.2, fill=MUTED, anchor="middle"),
        text(115, 194, "markers (8-32D2)", size=9.2, weight="700", fill=AMBER, anchor="middle"),

        f'  <line x1="186" y1="173" x2="218" y2="173" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8d32-arr-amber)"/>',

        # Block 2: Gated LC Osc
        f'  <rect x="222" y="136" width="166" height="74" rx="7" fill="{ACCENT}" fill-opacity="0.09" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(305, 160, "Gated LC Oscillator", size=11.0, weight="700", fill=INK, anchor="middle"),
        text(305, 178, "f(kHz) ≈ 81 ÷ R(NM)", size=9.6, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(305, 195, "12.36 μs / round-trip NM", size=8.6, fill=MUTED, anchor="middle"),

        f'  <line x1="388" y1="173" x2="420" y2="173" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d32-arr-accent)"/>',

        # Block 3: Blocking Osc
        f'  <rect x="424" y="136" width="174" height="74" rx="7" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(511, 160, "Blocking Oscillator", size=11.0, weight="700", fill=INK, anchor="middle"),
        text(511, 178, "Very narrow high-quality", size=9.0, fill=MUTED, anchor="middle"),
        text(511, 194, "ring pulses (8-32D1)", size=9.2, weight="700", fill=TEAL, anchor="middle"),

        f'  <line x1="598" y1="173" x2="630" y2="173" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8d32-arr-teal)"/>',

        # Block 4: Video Amp
        f'  <rect x="634" y="136" width="96" height="74" rx="7" fill="{ACCENT}" fill-opacity="0.09" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(682, 166, "Video", size=11.0, weight="700", fill=INK, anchor="middle"),
        text(682, 182, "Amp", size=11.0, weight="700", fill=INK, anchor="middle"),

        f'  <line x1="730" y1="173" x2="758" y2="173" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d32-arr-accent)"/>',

        # Small PPI icon with concentric rings
        f'  <circle cx="808" cy="173" r="44" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <circle cx="808" cy="173" r="33" fill="none" stroke="{TEAL}" stroke-width="1.3"/>',
        f'  <circle cx="808" cy="173" r="22" fill="none" stroke="{TEAL}" stroke-width="1.3"/>',
        f'  <circle cx="808" cy="173" r="11" fill="none" stroke="{TEAL}" stroke-width="1.3"/>',
        f'  <circle cx="808" cy="173" r="2.5" fill="{AMBER}"/>',
        text(808, 229, "Fixed Rings", size=9.0, weight="600", fill=TEAL, anchor="middle"),

        # Bottom 4-card worked reference strip
        panel(24, 256, 852, 122, "Exact Exam Worked Reference: f(kHz) × R(NM) ≈ 80.9 (rounded to 81)", "Use f ≈ 81 ÷ NM or R ≈ 81 ÷ f(kHz) to verify every fixed range-ring problem"),
    ]

    cards = [
        ("27 kHz → 3 NM", "81 ÷ 27 = 3.0 NM", "8-32D3", ACCENT),
        ("10 NM → 8 kHz", "80.9 ÷ 10 = 8.09 kHz", "8-32D4", TEAL),
        ("20 kHz → 4 NM", "80.9 ÷ 20 = 4.04 NM", "8-32D5", AMBER),
        ("0.25 NM → 322 kHz", "80.9 ÷ 0.25 ≈ 323.6 kHz", "8-32D6", ACCENT),
    ]
    cw = 196
    gap = 12
    x0 = 40
    for i, (headline, formula, qid, col) in enumerate(cards):
        cx = x0 + i * (cw + gap)
        parts.append(f'  <rect x="{cx}" y="308" width="{cw}" height="56" rx="6" fill="{col}" fill-opacity="0.09" stroke="{col}" stroke-width="1.4"/>')
        parts.append(text(cx + cw / 2, 329, headline, size=11.5, weight="700", fill=col, anchor="middle", mono=True))
        parts.append(text(cx + cw / 2, 344, formula, size=8.6, fill=MUTED, anchor="middle", mono=True))
        parts.append(text(cx + cw / 2, 358, f"({qid})", size=8.5, weight="700", fill=INK, anchor="middle", mono=True))

    return svg_doc(
        w, h,
        "Fixed Range Ring Generator & Spacing Math",
        "Block diagram of the Timer, gated LC oscillator, blocking oscillator, and video amplifier feeding concentric PPI rings, with 4 worked exam cards using f(kHz) ≈ 81 ÷ NM.",
        "\n".join(parts),
        marker_prefix="e8d32",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
