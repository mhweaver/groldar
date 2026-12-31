"""Generate SVG diagram for Element 8 Key Topic 46: Equipment Faults-3."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt46/mixer-crystal-and-weak-magnet-faults.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Microwave Bench Faults: Mixer Crystal & Magnetron Magnet", size=17, weight="700"),
        text(28, 54, "Silicon crystal ohmmeter check, TR pair swap, weak external magnet overcurrent, and missing small targets (8-46F1–F6)", size=10.5, fill=MUTED),

        # Top Left: Silicon Crystal Diode Check
        panel(24, 72, 416, 154, "1. Crystal Diode Check & TR Swap (8-46F1, F2)", "Always verify front-to-back ratio with ohmmeter"),
        f'  <rect x="44" y="128" width="178" height="44" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.4"/>',
        text(133, 146, "GOOD Crystal (8-46F1)", size=9.6, weight="700", fill=TEAL, anchor="middle"),
        text(133, 162, "Low R fwd / High R rev", size=9.2, fill=INK, anchor="middle"),
        f'  <rect x="236" y="128" width="186" height="44" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.4"/>',
        text(329, 146, "BAD Crystal (8-46F2)", size=9.6, weight="700", fill=RED, anchor="middle"),
        text(329, 162, "Shorted or open both ways", size=9.2, fill=INK, anchor="middle"),
        text(232, 200, "Bad crystal? Replace BOTH Crystal + TR Tube!", size=9.8, weight="700", fill=RED, anchor="middle"),

        # Top Right: Zero Mixer Current
        panel(460, 72, 416, 154, "2. Zero Mixer Crystal Current (8-46F6)", "No LO drive or open crystal path"),
        f'  <circle cx="528" cy="162" r="34" fill="{SURFACE}" stroke="{RED}" stroke-width="2"/>',
        f'  <line x1="528" y1="162" x2="504" y2="176" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>',
        text(528, 184, "0 mA", size=9, weight="700", fill=RED, anchor="middle", mono=True),
        text(582, 142, "Check These Causes:", size=9.6, weight="700", fill=INK),
        text(582, 162, "• Defective local oscillator (LO)", size=9.4, fill=MUTED),
        text(582, 180, "• Open/bad mixer crystal diode", size=9.4, fill=MUTED),
        text(582, 198, "• Faulty crystal current meter / path", size=9.4, fill=MUTED),

        # Bottom Left: Weak External Magnet
        panel(24, 240, 416, 154, "3. Weak External Magnet (8-46F3, F5)", "Electrons crash straight into anode instead of spiraling"),
        f'  <rect x="44" y="294" width="126" height="82" rx="6" fill="{CORE}" fill-opacity="0.22" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        f'  <circle cx="107" cy="335" r="26" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <circle cx="107" cy="335" r="7" fill="{AMBER}"/>',
        f'  <line x1="107" y1="328" x2="107" y2="309" stroke="{RED}" stroke-width="2.2" marker-end="url(#e8e46-arr-red)"/>',
        text(188, 314, "Magnetron Current: HIGH ↑", size=10.2, weight="700", fill=RED),
        text(188, 334, "RF Output Power: LOW ↓", size=10.2, weight="700", fill=AMBER),
        text(188, 358, "= Weakening / Defective", size=9.6, weight="700", fill=INK),
        text(188, 372, "External Magnetic Field", size=9.6, weight="700", fill=INK),

        # Bottom Right: Missing Small Targets
        panel(460, 240, 416, 154, "4. Missing Small / Weak Targets (8-46F4)", "System sensitivity troubleshooting triad"),
        f'  <rect x="484" y="308" width="108" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(538, 334, "Magnetron", size=10, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="614" y="308" width="108" height="44" rx="6" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.3"/>',
        text(668, 334, "IF Amplifier", size=10, weight="700", fill=TEAL, anchor="middle"),
        f'  <rect x="744" y="308" width="108" height="44" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.3"/>',
        text(798, 334, "RX Tuning", size=10, weight="700", fill=AMBER, anchor="middle"),
        text(668, 376, "All three govern small-target sensitivity (8-46F4)", size=9.4, weight="600", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Microwave Bench Faults: Mixer Crystal and Weak Magnetron Magnet",
        "Four-panel troubleshooting chart for silicon crystal diode checking, TR pair replacement, zero mixer current causes, weak magnetron magnet overcurrent, and missing small targets.",
        "\n".join(parts),
        marker_prefix="e8e46",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
