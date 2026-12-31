"""Generate SVG diagram for Element 8 Key Topic 1: Marine RADAR System Architecture."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt01/marine-radar-system-overview.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x: float, y: float, w: float, h: float, title: str, sub: str, stroke: str = ACCENT) -> str:
    return "\n".join([
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.9"/>',
        text(x + w / 2, y + h / 2 - 4, title, size=12, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + h / 2 + 13, sub, size=9.8, fill=MUTED, anchor="middle"),
    ])


def build() -> str:
    w, h = 880, 460
    parts = [
        text(28, 34, "Shipboard Pulse RADAR System Architecture", size=17, weight="700"),
        text(28, 54, "Synchronizer timing, duplexer antenna sharing, peak vs. average power, and range equation (8-1A1–8-1A6)", size=11.5, fill=MUTED),
        panel(24, 72, 832, 240, "Core Block Diagram", "Master timer triggers both the transmitter modulator and the indicator sweep at the PRF"),

        # Top TX row
        box(52, 128, 138, 56, "Modulator", "HV Pulse Gate", ACCENT),
        box(226, 128, 174, 56, "Transmitter", "Peak vs. Avg Power (8-1A3)", ACCENT),
        box(442, 128, 170, 56, "Duplexer (TR/ATR)", "1 Antenna TX/RX (8-1A5)", TEAL),
        box(656, 128, 168, 56, "Rotating Antenna", "Directional SHF Beam", TEAL),

        # TX arrows
        f'  <line x1="190" y1="156" x2="224" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k01-arr-accent)"/>',
        f'  <line x1="400" y1="156" x2="440" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k01-arr-accent)"/>',
        f'  <line x1="612" y1="156" x2="654" y2="156" stroke="{TEAL}" stroke-width="1.8" marker-start="url(#e8k01-arr-teal)" marker-end="url(#e8k01-arr-teal)"/>',

        # RX / Indicator row
        box(442, 224, 170, 56, "Receiver", "Weak Echo Amp/IF", TEAL),
        box(656, 224, 168, 56, "Indicator (PPI)", "Sweep Freq = PRF (8-1A6)", AMBER),
        f'  <line x1="527" y1="184" x2="527" y2="222" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k01-arr-teal)"/>',
        f'  <line x1="612" y1="252" x2="654" y2="252" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k01-arr-teal)"/>',

        # Synchronizer bottom-left/center
        box(122, 224, 240, 56, "Synchronizer (Timer)", "Controls System Timing (8-1A4)", AMBER),
        f'  <path d="M 148 224 L 148 186" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#e8k01-arr-amber)"/>',
        text(156, 208, "TX Trigger (PRF)", size=9.6, weight="600", fill=AMBER),
        f'  <path d="M 362 252 L 420 252 L 420 296 L 740 296 L 740 282" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#e8k01-arr-amber)"/>',
        text(580, 292, "Sweep Trigger = PRF (8-1A6)", size=9.6, weight="600", fill=AMBER, anchor="middle"),

        # Bottom panels: Radar Range Equation + Recovery Time
        panel(24, 328, 536, 110, "Target Echo Size — Radar Range Equation (8-1A1)", "Five physical factors governing returned echo power at the receiver"),
        text(44, 388, "1. TX Power   •   2. Antenna Effective Area   •   3. TX / RX Losses", size=11, weight="600", fill=ACCENT),
        text(44, 412, "4. Target Radar Cross Section (RCS)   •   5. Range to Target (1/R⁴)", size=11, weight="600", fill=TEAL),

        panel(578, 328, 278, 110, "TR Recovery Time (8-1A2)", "What it affects vs. what it does NOT"),
        f'  <rect x="596" y="378" width="242" height="44" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.4"/>',
        text(717, 397, "Affects MINIMUM Range Only", size=11, weight="700", fill=RED, anchor="middle"),
        text(717, 413, "NO Effect on MAX Range", size=10.5, weight="600", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard Pulse RADAR System Architecture",
        "Block diagram of a shipboard pulse radar showing synchronizer timing, modulator, transmitter, duplexer, rotating antenna, receiver, indicator sweep, range equation factors, and recovery time rule.",
        "\n".join(parts),
        marker_prefix="e8k01",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
