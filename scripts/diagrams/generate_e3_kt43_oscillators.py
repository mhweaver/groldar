"""Generate SVG diagram for Element 3 Key Topic 43: Oscillator Topologies."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt43" / "three-oscillator-topologies.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Oscillator Feedback Condition & Three Classic Topologies", size=17, weight="700"),
        text(24, 54, "Sustained oscillation requires loop gain ≥ 1 and in-phase (positive) feedback through a frequency-selective tank.", size=12, fill=MUTED),

        # Top banner: Barkhausen loop
        panel(24, 70, 872, 108, "Condition for Oscillation (Positive Feedback Loop — 3-43F5)", "Signals circulate around the loop in phase with unity or greater loop gain"),
        f'<rect x="190" y="122" width="180" height="40" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(280, 146, "Amplifier (Gain ≥ 1)", size=12, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="370" y1="142" x2="498" y2="142" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k43-arr-accent)"/>',
        f'<rect x="502" y="122" width="218" height="40" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(611, 146, "Frequency-Selective Tank", size=12, weight="700", fill=TEAL, anchor="middle"),
        # Return feedback path
        f'<path d="M 720 142 L 774 142 L 774 170 L 146 170 L 146 142 L 186 142" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e3k43-arr-teal)"/>',
        f'<rect x="332" y="160" width="254" height="16" rx="4" fill="{BG}"/>',
        text(459, 172, "In-Phase Positive Feedback (0° / 360°)", size=10.5, weight="700", fill=TEAL, anchor="middle"),

        # Card 1: Colpitts
        panel(24, 194, 278, 206, "1. Colpitts Oscillator", "Capacitive voltage divider (3-43F1, 3-43F4)"),
        # Tank graphic: L on left, C1 & C2 in series on right with tap
        f'<line x1="90" y1="264" x2="216" y2="264" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="90" y1="344" x2="216" y2="344" stroke="{INK}" stroke-width="1.8"/>',
        # Inductor loops
        f'<path d="M 90 264 L 90 280 C 104 280 104 294 90 294 C 104 294 104 308 90 308 C 104 308 104 322 90 322 L 90 344" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(74, 308, "L", size=12, weight="700", fill=ACCENT, anchor="end"),
        # C1
        f'<line x1="216" y1="264" x2="216" y2="282" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="200" y1="282" x2="232" y2="282" stroke="{TEAL}" stroke-width="2.4"/>',
        f'<line x1="200" y1="290" x2="232" y2="290" stroke="{TEAL}" stroke-width="2.4"/>',
        text(240, 290, "C1", size=11, weight="700", fill=TEAL),
        # Mid tap
        f'<line x1="216" y1="290" x2="216" y2="318" stroke="{INK}" stroke-width="1.8"/>',
        f'<circle cx="216" cy="304" r="3.5" fill="{AMBER}"/>',
        f'<line x1="216" y1="304" x2="268" y2="304" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e3k43-arr-amber)"/>',
        text(262, 298, "Tap", size=9.5, weight="700", fill=AMBER, anchor="end"),
        # C2
        f'<line x1="200" y1="318" x2="232" y2="318" stroke="{TEAL}" stroke-width="2.4"/>',
        f'<line x1="200" y1="326" x2="232" y2="326" stroke="{TEAL}" stroke-width="2.4"/>',
        f'<line x1="216" y1="326" x2="216" y2="344" stroke="{INK}" stroke-width="1.8"/>',
        text(240, 326, "C2", size=11, weight="700", fill=TEAL),
        text(163, 372, "Favorite for stable VFOs", size=11.5, weight="600", fill=TEAL, anchor="middle"),
        text(163, 388, "Single L + tapped C1/C2 divider", size=10.5, fill=MUTED, anchor="middle"),

        # Card 2: Hartley
        panel(321, 194, 278, 206, "2. Hartley Oscillator", "Inductive tapped coil (3-43F3)"),
        f'<line x1="398" y1="264" x2="516" y2="264" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="398" y1="344" x2="516" y2="344" stroke="{INK}" stroke-width="1.8"/>',
        # Tapped inductor
        f'<path d="M 398 264 L 398 278 C 412 278 412 292 398 292 C 412 292 412 306 398 306 C 412 306 412 320 398 320 C 412 320 412 334 398 334 L 398 344" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'<circle cx="398" cy="306" r="3.5" fill="{AMBER}"/>',
        f'<line x1="398" y1="306" x2="348" y2="306" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e3k43-arr-amber)"/>',
        text(366, 298, "Tap", size=9.5, weight="700", fill=AMBER, anchor="middle"),
        # Single C
        f'<line x1="516" y1="264" x2="516" y2="300" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="500" y1="300" x2="532" y2="300" stroke="{TEAL}" stroke-width="2.4"/>',
        f'<line x1="500" y1="308" x2="532" y2="308" stroke="{TEAL}" stroke-width="2.4"/>',
        f'<line x1="516" y1="308" x2="516" y2="344" stroke="{INK}" stroke-width="1.8"/>',
        text(540, 308, "C", size=12, weight="700", fill=TEAL),
        text(460, 372, "Single C + tapped L coil", size=11.5, weight="600", fill=ACCENT, anchor="middle"),
        text(460, 388, "Feedback from inductive tap", size=10.5, fill=MUTED, anchor="middle"),

        # Card 3: Pierce
        panel(618, 194, 278, 206, "3. Pierce Oscillator", "Quartz crystal reference (3-43F3)"),
        # Horizontal crystal bridging C1 (left) and C2 (right)
        f'<line x1="684" y1="274" x2="736" y2="274" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="736" y1="258" x2="736" y2="290" stroke="{AMBER}" stroke-width="2.4"/>',
        f'<rect x="742" y="262" width="24" height="24" fill="{SURFACE}" stroke="{AMBER}" stroke-width="2"/>',
        f'<line x1="772" y1="258" x2="772" y2="290" stroke="{AMBER}" stroke-width="2.4"/>',
        f'<line x1="772" y1="274" x2="824" y2="274" stroke="{INK}" stroke-width="1.8"/>',
        text(754, 250, "XTAL", size=11, weight="700", fill=AMBER, anchor="middle"),
        # Load capacitors to common ground
        f'<line x1="684" y1="274" x2="684" y2="306" stroke="{INK}" stroke-width="1.6"/>',
        f'<line x1="672" y1="306" x2="696" y2="306" stroke="{TEAL}" stroke-width="2.2"/>',
        f'<line x1="672" y1="313" x2="696" y2="313" stroke="{TEAL}" stroke-width="2.2"/>',
        f'<line x1="684" y1="313" x2="684" y2="344" stroke="{INK}" stroke-width="1.6"/>',
        text(664, 314, "C1", size=10, fill=TEAL, anchor="end"),
        f'<line x1="824" y1="274" x2="824" y2="306" stroke="{INK}" stroke-width="1.6"/>',
        f'<line x1="812" y1="306" x2="836" y2="306" stroke="{TEAL}" stroke-width="2.2"/>',
        f'<line x1="812" y1="313" x2="836" y2="313" stroke="{TEAL}" stroke-width="2.2"/>',
        f'<line x1="824" y1="313" x2="824" y2="344" stroke="{INK}" stroke-width="1.6"/>',
        text(844, 314, "C2", size=10, fill=TEAL),
        # Ground rail and symbol
        f'<line x1="684" y1="344" x2="824" y2="344" stroke="{INK}" stroke-width="1.8"/>',
        f'<line x1="754" y1="344" x2="754" y2="352" stroke="{INK}" stroke-width="1.6"/>',
        f'<line x1="744" y1="352" x2="764" y2="352" stroke="{INK}" stroke-width="1.6"/>',
        f'<line x1="748" y1="356" x2="760" y2="356" stroke="{INK}" stroke-width="1.4"/>',
        text(757, 372, "Crystal-controlled stability", size=11.5, weight="600", fill=AMBER, anchor="middle"),
        text(757, 388, "No tuned inductor required", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Colpitts, Hartley, and Pierce Oscillator Topologies",
        "Positive feedback loop condition banner above side-by-side mini schematics for Colpitts (split capacitors), Hartley (tapped inductor), and Pierce (quartz crystal) oscillators.",
        "\n".join(parts),
        marker_prefix="e3k43",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
