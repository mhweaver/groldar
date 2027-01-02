---
title: "Waveguides-2"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 43
weight: 43
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Building on the waveguide propagation and skin-effect principles in [Waveguides-1]({{< relref "/element-8/kt-42-waveguides-1.md" >}}), practical shipboard installations must route rectangular waveguide from the transceiver up to a continuously rotating masthead scanner without distorting internal fields or introducing reflections. Key Topic 43 covers **rotary joints**, the minimum X-band **bend radius**, why waveguide **resistive losses** remain low, valid **coupling methods**, and where the **magnetic field** concentrates inside a rectangular guide.

## Waveguide Hardware: Rotary Joints, Bend Radius, and Resistive Loss

1. **The rotary joint:** A marine radar scanner rotates continuously at roughly 24 RPM while the rectangular waveguide along the mast remains fixed. Inside the antenna pedestal, a precision circular choke assembly—converting rectangular $\text{TE}_{10}$ into axially symmetric circular $\text{TM}_{01}$ so rotation does not alter polarization or impedance—couples the two sections. A **rotary joint** is used to **connect a stationary waveguide to the rotating antenna array** {{< q "8-43E1" >}}.
2. **Minimum X-band bend radius:** Bending a rectangular waveguide too sharply distorts its internal field geometry and reflects energy back toward the magnetron. Microwave practice requires smooth bends with a radius greater than two wavelengths ($R > 2\lambda$); at X-band (~9.4 GHz, $\lambda \approx 1.25\text{ inches}$), a right-angle X-band waveguide bend must have a radius **greater than two inches** {{< q "8-43E3" >}}.
3. **Why waveguide resistive losses remain small:**
   - Because skin effect confines microwave currents to the inner metal boundary, coax concentrates its loss along a narrow center wire. In a hollow waveguide, current distributes across the broad interior perimeter of all four walls; waveguide resistive losses are therefore very small because the **inner surface of the waveguide is large** {{< q "8-43E2" >}}. Keeping that wide interior surface clean and free of moisture prevents the signal degradation and ring artifacts addressed in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}}).
   - Together with eliminating solid dielectric losses, this large conducting surface explains why waveguides are used instead of conventional coaxial transmission lines at microwave frequencies: they have **considerably less loss** {{< q "8-43E6" >}}.

## Coupling RF Energy and TE₁₀ Field Distribution

### Coupling RF Energy Into and Out of a Waveguide
RF energy is inserted into or extracted from a hollow waveguide using three physical mechanisms:
- **Voltage probe:** A short quarter-wave wire inserted parallel to the electric ($E$) field.
- **Current loop:** A small closed wire loop or J-hook oriented to link magnetic ($H$) field lines.
- **Aperture window:** An opening cut between adjacent waveguides or cavities allowing fields to couple directly across.

**Coupling capacitance** is *not* used for waveguide energy transfer {{< q "8-43E4" >}}, because lumped discrete capacitors are ineffective as waveguide couplers at microwave frequencies.

### Magnetic and Electric Field Distribution in the TE₁₀ Mode
Inside a rectangular waveguide operating in the dominant **$\text{TE}_{10}$ mode**:
- The vertical **electric ($E$) field** follows a half-sine profile across the wide wall—peaking at the **center** and dropping to zero at the conductive side walls.
- The **magnetic ($H$) field** loops horizontally around the $E$-field maximum and crowds along the outer boundaries, so the **magnetic field is strongest at the edges** (side walls) of the waveguide {{< q "8-43E5" >}}.

{{< diagram src="diagrams/e8-kt43/waveguide-rotary-joint-bend-and-fields.svg" caption="Waveguide installation: rotary joint and >2-inch X-band bend radius (8-43E1, E3), TE₁₀ edge H-field density (8-43E5), low resistive loss (8-43E2, E6), and valid coupling methods (8-43E4)." >}}

## Quick Exam Checkpoints

- **Mechanical routing and loss:** A **rotary joint** connects a stationary waveguide to the rotating antenna array {{< q "8-43E1" >}}, right-angle X-band bends require a radius **greater than two inches** {{< q "8-43E3" >}}, and resistive losses stay small because the **inner surface is large** {{< q "8-43E2" >}}—giving waveguides **considerably less loss** than coax {{< q "8-43E6" >}}.
- **Waveguide coupling:** Voltage probes, current loops, and aperture windows are valid coupling methods; **coupling capacitance** is *not* used {{< q "8-43E4" >}}.
- **TE₁₀ field distribution:** The **magnetic field is strongest at the edges** of the rectangular waveguide (whereas the electric field peaks at the center) {{< q "8-43E5" >}}.

{{< pool-quiz >}}
