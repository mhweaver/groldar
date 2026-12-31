"""Generate SVG diagram for Element 3 Key Topic 92: RADAR Range, PW & PRR Ladder."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt92/radar-range-pw-prr-ladder.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 420
    parts = [
        text(28, 34, "Marine RADAR Range-Scale Pairing Ladder", size=17, weight="700"),
        text(28, 54, "Short range = narrow PW + fast PRR  •  Long range = wide PW + slow PRR (3-92O1–3-92O6)", size=11.5, fill=MUTED),
        panel(24, 72, 744, 322, "Pulse Train Comparison by Range Scale", "As range increases: pulse width WIDENS ↑ and repetition rate SLOWS ↓"),
    ]
    # Track 1: Short range
    parts.append(text(44, 146, "SHORT (1.5 NM)", size=12, weight="700", fill=TEAL))
    parts.append(text(44, 163, "0.05 µs  •  2,000 pps", size=10.5, fill=MUTED, mono=True))
    parts.append(text(44, 178, "(3-92O5, O6)", size=9.8, fill=TEAL, mono=True))
    parts.append(f'  <line x1="210" y1="176" x2="736" y2="176" stroke="{GRID}" stroke-width="1.4"/>')
    for i in range(10):
        x = 220 + i * 52
        parts.append(f'  <rect x="{x}" y="132" width="5" height="44" fill="{TEAL}"/>')

    # Track 2: Medium range
    parts.append(text(44, 240, "MEDIUM (6 NM)", size=12, weight="700", fill=ACCENT))
    parts.append(text(44, 257, "0.25 µs  •  1,000 pps", size=10.5, fill=MUTED, mono=True))
    parts.append(text(44, 272, "(3-92O2)", size=9.8, fill=ACCENT, mono=True))
    parts.append(f'  <line x1="210" y1="270" x2="736" y2="270" stroke="{GRID}" stroke-width="1.4"/>')
    for i in range(5):
        x = 220 + i * 106
        parts.append(f'  <rect x="{x}" y="226" width="14" height="44" fill="{ACCENT}"/>')

    # Track 3: Long range
    parts.append(text(44, 334, "LONG (25–48 NM)", size=12, weight="700", fill=AMBER))
    parts.append(text(44, 351, "1.0 µs  •  500 pps", size=10.5, fill=MUTED, mono=True))
    parts.append(text(44, 366, "(3-92O1, O3, O4)", size=9.8, fill=AMBER, mono=True))
    parts.append(f'  <line x1="210" y1="364" x2="736" y2="364" stroke="{GRID}" stroke-width="1.4"/>')
    for i in range(2):
        x = 220 + i * 260
        parts.append(f'  <rect x="{x}" y="320" width="38" height="44" fill="{AMBER}"/>')

    # Side arrow indicator
    parts.append(f'  <line x1="804" y1="128" x2="804" y2="374" stroke="{RED}" stroke-width="2.5" marker-end="url(#e3k92-arr-red)"/>')
    parts.append(f'  <text x="822" y="250" font-size="11" font-weight="700" fill="{RED}" text-anchor="middle" transform="rotate(90 822 250)">Range ↑  PW ↑  PRR ↓</text>')

    return svg_doc(
        w, h,
        "Marine RADAR Range-Scale Pairing Ladder",
        "Three stacked pulse trains comparing short range (0.05 µs, 2,000 pps), medium range (0.25 µs, 1,000 pps), and long range (1.0 µs, 500 pps).",
        "\n".join(parts),
        marker_prefix="e3k92",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
