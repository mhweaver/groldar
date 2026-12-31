"""Generate SVG diagram for Element 8 Key Topic 6: PRF/PRI Conversions, PW/PRR Pairing & Small Targets."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt06/prf-pri-duty-and-small-targets.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "PRF/PRI Conversions, PW/PRR Pairing & Small-Target Energy", size=17, weight="700"),
        text(28, 54, "Reciprocal PRI = 1/PRF, inverse PW/PRR balance, and long-pulse energy detection (8-6A1–8-6A6)", size=11.5, fill=MUTED),

        # Left panel: Worked cards
        panel(24, 72, 412, 314, "PRF ↔ PRI & Duty Cycle Math (8-6A1–8-6A4)", "Always convert kHz → Hz and µs → s before multiplying"),
        f'  <rect x="44" y="130" width="372" height="62" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(62, 152, "PRI = 1 / PRF", size=11.5, weight="700", fill=ACCENT, mono=True),
        text(62, 174, "2,500 Hz → 400 µs   |   2,000 Hz → 0.0005 s", size=11, fill=INK, mono=True),

        f'  <rect x="44" y="206" width="372" height="58" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.3"/>',
        text(62, 229, "PRR = Magnetron Pulse Rate", size=11.5, weight="700", fill=TEAL),
        text(62, 249, "Number of transmitted RF pulses generated per second", size=10.5, fill=MUTED),

        f'  <rect x="44" y="278" width="372" height="84" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.3"/>',
        text(62, 302, "Duty Cycle = PRF × PW", size=11.5, weight="700", fill=AMBER, mono=True),
        text(62, 326, "2,000 Hz × 0.05 µs = 2,000 × 0.05×10⁻⁶", size=10.8, fill=INK, mono=True),
        text(62, 348, "= 0.0001  (0.01% ON, 99.99% listening)", size=11, weight="700", fill=AMBER, mono=True),

        # Right panel: Seesaw + small target energy
        panel(456, 72, 400, 314, "PW vs. PRR & Small Targets (8-6A5, 8-6A6)", "Keep magnetron average power safe; maximize echo energy"),
        # Seesaw fulcrum & beam
        f'  <polygon points="656,196 638,220 674,220" fill="{GRID}" stroke="{INK}" stroke-width="1.3"/>',
        f'  <line x1="510" y1="184" x2="802" y2="206" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>',
        f'  <rect x="492" y="144" width="128" height="36" rx="6" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(556, 166, "Wider Pulse Width", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="692" y="164" width="128" height="36" rx="6" fill="{AMBER}" fill-opacity="0.16" stroke="{AMBER}" stroke-width="1.4"/>',
        text(756, 186, "Lower PRR (8-6A6)", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(656, 240, "Inverse Pairing: Wider PW ↔ Lower PRR", size=10.5, weight="600", fill=MUTED, anchor="middle"),

        # Small target detection box
        f'  <rect x="478" y="258" width="356" height="106" rx="7" fill="{TEAL}" fill-opacity="0.09" stroke="{TEAL}" stroke-width="1.5"/>',
        # Tall wide pulse hitting small boat icon
        f'  <path d="M 498 320 L 498 282 L 560 282 L 560 320" fill="{TEAL}" fill-opacity="0.28" stroke="{TEAL}" stroke-width="2"/>',
        text(529, 306, "E = P×PW", size=9.6, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="564" y1="301" x2="606" y2="301" stroke="{TEAL}" stroke-width="2" marker-end="url(#e8k06-arr-teal)"/>',
        text(620, 290, "Small Targets Best Detected By:", size=10.8, weight="700", fill=INK),
        text(620, 310, "Long Pulse Width + High Output Power", size=10.8, weight="700", fill=TEAL),
        text(620, 329, "(8-6A5: Max Pulse Energy = P × PW)", size=9.8, fill=MUTED),
        text(656, 352, "Wooden boats & buoys need more energy per pulse to return a visible blip", size=9.4, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "PRF/PRI Conversions, PW/PRR Pairing & Small-Target Energy",
        "Worked PRF-to-PRI and duty cycle cards paired with inverse PW/PRR seesaw and long-pulse high-power small-target detection illustration.",
        "\n".join(parts),
        marker_prefix="e8k06",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
