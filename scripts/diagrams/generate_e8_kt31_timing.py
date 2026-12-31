"""Generate SVG diagram for Element 8 Key Topic 31: Timing Circuits / Synchronizer."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt31/synchronizer-display-timing.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 390
    parts = [
        text(28, 34, "RADAR Timing Circuit / Synchronizer Distribution", size=17, weight="700"),
        text(28, 54, "Master pulse/square-wave trigger driving transmitter modulator and display sweep drive (independent of antenna resolver) (8-31D1–D6)", size=10.2, fill=MUTED),

        # Top main distribution panel
        panel(24, 72, 832, 186, "Synchronized Signal Paths", "Both transmitter firing and CRT sweep start are locked to the exact same timing pulse"),

        # Left block: Modulator (TX)
        f'  <rect x="52" y="136" width="212" height="92" rx="8" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.8"/>',
        text(158, 160, "Transmitter Modulator", size=12, weight="700", fill=INK, anchor="middle"),
        text(158, 180, "Develops sync pulses for TX", size=9.6, fill=TEAL, anchor="middle"),
        text(158, 196, "Primarily affects modulator", size=9.2, fill=MUTED, anchor="middle"),
        text(158, 214, "(8-31D1, D4) · Sets PRF", size=9.2, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Center block: Timing Circuit / Synchronizer
        f'  <rect x="330" y="128" width="220" height="108" rx="8" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(440, 152, "Timing Circuit", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(440, 169, "= Synchronizer (8-31D2)", size=10.2, weight="700", fill=INK, anchor="middle"),
        # Pulse / square wave icon inside center box
        f'  <polyline points="366,204 382,204 382,184 406,184 406,204 434,204 434,184 458,184 458,204 486,204 486,184 510,184 510,204 516,204" fill="none" stroke="{AMBER}" stroke-width="2.2"/>',
        text(440, 223, "Pulse or Square Wave (8-31D5)", size=9.3, weight="700", fill=AMBER, anchor="middle"),

        # Right block: Sweep Drive (Display)
        f'  <rect x="616" y="136" width="212" height="92" rx="8" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.8"/>',
        text(722, 160, "Display Sweep Drive", size=12, weight="700", fill=INK, anchor="middle"),
        text(722, 180, "Initiated by Synchronizer", size=9.6, fill=TEAL, anchor="middle"),
        text(722, 196, "Starts CRT beam at range = 0", size=9.2, fill=MUTED, anchor="middle"),
        text(722, 214, "(8-31D6)", size=9.2, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Arrows from center to left & right
        f'  <line x1="330" y1="182" x2="269" y2="182" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8d31-arr-accent)"/>',
        text(299, 173, "TX Sync", size=8.8, weight="700", fill=ACCENT, anchor="middle"),
        f'  <line x1="550" y1="182" x2="611" y2="182" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8d31-arr-accent)"/>',
        text(580, 173, "Trigger", size=8.8, weight="700", fill=ACCENT, anchor="middle"),

        # Red separation line
        f'  <line x1="32" y1="274" x2="848" y2="274" stroke="{RED}" stroke-width="2" stroke-dasharray="8,5"/>',
        f'  <rect x="330" y="263" width="220" height="22" rx="11" fill="{RED}" stroke="{RED}" stroke-width="1"/>',
        text(440, 278, "NOT CONNECTED TO TIMING", size=9.2, weight="700", fill="#ffffff", anchor="middle"),

        # Isolated bottom block: Antenna Resolver
        f'  <rect x="130" y="298" width="620" height="72" rx="8" fill="{RED}" fill-opacity="0.06" stroke="{RED}" stroke-width="1.6"/>',
        # Simple spinning antenna icon
        f'  <line x1="210" y1="354" x2="210" y2="328" stroke="{INK}" stroke-width="2.5"/>',
        f'  <line x1="176" y1="328" x2="244" y2="328" stroke="{AMBER}" stroke-width="3.5" stroke-linecap="round"/>',
        f'  <path d="M 190 318 A 22 10 0 0 1 230 318" fill="none" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#e8d31-arr-amber)"/>',
        text(276, 326, "Antenna Mast Scanner & Resolver Output (8-31D3)", size=12, weight="700", fill=RED),
        text(276, 346, "Independent mechanical rotation — NOT affected by timing / synchronizer circuit.", size=10.2, fill=INK),
        text(276, 362, "Provides azimuth angle (sin θ / cos θ), not pulse repetition timing.", size=9.3, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "RADAR Timing / Synchronizer Signals",
        "Schematic showing the timing circuit (synchronizer) outputting a pulse or square wave to both the transmitter modulator and display sweep drive, separated from the independent antenna resolver.",
        "\n".join(parts),
        marker_prefix="e8d31",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
