---
title: "RADAR Equipment"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 94
weight: 94
status: "ai-reviewed"
summary: "TWT magnetic focusing, magnetron care, radar antenna safety (5.0 mW/cm² limit), and ARPA collision-avoidance inputs."
questions:
  - "3-94O1"
  - "3-94O2"
  - "3-94O3"
  - "3-94O4"
  - "3-94O5"
  - "3-94O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 11 & Module 18 (TWTs, magnetrons, radar safety — public domain)"
  - "47 CFR Part 80 (§ 80.169 — Operators required to adjust transmitters or radar)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"

---

Servicing a commercial vessel's radar follows a natural deck-to-bridge progression: inspecting microwave tubes in the transceiver cabinet, verifying RF safety clearances before energizing the scanner aloft, and confirming the navigation-sensor feeds entering the wheelhouse **ARPA** collision-avoidance computer.

## 1. Inside the Cabinet: TWT Focusing & Magnetron Care

Begin with the power-generating tubes before applying high voltage. In specialized radars and satellite uplinks using a **Traveling-Wave Tube (TWT)** amplifier, a narrow stream of negatively charged electrons races down the center of a coiled wire helix to amplify a traveling microwave wave. Because like charges repel, an axial magnetic structure (permanent magnets or a solenoid) wraps around the envelope to keep the **electron beam** from **spreading** outward into the fragile helix wall {{< q "3-94O1" >}}.

On a conventional shipboard magnetron radar, the tube relies on a strong permanent magnet to bend electrons into cycloidal orbits inside its copper anode cavities. Protecting that magnet from losing field strength requires three physical habits: keep **steel or iron tools** away from the magnet (ferrous wrenches shunt and permanently weaken flux), shield it from **excessive heat**, and avoid **physical shocks or blows**. By contrast, **TR box tuning** belongs to receiver front-end protection rather than preserving the magnetron's permanent magnet {{< q "3-94O4" >}}.

## 2. Before Energizing Aloft: Scanner Clearance & Radiation Limits

Once the cabinet checks out and the radar is ready to radiate, move attention topside. Concentrated microwave energy from an active scanner can cause severe thermal injury to eyes and skin, complementing the broader RF exposure standards in [Radiation Exposure]({{< relref "/element-3/kt-99-radiation-exposure.md" >}}). Before energizing any radar unit for testing, always verify the area ahead of the **scanner is clear** of personnel {{< q "3-94O2" >}}.

Where personnel work near active radar emitters, FCC occupational/controlled guidelines (47 CFR § 1.1310, 1.5–100 GHz) cap microwave exposure power density at **5.0 mW/cm²** averaged over 6 minutes {{< q "3-94O5" >}}—whereas the stricter general-population/uncontrolled limit is **1.0 mW/cm²** averaged over 30 minutes (detailed in [Radiation Exposure]({{< relref "/element-3/kt-99-radiation-exposure.md" >}})).

*(Note: Classic health-guideline text occasionally abbreviates this power-density limit as "5.0 mW/centimeter," referring to $5.0\text{ mW/cm}^2$.)*

## 3. On the Bridge: ARPA Collision-Avoidance Integration

With the transmitter running cleanly and decks clear, finish the service visit at the wheelhouse display. Modern vessels pair raw radar returns with **ARPA**—short for **Automatic RADAR Plotting Aid** {{< q "3-94O3" >}} (expanded in [ARPA & CAS]({{< relref "/element-8/kt-36-arpa-cas.md" >}})). ARPA tracks surrounding vessels automatically and computes true course, speed, Closest Point of Approach (CPA), and Time to CPA (TCPA).

To compute those true-motion vectors over bridge [NMEA]({{< relref "/element-3/kt-89-nmea-data.md" >}}) links, ARPA draws on three vessel-motion sensors: the **gyrocompass** (true heading), **speed indicator** (speed through water or over ground), and **navigation position receiver** (GPS position and course over ground) {{< q "3-94O6" >}}. Wind-speed data from the ship's anemometer plays no part in those radar collision-avoidance equations.

{{< diagram src="diagrams/e3-kt94/twt-arpa-and-radar-safety.svg" caption="TWT magnetic beam focusing, magnetron handling precautions, 5.0 mW/cm² microwave safety limit, and ARPA sensor inputs (3-94O1–3-94O6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| TWT focusing magnet | Keeps **electron beam** from **spreading** | {{< q "3-94O1" >}} |
| Pre-test radar safety | Confirm **scanner area clear** of personnel | {{< q "3-94O2" >}} |
| ARPA acronym | **Automatic RADAR Plotting Aid** | {{< q "3-94O3" >}} |
| Magnetron care | No ferrous tools, heat, or shocks *(TR tuning is receiver-side)* | {{< q "3-94O4" >}} |
| Microwave exposure limit | **5.0 mW/cm²** occupational/controlled (1.0 mW/cm² public) | {{< q "3-94O5" >}} |
| ARPA sensor inputs | **Gyrocompass**, **GPS**, **speed indicator** *(excludes anemometer)* | {{< q "3-94O6" >}} |

{{< pool-quiz >}}

