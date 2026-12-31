#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 20 (Capacitors)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt20"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def capacitor_geometry_and_coupling() -> str:
    body = []
    body.append(s.text(440, 32, "Capacitor Geometry & Coupling vs. Bypass Functions", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Capacitance depends on physical construction — not applied voltage or stored charge", size=12, fill=s.MUTED, anchor="middle"))

    # Left Panel: Parallel-plate formula
    body.append(s.panel(24, 72, 404, 370, "Physical Factors (3-20C1)", "C = ε₀ · k · (A / d)"))

    # Plates
    body.append(f'  <rect x="96" y="160" width="220" height="18" rx="3" fill="{s.ACCENT}"/>')
    body.append(f'  <rect x="96" y="232" width="220" height="18" rx="3" fill="{s.ACCENT}"/>')
    # Dielectric slab
    body.append(f'  <rect x="102" y="178" width="208" height="54" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(s.text(206, 209, "Dielectric (constant k)", size=12, weight="700", fill=s.TEAL, anchor="middle"))
    # Leads
    body.append(f'  <line x1="206" y1="132" x2="206" y2="160" stroke="{s.INK}" stroke-width="2.5"/>')
    body.append(f'  <line x1="206" y1="250" x2="206" y2="278" stroke="{s.INK}" stroke-width="2.5"/>')
    body.append(s.text(220, 146, "Plate Area (A)", size=11.5, weight="700", fill=s.ACCENT))
    # Distance arrow d
    body.append(f'  <line x1="338" y1="178" x2="338" y2="232" stroke="{s.AMBER}" stroke-width="2" marker-start="url(#e3kt20-arr-amber)" marker-end="url(#e3kt20-arr-amber)"/>')
    body.append(s.text(350, 209, "d", size=14, weight="700", fill=s.AMBER, mono=True))
    body.append(s.text(350, 224, "spacing", size=10, fill=s.MUTED))

    # Formula card
    body.append(f'  <rect x="46" y="294" width="360" height="62" rx="7" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.4"/>')
    body.append(s.text(226, 321, "C = ε₀ · k · (A / d)", size=16, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(226, 342, "Area ↑  ⇒  C ↑    •    Dielectric k ↑  ⇒  C ↑    •    Distance d ↑  ⇒  C ↓", size=10.5, fill=s.INK, anchor="middle"))

    # Warning pill
    body.append(f'  <rect x="46" y="370" width="360" height="50" rx="7" fill="{s.SURFACE}" stroke="{s.RED}" stroke-width="1.4"/>')
    body.append(s.text(226, 392, "Does NOT depend on voltage or stored charge!", size=11.5, weight="700", fill=s.RED, anchor="middle"))
    body.append(s.text(226, 409, "More voltage stores more charge (Q = C·V), keeping ratio C constant", size=10, fill=s.MUTED, anchor="middle"))

    # Right Panel: Coupling vs. Bypass
    body.append(s.panel(452, 72, 404, 370, "Coupling vs. Bypass Roles (3-20C4, C6)", "Reactance X_C = 1 / (2πfC) blocks DC, passes AC"))

    # Stage 1 -> Coupling Cap -> Stage 2
    body.append(f'  <rect x="472" y="148" width="110" height="86" rx="7" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.5"/>')
    body.append(s.text(527, 178, "Stage 1", size=12.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(527, 198, "DC = +9 V", size=10.5, fill=s.RED, anchor="middle", mono=True))
    body.append(s.text(527, 216, "+ AC Signal", size=10.5, fill=s.TEAL, anchor="middle", mono=True))

    # Series wire and coupling cap
    body.append(f'  <line x1="582" y1="191" x2="646" y2="191" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="646" y1="168" x2="646" y2="214" stroke="{s.ACCENT}" stroke-width="3.2"/>')
    body.append(f'  <line x1="660" y1="168" x2="660" y2="214" stroke="{s.ACCENT}" stroke-width="3.2"/>')
    body.append(f'  <line x1="660" y1="191" x2="724" y2="191" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(s.text(653, 158, "C_couple (Series)", size=11, weight="700", fill=s.ACCENT, anchor="middle"))

    # DC blocked badge
    body.append(s.text(653, 232, "✕ DC Blocked", size=11, weight="700", fill=s.RED, anchor="middle"))
    # Passing AC sine wave
    body.append(f'  <path d="M 622 252 q 8 -14 16 0 t 16 0 t 16 0 t 16 0" fill="none" stroke="{s.TEAL}" stroke-width="2.2"/>')
    body.append(s.text(653, 274, "✓ AC Signal Passes", size=11, weight="700", fill=s.TEAL, anchor="middle"))

    body.append(f'  <rect x="724" y="148" width="112" height="86" rx="7" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.5"/>')
    body.append(s.text(780, 178, "Stage 2", size=12.5, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(780, 198, "DC = +1.4 V", size=10.5, fill=s.RED, anchor="middle", mono=True))
    body.append(s.text(780, 216, "+ AC Signal", size=10.5, fill=s.TEAL, anchor="middle", mono=True))

    # Shunt bypass summary card
    body.append(f'  <rect x="472" y="294" width="364" height="126" rx="7" fill="{s.SURFACE}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(490, 318, "Shunt Bypass Capacitor (Signal Ground)", size=12, weight="700", fill=s.TEAL))
    # Tiny shunt diagram inside card
    body.append(f'  <line x1="494" y1="344" x2="600" y2="344" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <circle cx="546" cy="344" r="3" fill="{s.INK}"/>')
    body.append(f'  <line x1="546" y1="344" x2="546" y2="368" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="530" y1="368" x2="562" y2="368" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(f'  <line x1="530" y1="378" x2="562" y2="378" stroke="{s.TEAL}" stroke-width="2.8"/>')
    body.append(f'  <line x1="546" y1="378" x2="546" y2="398" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="534" y1="398" x2="558" y2="398" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="539" y1="404" x2="553" y2="404" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="543" y1="410" x2="549" y2="410" stroke="{s.INK}" stroke-width="2"/>')

    body.append(s.text(622, 352, "• Wired shunt to ground", size=11, fill=s.INK))
    body.append(s.text(622, 374, "• Holds steady DC bias", size=11, fill=s.INK))
    body.append(s.text(622, 396, "• Shunts AC/RF to ground", size=11, fill=s.TEAL, weight="600"))

    return s.svg_doc(
        880,
        466,
        "Physical Factors Controlling Capacitance and Coupling vs. Bypass Roles",
        "Parallel-plate capacitor geometry diagram illustrating C = ε₀ k A/d alongside series coupling (blocks DC, passes AC) and shunt bypass (signal ground).",
        "\n".join(body),
        marker_prefix="e3kt20",
    )


if __name__ == "__main__":
    out = OUT_DIR / "capacitor-geometry-and-coupling.svg"
    out.write_text(capacitor_geometry_and_coupling(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
