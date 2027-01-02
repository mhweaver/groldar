"""Generate SVG diagram for Element 1 Key Topic 24: NAVTEX Day/Night Propagation & ZCZC Header."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt24" / "navtex-propagation-and-header.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 340
    parts = [
        text(28, 34, "NAVTEX 518 kHz Propagation & Message Header Anatomy", size=17, weight="700"),
        text(28, 54, "Daytime ground-wave footprint (200–400 NM) vs. nighttime sky-wave extension after D-layer dissipation", size=11, fill=MUTED),

        # Left panel: Day vs Night propagation
        panel(24, 72, 488, 244, "1. Day vs. Night Propagation on 518 kHz", "Coastal transmitters share scheduled time slots to avoid night interference"),

        # Curved Earth sea line
        f'  <path d="M 48 258 Q 268 232 488 258" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>',
        # TX tower on left
        f'  <line x1="76" y1="254" x2="76" y2="210" stroke="{CORE_STROKE}" stroke-width="2.4"/>',
        text(76, 274, "TX", size=9.6, weight="700", fill=INK, anchor="middle"),

        # D-layer band (daytime absorbs skywave)
        f'  <path d="M 62 178 Q 268 156 474 178" fill="none" stroke="{AMBER}" stroke-width="6" stroke-opacity="0.32"/>',
        text(165, 162, "D-layer (daytime: absorbs sky wave)", size=9.4, weight="600", fill=AMBER, anchor="middle"),

        # Ground wave arc
        f'  <path d="M 76 226 Q 175 212 276 244" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e1k24-arr-teal)"/>',
        text(220, 224, "Ground wave: ~200–400 NM", size=9.6, weight="700", fill=TEAL, anchor="middle"),

        # Higher E/F layer night bounce
        f'  <path d="M 62 134 Q 268 112 474 134" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="6,4"/>',
        text(364, 118, "Night: D-layer vanishes → sky-wave skip", size=9.4, weight="600", fill=ACCENT, anchor="middle"),
        f'  <path d="M 76 212 Q 270 112 456 248" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#e1k24-arr-accent)"/>',
        text(456, 274, "Far beyond", size=9.2, fill=ACCENT, anchor="middle"),
        text(456, 286, "horizon", size=9.2, fill=ACCENT, anchor="middle"),
        text(276, 298, "Max range occurs in the middle of the night", size=9.8, weight="600", fill=INK, anchor="middle"),

        # Right panel: ZCZC Header Anatomy
        panel(528, 72, 328, 244, "2. Four-Character Header (ZCZC B1B2B3B4)", "Example: ZCZC GA14"),

        f'  <rect x="556" y="138" width="54" height="44" rx="6" fill="{CORE}" fill-opacity="0.25" stroke="{CORE_STROKE}" stroke-width="1.4"/>',
        text(583, 166, "ZCZC", size=12, weight="700", fill=INK, anchor="middle", mono=True),

        f'  <rect x="622" y="138" width="46" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(645, 167, "G", size=18, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(645, 198, "B1", size=9.5, weight="700", fill=ACCENT, anchor="middle", mono=True),

        f'  <rect x="678" y="138" width="46" height="44" rx="6" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.6"/>',
        text(701, 167, "A", size=18, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(701, 198, "B2", size=9.5, weight="700", fill=TEAL, anchor="middle", mono=True),

        f'  <rect x="734" y="138" width="90" height="44" rx="6" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.6"/>',
        text(779, 167, "14", size=18, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(779, 198, "B3 B4", size=9.5, weight="700", fill=AMBER, anchor="middle", mono=True),

        text(556, 226, "B1 — Transmitting station ID (filterable)", size=10, fill=ACCENT),
        text(556, 247, "B2 — Subject category (A, B, D, L mandatory)", size=10, fill=TEAL),
        text(556, 268, "B3B4 — Serial number (00–99; skips dupes)", size=10, fill=AMBER),
        text(556, 294, "Note: 518 kHz = English · 490 kHz = national", size=9.4, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "NAVTEX 518 kHz Propagation and Header Anatomy",
        "Comparison of daytime ground-wave NAVTEX coverage (200 to 400 NM) and nighttime sky-wave extension when D-layer absorption vanishes, alongside the 4-character ZCZC B1B2B3B4 header structure.",
        "\n".join(parts),
        marker_prefix="e1k24",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
