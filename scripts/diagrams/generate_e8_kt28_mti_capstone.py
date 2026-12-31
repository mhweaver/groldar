"""Generate SVG diagram for Element 8 Key Topic 28: MTI Filter, Glint, TR Cell & AFC Attenuator."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt28/mti-glint-tr-and-afc-attenuator.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "Receiving Systems Capstone: MTI, Glint & Front-End Review", size=17, weight="700"),
        text(28, 54, "MTI moving-target Doppler cancellation, glint fault (8-28C2, C4, C6), discriminator, attenuator & TR cell (8-28C1, C3, C5)", size=10.8, fill=MUTED),

        # Top panel: MTI Filter
        panel(24, 72, 832, 166, "MTI — Moving Target Indicator Filter (8-28C2, C4, C6)", "Subtracts stationary echoes pulse-to-pulse so ONLY moving targets appear on the display"),

        f'  <rect x="44" y="132" width="194" height="60" rx="7" fill="{SURFACE}" stroke="{MUTED}" stroke-width="1.6"/>',
        text(141, 155, "Raw Radar Echoes", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(141, 173, "Bridge/Land + Moving Ship", size=9.2, fill=MUTED, anchor="middle"),
        f'  <line x1="238" y1="162" x2="282" y2="162" stroke="{ACCENT}" stroke-width="1.9" marker-end="url(#e8k28-arr-accent)"/>',

        f'  <rect x="286" y="128" width="276" height="68" rx="7" fill="{ACCENT}" fill-opacity="0.09" stroke="{ACCENT}" stroke-width="2.0"/>',
        text(424, 152, "MTI Doppler Cancellation Filter", size=11.4, weight="700", fill=ACCENT, anchor="middle"),
        text(424, 170, "Stationary Clutter → Cancelled (0)", size=9.4, fill=INK, anchor="middle"),
        text(424, 185, "8-28C2, 8-28C6", size=8.9, weight="600", fill=ACCENT, anchor="middle"),

        f'  <line x1="562" y1="162" x2="606" y2="162" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#e8k28-arr-teal)"/>',

        f'  <rect x="610" y="132" width="224" height="60" rx="7" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.8"/>',
        text(722, 155, "Display Output", size=10.8, weight="700", fill=TEAL, anchor="middle"),
        text(722, 173, "ONLY Moving Targets!", size=9.8, weight="700", fill=INK, anchor="middle"),

        # Red fault banner
        f'  <rect x="210" y="204" width="460" height="24" rx="5" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.3"/>',
        text(440, 220, "Faulty MTI Filter → \"Glint\" (clutter shifting with each pulse — 8-28C4)", size=9.4, weight="700", fill=RED, anchor="middle"),

        # Bottom 3-Card Front-End Summary
        panel(24, 254, 832, 130, "Front-End Review Summary (8-28C1, C3, C5)", "Three high-yield receiver front-end facts tying back to Fig. 8A1"),

        f'  <rect x="44" y="308" width="252" height="62" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        text(170, 329, "Discriminator (8-28C1)", size=10.8, weight="700", fill=AMBER, anchor="middle"),
        text(170, 347, "Generates corrective voltage to", size=9.2, fill=INK, anchor="middle"),
        text(170, 360, "control klystron LO frequency", size=9.2, fill=MUTED, anchor="middle"),

        f'  <rect x="314" y="308" width="252" height="62" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.7"/>',
        text(440, 329, "RF Attenuator (8-28C3)", size=10.8, weight="700", fill=ACCENT, anchor="middle"),
        text(440, 347, "Located between Magnetron", size=9.2, fill=INK, anchor="middle"),
        text(440, 360, "and AFC section (Fig. 8A1 Blk 47)", size=9.2, fill=MUTED, anchor="middle"),

        f'  <rect x="584" y="308" width="252" height="62" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        text(710, 329, "Ion-Discharge TR Cell (8-28C5)", size=10.8, weight="700", fill=TEAL, anchor="middle"),
        text(710, 347, "Protects receiver mixer diode", size=9.2, fill=INK, anchor="middle"),
        text(710, 360, "during high-power TX pulse", size=9.2, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "MTI Filter, Glint, Discriminator, Attenuator and TR Cell",
        "Capstone diagram of Element 8 Subelement C showing MTI moving-target Doppler cancellation, glint fault from a bad MTI filter, discriminator LO control, RF attenuator placement, and TR cell mixer protection.",
        "\n".join(parts),
        marker_prefix="e8k28",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
