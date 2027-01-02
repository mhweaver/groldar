"""Generate SVG diagram for Element 8 Key Topic 25: Sensitivity Time Control (STC) & Sea Clutter."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt25/stc-sea-clutter-curve.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "Sensitivity Time Control (STC) & Sea Return Clutter", size=17, weight="700"),
        text(28, 54, "Gain-vs-range curve reducing close-in receiver sensitivity to suppress nearby wave reflections (8-25C1–C6)", size=10.8, fill=MUTED),

        # Left panel: STC Gain Curve
        panel(24, 72, 414, 312, "STC Receiver Gain vs. Range (8-25C6)", "Low gain right after TX pulse → rises smoothly to 100%"),

        # Axes
        f'  <line x1="74" y1="322" x2="404" y2="322" stroke="{INK}" stroke-width="1.5"/>',
        f'  <line x1="74" y1="150" x2="74" y2="322" stroke="{INK}" stroke-width="1.5"/>',
        # 100% reference line
        f'  <line x1="74" y1="170" x2="404" y2="170" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        text(66, 174, "100%", size=9.0, fill=MUTED, anchor="end", mono=True),
        text(66, 248, "50%", size=9.0, fill=MUTED, anchor="end", mono=True),
        text(66, 322, "0%", size=9.0, fill=MUTED, anchor="end", mono=True),

        # X ticks
        text(74, 340, "0 NM", size=9.0, fill=MUTED, anchor="middle", mono=True),
        text(184, 340, "5 NM", size=9.0, fill=MUTED, anchor="middle", mono=True),
        text(390, 340, "20 NM", size=9.0, fill=MUTED, anchor="middle", mono=True),
        text(240, 358, "Range / Time After Transmitted Pulse", size=9.4, fill=MUTED, anchor="middle"),

        # Exponential STC curve
        f'  <path d="M 74 316 Q 112 204 205 178 T 402 170" fill="none" stroke="{TEAL}" stroke-width="3"/>',
        f'  <rect x="86" y="266" width="136" height="40" rx="5" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.2"/>',
        text(154, 283, "Low Close-In Gain", size=9.2, weight="700", fill=AMBER, anchor="middle"),
        text(154, 297, "Suppresses wave clutter", size=8.4, fill=INK, anchor="middle"),

        text(312, 160, "Full Sensitivity Restored", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        text(240, 375, "Can't reduce sea clutter? Check STC circuit (8-25C4)", size=8.8, weight="600", fill=ACCENT, anchor="middle"),

        # Right panel: Before vs After PPI
        panel(454, 72, 402, 312, "Before vs. After STC on PPI (8-25C1–C5)", "Sea return = reflections from nearby ocean waves (8-25C3)"),

        # Left PPI: STC OFF
        f'  <circle cx="556" cy="236" r="82" fill="{SURFACE}" stroke="{RED}" stroke-width="2.0"/>',
        f'  <circle cx="556" cy="236" r="56" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="556" cy="236" r="28" fill="none" stroke="{GRID}" stroke-width="1"/>',
        # Clutter cloud near center
        f'  <circle cx="556" cy="236" r="36" fill="{RED}" fill-opacity="0.22"/>',
        f'  <circle cx="556" cy="236" r="22" fill="{RED}" fill-opacity="0.30"/>',
        # Speckles
        f'  <circle cx="540" cy="222" r="2.2" fill="{RED}"/><circle cx="570" cy="226" r="2.5" fill="{RED}"/>',
        f'  <circle cx="552" cy="252" r="2.4" fill="{RED}"/><circle cx="566" cy="248" r="2.0" fill="{RED}"/>',
        f'  <circle cx="546" cy="240" r="2.3" fill="{RED}"/><circle cx="560" cy="216" r="2.1" fill="{RED}"/>',
        # Distant ship blip
        f'  <circle cx="606" cy="196" r="4" fill="{ACCENT}"/>',
        text(556, 144, "STC OFF / Faulty", size=10.4, weight="700", fill=RED, anchor="middle"),
        text(556, 338, "Dense clutter masks", size=9.0, fill=RED, anchor="middle"),
        text(556, 352, "nearby boat/buoy", size=9.0, fill=MUTED, anchor="middle"),

        # Right PPI: STC ON
        f'  <circle cx="754" cy="236" r="82" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.0"/>',
        f'  <circle cx="754" cy="236" r="56" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="754" cy="236" r="28" fill="none" stroke="{GRID}" stroke-width="1"/>',
        # Center own-ship dot
        f'  <circle cx="754" cy="236" r="2.5" fill="{INK}"/>',
        # Clean nearby buoy blip revealed
        f'  <circle cx="736" cy="222" r="4.2" fill="{TEAL}"/>',
        # Distant ship blip preserved
        f'  <circle cx="804" cy="196" r="4" fill="{ACCENT}"/>',
        text(754, 144, "STC ON (Properly Set)", size=10.4, weight="700", fill=TEAL, anchor="middle"),
        text(754, 338, "Center cleared; near & far", size=9.0, fill=TEAL, anchor="middle"),
        text(754, 352, "targets remain sharp", size=9.0, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Sensitivity Time Control Gain Curve and PPI Comparison",
        "Plot of STC receiver sensitivity rising smoothly from near zero at 0 NM to 100% at distance, paired with side-by-side PPI scopes showing sea clutter suppression.",
        "\n".join(parts),
        marker_prefix="e8k25",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
