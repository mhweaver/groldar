"""Generate SVG diagram for Element 3 Key Topic 58: SSB Two-Tone Linearity Test."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt58" / "ssb-two-tone-test.svg"


def _two_tone_envelope(x0: float, width: float, cy: float, amp: float, clip: float | None, color: str) -> str:
    n = 180
    top_pts = []
    bot_pts = []
    for i in range(n + 1):
        u = i / n
        px = x0 + width * u
        env = abs(math.cos(2 * math.pi * 1.5 * u)) * amp
        if clip is not None:
            env = min(env, clip)
        top_pts.append(f"{px:.1f},{cy - env:.1f}")
        bot_pts.append(f"{px:.1f},{cy + env:.1f}")
    poly = " ".join(top_pts + list(reversed(bot_pts)))
    top_line = " ".join(top_pts)
    bot_line = " ".join(bot_pts)
    return "\n".join([
        f'  <polygon points="{poly}" fill="{color}" fill-opacity="0.22"/>',
        f'  <polyline points="{top_line}" fill="none" stroke="{color}" stroke-width="2.2"/>',
        f'  <polyline points="{bot_line}" fill="none" stroke="{color}" stroke-width="2.2"/>',
    ])


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "SSB Two-Tone Linearity Test: Clean Envelope vs. Flat-Topping", size=17, weight="700"),
        text(24, 54, "Two non-harmonically related sine waves test SSB amplitude linearity on an oscilloscope (3-58H3, 3-58H4, 3-58H6).", size=12, fill=MUTED),

        # Top test bench strip
        f'  <rect x="24" y="72" width="872" height="62" rx="8" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <rect x="44" y="84" width="268" height="38" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(178, 100, "2 Non-Harmonically Related Tones", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(178, 115, "e.g., 700 Hz + 1900 Hz (300–2700 Hz)", size=9.8, fill=MUTED, anchor="middle", mono=True),

        f'  <line x1="312" y1="103" x2="362" y2="103" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k58-arr-accent)"/>',

        f'  <rect x="366" y="84" width="206" height="38" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(469, 100, "SSB Transmitter", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(469, 115, "Tests Amplitude Linearity", size=9.8, fill=MUTED, anchor="middle"),

        f'  <line x1="572" y1="103" x2="622" y2="103" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k58-arr-teal)"/>',

        f'  <rect x="626" y="84" width="248" height="38" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>',
        text(750, 100, "50 Ω Dummy Load + Scope", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(750, 115, "Inspect RF Envelope Shape", size=9.8, fill=MUTED, anchor="middle"),

        # Left scope: Linear
        panel(24, 152, 428, 250, "1. Healthy Linear SSB Transmitter (Good!)", "Smooth rounded sine-envelope beads meeting at crisp X crossings"),
        f'  <rect x="44" y="206" width="388" height="148" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        f'  <line x1="54" y1="280" x2="422" y2="280" stroke="{GRID}" stroke-width="1" stroke-dasharray="4,3"/>',
        _two_tone_envelope(58, 360, 280, 56, None, TEAL),
        text(238, 378, "Clean Rounded Envelope = Linear Operation", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(238, 393, "Minimal intermodulation distortion (IMD) & clean passband", size=10, fill=MUTED, anchor="middle"),

        # Right scope: Flat-topping
        panel(468, 152, 428, 250, "2. Overdriven / Nonlinear (Flat-Topping!)", "Crests sheared flat along saturation ceiling"),
        f'  <rect x="488" y="206" width="388" height="148" rx="7" fill="{BG}" stroke="{RED}" stroke-width="1.5"/>',
        f'  <line x1="498" y1="280" x2="866" y2="280" stroke="{GRID}" stroke-width="1" stroke-dasharray="4,3"/>',
        # Red limit rails
        f'  <line x1="498" y1="238" x2="866" y2="238" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>',
        f'  <line x1="498" y1="322" x2="866" y2="322" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>',
        _two_tone_envelope(502, 360, 280, 62, 42, RED),
        text(682, 378, "Flat-Topped Envelope = Distortion & Splatter", size=11.5, weight="700", fill=RED, anchor="middle"),
        text(682, 393, "Reduce mic / audio drive or check linear PA bias", size=10, fill=MUTED, anchor="middle"),
    ]

    return svg_doc(
        w, h,
        "SSB Two-Tone Linearity Test Oscilloscope Patterns",
        "Dual oscilloscope comparison of a healthy linear SSB two-tone envelope versus an overdriven flat-topped envelope.",
        "\n".join(parts),
        marker_prefix="e3k58",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
