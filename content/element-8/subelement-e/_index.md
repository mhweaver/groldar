---
title: "Subelement E: Antenna Systems"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
weight: 5
status: "draft"
summary: "How microwave energy travels cleanly from transceiver to masthead through rectangular waveguides and rotary joints, radiates from a narrow-beam slotted array, and reports exact bearing back to the bridge."
sources:
  - "2009 FCC Commercial Element 8 Question Pool (updated 6 March 2024; Subelement E: Key Topics 39–43)"
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"
---

Even a perfectly tuned magnetron and razor-sharp display cannot separate two passing vessels in fog if microwave power bleeds away in the feedline, the scanner beam is too wide, or the display disagrees with the masthead about where the antenna is pointing. Subelement E (**Key Topics 39 through 43**) connects the entire mast-to-transceiver highway—guiding gigahertz pulses up to the scanner, shaping them into a knife-edged horizontal beam, and sending precise angular position back down to the bridge.

## How the Pieces Connect

Trace both paths running between the equipment cabinet and the rotating scanner—**microwave RF going up and down**, and **azimuth angle coming back**:

### 1. Guiding Microwaves Without Melting Coax — Transmission Lines and Waveguides (KT 40, KT 42, KT 43)
Every feedline follows universal **transmission-line physics** (KT 40): characteristic impedance depends on cross-sectional geometry rather than cable length, mismatches create standing waves measured by microwave VSWR instruments, and moisture trapped at low elbows ruins performance unless properly drained. At X-band (~9.4 GHz), however, dielectric losses in ordinary coax become prohibitive—so radar shifts to **hollow rectangular waveguides** (KT 42).

Because microwave currents flow exclusively in a razor-thin inner layer (**skin effect**), silver-plated or smooth copper, brass, and aluminum waveguides carry kilowatts with minimal resistive loss in the dominant **$\text{TE}_{10}$ mode** (where magnetic field density concentrates along the narrow side walls, KT 43). Energy is launched and extracted via **J-hook probes**, loops, or slots (often supported by quarter-wave stubs, alongside planar **stripline and microstrip** lines on internal microwave circuit boards, KT 42). Mechanically, waveguides demand smooth bends—keeping X-band bend radii greater than **2 inches** to avoid reflections—and cross onto the spinning antenna pedestal through a precision **waveguide rotary joint** (KT 43).

### 2. Carving a Knife-Edge Horizontal Beam — Slotted Waveguide Arrays (KT 39)
Perched atop the rotary joint is the familiar bar-shaped marine radar scanner: an **end-fed slotted waveguide array** (KT 39). Precisely angled slots cut into the waveguide wall radiate in phase (with a small frequency-dependent **squint angle**), producing a fan beam that is vertically wide enough to tolerate ship roll yet horizontally narrow enough to resolve two ships side by side. The key physical relationship is aperture length: **longer scanners produce narrower horizontal beamwidths**, directly sharpening **bearing resolution**.

### 3. Closing the Angular Loop — Antenna-to-Display Interfaces (KT 41)
Knowing an echo arrived 24.7 µs after transmit tells you the target is 2 nautical miles away—but without knowing where the slotted array was pointing at that millisecond, you cannot place it on the PPI. Key Topic 41 compares the three generations of **azimuth sensors** linking the rotating scanner to the display console: classic **3-phase synchros**, modern **2-phase 90° resolvers**, and digital **optical encoders**.

## What to Keep in Mind While Studying

As you read Key Topics 39–43, link geometry directly to performance: waveguide dimensions set frequency cutoff and mode; bend radius and water drainage control VSWR; scanner length sets horizontal beamwidth and bearing resolution; and resolver/encoder alignment sets true bearing accuracy. Every physical flaw you learn to prevent here becomes a classic shipboard failure symptom in **Subelement F**.
