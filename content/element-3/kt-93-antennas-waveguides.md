---
title: "Antennas & Waveguides"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 93
weight: 93
status: "fact-checked"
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

At 3 GHz and 9.4 GHz microwave frequencies, conventional coaxial [transmission lines]({{< relref "/element-3/kt-66-transmission-lines.md" >}}) suffer severe dielectric loss and skin-effect attenuation—especially when carrying 25-kilowatt pulses up a shipboard mast. Commercial marine radars instead pipe microwave energy through hollow rectangular metal tubes called **waveguides**, couple energy with quarter-wave wire probes and **J-hooks**, and radiate narrow horizontal fan beams from rotating **slotted waveguide arrays** or parabolic dish reflectors.

## Microwave Waveguide Propagation & Coupling

### 1. How Energy Propagates Inside a Waveguide
A waveguide has *no* center conductor; it is a precisely machined hollow rectangular (or circular) brass, aluminum, or copper tube whose width exceeds half a wavelength ($\lambda/2$) at the operating frequency. Microwave energy does not travel as ordinary current along a center wire; instead, alternating **electric (electrostatic) and magnetic (electromagnetic) fields** reflect along the hollow interior, supported by surface currents induced along the conductive inner walls (detailed further in [Waveguides 1]({{< relref "/element-8/kt-42-waveguides-1.md" >}})).

Formally, conductance (energy propagation) takes place in a waveguide through **electromagnetic and electrostatic fields in the walls of the waveguide** {{< q "3-93O5" >}}.

### 2. Coupling Energy Into and Out of a Waveguide
Launching a microwave signal from a magnetron or coaxial adapter into a hollow waveguide—or extracting the received radar echo into a crystal mixer—uses two specialized wire structures:
* **Thin Wire Probe:** Inserting a short quarter-wave **thin piece of wire** into the center of the broad wall (parallel to the electric $E$-field lines) behaves like a miniature dipole antenna inside the guide, launching or picking up energy cleanly {{< q "3-93O6" >}}.
* **The J-Hook Pickup:** When coupling from a feedhorn end or rotary joint, a curved J-shaped wire probe loops into the waveguide's internal field; specifically, a **J-hook** is the pickup device used to extract the RADAR signal from the waveguide {{< q "3-93O2" >}}.

## Shipboard Radar Antennas: Slotted Arrays, Gain, and Beamwidth

### 1. Common Shipboard Radar Antenna: The Slotted Array
Inside the white fiberglass radome atop most commercial vessels sits a horizontal section of rectangular waveguide milled with precision slanted slots along its front face, as examined in [Antenna Systems]({{< relref "/element-8/kt-39-antenna-systems.md" >}}). Each slot radiates a portion of microwave energy in phase, combining to project a narrow horizontal beam ($1^\circ\text{–}2^\circ$ wide for crisp bearing resolution) paired with a wide vertical beam ($20^\circ\text{–}25^\circ$ tall so targets remain illuminated when the vessel rolls in swells).

That compact **slotted array** is the antenna type most commonly used on shipboard RADAR {{< q "3-93O4" >}}.

### 2. Gain vs. Beamwidth
A passive antenna cannot generate additional RF power—it creates directional **gain** solely by concentrating radiated energy into a tighter angular beam. Focusing the radiation pattern more tightly in azimuth or elevation narrows the angular width of the main lobe.

Therefore, as the gain of an antenna is increased, its **beamwidth decreases** {{< q "3-93O3" >}}, yielding a sharper spotlight beam and finer bearing resolution.

### 3. Parabolic Dish Gain When Operating Frequency Doubles (+6 dB)
The power gain of a fixed-diameter parabolic dish reflector is proportional to its physical aperture area divided by the **square** of the wavelength:

$$G \propto \frac{A}{\lambda^2} \propto f^2$$

Because gain scales with **$f^2$**, keeping the same physical dish diameter while doubling the operating frequency ($2f$) cuts the wavelength in half ($\lambda/2$). The dish then spans twice as many wavelengths *horizontally* and twice as many *vertically*, multiplying its power gain by **$2^2 = 4\times$**. Converting a $4\times$ power increase into decibels gives $10 \log_{10}(4) = +6.02\text{ dB}$:

When the operating frequency of a parabolic dish antenna is doubled, its gain **increases by 6 dB** {{< q "3-93O1" >}} (not $3\text{ dB}$, which represents a $2\times$ power ratio rather than two-dimensional $4\times$ aperture scaling).

{{< diagram src="diagrams/e3-kt93/waveguide-slotted-array-and-gain.svg" caption="Hollow rectangular waveguide E/H fields and probe/J-hook coupling, slotted waveguide array, gain vs. beamwidth, and +6 dB frequency doubling (3-93O1–3-93O6)." >}}

## Quick Exam Checkpoints

- **Waveguide Propagation and Coupling:** Energy propagates through **electromagnetic and electrostatic fields in the walls of the waveguide**; a **thin piece of wire** serves as the internal antenna probe, and a **J-hook** (not a K-hook) extracts the RADAR signal from the waveguide.
- **Shipboard Antenna and Beamwidth:** Most marine radars use a **slotted array**; as antenna **gain increases**, **beamwidth decreases**.
- **Parabolic Dish Frequency Doubling:** Doubling operating frequency quarters $\lambda^2$ ($2^2 = 4\times$ power), increasing dish gain by **6 dB** (not 3 dB).

{{< pool-quiz >}}
