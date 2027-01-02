---
title: "Frequency and Bandwidth"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 65
weight: 65
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

Vessels and aircraft rarely have physical space for a full-size 110-foot quarter-wave vertical at 2,182 kHz marine MF distress. Instead, technicians mount physically shorter whips and **electrically lengthen** them with series **loading coils**, or insert **series capacitors** to electrically shorten a longer element, balancing mechanical size against the resulting change in [antenna bandwidth]({{< relref "/element-3/kt-63-antenna-theory.md" >}}). Understanding how vertical antennas radiate, how coupled electric and magnetic fields launch into space, and how series reactance shifts resonance links physical antenna dimensions directly to operating frequency.

## Radiation Patterns and Electromagnetic/Electrostatic Fields

### 1. Quarter-Wave Vertical Antenna: Omnidirectional in the Horizontal Plane
A **vertical 1/4-wave antenna** (a Marconi whip mounted above a metal vehicle roof, aircraft skin, or shipboard ground plane) radiates vertically polarized waves symmetrically around the horizon. Consequently, a vertical 1/4-wave antenna **receives (and transmits) signals equally from all horizontal directions** {{< q "3-65J1" >}}, which suits ships, mobile fleets, and aircraft that continually change heading relative to shore stations and control towers.

### 2. Dual Fields of an Excited Half-Wave Antenna
Every radiating antenna simultaneously produces two perpendicular, coupled energy fields:
- An **electrostatic (electric, $E$) field** produced by alternating voltage charges oscillating along the conductor ends (oriented parallel to the wire).
- An **electromagnetic (magnetic, $H$) field** produced by alternating RF current flowing along the conductor (wrapping concentrically around the wire).

These interlocking fields detach and propagate away at the speed of light as a radio wave. Together, an excited 1/2-wavelength antenna establishes **both electro-magnetic and electro-static fields** {{< q "3-65J3" >}}.

## Electrically Lengthening and Shortening Antennas (Inductors vs. Capacitors)

As covered in [Frequency]({{< relref "/element-3/kt-11-frequency.md" >}}), wavelength and resonant frequency are inversely related ($f = c / \lambda$):
- **Longer antenna** $\Longleftrightarrow$ **Lower resonant frequency**
- **Shorter antenna** $\Longleftrightarrow$ **Higher resonant frequency**

Without cutting metal, technicians routinely shift an antenna's *electrical* length by adding lossless series reactance at the feedpoint.

### 1. Adding a Series Inductor (Coil): Electrically Lengthens and Lowers Resonance
An element that is physically *too short* for a desired frequency presents net **capacitive reactance ($-jX_C$)**. Inserting an **inductor (loading coil)** in series adds positive inductive reactance ($+jX_L$) that cancels the capacitive reactance and slows the effective current distribution along the element:
- Adding a **coil (inductor)** increases an antenna's effective electrical length {{< q "3-65J6" >}}.
- Placing an **inductance in series** lowers the resonant frequency of a Hertz (half-wave) antenna {{< q "3-65J2" >}}.

### 2. The Trade-Off of Loading Coils: Narrower Bandwidth
Adding a series loading coil increases stored reactive energy relative to the antenna's reduced radiation resistance, raising its circuit **$Q$ factor**. Because bandwidth varies inversely with $Q$ ($\text{BW} = f_r / Q$), **shortening an antenna with loading coils decreases its bandwidth** {{< q "3-65J5" >}}. That is why a compact base-loaded HF whip has a narrow low-SWR window and must be retuned after small frequency shifts.

### 3. Adding a Series Capacitor: Electrically Shortens and Increases Resonance
An element that is physically *too long* for a target frequency exhibits net **inductive reactance ($+jX_L$)**. Placing a **capacitor in series** adds negative capacitive reactance ($-jX_C$) to cancel that excess inductance, making the element behave electrically *shorter* and raising its resonant frequency {{< q "3-65J4" >}}. (*Note:* Although physically trimming an element also raises its resonant frequency in the shop, the FCC Element 3 pool tests the non-destructive electrical method—adding a **capacitor in series**.)

### Electrical Tuning Summary

| Component Added in Series | Electrical Length Effect | Resonant Frequency Effect | Bandwidth Note |
| :--- | :--- | :--- | :--- |
| **Inductor / Loading Coil** | Electrically lengthens {{< q "3-65J6" >}} | Lowers resonant frequency {{< q "3-65J2" >}} | Shortening with coils decreases bandwidth {{< q "3-65J5" >}} |
| **Capacitor (Condenser)** | Electrically shortens | Increases resonant frequency {{< q "3-65J4" >}} | Cancels excess inductive reactance without cutting wire |

{{< diagram src="diagrams/e3-kt65/electrical-loading-and-radiation.svg" caption="Quarter-wave vertical omnidirectional pattern, perpendicular E and H fields, and series coil versus capacitor reactive tuning (3-65J1–3-65J6)." >}}

## Quick Exam Checkpoints

- **Series inductor vs. series capacitor:** Adding an **inductor (coil)** electrically lengthens an antenna and **lowers** its resonant frequency {{< q "3-65J6" >}} {{< q "3-65J2" >}}; adding a **capacitor in series** electrically shortens an antenna and **increases** its resonant frequency (use this electrical method rather than physical cutting) {{< q "3-65J4" >}}.
- **Hertz vs. Marconi terminology:** A *Hertz antenna* is an ungrounded half-wave ($\lambda/2$) dipole, whereas a *Marconi antenna* is a grounded quarter-wave ($\lambda/4$) vertical; both obey the same series-reactance tuning rules {{< q "3-65J2" >}}.
- **Loading coils narrow bandwidth:** Shortening an antenna with loading coils raises circuit $Q$ and **decreases** usable bandwidth {{< q "3-65J5" >}}.
- **Quarter-wave pattern and dipole fields:** A vertical 1/4-wave antenna receives equally from all horizontal directions {{< q "3-65J1" >}}, and an excited 1/2-wave antenna produces both electromagnetic and electrostatic fields {{< q "3-65J3" >}}.

{{< pool-quiz >}}
