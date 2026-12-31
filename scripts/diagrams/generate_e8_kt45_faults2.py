"""Generate SVG diagram for Element 8 Key Topic 45: Equipment Faults-2."""

from pathlib import Path
from style import ACCENT, AMBER, CORE_STROKE, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt45/afc-spoking-tr-and-range-error.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "RADAR Faults-2 Matrix: AFC, Spoking, TR & Range Error", size=17, weight="700"),
        text(28, 54, "Non-schematic diagnostics for Key Topic 45 (8-45F2, F3, F5, F6) — see Fig. 8F12 above for DAC faults (8-45F1, F4)", size=10.5, fill=MUTED),

        # Top Left: Defective AFC Crystal
        panel(24, 72, 416, 154, "1. Defective AFC Crystal (8-45F2)", "Receiver local oscillator drifts off frequency"),
        f'  <circle cx="96" cy="162" r="40" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        f'  <path d="M 96 162 L 96 122 A 40 40 0 0 1 124 134 Z" fill="{AMBER}" fill-opacity="0.85"/>',
        f'  <path d="M 96 162 L 130 182 A 40 40 0 0 1 102 202 Z" fill="{AMBER}" fill-opacity="0.85"/>',
        f'  <path d="M 96 162 L 64 186 A 40 40 0 0 1 60 144 Z" fill="{AMBER}" fill-opacity="0.85"/>',
        text(156, 150, "Symptom on PPI:", size=9.6, weight="700", fill=AMBER),
        text(156, 168, "Bright Flashing", size=11, weight="700", fill=INK),
        text(156, 184, "Pie Sections", size=11, weight="700", fill=INK),
        text(156, 202, "AFC crystal fails to lock LO", size=9.2, fill=MUTED),

        # Top Right: Spoking / Nearby Ship Interference
        panel(460, 72, 416, 154, "2. Solid Video Sectors / Spoking (8-45F3)", "Radial interference spokes radiating from center"),
        f'  <circle cx="532" cy="162" r="40" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        *[
            f'  <line x1="532" y1="162" x2="{532 + dx}" y2="{162 + dy}" stroke="{TEAL}" stroke-width="2" stroke-dasharray="6,3"/>'
            for dx, dy in [(36, -12), (24, 30), (-34, -18), (-20, 32)]
        ],
        text(592, 150, "First Thing to Check:", size=9.6, weight="700", fill=TEAL),
        text(592, 168, "Interference From", size=11, weight="700", fill=INK),
        text(592, 184, "Nearby Ships", size=11, weight="700", fill=INK),
        text(592, 202, "(running same radar band)", size=9.2, fill=MUTED),

        # Bottom Left: TR Tube Malfunction
        panel(24, 240, 416, 154, "3. TR Tube Malfunction (8-45F5)", "Duplexer fails to isolate receiver during TX pulse"),
        f'  <rect x="46" y="304" width="84" height="36" rx="5" fill="{RED}" fill-opacity="0.16" stroke="{RED}" stroke-width="1.5"/>',
        text(88, 326, "TX Pulse", size=9.8, weight="700", fill=RED, anchor="middle"),
        f'  <line x1="130" y1="322" x2="174" y2="322" stroke="{RED}" stroke-width="2.4" marker-end="url(#e8e45-arr-red)"/>',
        text(152, 314, "Leak!", size=8.8, weight="700", fill=RED, anchor="middle"),
        f'  <rect x="180" y="304" width="84" height="36" rx="5" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.5"/>',
        text(222, 326, "RX Mixer", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        text(280, 316, "Result:", size=9.6, weight="700", fill=RED),
        text(280, 333, "The Receiver", size=10.5, weight="700", fill=INK),
        text(280, 349, "Might Be Damaged", size=10.5, weight="700", fill=INK),

        # Bottom Right: Lighthouse Distance Error
        panel(460, 240, 416, 154, "4. Lighthouse Distance Error (8-45F6)", "Known landmark plotted at wrong range vs. rings"),
        f'  <circle cx="532" cy="330" r="40" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        f'  <circle cx="532" cy="330" r="24" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <circle cx="532" cy="330" r="12" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <circle cx="556" cy="316" r="4" fill="{RED}"/>',
        text(592, 316, "Suspect Circuit:", size=9.6, weight="700", fill=ACCENT),
        text(592, 334, "Range Ring", size=11, weight="700", fill=INK),
        text(592, 350, "Oscillator", size=11, weight="700", fill=INK),
        text(592, 368, "(calibrates fixed range spacing)", size=9.2, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "RADAR Faults-2 Diagnostic Matrix",
        "Two-by-two matrix showing defective AFC crystal bright pie sections, nearby-ship spoking interference, TR malfunction receiver damage, and range-ring oscillator distance errors.",
        "\n".join(parts),
        marker_prefix="e8e45",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
