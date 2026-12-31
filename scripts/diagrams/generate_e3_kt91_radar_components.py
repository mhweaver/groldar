"""Generate SVG diagram for Element 3 Key Topic 91: Shipboard RADAR Components."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt91/radar-system-components.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 420
    parts = [
        text(28, 34, "Shipboard RADAR Block Architecture", size=17, weight="700"),
        text(28, 54, "Magnetron, ATR box, duplexer/circulator, echo box, synchro bearing link, and DSP (3-91O1–3-91O6)", size=11.5, fill=MUTED),
        panel(24, 72, 812, 324, "Transmit, Receive, Antenna & Display Subsystems", "One rotating antenna handles both high-power TX pulses and faint µV echoes"),
        # Top row: Magnetron -> ATR -> Duplexer -> Antenna
        f'  <rect x="46" y="138" width="150" height="66" rx="7" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(121, 163, "Magnetron", size=12.5, weight="700", fill=RED, anchor="middle"),
        text(121, 180, "TX Output Power", size=10.2, fill=INK, anchor="middle"),
        text(121, 195, "(3-91O6)", size=9.8, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="196" y1="171" x2="232" y2="171" stroke="{RED}" stroke-width="2" marker-end="url(#e3k91-arr-red)"/>',

        f'  <rect x="238" y="138" width="146" height="66" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(311, 163, "ATR Box", size=12.5, weight="700", fill=AMBER, anchor="middle"),
        text(311, 180, "Blocks Echo from TX", size=10.2, fill=INK, anchor="middle"),
        text(311, 195, "(3-91O1)", size=9.8, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="384" y1="171" x2="420" y2="171" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k91-arr-accent)"/>',

        f'  <rect x="426" y="138" width="166" height="66" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(509, 163, "Duplexer / Circulator", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(509, 180, "1 Antenna TX/RX Switch", size=10.2, fill=INK, anchor="middle"),
        text(509, 195, "(3-91O2)", size=9.8, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="592" y1="171" x2="634" y2="171" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k91-arr-accent)"/>',

        f'  <rect x="640" y="138" width="168" height="66" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(724, 163, "Rotating Antenna", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(724, 180, "Slotted Array / Dish", size=10.2, fill=MUTED, anchor="middle"),
        text(724, 195, "+ Echo Box Tap", size=9.8, weight="600", fill=TEAL, anchor="middle"),

        # Echo box off antenna
        f'  <line x1="724" y1="204" x2="724" y2="232" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4,3"/>',
        f'  <rect x="646" y="232" width="156" height="52" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(724, 253, "Echo Box (3-91O3)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(724, 269, "At-Sea Perf. Check", size=10, fill=MUTED, anchor="middle"),

        # Bottom row: Duplexer -> Receiver -> DSP -> PPI
        f'  <line x1="509" y1="204" x2="509" y2="294" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k91-arr-teal)"/>',
        f'  <rect x="426" y="300" width="166" height="66" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(509, 325, "TR / Receiver", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(509, 342, "Protects Mixer & Amplifies", size=10, fill=MUTED, anchor="middle"),
        f'  <line x1="426" y1="333" x2="390" y2="333" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k91-arr-teal)"/>',

        f'  <rect x="238" y="300" width="146" height="66" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(311, 325, "DSP Stage", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(311, 342, "Target Enhancement", size=10.2, fill=INK, anchor="middle"),
        text(311, 357, "(3-91O5)", size=9.8, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="238" y1="333" x2="202" y2="333" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k91-arr-accent)"/>',

        f'  <rect x="46" y="300" width="150" height="66" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(121, 325, "Indicator (PPI)", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(121, 342, "Range & Bearing Display", size=10.2, fill=MUTED, anchor="middle"),

        # Synchro dashed link from antenna down & left to PPI
        f'  <path d="M 672 204 L 672 222 L 121 222 L 121 294" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#e3k91-arr-amber)"/>',
        text(396, 240, "Synchro Link: Antenna Angular Position → Indicator (3-91O4)", size=10.5, weight="700", fill=AMBER, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard RADAR Block Architecture",
        "Block diagram of shipboard radar: magnetron, ATR box, duplexer/circulator, rotating antenna, echo box, synchro bearing link, receiver, DSP, and PPI display.",
        "\n".join(parts),
        marker_prefix="e3k91",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
