---
title: "EBL, Azimuth and True Bearing"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 34
weight: 34
status: "draft"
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

## Overview & Shipboard Context

While the VRM measures *how far away* a ship sits, the **Electronic Bearing Line (EBL)** measures *which compass direction* it lies from your vessel—and linking the radar to the ship's **gyrocompass** transforms a basic relative Head-Up display into a chart-aligned **True Bearing (North-Up)** presentation! Key Topic 34 covers EBL operation, gyrocompass heading inputs, and how a True Bearing display looks on the bridge.

---

## 1. Electronic Bearing Line (EBL) — Precision Target Compass Bearings

On any marine radar screen, an **Electronic Bearing Line (EBL)** is a crisp electronic radial line radiating straight outward from your own ship's center origin that the navigator rotates around the $360^\circ$ azimuth ring until it bisects a target blip (such as a lighthouse or oncoming freighter) to read its exact bearing in degrees!

Check both EBL exam questions verbatim:
* **Purpose (`8-34D1`):** **Operators use the EBL to read off a selected target's bearing** {{< q "8-34D1" >}} *(not distance—distance is VRM!—and not own ship's heading—that's the heading flasher!)*.
* **Visual Definition (`8-34D2`):** **Visually, the EBL extends straight from your own ship to a chosen target** {{< q "8-34D2" >}}.

---

## 2. Gyrocompass Inputs & True Bearing (North-Up) Presentation

Without a compass input, a radar only knows angles *relative to your ship's bow* ("Head-Up" mode: your bow stays permanently locked at `000°` at the top of the screen, and every time your ship turns $30^\circ$ to starboard, the entire coastline smears and spins $30^\circ$ counter-clockwise!).

Connecting the ship's **gyrocompass** feeds real-time true heading continuously into the radar's azimuth stabilization circuitry:
* **Input Required for True Azimuth (`8-34D3`):** **Gyro signals are the input required to indicate azimuth (true compass bearing)** {{< q "8-34D3" >}}.
* **What Gyro Information Provides (`8-34D4`):** A gyrocompass sits inside *your own* ship—it cannot sense what direction another vessel is heading! Therefore, **bearing information from the gyro is used to provide the vessel's own heading** {{< q "8-34D4" >}}.

### How a "True Bearing" (North-Up) Presentation Looks (`8-34D5` & `8-34D6`)
With gyro stabilization active in **True Bearing (North-Up)** mode, the radar display matches a standard paper nautical chart:
- **True North (`000°`) stays locked permanently at the top of the screen** (so coastlines and islands stay rock-steady even while your ship executes sharp turns!).
- Your **ship's heading flasher** (the solid radial line extending out from center along your bow) swings smoothly around the compass rose to point directly at **your vessel's true course/heading** (e.g., `045°` if steaming northeast)!

Both exam questions test this exact same definition:
* **In a "true bearing" presentation, True North is at the top of the screen and the heading flasher indicates the vessel's course** {{< q "8-34D5" >}} {{< q "8-34D6" >}}.

{{< diagram src="diagrams/e8-kt34/ebl-gyro-and-north-up-display.svg" caption="North-Up (True Bearing) compass rose PPI stabilized by the ship's gyrocompass, showing the heading flasher (055°) and dashed Electronic Bearing Line (EBL) measuring a target at 130° (8-34D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **EBL vs. VRM vs. Heading Flasher (`8-34D1`, `D2`, `D5`):**
  - **VRM:** Adjustable circle $\rightarrow$ measures target **range**.
  - **EBL:** Radial line from own vessel to a specific target $\rightarrow$ measures target **bearing**.
  - **Heading Flasher:** Radial line along your bow $\rightarrow$ shows **own vessel's course** (top of screen in Head-Up; rotating around compass in **True Bearing / North-Up**!).
- **Gyrocompass Input (`8-34D3`, `D4`):** Provides **vessel's own heading** and is the input required to indicate true **azimuth**!

{{< pool-quiz >}}
