"""Generate SVG diagram for Element 8 Key Topic 17: RADAR Synchronizer / Timer / Triggering Section Hub."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt17/synchronizer-timer-hub.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 390
    parts = [
        text(28, 34, "RADAR Synchronizer / Timer / Triggering Section Hub", size=17, weight="700"),
        text(28, 54, "Master clock origin, single-swing blocking oscillator, PRR, range markers, and CRT unblanking (8-17B1–8-17B6)", size=11.2, fill=MUTED),

        panel(24, 72, 832, 238, "Hub-and-Spoke Timing Architecture", "Timer circuit performs ALL THREE output jobs simultaneously (8-17B4: All of the above)"),

        # Central hub
        f'  <rect x="64" y="146" width="290" height="122" rx="10" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="2.2"/>',
        text(209, 174, "TRIGGERING SECTION", size=13, weight="700", fill=AMBER, anchor="middle"),
        text(209, 193, "= Synchronizer = Timer Circuit (8-17B2)", size=10.3, weight="600", fill=INK, anchor="middle"),
        f'  <line x1="88" y1="206" x2="330" y2="206" stroke="{AMBER}" stroke-width="1" opacity="0.5"/>',
        text(209, 226, "Where RADAR Operation Begins (8-17B3)", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        text(209, 245, "Heart: Single-Swing Blocking Oscillator", size=9.6, weight="600", fill=TEAL, anchor="middle"),
        text(209, 259, "(8-17B5 • Sharp timing triggers)", size=8.9, fill=MUTED, anchor="middle"),

        # 3 branch lines
        f'  <path d="M 354 176 L 444 176 L 444 148 L 490 148" fill="none" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8k17-arr-accent)"/>',
        f'  <line x1="354" y1="207" x2="490" y2="207" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e8k17-arr-teal)"/>',
        f'  <path d="M 354 238 L 444 238 L 444 268 L 490 268" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e8k17-arr-amber)"/>',

        # Top branch: Modulator / Magnetron
        f'  <rect x="492" y="122" width="338" height="50" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(512, 144, "1. Modulator / Magnetron", size=11.2, weight="700", fill=ACCENT),
        text(512, 160, "Determines Pulse Repetition Rate (PRR)  •  8-17B1", size=9.6, fill=INK),

        # Middle branch: Range Marker Generator
        f'  <rect x="492" y="182" width="338" height="50" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(512, 204, "2. Range Marker Generator", size=11.2, weight="700", fill=TEAL),
        text(512, 220, "Starts fixed range rings cleanly at range = 0  •  8-17B4", size=9.6, fill=INK),

        # Bottom branch: CRT Display
        f'  <rect x="492" y="242" width="338" height="50" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(512, 264, "3. CRT Display (Indicator)", size=11.2, weight="700", fill=AMBER),
        text(512, 280, "Blanking & unblanking pulses sent to CRT  •  8-17B6", size=9.6, fill=INK),

        # Bottom strip
        f'  <rect x="24" y="324" width="832" height="44" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(440, 350, "Remember:  Timer (Synchronizer) sets PRR (8-17B1)   •   PFN (Artificial Line) sets Pulse Width   •   Unblanking pulses → CRT (8-17B6)", size=10.4, weight="600", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Synchronizer Timer Triggering Section Hub",
        "Hub-and-spoke diagram showing the triggering section (synchronizer/timer) with a single-swing blocking oscillator driving the modulator PRR, range marker generator, and CRT blanking and unblanking pulses.",
        "\n".join(parts),
        marker_prefix="e8k17",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
