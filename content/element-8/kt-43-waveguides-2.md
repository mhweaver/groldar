---
title: "Waveguides-2"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 43
weight: 43
status: "ai-reviewed"
summary: "Waveguide rotary joints, X-band >2-inch bend radius, TE10 edge H-field density, low resistive loss, and valid coupling methods."
questions:
  - "8-43E1"
  - "8-43E2"
  - "8-43E3"
  - "8-43E4"
  - "8-43E5"
  - "8-43E6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

Building on the waveguide propagation and skin-effect principles in [Waveguides-1]({{< relref "/element-8/kt-42-waveguides-1.md" >}}), practical shipboard installations must route rectangular waveguide from the transceiver up to a continuously rotating masthead scanner without distorting internal fields or introducing reflections. Key Topic 43 covers **rotary joints**, the minimum X-band **bend radius**, why waveguide **resistive losses** remain low, valid **coupling methods**, and where the **magnetic field** concentrates inside a rectangular guide.

## Waveguide Hardware: Rotary Joints, Bend Radius, and Resistive Loss

A marine radar scanner rotates continuously at roughly 24 RPM while the rectangular waveguide climbing the mast stays fixed. Inside the pedestal, a precision circular choke assembly converts rectangular $\text{TE}_{10}$ into axially symmetric circular $\text{TM}_{01}$ so rotation never alters polarization or impedance; this **rotary joint** connects the stationary waveguide to the rotating antenna array {{< q "8-43E1" >}}. Along the run itself, bending rectangular waveguide too sharply distorts its internal field geometry and reflects energy back toward the magnetron. Good practice keeps bend radii larger than two wavelengths ($R > 2\lambda$), so at X-band (~9.4 GHz, $\lambda \approx 1.25\text{ in}$), a right-angle bend needs a radius **greater than two inches** {{< q "8-43E3" >}}.

Resistive losses remain remarkably small because skin-effect current spreads across the broad perimeter of all four walls rather than crowding onto a thin center wire—the **large inner surface** of the guide keeps attenuation low {{< q "8-43E2" >}}, provided that surface stays clean and dry to prevent the artifacts covered in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}}). Combined with the air dielectric noted in [Waveguides-1]({{< relref "/element-8/kt-42-waveguides-1.md" >}}), this geometry gives waveguides **considerably less loss** than conventional coaxial cable at microwave frequencies {{< q "8-43E6" >}}.

## Coupling RF Energy and TE₁₀ Field Distribution

### Coupling RF Energy Into and Out of a Waveguide
RF energy is inserted into or extracted from a hollow waveguide using three physical mechanisms:
- **Voltage probe:** A short quarter-wave wire inserted parallel to the electric ($E$) field.
- **Current loop:** A small closed wire loop (or wall-shorted **J-hook** coupler) oriented to link magnetic ($H$) field lines.
- **Aperture window:** An opening cut between adjacent waveguides or cavities allowing fields to couple directly across.

**Coupling capacitance** is excluded from waveguide energy transfer {{< q "8-43E4" >}}, because lumped discrete capacitors are ineffective as waveguide couplers at microwave frequencies.

### Magnetic and Electric Field Distribution in the TE₁₀ Mode
Inside a rectangular waveguide operating in the dominant **$\text{TE}_{10}$ mode**:
- The vertical **electric ($E$) field** follows a half-sine profile across the wide wall—peaking at the **center** and dropping to zero at the conductive side walls.
- The **magnetic ($H$) field** wraps horizontally around the $E$-field maximum: its **longitudinal component ($H_z$)** peaks **at the edges** (side walls, where side-wall currents flow), which is the standard simplified statement {{< q "8-43E5" >}}. *(Precision note: transverse $H_x$ peaks at the center, so in WR-90 at marine X-band $9.4\text{ GHz}$—where $f > \sqrt{2}\,f_c \approx 9.27\text{ GHz}$—total $|H|$ is actually slightly stronger at the center than at the side walls.)*

{{< diagram src="diagrams/e8-kt43/waveguide-rotary-joint-bend-and-fields.svg" caption="Waveguide installation: rotary joint and >2-inch X-band bend radius (8-43E1, E3), TE₁₀ longitudinal H_z edge density (8-43E5), low resistive loss (8-43E2, E6), and valid coupling methods (8-43E4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Rotary joint role | Connects stationary waveguide to the rotating antenna array | {{< q "8-43E1" >}} |
| Low resistive loss | Large inner wall surface spreads skin-effect current | {{< q "8-43E2" >}} |
| X-band bend radius | Right-angle bend requires a radius greater than 2 inches | {{< q "8-43E3" >}} |
| Excluded coupler | Coupling capacitance is not used in waveguides | {{< q "8-43E4" >}} |
| $\text{TE}_{10}$ magnetic field | Strongest at the waveguide edges (*$H_z$ peaks at walls; total $|H|$ shifts toward center above $\sqrt{2}f_c$*) | {{< q "8-43E5" >}} |
| Waveguide vs. coax | Considerably less loss at microwave radar frequencies | {{< q "8-43E6" >}} |

{{< pool-quiz >}}
