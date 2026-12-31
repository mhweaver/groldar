"""Generate SVG diagram for Element 3 Key Topic 45: IF Filter Bandwidth Matching."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt45" / "if-bandwidth-matching.svg"


def build() -> str:
    w, h = 920, 390
    parts = [
        text(24, 34, "IF Filter Bandwidths by Modulation Mode & SAW Filters", size=17, weight="700"),
        text(24, 54, "Match the IF passband to be just slightly wider than the desired signal's occupied bandwidth (3-45F5, 3-45F6).", size=12, fill=MUTED),

        panel(24, 72, 872, 232, "1. Nested IF Passband Comparison (Centered on f_IF)", "Drawn to relative horizontal scale: SSB 2.4 kHz, AM 10 kHz, Wideband FM 15 kHz"),

        # Baseline
        f'<line x1="80" y1="262" x2="840" y2="262" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="460" y1="128" x2="460" y2="268" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4,4"/>',
        text(460, 286, "f_IF (Center Frequency)", size=11, fill=MUTED, anchor="middle", mono=True),

        # Wideband FM 15 kHz (outer amber)
        f'<path d="M 140 262 L 195 142 L 725 142 L 780 262" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="2.4"/>',
        text(460, 134, "15 kHz — Wideband FM Voice (3-45F1)", size=12, weight="700", fill=AMBER, anchor="middle"),

        # AM 10 kHz (middle accent)
        f'<path d="M 250 262 L 295 178 L 625 178 L 670 262" fill="{ACCENT}" fill-opacity="0.13" stroke="{ACCENT}" stroke-width="2.4"/>',
        text(460, 170, "10 kHz — Double-Sideband AM (3-45F4)", size=12, weight="700", fill=ACCENT, anchor="middle"),

        # SSB 2.4 kHz (inner teal)
        f'<path d="M 404 262 L 420 218 L 500 218 L 516 262" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="2.6"/>',
        text(460, 210, "2.4 kHz — SSB Voice (3-45F3)", size=11.5, weight="700", fill=TEAL, anchor="middle"),

        # Left/right rule note
        text(102, 162, "Too wide →", size=10.5, fill=MUTED),
        text(102, 176, "extra noise &", size=10.5, fill=MUTED),
        text(102, 190, "adjacent QRM", size=10.5, fill=MUTED),
        text(768, 162, "← Too narrow", size=10.5, fill=MUTED),
        text(768, 176, "clips sidebands", size=10.5, fill=MUTED),
        text(768, 190, "& distorts audio", size=10.5, fill=MUTED),

        # Bottom summary strip: SAW filter
        panel(24, 318, 872, 56, "2. Surface Acoustic Wave (SAW) Filter (3-45F2)", "Converts RF electrical signals into mechanical surface waves on a piezoelectric substrate for compact, sharp VHF/UHF bandpass selectivity."),
    ]
    return svg_doc(
        w, h,
        "Optimal Receiver IF Filter Bandwidths by Mode",
        "Nested IF filter passband comparison showing 2.4 kHz SSB, 10 kHz AM, and 15 kHz FM bandwidths centered on f_IF, plus a SAW filter summary.",
        "\n".join(parts),
        marker_prefix="e3k45",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
