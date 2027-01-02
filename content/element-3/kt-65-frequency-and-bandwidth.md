---
title: "Frequency and Bandwidth"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 65
weight: 65
status: "ai-reviewed"
summary: "Quarter-wave vertical omnidirectional reception, orthogonal E and H radiation fields, and series coil versus capacitor antenna loading."
questions:
  - "3-65J1"
  - "3-65J2"
  - "3-65J3"
  - "3-65J4"
  - "3-65J5"
  - "3-65J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"

---

Vessels and aircraft rarely have physical space for a full-size 110-foot quarter-wave vertical at 2,182 kHz marine MF distress. Instead, technicians mount physically shorter whips and **electrically lengthen** them with series **loading coils**, or insert **series capacitors** to electrically shorten a longer element, balancing mechanical size against the resulting change in [antenna bandwidth]({{< relref "/element-3/kt-63-antenna-theory.md" >}}). Understanding how vertical antennas radiate, how coupled electric and magnetic fields launch into space, and how series reactance shifts resonance links physical antenna dimensions directly to operating frequency.

## Quick Foundation Recap: Pattern and Radiation Fields

Before modifying an antenna's electrical length, keep two baseline behaviors from [Antenna Theory]({{< relref "/element-3/kt-63-antenna-theory.md" >}}) and [Voltage, Current and Power Relationships]({{< relref "/element-3/kt-64-voltage-current-and-power-relationships.md" >}}) in mind:

- **Quarter-Wave Vertical (Marconi) Pattern:** Mounted above a metal vehicle roof, aircraft skin, or shipboard ground plane, a vertical 1/4-wave whip radiates and receives signals equally from all horizontal directions {{< q "3-65J1" >}}—ideal for vessels and aircraft that continually change heading relative to shore stations and control towers.
- **Dual Fields of an Excited Half-Wave (Hertz) Antenna:** Alternating voltage charges along the conductor generate an electrostatic ($E$) field while alternating RF current sets up a perpendicular magnetic ($H$) field; when driven by RF, a half-wave dipole radiates both coupled fields simultaneously into free space {{< q "3-65J3" >}}.

## Electrically Lengthening and Shortening Antennas (Inductors vs. Capacitors)

As covered in [Frequency]({{< relref "/element-3/kt-11-frequency.md" >}}), wavelength and resonant frequency are inversely related ($f = c / \lambda$): longer antennas resonate lower, and shorter antennas resonate higher. Without cutting metal, technicians shift an antenna's *electrical* length by adding lossless series reactance at the feedpoint.

### Adding a Series Inductor (Coil): Electrically Lengthens and Lowers Resonance
An element that is physically *too short* for a desired frequency presents net capacitive reactance ($-jX_C$). Inserting an **inductor (loading coil)** in series adds positive inductive reactance ($+jX_L$) that cancels the capacitive reactance and slows the effective current distribution—increasing the antenna's effective electrical length {{< q "3-65J6" >}} and lowering the resonant frequency of a Hertz (half-wave) antenna {{< q "3-65J2" >}}.

### The Trade-Off of Loading Coils: Narrower Bandwidth
Adding a series loading coil increases stored reactive energy relative to the antenna's reduced radiation resistance, raising its circuit $Q$ factor. Because bandwidth varies inversely with $Q$ ($\text{BW} = f_r / Q$), shortening an antenna with loading coils decreases its bandwidth {{< q "3-65J5" >}}. That is why a compact base-loaded HF whip has a narrow low-SWR window and must be retuned after small frequency shifts.

### Adding a Series Capacitor: Electrically Shortens and Increases Resonance
An element that is physically *too long* for a target frequency exhibits net inductive reactance ($+jX_L$). Placing a **capacitor in series** adds negative capacitive reactance ($-jX_C$) to cancel that excess inductance, making the element behave electrically *shorter* and raising its resonant frequency {{< q "3-65J4" >}}. *(Note: Although physically trimming a wire also raises resonance in the shop, inserting a series capacitor achieves the shift non-destructively without cutting metal.)*

### Electrical Tuning Summary

| Component Added in Series | Electrical Length Effect | Resonant Frequency Effect | Bandwidth Note |
| :--- | :--- | :--- | :--- |
| **Inductor / Loading Coil** | Electrically lengthens | Lowers resonant frequency | Shortening with coils decreases bandwidth |
| **Capacitor** | Electrically shortens | Increases resonant frequency | Cancels excess inductive reactance without cutting wire |

{{< diagram src="diagrams/e3-kt65/electrical-loading-and-radiation.svg" caption="Quarter-wave vertical omnidirectional pattern, perpendicular E and H fields, and series coil versus capacitor reactive tuning (3-65J1–3-65J6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 1/4-wave vertical pattern | Receives equally from all horizontal directions | {{< q "3-65J1" >}} |
| Series inductance on Hertz dipole | Electrically lengthens → lowers resonant frequency | {{< q "3-65J2" >}} |
| 1/2-wave antenna fields | Establishes both electro-magnetic and electro-static fields | {{< q "3-65J3" >}} |
| Series capacitor tuning | Electrically shortens → raises resonant frequency | {{< q "3-65J4" >}} |
| Loading coil bandwidth effect | Raises $Q$, which decreases usable bandwidth | {{< q "3-65J5" >}} |
| Component to lengthen electrically | Add an inductor (coil) in series | {{< q "3-65J6" >}} |

{{< pool-quiz >}}
