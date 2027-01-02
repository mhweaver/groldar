"""Generate SVG diagram for Element 3 Key Topic 100: Station & Shop Safety Steps."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt100/lightning-gfi-and-shop-safety.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "Station & Workshop Safety Steps", size=17, weight="700"),
        text(28, 54, "Lightning grounding, shorted-stub protector, GFI outlet, eye protection, and electrical fire (3-100Q1–3-100Q6)", size=11.5, fill=MUTED),
        # TL: Lightning ground bends
        panel(24, 72, 396, 168, "Lightning Ground Routing (3-100Q1, Q2)", "No device protects against a direct lightning strike"),
        f'  <path d="M 76 130 L 76 184 L 154 184" fill="none" stroke="{RED}" stroke-width="3"/>',
        text(114, 152, "✗ Sharp 90°", size=11, weight="700", fill=RED, anchor="middle"),
        text(114, 167, "High inductance", size=9.8, fill=MUTED, anchor="middle"),
        f'  <path d="M 244 130 L 244 150 Q 244 184 284 184 L 352 184" fill="none" stroke="{TEAL}" stroke-width="3"/>',
        text(312, 152, "✓ Sweeping Curve", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(312, 167, "Smooth path to earth", size=9.8, fill=MUTED, anchor="middle"),
        text(222, 218, "Avoid sharp bends in ground leads (3-100Q2)", size=10.5, weight="700", fill=INK, anchor="middle"),

        # TR: Shorted-stub lightning protector
        panel(440, 72, 396, 168, "Quarter-Wave Shorted Stub (3-100Q5)", "DC/lightning shorted to ground; RF passes on-band"),
        f'  <line x1="478" y1="154" x2="796" y2="154" stroke="{ACCENT}" stroke-width="3"/>',
        f'  <line x1="638" y1="154" x2="638" y2="196" stroke="{TEAL}" stroke-width="3"/>',
        f'  <line x1="622" y1="196" x2="654" y2="196" stroke="{TEAL}" stroke-width="2.5"/>',
        f'  <line x1="628" y1="202" x2="648" y2="202" stroke="{TEAL}" stroke-width="2"/>',
        text(548, 142, "RF In (Coax)", size=10.5, weight="600", fill=ACCENT, anchor="middle"),
        text(728, 142, "To Radio", size=10.5, weight="600", fill=ACCENT, anchor="middle"),
        text(704, 182, "λ/4 Grounded Stub", size=10.5, weight="700", fill=TEAL),
        text(638, 224, "Effective only over its tuned frequency band", size=10.5, weight="700", fill=AMBER, anchor="middle"),

        # BL: GFI
        panel(24, 256, 396, 160, "GFI Electrical Socket (3-100Q6)", "Ground Fault Interrupter prevents lethal shock"),
        f'  <rect x="64" y="314" width="110" height="72" rx="8" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(119, 340, "GFCI", size=14, weight="700", fill=TEAL, anchor="middle"),
        text(119, 358, "TEST / RESET", size=9.8, weight="600", fill=MUTED, anchor="middle", mono=True),
        text(119, 374, "120 V AC", size=9.8, fill=INK, anchor="middle"),
        text(196, 336, "Senses tiny ground-path", size=11, weight="700", fill=INK),
        text(196, 354, "leakage current (~5 mA)", size=11, fill=MUTED),
        text(196, 374, "and shuts circuit down", size=11, weight="700", fill=TEAL),

        # BR: Eye protection + Class C fire
        panel(440, 256, 396, 160, "Eye Protection & Electrical Fires (3-100Q3, Q4)", "Workshop PPE and non-conductive fire suppression"),
        f'  <rect x="462" y="312" width="170" height="74" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(547, 336, "Power Drill PPE", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(547, 355, "ALWAYS wear", size=10.8, fill=INK, anchor="middle"),
        text(547, 372, "Eye Protection (Q3)", size=10.8, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="646" y="312" width="170" height="74" rx="7" fill="{SURFACE}" stroke="{RED}" stroke-width="1.6"/>',
        text(731, 336, "Electrical Fire", size=11.5, weight="700", fill=RED, anchor="middle"),
        text(731, 355, "Class C / CO₂ agent", size=10.5, fill=INK, anchor="middle"),
        text(731, 372, "Class C / CO₂ (FE30 erratum, Q4)", size=9.8, weight="600", fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Station and Workshop Safety Steps",
        "2x2 diagram showing sweeping ground bends, quarter-wave shorted-stub lightning protector, GFCI outlet shock protection, eye protection, and electrical fire extinguishers.",
        "\n".join(parts),
        marker_prefix="e3k100",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
