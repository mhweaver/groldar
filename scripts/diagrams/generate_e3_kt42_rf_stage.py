"""Generate SVG diagram for Element 3 Key Topic 42: VHF Receiver Front-End & RF Amplifier."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt42" / "receiver-frontend-rf-stage.svg"


def build() -> str:
    w, h = 920, 380
    parts = [
        text(24, 34, "Receiver Front-End Architecture & RF Gain Balance", size=17, weight="700"),
        text(24, 54, "The preselector rejects out-of-band energy; the LNA sets noise figure without overloading the first mixer.", size=12, fill=MUTED),

        # Top panel: Signal chain
        panel(24, 72, 872, 152, "1. Front-End Signal Chain", "Antenna through preselector, GaAsFET LNA, first mixer, and IF strip"),

        # Antenna symbol
        f'<line x1="68" y1="130" x2="68" y2="184" stroke="{INK}" stroke-width="2.2"/>',
        f'<line x1="54" y1="130" x2="68" y2="148" stroke="{INK}" stroke-width="2"/>',
        f'<line x1="82" y1="130" x2="68" y2="148" stroke="{INK}" stroke-width="2"/>',
        text(68, 202, "Antenna", size=11, weight="600", anchor="middle"),
        f'<line x1="68" y1="158" x2="108" y2="158" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k42-arr-accent)"/>',

        # Preselector
        f'<rect x="112" y="128" width="152" height="62" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(188, 150, "Preselector", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(188, 167, "Front-End Selectivity", size=10.5, fill=INK, anchor="middle"),
        text(188, 181, "(3-42F1)", size=10, fill=MUTED, anchor="middle"),
        f'<line x1="264" y1="158" x2="296" y2="158" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k42-arr-accent)"/>',

        # GaAsFET LNA
        f'<rect x="300" y="122" width="208" height="74" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        text(404, 145, "RF Amp / GaAsFET LNA", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(404, 163, "Improves Noise Figure", size=10.5, fill=INK, anchor="middle"),
        text(404, 178, "High Gain • Low Noise Floor", size=10.5, fill=MUTED, anchor="middle"),
        text(404, 191, "(3-42F2, 3-42F5, 3-42F6)", size=9.5, fill=MUTED, anchor="middle"),
        f'<line x1="508" y1="158" x2="540" y2="158" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k42-arr-accent)"/>',

        # First Mixer
        f'<rect x="544" y="128" width="144" height="62" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(616, 150, "First Mixer", size=12.5, weight="700", fill=AMBER, anchor="middle"),
        text(616, 167, "Relatively Noisy Stage", size=10.5, fill=INK, anchor="middle"),
        text(616, 181, "Vulnerable to IMD", size=10, fill=MUTED, anchor="middle"),
        f'<line x1="688" y1="158" x2="720" y2="158" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k42-arr-accent)"/>',

        # IF Strip
        f'<rect x="724" y="128" width="150" height="62" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.8"/>',
        text(799, 150, "IF Strip", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(799, 167, "Provides Bulk of", size=10.5, fill=MUTED, anchor="middle"),
        text(799, 181, "Receiver Gain", size=10.5, fill=MUTED, anchor="middle"),

        # Bottom panel: Gain sweet spot bar
        panel(24, 240, 872, 120, "2. RF Front-End Gain Sweet Spot", "Balance sensitivity against intermodulation distortion (IMD) in the mixer"),

        # Left zone: too little gain
        f'<rect x="44" y="294" width="268" height="46" rx="6" fill="{BG}" stroke="{MUTED}" stroke-width="1.4"/>',
        text(178, 314, "Too Little Gain", size=12, weight="700", fill=MUTED, anchor="middle"),
        text(178, 330, "Weak signals buried in mixer noise", size=10.5, fill=MUTED, anchor="middle"),

        # Center zone: just right
        f'<rect x="322" y="290" width="276" height="54" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.4"/>',
        text(460, 312, "JUST RIGHT (Optimal RF Gain)", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(460, 330, "Enough to overcome mixer noise (3-42F3)", size=10.5, fill=INK, anchor="middle"),

        # Right zone: too much gain
        f'<rect x="608" y="294" width="268" height="46" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.5"/>',
        text(742, 314, "Too Much Gain", size=12, weight="700", fill=RED, anchor="middle"),
        text(742, 330, "Mixer overload & IMD spurs (3-42F4)", size=10.5, fill=RED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "VHF Receiver Front-End Architecture and RF Gain Balance",
        "Signal chain from antenna through preselector, GaAsFET low-noise RF amplifier, first mixer, and IF strip, plus the RF gain sweet spot bar.",
        "\n".join(parts),
        marker_prefix="e3k42",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
