"""Generate SVG diagram for Element 3 Key Topic 80: Installation Codes & Procedures."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt80" / "25pair-color-code-and-install-standards.svg"


def build() -> str:
    w, h = 920, 480
    parts = [
        text(24, 34, "Telecom Multi-Pair Color Codes & Field Installation Standards", size=17, weight="700"),
        text(24, 54, "100-pair binder groups, 25-pair matrix, and mobile/tower/rack/marine install rules (3-80L1–3-80L6).", size=12, fill=MUTED),
    ]

    # Left panel: Telecom Color Codes (3-80L1, L4)
    parts.append(panel(24, 72, 466, 384, "Telecom Multi-Pair Color Code (3-80L1, L4)", "Standard 25-pair & 100-pair binder identification"))
    parts.append(text(42, 134, "100-Pair Binder Groups (3-80L1):", size=11.5, weight="700", fill=INK))
    binders = [
        ("Pairs 1–25", "Blue", BG, ACCENT, "1.2"),
        ("Pairs 26–50", "Orange", BG, AMBER, "1.2"),
        ("Pairs 51–75", "GREEN ★", BG, TEAL, "2.4"),
        ("Pairs 76–100", "Brown", BG, MUTED, "1.2"),
    ]
    bx = 42
    for rng, lbl, fill, stroke, sw in binders:
        parts.append(f'  <rect x="{bx}" y="144" width="104" height="46" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(text(bx + 52, 163, rng, size=10, fill=MUTED, anchor="middle"))
        parts.append(text(bx + 52, 180, lbl, size=11, weight="700", fill=stroke, anchor="middle"))
        bx += 108

    parts.append(text(42, 222, "25-Pair Matrix — Pair 6 Highlighted (3-80L4):", size=11.5, weight="700", fill=INK))
    cols = ["Blue", "Orange", "Green", "Brown", "Slate"]
    rows = ["White", "Red", "Black", "Yellow", "Violet"]
    start_x, start_y = 112, 250
    cw, rh = 72, 34
    for ci, c in enumerate(cols):
        parts.append(text(start_x + ci * cw + cw / 2, start_y - 8, c, size=10, weight="700", fill=MUTED, anchor="middle"))
    pair_num = 1
    for ri, r in enumerate(rows):
        y = start_y + ri * rh
        parts.append(text(start_x - 10, y + 21, r, size=10, weight="700", fill=MUTED, anchor="end"))
        for ci, c in enumerate(cols):
            x = start_x + ci * cw
            is_six = (pair_num == 6)
            stroke = RED if is_six else GRID
            sw = "2.2" if is_six else "1"
            fill = BG if is_six else SURFACE
            txt_fill = RED if is_six else INK
            wt = "700" if is_six else "400"
            parts.append(f'  <rect x="{x}" y="{y}" width="{cw - 4}" height="{rh - 4}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            parts.append(text(x + (cw - 4) / 2, y + 19, f"P{pair_num}", size=10.5, weight=wt, fill=txt_fill, anchor="middle", mono=True))
            pair_num += 1
    parts.append(f'  <rect x="42" y="424" width="430" height="22" rx="4" fill="{BG}" stroke="{RED}" stroke-width="1.2"/>')
    parts.append(text(257, 439, "Pair 6 = Red / Blue & Blue / Red (3-80L4)", size=10.5, weight="700", fill=RED, anchor="middle"))

    # Right panel: Field Install Checklist (3-80L2, L3, L5, L6)
    parts.append(panel(508, 72, 388, 384, "Field Installation Rules (3-80L2, L3, L5, L6)", "Mobile, tower, equipment rack & marine SSB"))
    rules = [
        (126, "Mobile Cable Routing (3-80L2)", ACCENT,
         "Never interfere with normal vehicle operation",
         "Keep clear of pedals, steering, and airbags"),
        (210, "Outdoor Tower Cable Ties (3-80L3)", RED,
         "Do NOT use white / translucent nylon ties",
         "UV sunlight causes rapid outdoor deterioration"),
        (294, "Equipment Rack Plumb Level (3-80L5)", TEAL,
         "Center bubble just inside the bubble lines",
         "Keep cabinets vertically plumb before anchoring"),
        (378, "Marine SSB Backstay Feed (3-80L6)", AMBER,
         "Use GTO-15 high-voltage cable (15 kV)",
         "Insulates high RF voltages from tuner to backstay"),
    ]
    for ry, title, color, l1, l2 in rules:
        parts.append(f'  <rect x="526" y="{ry}" width="352" height="68" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(542, ry + 22, title, size=11, weight="700", fill=color))
        parts.append(text(542, ry + 41, l1, size=11, weight="700", fill=INK))
        parts.append(text(542, ry + 57, l2, size=10, fill=MUTED))

    return svg_doc(
        w, h,
        "Telecom Multi-Pair Color Codes and Field Installation Standards",
        "100-pair binder groups highlighting green (pairs 51-75), 25-pair matrix highlighting pair 6 (red/blue), and four field installation rules.",
        "\n".join(parts),
        marker_prefix="e3k80",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
