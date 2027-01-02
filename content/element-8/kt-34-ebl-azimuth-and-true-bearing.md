---
title: "EBL, Azimuth and True Bearing"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 34
weight: 34
status: "fact-checked"
summary: "North-Up (True Bearing) bridge display stabilized by ship's gyrocompass heading, heading flasher, and Electronic Bearing Line (EBL)."
questions:
  - "8-34D1"
  - "8-34D2"
  - "8-34D3"
  - "8-34D4"
  - "8-34D5"
  - "8-34D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---
While the [Variable Range Marker]({{< relref "/element-8/kt-33-variable-range-markers.md" >}}) measures distance to a contact, the **Electronic Bearing Line (EBL)** measures its compass direction from own ship. Linking the radar console to the ship's **gyrocompass** transforms a relative Head-Up presentation into a chart-aligned **True Bearing (North-Up)** display.

## Electronic Bearing Line (EBL)

On a marine radar display, an **Electronic Bearing Line (EBL)** is a radial line originating at own ship's center position that the watch officer rotates around the $360^\circ$ azimuth ring until it bisects a target echo to read its exact bearing in degrees.

- **Navigational purpose:** Operators use the EBL to read off a selected target's bearing {{< q "8-34D1" >}}, complementing the VRM (which measures range) and the heading flasher (which marks own ship's bow).
- **Visual geometry:** On the PPI screen, the EBL extends straight from own ship's position to a chosen target {{< q "8-34D2" >}}.

## Gyrocompass Inputs and True Bearing Presentation

Without an external heading reference, a radar only measures angles *relative to the ship's bow*. In that unstabilized **Head-Up** mode, the bow stays fixed at `000°` at the top of the screen, causing land masses and buoys to smear and rotate across the phosphor or digital screen whenever the vessel turns.

Connecting the ship's **gyrocompass** supplies real-time true heading to the radar's azimuth stabilization circuitry, working alongside the [antenna-to-display bearing interface]({{< relref "/element-8/kt-41-antenna-to-display-interface.md" >}}) that tracks scanner rotation:

- **Input required for true azimuth:** Gyro signals provide the heading input required for the display to indicate true azimuth (compass bearing) {{< q "8-34D3" >}}.
- **What gyro data represents:** Because the gyrocompass measures the orientation of own ship's hull rather than external contacts, bearing information from the gyro provides the vessel's own heading {{< q "8-34D4" >}}.

### True Bearing (North-Up) Presentation

With gyro stabilization active in **True Bearing (North-Up)** mode, the radar picture matches the orientation of a standard nautical chart:

- **True North (`000°`)** remains fixed at the top of the display, keeping coastlines, buoys, and stationary landmarks steady even as the ship alters course.
- The **heading flasher**—the radial line projecting from the center origin along the ship's bow—rotates around the compass rose to point directly at the vessel's true course.

In a true bearing presentation, North is at the top of the display and the ship's heading flasher indicates the vessel's course {{< q "8-34D5" >}} {{< q "8-34D6" >}}.

{{< diagram src="diagrams/e8-kt34/ebl-gyro-and-north-up-display.svg" caption="North-Up (True Bearing) compass rose PPI stabilized by the ship's gyrocompass, showing the heading flasher (055°) and dashed Electronic Bearing Line (EBL) measuring a target at 130° (8-34D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| EBL navigational purpose | Radial line rotated onto a target to read its bearing | {{< q "8-34D1" >}} |
| EBL screen geometry | Extends straight from own ship's center to the chosen target | {{< q "8-34D2" >}} |
| True azimuth input | Gyrocompass supplies the heading feed required for true azimuth | {{< q "8-34D3" >}} |
| Gyrocompass data | Represents own vessel's heading (not external target bearings) | {{< q "8-34D4" >}} |
| North-Up orientation | True North (`000°`) stays fixed at the top of the display | {{< q "8-34D5" >}} |
| Heading flasher role | Radial line pointing to own vessel's true course | {{< q "8-34D6" >}} |

{{< pool-quiz >}}
