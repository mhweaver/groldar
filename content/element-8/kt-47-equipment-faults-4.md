---
title: "Equipment Faults-4"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 47
weight: 47
status: "fact-checked"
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

Field troubleshooting beyond the receiver rack involves isolating magnetron magnetic-field failures, antenna bearing discrepancies, weather-related waveguide leaks, masthead VSWR faults, and range disagreements between dual shipboard installations.

## Magnetron Magnetic-Field Failures

Extending the magnetic-field diagnostics in [Equipment Faults-3]({{< relref "/element-8/kt-46-equipment-faults-3.md" >}}) and [Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}}), the external magnetic field is the primary barrier preventing cathode electrons from streaming straight into the copper anode:
1. **Partial field weakening:** A rising deflection on the magnetron current meter indicates a **decrease in magnetic field strength** {{< q "8-47F6" >}} *(whereas a lower duty cycle or lower pulse amplitude would reduce average current rather than increase it)*.
2. **Operating without a magnetic field:** Energizing a magnetron on the bench with its permanent magnet removed removes the crossed magnetic field completely, allowing unchecked surge current through the tube. Operating a magnetron with its magnetic field removed causes it to **quickly destroy itself from excessive current flow** {{< q "8-47F1" >}}.

## Bearing, Wet-Weather Waveguide, Array VSWR, and Dual-Radar Faults

### 1. Displayed Target Bearing Disagrees With Visual Bearing
If a landmark dead ahead visually (`000°` relative) appears offset in azimuth on the radar screen, the sweep length is not at fault because sweep duration governs range rather than bearing. When radar target bearings disagree with visual bearings, first suspect **incorrect antenna position information** {{< q "8-47F2" >}}—such as a slipped synchro or resolver coupling, a misaligned heading-marker switch, or an inaccurate gyrocompass input (see [Antenna to Display Interface]({{< relref "/element-8/kt-41-antenna-to-display-interface.md" >}})).

### 2. Distant Targets Vanish During and Immediately After Wet Weather
Atmospheric rain attenuation disappears as soon as a rain squall clears, so distant echoes that remain missing *immediately after* wet weather prove that moisture entered the feed path and remains trapped inside. Losing distant echoes during and right after rain points to a **leak in the waveguide or rotary joint** {{< q "8-47F3" >}}.

### 3. High VSWR at Magnetron Output With Good Waveguide and Rotary Joint
Tracing the transmit path outward leads from the magnetron through the waveguide and rotary joint to the [slotted waveguide array]({{< relref "/element-8/kt-39-antenna-systems.md" >}}) and its far-end dummy load. Because an end-fed slotted array relies on a precision matched absorbing load at its far tip to prevent unused energy from reflecting back down the mast, high VSWR at the magnetron output while the waveguide and rotary joint function normally points to a faulty **waveguide array termination** {{< q "8-47F4" >}}.

### 4. Resolving a Range Disagreement Between Two Shipboard Radars
Large commercial vessels often carry two independent radars (such as X-band and S-band). When both sets display different ranges to the same buoy or landmark, averaging the two readings is unsafe because one console may be badly miscalibrated. To determine which radar is inaccurate, **check the sweep and timing circuits of both indicators for correct readings** {{< q "8-47F5" >}}.

{{< diagram src="diagrams/e8-kt47/field-radar-fault-isolation.svg" caption="Field RADAR fault isolation: missing magnetron magnet destruction (8-47F1), high current meter deflection (8-47F6), bearing mismatch (8-47F2), post-rain leak (8-47F3), array termination VSWR (8-47F4), and dual-radar range check (8-47F5)." >}}

## Quick Exam Checkpoints

- **Magnetron magnetic-field faults:** Rising magnetron current signals a **decrease in magnetic field strength** {{< q "8-47F6" >}}, and operating a magnetron with its magnet removed causes it to **destroy itself from excessive current flow** {{< q "8-47F1" >}}.
- **Bearing and dual-radar range checks:** Visual-to-radar bearing disagreement points to **incorrect antenna position information** {{< q "8-47F2" >}}, while two disagreeing shipboard radars require **checking the sweep and timing circuits of both indicators** {{< q "8-47F5" >}} rather than averaging readings.
- **After-rain attenuation and VSWR:** Distant-target loss persisting *immediately after* rain proves water entered the feed path via a **leak in the waveguide or rotary joint** {{< q "8-47F3" >}}; high magnetron VSWR with a verified waveguide and rotary joint implicates the **waveguide array termination** {{< q "8-47F4" >}}.

{{< pool-quiz >}}
