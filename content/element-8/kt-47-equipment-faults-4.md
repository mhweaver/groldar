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

Field troubleshooting beyond the receiver rack involves isolating magnetron magnetic-field failures, weather-related waveguide leaks, masthead VSWR faults, antenna bearing discrepancies, and range disagreements between dual shipboard installations.

## Magnetron Magnetic-Field Failures

As detailed in [Equipment Faults-3]({{< relref "/element-8/kt-46-equipment-faults-3.md" >}}), the external magnet keeps cathode electrons from streaming straight into the anode. A rising magnetron current meter deflection points to a **weaker magnetic field** {{< q "8-47F6" >}}, whereas energizing a magnetron with its permanent magnet completely removed eliminates that barrier entirely—causing unchecked surge current that quickly **destroys the tube** {{< q "8-47F1" >}}.

## RF Feed & Antenna Path

Out along the masthead run, atmospheric rain attenuation clears the moment a squall passes. When distant echoes stay missing *immediately after* wet weather, moisture has entered the feed path and remained trapped inside, pointing to a **waveguide or rotary-joint leak** {{< q "8-47F3" >}}—water's high dielectric constant and conductivity detune the guide, cause impedance mismatches and ohmic microwave loss, and can even trigger internal arcing at peak pulse power.

If the waveguide and rotary joint themselves check dry and intact yet VSWR climbs at the magnetron output, trace outward to the end of the [slotted waveguide array]({{< relref "/element-8/kt-39-antenna-systems.md" >}}). Because an end-fed slotted array relies on a matched absorbing dummy load at its far tip to prevent unused RF from reflecting down the mast, high magnetron VSWR with a healthy feedline points to a faulty **array termination** {{< q "8-47F4" >}} *(check for cracked/burned absorbing material, water ingress, or loose flange hardware at the far end cap)*.

## Display & Calibration Cross-Checks

When a landmark visible dead ahead (`000°` relative) appears offset in azimuth on screen, sweep length is not at fault because sweep duration governs range rather than bearing. Suspect **incorrect antenna position information** {{< q "8-47F2" >}}—such as a slipped synchro or resolver coupling, a misaligned heading-marker switch, or a faulty gyrocompass feed (see [Antenna to Display Interface]({{< relref "/element-8/kt-41-antenna-to-display-interface.md" >}})).

Finally, large vessels typically carry two independent radars (such as X-band and S-band). If both units report different distances to the same buoy or landmark, never average the two numbers; check the **sweep and timing circuits** of both indicators {{< q "8-47F5" >}} to find which console has drifted out of calibration.

{{< diagram src="diagrams/e8-kt47/field-radar-fault-isolation.svg" caption="Field RADAR fault isolation: missing magnetron magnet destruction (8-47F1), high current meter deflection (8-47F6), bearing mismatch (8-47F2), post-rain leak (8-47F3), array termination VSWR (8-47F4), and dual-radar range check (8-47F5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Magnet removed | Magnetron quickly destroys itself from excessive current flow | {{< q "8-47F1" >}} |
| Bearing mismatch | Suspect incorrect antenna position information (not sweep length) | {{< q "8-47F2" >}} |
| Post-rain range drop | Leak trapped water in the waveguide or rotary joint | {{< q "8-47F3" >}} |
| High VSWR, good feedline | Faulty waveguide array termination (far-end dummy load) | {{< q "8-47F4" >}} |
| Dual-radar range conflict | Check sweep and timing circuits on both indicators (never average) | {{< q "8-47F5" >}} |
| Rising current meter | Signals a decrease in magnetic field strength | {{< q "8-47F6" >}} |

{{< pool-quiz >}}
