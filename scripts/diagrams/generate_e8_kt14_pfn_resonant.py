"""Generate SVG diagram for Element 8 Key Topic 14: PFN Artificial Delay Line & Resonant Charging."""

import math
from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt14/pfn-artificial-line-and-resonant-charging.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def inductor_bumps(x0: float, y: float, n: int = 3, step: float = 11.0, stroke: str = ACCENT) -> str:
    d = f"M {x0} {y}"
    for i in range(n):
        xs = x0 + i * step
        d += f" C {xs + 2} {y - 12} {xs + step - 2} {y - 12} {xs + step} {y}"
    return f'  <path d="{d}" fill="none" stroke="{stroke}" stroke-width="2"/>'


def build() -> str:
    w, h = 880, 460
    parts = [
        text(28, 34, "Pulse Forming Network (PFN) & Resonant Charging Choke", size=17, weight="700"),
        text(28, 54, "Artificial delay / transmission line (series L, shunt C), SCR/thyratron switch, and 2× E_DC resonant swing (8-14B1–8-14B6)", size=11.1, fill=MUTED),

        # Top panel: Circuit schematic
        panel(24, 72, 832, 200, "Guillemin PFN / Artificial Delay Line Schematic", "Series inductors and shunt capacitors mimic an open coaxial cable (8-14B3–8-14B6)"),

        # HV DC source
        f'  <rect x="42" y="156" width="84" height="46" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(84, 177, "HV DC", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(84, 192, "E_DC", size=9.8, fill=INK, anchor="middle"),
        f'  <line x1="126" y1="179" x2="148" y2="179" stroke="{INK}" stroke-width="1.7"/>',

        # Resonant Charging Choke L_c
        inductor_bumps(148, 179, n=4, step=12, stroke=AMBER),
        text(172, 156, "L_c (Resonant", size=9.2, weight="700", fill=AMBER, anchor="middle"),
        text(172, 166, "Choke)", size=9.2, weight="700", fill=AMBER, anchor="middle"),
        f'  <line x1="196" y1="179" x2="214" y2="179" stroke="{INK}" stroke-width="1.7"/>',

        # Hold-off diode
        f'  <polygon points="214,170 214,188 228,179" fill="{AMBER}"/>',
        f'  <line x1="228" y1="170" x2="228" y2="188" stroke="{AMBER}" stroke-width="2"/>',
        text(221, 202, "Diode", size=8.6, fill=MUTED, anchor="middle"),
        f'  <line x1="228" y1="179" x2="262" y2="179" stroke="{INK}" stroke-width="1.7"/>',

        # PFN dashed box
        f'  <rect x="256" y="128" width="286" height="128" rx="8" fill="{TEAL}" fill-opacity="0.05" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="6,3"/>',
        text(399, 144, "PFN / Artificial Delay Line (Series L + Shunt C — 8-14B5)", size=9.6, weight="700", fill=TEAL, anchor="middle"),
    ]

    # 4 LC ladder sections inside PFN
    cap_xs = [292, 360, 428, 496]
    for idx, cx in enumerate(cap_xs):
        # Series inductor before cap (except draw lead for first)
        if idx == 0:
            parts.append(f'  <line x1="262" y1="179" x2="{cx}" y2="179" stroke="{INK}" stroke-width="1.7"/>')
        else:
            prev_x = cap_xs[idx - 1]
            parts.append(f'  <line x1="{prev_x}" y1="179" x2="{prev_x + 17}" y2="179" stroke="{INK}" stroke-width="1.7"/>')
            parts.append(inductor_bumps(prev_x + 17, 179, n=3, step=11, stroke=ACCENT))
            parts.append(f'  <line x1="{prev_x + 50}" y1="179" x2="{cx}" y2="179" stroke="{INK}" stroke-width="1.7"/>')
            parts.append(text(prev_x + 34, 163, f"L{idx}", size=8.8, weight="600", fill=ACCENT, anchor="middle"))

        # Shunt capacitor
        parts.append(f'  <circle cx="{cx}" cy="179" r="3" fill="{INK}"/>')
        parts.append(f'  <line x1="{cx}" y1="179" x2="{cx}" y2="206" stroke="{TEAL}" stroke-width="1.7"/>')
        parts.append(f'  <line x1="{cx - 10}" y1="206" x2="{cx + 10}" y2="206" stroke="{TEAL}" stroke-width="2.1"/>')
        parts.append(f'  <line x1="{cx - 10}" y1="213" x2="{cx + 10}" y2="213" stroke="{TEAL}" stroke-width="2.1"/>')
        parts.append(f'  <line x1="{cx}" y1="213" x2="{cx}" y2="236" stroke="{TEAL}" stroke-width="1.7"/>')
        parts.append(text(cx + 14, 213, f"C{idx+1}", size=8.8, weight="600", fill=TEAL))

    parts.extend([
        # Ground bus inside PFN
        f'  <line x1="276" y1="236" x2="520" y2="236" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="399" y1="236" x2="399" y2="246" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="389" y1="246" x2="409" y2="246" stroke="{INK}" stroke-width="1.6"/>',

        # Output from PFN through series switch into pulse transformer primary
        f'  <line x1="496" y1="179" x2="556" y2="179" stroke="{INK}" stroke-width="1.7"/>',
        f'  <rect x="556" y="157" width="76" height="44" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        text(594, 176, "SCR /", size=9.6, weight="700", fill=AMBER, anchor="middle"),
        text(594, 190, "Thyratron", size=9.0, fill=INK, anchor="middle"),
        text(594, 214, "Series Switch", size=8.3, fill=MUTED, anchor="middle"),
        text(594, 226, "8-14B2", size=8.7, weight="600", fill=AMBER, anchor="middle"),
        f'  <line x1="632" y1="179" x2="660" y2="179" stroke="{INK}" stroke-width="1.7"/>',

        f'  <rect x="660" y="150" width="102" height="58" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(711, 175, "Pulse XFMR", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(711, 191, "Flat-top pulse", size=9.2, fill=MUTED, anchor="middle"),
        # Transformer primary ground return
        f'  <line x1="711" y1="208" x2="711" y2="236" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="701" y1="236" x2="721" y2="236" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="705" y1="240" x2="717" y2="240" stroke="{INK}" stroke-width="1.3"/>',

        # Mini flat-top output pulse icon
        f'  <path d="M 772 198 L 786 198 L 788 162 L 826 162 L 828 198 L 840 198" fill="none" stroke="{TEAL}" stroke-width="2.2"/>',
        text(807, 155, "Pulse Width", size=8.8, weight="700", fill=TEAL, anchor="middle"),
        text(807, 214, "8-14B3, B4, B6", size=8.5, fill=MUTED, anchor="middle"),

        # Bottom panel: Resonant charging curve
        panel(24, 288, 832, 148, "Resonant Charging Choke Voltage Swing (8-14B1)", "Inductor flywheel rings the PFN up to ~2× E_DC — hold-off diode traps the peak until SCR fires"),

        # Axes
        f'  <line x1="82" y1="406" x2="824" y2="406" stroke="{INK}" stroke-width="1.4"/>',
        f'  <line x1="82" y1="406" x2="82" y2="338" stroke="{INK}" stroke-width="1.4"/>',
        text(74, 408, "0 V", size=9.2, fill=MUTED, anchor="end"),
        text(74, 378, "1× E_DC", size=9.2, fill=MUTED, anchor="end"),
        text(74, 348, "2× E_DC", size=9.2, weight="700", fill=AMBER, anchor="end"),
        f'  <line x1="82" y1="375" x2="620" y2="375" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="4,4"/>',
        f'  <line x1="82" y1="345" x2="620" y2="345" stroke="{AMBER}" stroke-width="1.1" stroke-dasharray="4,4"/>',
    ])

    # Smooth half-sine charging curve from x=100 to x=360
    pts = []
    for k in range(37):
        t = k / 36.0
        px = 100 + t * 260
        py = 406 - 30.5 * (1 - math.cos(math.pi * t))
        pts.append(f"{px:.1f},{py:.1f}")
    path_d = "M " + " L ".join(pts) + " L 560,345 L 562,406 L 620,406"
    parts.extend([
        f'  <path d="{path_d}" fill="none" stroke="{AMBER}" stroke-width="2.5"/>',
        text(230, 369, "Resonant LC swing", size=9.4, fill=AMBER, anchor="middle"),
        text(460, 339, "Trapped at ≈ 2× E_DC by diode", size=9.6, weight="700", fill=AMBER, anchor="middle"),
        text(584, 396, "SCR fires", size=9.0, weight="700", fill=RED),

        # Right callout box
        f'  <rect x="646" y="344" width="190" height="66" rx="6" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(741, 366, "Pulse Amplitude > E_DC", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(741, 383, "Achieved by employing a", size=9.4, fill=INK, anchor="middle"),
        text(741, 397, "resonant charging choke", size=9.6, weight="700", fill=TEAL, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "Pulse Forming Network and Resonant Charging Choke",
        "Schematic of a Guillemin pulse forming network artificial delay line with series inductors and shunt capacitors, SCR or thyratron switch, and a resonant charging curve showing voltage swinging to twice the DC supply.",
        "\n".join(parts),
        marker_prefix="e8k14",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
