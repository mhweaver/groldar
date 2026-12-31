"""Generate SVG diagram for Element 3 Key Topic 61: Battery Runtime & Internal Resistance."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt61" / "battery-runtime-and-internal-r.svg"


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "Battery Runtime Budget & Internal Resistance Equivalent Circuit", size=17, weight="700"),
        text(24, 54, "Divide stored watt-hours by total load watts for runtime; always add R_int in series with the external load (3-61I1–3-61I6).", size=12, fill=MUTED),

        # Left panel: Runtime Budget
        panel(24, 72, 430, 314, "1. Emergency Runtime Budget (3-61I1, I3, I4, I6)", "Hours = (V × Ah) ÷ Total Load Watts"),

        f'  <rect x="44" y="128" width="390" height="54" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(239, 152, "Runtime (hrs) = (V × Ah) / (P₁ + P₂)", size=14.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(239, 171, "Convert decimal hours × 60 = minutes", size=10.5, fill=MUTED, anchor="middle"),

        # Mini summary table
        f'  <rect x="44" y="198" width="390" height="168" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <rect x="44" y="198" width="390" height="30" rx="6" fill="{BG}"/>',
        text(60, 217, "Question", size=10.5, weight="700", fill=INK),
        text(146, 217, "Stored Wh", size=10.5, weight="700", fill=INK),
        text(248, 217, "Load W", size=10.5, weight="700", fill=INK),
        text(334, 217, "Runtime", size=10.5, weight="700", fill=TEAL),

        text(60, 250, "3-61I1", size=11, weight="600", fill=ACCENT, mono=True),
        text(146, 250, "693 Wh", size=11, fill=INK, mono=True),
        text(248, 250, "375 W", size=11, fill=INK, mono=True),
        text(334, 250, "1.8 hrs", size=11, weight="700", fill=TEAL, mono=True),
        f'  <line x1="56" y1="262" x2="422" y2="262" stroke="{GRID}" stroke-width="1"/>',

        text(60, 284, "3-61I3", size=11, weight="600", fill=ACCENT, mono=True),
        text(146, 284, "630 Wh", size=11, fill=INK, mono=True),
        text(248, 284, "365 W", size=11, fill=INK, mono=True),
        text(334, 284, "1 h 43 m", size=11, weight="700", fill=TEAL, mono=True),
        f'  <line x1="56" y1="296" x2="422" y2="296" stroke="{GRID}" stroke-width="1"/>',

        text(60, 318, "3-61I4", size=11, weight="600", fill=ACCENT, mono=True),
        text(146, 318, "600 Wh", size=11, fill=INK, mono=True),
        text(248, 318, "400 W", size=11, fill=INK, mono=True),
        text(334, 318, "1.5 hrs", size=11, weight="700", fill=TEAL, mono=True),
        f'  <line x1="56" y1="330" x2="422" y2="330" stroke="{GRID}" stroke-width="1"/>',

        text(60, 352, "3-61I6", size=11, weight="600", fill=ACCENT, mono=True),
        text(146, 352, "100.8 Wh", size=11, fill=INK, mono=True),
        text(248, 352, "350 W", size=11, fill=INK, mono=True),
        text(334, 352, "17 min", size=11, weight="700", fill=TEAL, mono=True),

        # Right panel: Internal Resistance Equivalent Circuit
        panel(470, 72, 426, 314, "2. Internal Resistance Circuit (3-61I2, I5)", "R_int sits in series with external parallel load"),

        # Dashed box for Real Battery
        f'  <rect x="492" y="138" width="210" height="156" rx="8" fill="{BG}" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="6,4"/>',
        text(597, 157, "Real 6 V Battery", size=11.5, weight="700", fill=AMBER, anchor="middle"),

        # Ideal 6V cell
        f'  <rect x="514" y="188" width="70" height="62" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(549, 215, "6 V", size=14, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(549, 234, "Ideal", size=10, fill=MUTED, anchor="middle"),

        # Wire to R_int
        f'  <line x1="549" y1="188" x2="549" y2="174" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="549" y1="174" x2="604" y2="174" stroke="{INK}" stroke-width="1.8"/>',
        f'  <rect x="604" y="162" width="76" height="24" rx="4" fill="{SURFACE}" stroke="{RED}" stroke-width="1.6"/>',
        text(642, 178, "R_int=1.2Ω", size=10, weight="700", fill=RED, anchor="middle", mono=True),

        # Top & bottom wires out to parallel bulbs
        f'  <line x1="680" y1="174" x2="830" y2="174" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="549" y1="250" x2="549" y2="274" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="549" y1="274" x2="830" y2="274" stroke="{INK}" stroke-width="1.8"/>',

        # Parallel loads 12 || 12
        f'  <line x1="752" y1="174" x2="752" y2="274" stroke="{INK}" stroke-width="1.8"/>',
        f'  <rect x="724" y="206" width="56" height="36" rx="5" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(752, 228, "12 Ω", size=11, weight="700", fill=TEAL, anchor="middle", mono=True),

        f'  <line x1="830" y1="174" x2="830" y2="274" stroke="{INK}" stroke-width="1.8"/>',
        f'  <rect x="802" y="206" width="56" height="36" rx="5" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(830, 228, "12 Ω", size=11, weight="700", fill=TEAL, anchor="middle", mono=True),

        text(791, 165, "12 Ω ‖ 12 Ω = 6 Ω", size=10, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Loop equation box
        f'  <rect x="492" y="310" width="382" height="58" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(683, 333, "R_total = 1.2 + 6.0 = 7.2 Ω", size=12, weight="700", fill=INK, anchor="middle", mono=True),
        text(683, 355, "I = E / (R_int + R_load) = 6 / 7.2 = 0.83 A", size=12, weight="700", fill=ACCENT, anchor="middle", mono=True),
    ]

    return svg_doc(
        w, h,
        "Battery Runtime Formula and Internal Resistance Equivalent Circuit",
        "Battery runtime budget equation with summary table of four exam scenarios alongside an internal resistance equivalent circuit.",
        "\n".join(parts),
        marker_prefix="e3k61",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
