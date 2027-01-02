"""Generate SVG diagram for Element 1 Key Topic 13: Annotated Marine VHF Front Panel."""

from pathlib import Path
from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt13" / "vhf-front-panel-controls.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 350
    parts = [
        text(28, 34, "Annotated Marine VHF-FM Transceiver Front Panel", size=17, weight="700"),
        text(28, 54, "Core controls for harbor power reduction, squelch threshold, channel plan, Dual Watch, Scan, and Channel 16", size=11, fill=MUTED),

        # Radio bezel
        f'  <rect x="200" y="96" width="480" height="172" rx="14" fill="{CORE}" fill-opacity="0.28" stroke="{CORE_STROKE}" stroke-width="2.2"/>',
        # Speaker grille
        *[f'  <line x1="226" y1="{126 + i*10}" x2="316" y2="{126 + i*10}" stroke="{CORE_STROKE}" stroke-width="2.2" stroke-linecap="round"/>' for i in range(9)],
        # LCD Display
        f'  <rect x="338" y="122" width="194" height="68" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(352, 141, "USA   25W / 1W", size=9.2, weight="700", fill=TEAL, mono=True),
        text(435, 174, "CH 16", size=24, weight="700", fill=INK, anchor="middle", mono=True),
        text(520, 141, "DW", size=9.2, weight="700", fill=AMBER, anchor="end", mono=True),

        # Knobs: VOL & SQL
        f'  <circle cx="578" cy="144" r="18" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="2"/>',
        text(578, 177, "VOL", size=9.0, weight="700", fill=INK, anchor="middle"),
        f'  <circle cx="634" cy="144" r="18" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(634, 177, "SQL", size=9.0, weight="700", fill=ACCENT, anchor="middle"),

        # Button row
        f'  <rect x="338" y="210" width="54" height="32" rx="5" fill="{RED}" fill-opacity="0.16" stroke="{RED}" stroke-width="1.5"/>',
        text(365, 230, "16", size=11, weight="700", fill=RED, anchor="middle"),

        f'  <rect x="402" y="210" width="60" height="32" rx="5" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="1.5"/>',
        text(432, 230, "1W/25W", size=9.5, weight="700", fill=TEAL, anchor="middle"),

        f'  <rect x="472" y="210" width="62" height="32" rx="5" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(503, 230, "INT/USA", size=9.5, weight="700", fill=ACCENT, anchor="middle"),

        f'  <rect x="544" y="210" width="50" height="32" rx="5" fill="{AMBER}" fill-opacity="0.16" stroke="{AMBER}" stroke-width="1.5"/>',
        text(569, 230, "DW", size=10, weight="700", fill=AMBER, anchor="middle"),

        f'  <rect x="604" y="210" width="54" height="32" rx="5" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        text(631, 230, "SCAN", size=9.5, weight="700", fill=INK, anchor="middle"),

        # Top callout: SQL
        f'  <line x1="634" y1="126" x2="720" y2="108" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <rect x="702" y="78" width="154" height="44" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(779, 96, "Squelch (SQL)", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(779, 111, "Minimum to mute hiss", size=9.2, fill=INK, anchor="middle"),

        # Left callout: Dedicated Ch 70 note
        f'  <rect x="24" y="132" width="154" height="66" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.3"/>',
        text(101, 152, "Separate DSC RX", size=10, weight="700", fill=RED, anchor="middle"),
        text(101, 168, "Dedicated Ch 70 watch", size=9.2, fill=INK, anchor="middle"),
        text(101, 183, "independent of DW", size=9.2, fill=MUTED, anchor="middle"),

        # Bottom callout boxes
        f'  <rect x="24" y="286" width="198" height="46" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.3"/>',
        text(123, 305, "1W / 25W Power", size=10, weight="700", fill=TEAL, anchor="middle"),
        text(123, 321, "Must reduce to 1 W in port", size=9.2, fill=INK, anchor="middle"),
        f'  <line x1="123" y1="286" x2="432" y2="242" stroke="{TEAL}" stroke-width="1.1" stroke-dasharray="4,3"/>',

        f'  <rect x="236" y="286" width="212" height="46" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(342, 305, "INT / USA Channel Plan", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(342, 321, "Selects U.S. simplex for VTS", size=9.2, fill=INK, anchor="middle"),
        f'  <line x1="342" y1="286" x2="503" y2="242" stroke="{ACCENT}" stroke-width="1.1" stroke-dasharray="4,3"/>',

        f'  <rect x="462" y="286" width="194" height="46" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.3"/>',
        text(559, 305, "Dual Watch (DW)", size=10, weight="700", fill=AMBER, anchor="middle"),
        text(559, 321, "Working ch + samples Ch 16", size=9.2, fill=INK, anchor="middle"),
        f'  <line x1="559" y1="286" x2="569" y2="242" stroke="{AMBER}" stroke-width="1.1" stroke-dasharray="4,3"/>',

        f'  <rect x="670" y="286" width="186" height="46" rx="6" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.3"/>',
        text(763, 305, "SCAN Mode", size=10, weight="700", fill=INK, anchor="middle"),
        text(763, 321, "Steps through selected chs", size=9.2, fill=INK, anchor="middle"),
        f'  <line x1="763" y1="286" x2="631" y2="242" stroke="{CORE_STROKE}" stroke-width="1.1" stroke-dasharray="4,3"/>',
    ]
    return svg_doc(
        w, h,
        "Annotated Marine VHF-FM Transceiver Front Panel",
        "Diagram of a marine VHF front panel highlighting Squelch, 1W/25W power reduction, INT/USA channel-plan selector, Dual Watch, Scan, Channel 16 button, and separate dedicated DSC Channel 70 receiver.",
        "\n".join(parts),
        marker_prefix="e1k13",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
