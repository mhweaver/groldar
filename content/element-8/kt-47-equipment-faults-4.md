---
title: "Equipment Faults-4"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 47
weight: 47
status: "draft"
summary: "Field fault isolation for missing magnetron magnets, bearing errors, wet-weather waveguide leaks, array termination VSWR, and dual-radar range checks."
questions:
  - "8-47F1"
  - "8-47F2"
  - "8-47F3"
  - "8-47F4"
  - "8-47F5"
  - "8-47F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

## Overview & Shipboard Context

Key Topic 47 rounds out your shipboard fault-diagnosis toolkit with six unmistakable real-world field scenarios: what happens if a magnetron is powered **without its magnetic field**, why **displayed bearings disagree with visual bearings**, why distant targets vanish **during and immediately after rain**, where to look when **magnetron VSWR stays high despite a good waveguide and rotary joint**, and how to arbitrate a **range disagreement between two radars** aboard the same ship!

---

## Magnetron Magnetic-Field Failures (`8-47F1` & `8-47F6`)

Building directly on Key Topic 46, a magnetron's permanent magnetic field is literally the only barrier stopping electrons from shorting violently straight from cathode to copper anode:
1. **Partial Weakening (`8-47F6`):** **rising deflection on the magnetron current meter likely indicates a decrease of the magnetic field strength** {{< q "8-47F6" >}} *(note: lower duty cycle or lower pulse amplitude would *decrease* average current, not increase it!)*.
2. **Operating With NO Magnetic Field at All (`8-47F1`):** Never energize a magnetron on the bench with its permanent magnet removed! Without the magnetic field bending electrons away from the anode, massive uncontrolled surge current slams straight through the tube—**operating a magnetron with its magnetic field removed means, it will quickly destroy itself from excessive current flow** {{< q "8-47F1" >}}.

---

## Bearing, Wet-Weather Waveguide, Array VSWR, and Dual-Radar Range Faults

### 1. Displayed Target Bearing Disagrees With Visual Bearing (`8-47F2`)
Suppose you look straight out the bridge window at a lighthouse sitting dead ahead (`000° relative`), yet your radar paints that lighthouse $15^\circ$ off to starboard! Because the sweep length sets *range* rather than compass angle, **when targets displayed on the RADAR display are not on the same bearing as their visual bearing, you should first suspect incorrect antenna position information** {{< q "8-47F2" >}} (such as a slipped synchro/resolver coupling, misaligned heading-flash reed switch, or bad gyrocompass offset!).

### 2. Distant Targets Vanish During and *Immediately After* Wet Weather (`8-47F3`)
Read the subtle diagnostic clue in `8-47F3`! Pure atmospheric rain attenuation disappears the *instant* the rain squall clears—yet here, distant targets remain missing **even immediately AFTER wet weather passes**! Why? Because rainwater seeped through a cracked gasket or O-ring and is still sitting trapped inside the microwave feed path! Therefore, **losing distant echoes during and right after rain points to a leak in the waveguide or rotary joint** {{< q "8-47F3" >}}.

### 3. High VSWR at Magnetron Output (Waveguide & Rotary Joint Verified OK!) (`8-47F4`)
Trace the microwave transmit path outward from the magnetron step-by-step:
`Magnetron` $\rightarrow$ `Waveguide` *(verified OK)* $\rightarrow$ `Rotary Joint` *(verified OK)* $\rightarrow$ **`Slotted Waveguide Array & Far-End Matched Termination Load`**!
Remember from Key Topic 39 that an end-fed slotted waveguide array relies on a precision matched absorbing dummy load (**waveguide array termination**) bolted to its far tip so unused microwave energy doesn't bounce back down the mast! If that far-end termination burns open, corrodes, or loosens, reflected waves surge straight back down the good waveguide to the magnetron! Therefore, **when a high VSWR is indicated at the magnetron output while the waveguide and rotary joint function properly, the malfunctioning component may be the waveguide array termination** {{< q "8-47F4" >}}.

### 4. Arbitrating a Range Disagreement Between Two Shipboard Radars (`8-47F5`)
Large commercial ships carry two independent radars (e.g., X-band + S-band). Suppose Radar #1 puts a buoy at `4.2 NM` while Radar #2 puts the exact same buoy at `4.6 NM`! Never just "average the two" (one could be dangerously wrong in fog!)—go straight to the electronics that govern range scaling on both consoles: **to determine which RADAR is incorrect, check the sweep and timing circuits of both indicators for correct readings** {{< q "8-47F5" >}}.

{{< diagram src="diagrams/e8-kt47/field-radar-fault-isolation.svg" caption="Field RADAR fault isolation: missing magnetron magnet destruction (8-47F1), high current meter deflection (8-47F6), bearing mismatch (8-47F2), post-rain leak (8-47F3), array termination VSWR (8-47F4), and dual-radar range check (8-47F5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **After-Rain Persistence (`8-47F3`):** Atmospheric absorption ends when the storm ends—lingering loss *immediately after* wet weather proves water got inside: **a leak in the waveguide or rotary joint**!
- **Process of Elimination on High VSWR (`8-47F4`):** Since waveguide and rotary joint are verified good, the only RF load remaining at the top of the mast is **the waveguide array termination**!
- **Never Average Two Disagreeing Radars (`8-47F5`):** Always **check the sweep and timing circuits of both indicators for correct readings**!

{{< pool-quiz >}}
