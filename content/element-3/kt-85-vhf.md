---
title: "VHF"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 85
weight: 85
status: "draft"
summary: "Marine VHF band standards: 25 kHz spacing, ±5 kHz deviation, Ch. 16 distress, Ch. 70 DSC, USA-INT simplex/duplex switch, and GPS verification."
questions:
  - "3-85N1"
  - "3-85N2"
  - "3-85N3"
  - "3-85N4"
  - "3-85N5"
  - "3-85N6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 80 (Maritime Radio Services — public domain)"
  - "Original engineering synthesis (public-domain marine VHF FM & DSC operational standards)"
---

## Overview & Commercial Radio Context

Every commercial tug, ferry, cargo vessel, and recreational boat sailing U.S. coastal and inland waters relies on the **VHF Marine Band** ($156\text{–}162\text{ MHz}$) for harbor traffic control, bridge-to-bridge collision avoidance, weather bulletins, and immediate emergency calling. Unlike land-mobile public safety systems that migrated to narrowband $12.5\text{ kHz}$ channels, international maritime VHF retains standardized wideband FM parameters worldwide so a vessel from any nation can communicate seamlessly with any coast station or passing ship. This Key Topic locks down the six essential VHF marine specifications every GROL technician verifies during installation and bench alignment.

---

## Core RF Channel Parameters: 25 kHz Spacing & ±5 kHz Deviation

Under FCC Part 80 and ITU international maritime radio regulations, marine VHF voice channels operate with frequency-modulated voice (`F3E`) on a fixed global channel grid:

* **Channel Spacing:** **The channel spacing used for VHF marine radio is 25 kHz** {{< q "3-85N1" >}} (meaning adjacent channels like Ch. 68 at $156.425\text{ MHz}$ and Ch. 09 at $156.450\text{ MHz}$ are separated by $25\text{ kHz}$).
* **Peak FM Deviation Limit:** Matching standard wideband FM voice alignment (Key Topic 78, `3-78L6`), marine VHF transceivers are capped at **±5 kHz peak deviation** {{< q "3-85N4" >}}. Over-deviating a marine transmitter past $\pm 5\text{ kHz}$ causes audio clipping inside neighboring ships' $15\text{ kHz}$ IF filters and splatters into adjacent harbor channels.

---

## The Two Protected Distress Channels: Channel 16 & Channel 70

Two specific frequencies inside the VHF marine band are legally safeguarded worldwide exclusively for emergency alerting and calling:

1. **Channel 16 ($156.800\text{ MHz}$) — Voice Distress, Safety & Calling:**
   **VHF Channel 16 is assigned for distress and calling** {{< q "3-85N2" >}}. Vessels maintain a continuous watch on Channel 16 (unless exempted under specific GMDSS rules), initiate voice MAYDAY/PAN-PAN/SECURITE calls or brief ship-to-ship hails on Ch. 16, and immediately shift to an authorized working channel (such as Ch. 68, 69, or 72) once contact is established.
2. **Channel 70 ($156.525\text{ MHz}$) — Digital Selective Calling (DSC) Only:**
   **VHF Channel 70 is used for Digital Selective Calling (DSC) and acknowledgement** {{< q "3-85N3" >}}. Voice transmissions are strictly prohibited on Channel 70! Every modern DSC marine radio incorporates a dedicated internal Ch. 70 watch receiver continuously listening for digital distress alerts, ship-to-ship selective calls, and Coast Guard acknowledgements even while the crew listens to voice traffic on another channel.

---

## Operational Controls & Installation Checks: USA-INT Mode and GPS Sentence Verification

### 1. The `USA / INT` (International) Channel-Bank Switch (`3-85N5`)
Outside the United States, many marine VHF channels (such as Channels 01, 05, 07, 18, 19, 20, 21, 22, 23, 63, 65, 66, 78, 79, 80, etc.) are configured as **duplex** channels—meaning the ship transmits on a lower frequency (~156 MHz) and receives on a paired coast-station frequency $4.6\text{ MHz}$ higher (~161 MHz) for public marine telephone operators!

Because U.S. domestic coastal waters repurpose many of those unused marine-operator duplex pairs for ship-to-ship, Coast Guard working, and port operations (denoted with an **"A"** suffix in U.S. mode, like **21A** or **22A**), flipping a marine VHF radio from International (`INT`) to U.S. (`USA`) mode converts those paired duplex channels into **single-frequency simplex** channels (transmitting and receiving on the lower ship frequency alone)!

Therefore, **the reason for the USA-INT control or function is that it changes some channels that are normally duplex channels into simplex channels** {{< q "3-85N5" >}}. *(Setting a U.S. boat accidentally to `INT` mode breaks communication on U.S. simplex channels like 22A Coast Guard broadcasts—a classic field troubleshooting check!)*

### 2. Verifying Proper GPS Data to a Marine DSC VHF Radio (`3-85N6`)
Reinforcing Key Topic 81 (`3-81L5`), once you wire a vessel's GPS NMEA 0183 or NMEA 2000 data cable into a DSC VHF transceiver, **never press and hold the red distress button** to test it! Instead, confirm live NMEA sentences right on the front panel: **an installer verifies a correct GPS sentence to a marine DSC VHF radio by looking for latitude and longitude, plus speed (or time/COG/SOG), on the VHF display** {{< q "3-85N6" >}}.

{{< diagram src="diagrams/e3-kt85/marine-vhf-channels-and-modes.svg" caption="Marine VHF band standards: 25 kHz spacing, ±5 kHz deviation, Ch. 16 voice distress, Ch. 70 DSC, USA-INT duplex-to-simplex switch, and GPS display check (3-85N1–3-85N6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Channel 16 vs. Channel 70 (`3-85N2` vs. `3-85N3`):** **Ch. 16** = voice **distress and calling**; **Ch. 70** = **Digital Selective Calling (DSC)** and acknowledgement!
- **USA-INT Direction (`3-85N5`):** Remember it changes some channels that are normally **duplex** into **simplex** channels (NOT simplex into duplex!).
- **25 kHz Spacing & ±5 kHz Deviation (`3-85N1`, `3-85N4`):** Marine VHF stayed wideband (`25 kHz` channels, `±5 kHz` deviation)—do not pick land-mobile narrowband `12.5 kHz` / `±2.5 kHz`!

{{< pool-quiz >}}
