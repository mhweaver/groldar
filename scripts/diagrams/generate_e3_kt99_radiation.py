"""Generate SVG diagram for Element 3 Key Topic 99: RF MPE & Fiber Eye Safety."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt99/rf-mpe-and-fiber-eye-safety.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 410
    parts = [
        text(28, 34, "RF MPE Compliance (OET-65) & Critical Eye Hazards", size=17, weight="700"),
        text(28, 54, "6/30 min averaging, 5% multi-antenna rule, 1,000 W ERP, yearly training, and eye safety (3-99Q1–3-99Q6)", size=11.5, fill=MUTED),
        panel(24, 72, 812, 148, "FCC Part 1 / OET Bulletin 65 RF MPE Compliance Matrix", "Maximum Permissible Exposure evaluation rules for transmitter sites"),
    ]
    tiles = [
        ("6 min / 30 min", "3-99Q1", ACCENT, "Controlled: 6 min avg", "Uncontrolled: 30 min avg"),
        ("> 5% Rule", "3-99Q2", TEAL, "Multi-antenna sites", "include all > 5% of MPE"),
        ("1,000 W ERP", "3-99Q4", AMBER, "Aggregate site power", "threshold for MPE study"),
        ("Yearly", "3-99Q6", RED, "Train & certify crew", "accessing MPE zones"),
    ]
    tx = 44
    tw = 180
    for big, qid, col, l1, l2 in tiles:
        parts.append(f'  <rect x="{tx}" y="126" width="{tw}" height="78" rx="7" fill="{SURFACE}" stroke="{col}" stroke-width="1.8"/>')
        parts.append(text(tx + tw / 2, 152, big, size=14.5, weight="700", fill=col, anchor="middle"))
        parts.append(text(tx + tw / 2, 168, qid, size=9.5, weight="600", fill=MUTED, anchor="middle", mono=True))
        parts.append(text(tx + tw / 2, 184, l1, size=10, fill=INK, anchor="middle"))
        parts.append(text(tx + tw / 2, 197, l2, size=10, fill=MUTED, anchor="middle"))
        tx += tw + 17.3

    # Bottom eye hazards
    parts += [
        panel(24, 238, 396, 148, "Portable Radio RF Eye Hazard (3-99Q3)", "High-level microwave/RF exposure near the face"),
        f'  <rect x="44" y="294" width="356" height="74" rx="7" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(222, 322, "RF Heating May Cause Cataracts", size=14, weight="700", fill=RED, anchor="middle"),
        text(222, 344, "Poor blood flow in the eye lens limits cooling;", size=10.5, fill=INK, anchor="middle"),
        text(222, 359, "keep portable antennas away from your eyes.", size=10.5, fill=MUTED, anchor="middle"),

        panel(440, 238, 396, 148, "Fiber-Optic Laser Eye Hazard (3-99Q5)", "NEVER look directly into a terminated or cleaved fiber"),
        f'  <rect x="460" y="294" width="356" height="74" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(638, 322, "Active Signal May Burn the Retina", size=14, weight="700", fill=AMBER, anchor="middle"),
        text(638, 344, "Infrared (IR) light is completely INVISIBLE —", size=10.5, fill=INK, anchor="middle"),
        text(638, 359, "no blink reflex warns you before damage occurs!", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "FCC OET-65 RF MPE Compliance and Eye Hazards",
        "Four compliance tiles for OET Bulletin 65 (6/30 min, 5% rule, 1000W ERP, yearly training) plus RF cataract and fiber IR retina burn warnings.",
        "\n".join(parts),
        marker_prefix="e3k99",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
