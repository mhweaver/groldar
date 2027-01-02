---
title: "Antenna Systems"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 39
weight: 39
status: "ai-reviewed"
summary: "End-fed slotted waveguide arrays, squint angle, frequency scan, and how antenna length controls horizontal beamwidth and bearing resolution."
questions:
  - "8-39E1"
  - "8-39E2"
  - "8-39E3"
  - "8-39E4"
  - "8-39E5"
  - "8-39E6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

Shipboard marine radar antennas shape high-power microwave pulses into a narrow horizontal fan beam and collect returning echoes for the transceiver. Modern commercial vessels rely almost universally on the **slotted waveguide array**, whose physical length governs horizontal beamwidth and **bearing resolution**, and whose end-fed slot geometry introduces a deliberate **squint angle** and **frequency scan** (see also [Antennas & Waveguides]({{< relref "/element-3/kt-93-antennas-waveguides.md" >}})).

## The Commercial Marine Standard: Slotted Waveguide Array

Earlier marine radars rotated bulky, wind-catching parabolic dish reflectors on the mast. Modern commercial freighters, tugs, ferries, and workboats instead use a horizontal fiberglass housing enclosing a precision-milled **slotted waveguide array**—a length of rectangular waveguide with slanted slots cut along its radiating face.

Across both standard shipboard installations {{< q "8-39E2" >}} and commercial maritime vessels broadly {{< q "8-39E6" >}}, the typical marine radar antenna is a **slotted waveguide array**.

## Horizontal Beamwidth, Antenna Length, and Bearing Resolution

Commercial vessels mount 6-foot, 8-foot, or 12-foot open-array scanners rather than compact radomes whenever mast space permits because horizontal beamwidth ($\theta_H$) is **inversely proportional** to the antenna's horizontal aperture width ($D$) measured in wavelengths ($\theta_H \approx \frac{70\lambda}{D}$ degrees):

- **Longer antenna aperture:** A longer horizontal bar concentrates energy into a **narrower horizontal beamwidth**—for example, a 6-foot X-band array forms roughly a $1.2^\circ$ horizontal beam, whereas a 2-foot dome spreads energy across roughly $4^\circ$ {{< q "8-39E5" >}}.
- **Sharper bearing resolution:** A narrower horizontal beam allows two closely spaced buoys or vessels at the same range to appear as separate echoes rather than merging into a single arc, as introduced in [Display & Control Systems]({{< relref "/element-8/kt-38-miscellaneous.md" >}}). Good bearing resolution therefore depends primarily on a narrow beam in the **horizontal plane** {{< q "8-39E3" >}}, not the vertical plane.
- **Wide vertical beamwidth:** Conversely, the antenna's vertical height stays compact so the vertical beam remains wide (roughly $20^\circ\text{–}25^\circ$), keeping surface targets illuminated even as the vessel rolls in heavy seas.

## End-Fed Slotted Array Physics: Squint Offset and Frequency Scan

Marine slotted waveguide arrays are typically **end-fed** traveling-wave antennas, driven from one end through the [transmission line]({{< relref "/element-8/kt-40-transmission-lines.md" >}}) and terminated in a matched load at the far end so unradiated energy is absorbed rather than reflected.

If engineers spaced the radiating slots *exactly* one half-guide-wavelength ($\lambda_g/2$) apart so the beam pointed dead perpendicular ($90^\circ$) to the array, small impedance reflections from every slot would return toward the magnetron *in phase*, combining into a high VSWR that could pull or damage the transmitter.

To prevent those reflections from adding in phase, designers space the slots slightly different from $\lambda_g/2$. That offset produces two characteristic behaviors:

1. **Beam squint offset:** Because each successive slot radiates with a small progressive phase shift along the bar, the center of the transmitted lobe points several degrees **offset from perpendicular** {{< q "8-39E4" >}} (typically $2^\circ\text{–}5^\circ$ off broadside, compensated during heading-flash alignment).
2. **Frequency scan:** Because that progressive phase shift depends directly on the electrical guide wavelength ($\lambda_g$) inside the waveguide, any shift in operating frequency slightly steers the beam's squint angle. Consequently, end-fed slotted waveguide arrays exhibit **frequency scan** {{< q "8-39E1" >}}.

{{< diagram src="diagrams/e8-kt39/slotted-waveguide-array-and-beamwidth.svg" caption="End-fed slotted waveguide array with squint offset and frequency scan (8-39E1, E2, E4, E6), plus antenna length vs. horizontal beamwidth and bearing resolution (8-39E3, E5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Frequency scan | Slot phase shift varies with $\lambda_g$, steering the end-fed beam slightly | {{< q "8-39E1" >}} |
| Shipboard radar antenna | Slotted waveguide array is standard on shipboard radars | {{< q "8-39E2" >}} |
| Bearing resolution | Depends on a narrow beam in the horizontal plane | {{< q "8-39E3" >}} |
| Main-lobe squint angle | Radiates several degrees offset from perpendicular | {{< q "8-39E4" >}} |
| Aperture length effect | Longer antenna produces narrower horizontal beamwidth | {{< q "8-39E5" >}} |
| Commercial marine standard | Commercial vessels primarily use slotted waveguide arrays | {{< q "8-39E6" >}} |

{{< pool-quiz >}}
