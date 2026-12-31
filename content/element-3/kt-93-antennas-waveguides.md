---
title: "Antennas & Waveguides"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 93
weight: 93
status: "draft"
summary: "Rectangular waveguides, probe and J-hook coupling, slotted waveguide array scanners, gain vs. beamwidth, and dish frequency doubling."
questions:
  - "3-93O1"
  - "3-93O2"
  - "3-93O3"
  - "3-93O4"
  - "3-93O5"
  - "3-93O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles & Module 11 — Microwave Principles (public domain)"
  - "Original engineering synthesis (public-domain microwave waveguide & radar antenna physics)"
---

## Overview & Commercial Radio Context

At 3 GHz and 9.4 GHz microwave radar frequencies, ordinary coaxial cables suffer severe dielectric losses and skin-effect attenuation—especially when carrying 25-kilowatt pulses up a tall shipboard mast! Instead, commercial marine radars pipe microwave energy through hollow rectangular metal pipes called **waveguides**, extract or inject energy using miniature quarter-wave wire probes and **J-hooks**, and launch razor-sharp fan beams from spinning **slotted waveguide arrays** or parabolic dish reflectors.

---

## Microwave Waveguide Propagation & Coupling

### 1. How Energy Propagates Inside a Waveguide (`3-93O5`)
A waveguide has *no* center conductor at all—it is simply a precisely machined hollow rectangular (or circular) brass/aluminum/copper tube whose width exceeds half a wavelength ($\lambda/2$) at the operating frequency. Microwave energy does not travel as ordinary DC/wire current along a center conductor; instead, alternating **electric (electrostatic) and magnetic (electromagnetic) fields** bounce zigzag down the hollow interior, supported by surface currents induced along the conductive interior walls!

Formally, **conductance (energy propagation) takes place in a waveguide through electromagnetic and electrostatic fields in the walls of the waveguide** {{< q "3-93O5" >}}.

### 2. Coupling Energy Into and Out of a Waveguide (`3-93O6` & `3-93O2`)
How do you launch a microwave signal from a magnetron or coax connector *into* a hollow waveguide—or extract the received radar signal back *out* into a crystal mixer?
* **Thin Wire Probe (Miniature Antenna):** Inserting a short quarter-wave **thin piece of wire** into the center of the broad wall (parallel to the electric E-field lines) behaves like a tiny radiating/receiving dipole antenna right inside the pipe! That **thin wire probe** launches or picks up energy cleanly inside the guide {{< q "3-93O6" >}}.
* **The J-Hook Pickup:** When coupling magnetically (or launching cleanly from the end of a waveguide feedhorn / rotary joint), a curved J-shaped wire probe loops into the waveguide's magnetic/electric field. Specifically, **a J-hook is the type of antenna or pickup device used to extract the RADAR signal from the waveguide** {{< q "3-93O2" >}}.

---

## Shipboard Radar Antennas: Slotted Arrays, Gain, and Beamwidth

### 1. Common Shipboard Radar Antenna: The Slotted Array (`3-93O4`)
Look up at the spinning white fiberglass bar atop almost any commercial tug, yacht, or freighter mast: inside that aerodynamic radome sits a horizontal section of rectangular waveguide precision-milled with dozens of slanted slots cut down its front face! Each slot radiates a tiny slice of microwave energy in phase, combining to project a razor-narrow horizontal beam ($1^\circ\text{–}2^\circ$ wide for crisp bearing resolution) paired with a wide vertical beam ($20^\circ\text{–}25^\circ$ tall so targets don't vanish when the ship rolls in heavy ocean swells!).

That compact **slotted array** is the standard rotating scanner on most vessels {{< q "3-93O4" >}}.

### 2. Gain vs. Beamwidth: The Balloon-Squeezing Rule (`3-93O3`)
A passive antenna cannot manufacture new RF power out of thin air—it creates directional **gain** solely by focusing its radiated energy into a tighter, narrower spotlight! Think of squeezing a water balloon: pushing it longer in one direction forces it to grow narrower across the middle.

Therefore, **as the gain of an antenna is increased, the beamwidth decreases** {{< q "3-93O3" >}}. *(Higher gain = narrower, sharper spotlight beam = better target bearing resolution!)*

### 3. Parabolic Dish Gain When Operating Frequency Doubles: +6 dB (`3-93O1`)
The power gain of a fixed-diameter parabolic dish reflector is proportional to its physical aperture area divided by the **square** of the wavelength:

$$G \propto \frac{A}{\lambda^2} \propto f^2$$

Notice that **$f^2$** scaling! If you keep the exact same physical dish diameter and **double the operating frequency ($2f$)**, the wavelength is cut in half ($\lambda/2$), making the dish look twice as wide *horizontally* AND twice as tall *vertically* in wavelengths—multiplying its power gain by **$2^2 = 4\times$**! Converting a **$4\times$ power increase** into decibels ($10 \log_{10}(4) = +6.02\text{ dB}$):

**When the operating frequency of a parabolic dish antenna is doubled, its gain increases by 6 dB** {{< q "3-93O1" >}}! *(Watch out for distractor `3 dB`, which is only $2\times$ power—remember dish aperture is 2-dimensional, so doubling frequency quadruples gain = **$+6\text{ dB}$**!)*

{{< diagram src="diagrams/e3-kt93/waveguide-slotted-array-and-gain.svg" caption="Hollow rectangular waveguide E/H fields and probe/J-hook coupling, slotted waveguide array, gain vs. beamwidth, and +6 dB frequency doubling (3-93O1–3-93O6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **+6 dB, Not +3 dB (`3-93O1`):** Doubling a parabolic dish's frequency multiplies gain by $2^2 = 4\times$, which is **$+6\text{ dB}$**!
- **J-Hook vs. K-Hook (`3-93O2`):** Always **J-hook** (K-hook is a distractor!).
- **Gain UP means Beamwidth DOWN (`3-93O3`):** Higher gain focuses energy tighter, so beamwidth **decreases**.

{{< pool-quiz >}}
