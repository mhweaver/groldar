"""Generate SVG diagram for Element 3 Key Topic 54: L, Pi, and Pi-L Matching Networks."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt54" / "l-pi-pil-matching-networks.svg"


def _inductor(x: float, y: float, w: float = 44) -> str:
    # 3-bump coil
    r = w / 6
    return (
        f'  <path d="M {x:.1f} {y:.1f} '
        f'a {r:.1f},{r:.1f} 0 0 1 {2*r:.1f},0 '
        f'a {r:.1f},{r:.1f} 0 0 1 {2*r:.1f},0 '
        f'a {r:.1f},{r:.1f} 0 0 1 {2*r:.1f},0" '
        f'fill="none" stroke="{ACCENT}" stroke-width="2.2"/>'
    )


def _shunt_cap(x: float, y_top: float, label: str, y_gnd: float = 278) -> str:
    mid = y_top + 46
    return "\n".join([
        f'  <line x1="{x}" y1="{y_top}" x2="{x}" y2="{mid - 4}" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="{x - 11}" y1="{mid - 4}" x2="{x + 11}" y2="{mid - 4}" stroke="{TEAL}" stroke-width="2.4"/>',
        f'  <line x1="{x - 11}" y1="{mid + 4}" x2="{x + 11}" y2="{mid + 4}" stroke="{TEAL}" stroke-width="2.4"/>',
        f'  <line x1="{x}" y1="{mid + 4}" x2="{x}" y2="{y_gnd}" stroke="{INK}" stroke-width="1.8"/>',
        # Ground symbol
        f'  <line x1="{x - 9}" y1="{y_gnd}" x2="{x + 9}" y2="{y_gnd}" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="{x - 5}" y1="{y_gnd + 5}" x2="{x + 5}" y2="{y_gnd + 5}" stroke="{INK}" stroke-width="1.4"/>',
        f'  <line x1="{x - 2}" y1="{y_gnd + 10}" x2="{x + 2}" y2="{y_gnd + 10}" stroke="{INK}" stroke-width="1.2"/>',
        text(x + 16, mid + 3, label, size=10.5, weight="700", fill=TEAL, mono=True),
    ])


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "RF Output Matching Networks: L, Pi, and Pi-L Topologies", size=17, weight="700"),
        text(24, 54, "Adding reactive stages transforms impedance and sharpens low-pass harmonic attenuation (3-54G1–3-54G6).", size=12, fill=MUTED),

        # Panel 1: L-Network
        panel(24, 74, 276, 268, "1. L-Network (2 Parts)", "1 Inductor + 1 Capacitor (3-54G1)"),
        f'  <line x1="48" y1="184" x2="112" y2="184" stroke="{INK}" stroke-width="2"/>',
        text(48, 174, "Z_out", size=10, fill=MUTED, mono=True),
        _inductor(112, 184, 56),
        text(140, 166, "L1", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <line x1="168" y1="184" x2="276" y2="184" stroke="{INK}" stroke-width="2"/>',
        _shunt_cap(218, 184, "C1"),
        text(274, 174, "50 Ω", size=10, fill=MUTED, anchor="end", mono=True),
        f'  <rect x="44" y="302" width="236" height="28" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(162, 320, "Simple, low loss, fixed Q", size=10.5, fill=INK, anchor="middle"),

        # Panel 2: Pi-Network
        panel(316, 74, 276, 268, "2. Pi-Network (3 Parts)", "1 L + 2 C (or 2 L + 1 C) (3-54G2)"),
        f'  <line x1="340" y1="184" x2="416" y2="184" stroke="{INK}" stroke-width="2"/>',
        text(340, 174, "Z_out", size=10, fill=MUTED, mono=True),
        _shunt_cap(382, 184, "C1"),
        _inductor(416, 184, 56),
        text(444, 166, "L1", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <line x1="472" y1="184" x2="568" y2="184" stroke="{INK}" stroke-width="2"/>',
        _shunt_cap(508, 184, "C2"),
        text(566, 174, "50 Ω", size=10, fill=MUTED, anchor="end", mono=True),
        f'  <rect x="336" y="302" width="236" height="28" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(454, 320, "Adjustable Q & wide Z ratio", size=10.5, fill=INK, anchor="middle"),

        # Panel 3: Pi-L Network
        panel(608, 74, 288, 268, "3. Pi-L Network (4 Parts)", "2 L + 2 C (3-54G5, 3-54G6)"),
        f'  <line x1="630" y1="184" x2="690" y2="184" stroke="{INK}" stroke-width="2"/>',
        text(630, 174, "Z_out", size=10, fill=MUTED, mono=True),
        _shunt_cap(662, 184, "C1"),
        _inductor(690, 184, 48),
        text(714, 166, "L1", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <line x1="738" y1="184" x2="796" y2="184" stroke="{INK}" stroke-width="2"/>',
        _shunt_cap(764, 184, "C2"),
        _inductor(796, 184, 48),
        text(820, 166, "L2", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <line x1="844" y1="184" x2="876" y2="184" stroke="{INK}" stroke-width="2"/>',
        text(874, 174, "50 Ω", size=10, fill=MUTED, anchor="end", mono=True),
        f'  <rect x="628" y="302" width="248" height="28" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(752, 320, "★ Greatest Harmonic Suppression", size=10.5, weight="700", fill=TEAL, anchor="middle"),

        # Bottom formula bar
        f'  <rect x="24" y="356" width="872" height="38" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(275, 379, "Resonant Frequency Condition:  X_C = X_L  (3-54G3)", size=12, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <line x1="510" y1="364" x2="510" y2="386" stroke="{GRID}" stroke-width="1.4"/>',
        text(702, 379, "Standard TX Matching Trio: L, Pi, & Pi-L (3-54G4)", size=11.5, weight="600", fill=INK, anchor="middle"),
    ]

    return svg_doc(
        w, h,
        "L, Pi, and Pi-L RF Output Matching Networks",
        "Schematic comparison of L-network (2 parts), Pi-network (3 parts), and Pi-L network (4 parts, greatest harmonic suppression).",
        "\n".join(parts),
        marker_prefix="e3k54",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
