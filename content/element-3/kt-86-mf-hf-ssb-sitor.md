---
title: "MF-HF, SSB-SITOR"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 86
weight: 86
status: "draft"
summary: "Marine HF SSB wiring diagnostics (dual fuses and GTO-15 backstay lead) and SITOR operating modes (ARQ, FEC, and SFEC)."
questions:
  - "3-86N1"
  - "3-86N2"
  - "3-86N3"
  - "3-86N4"
  - "3-86N5"
  - "3-86N6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "ITU-R M.476 / M.625 (Direct-Printing Telegraph Equipment in the Maritime Mobile Service — public domain)"
  - "Original engineering synthesis (public-domain marine HF SSB installation & SITOR NBDP networking)"
---

## Overview & Commercial Radio Context

Once a ship sails more than 20 to 30 nautical miles offshore beyond VHF line-of-sight, **MF/HF Single-Sideband (SSB)** voice and **SITOR** (*Simplex Teletype Over Radio*, also called NBDP — Narrow-Band Direct Printing) become its vital long-range lifelines across open ocean. Installing and troubleshooting a 150-watt marine HF SSB system aboard a fiberglass or steel vessel brings unique DC power-bus quirks and high-voltage antenna wiring rules—while maintaining GMDSS marine telex demands clear mastery of SITOR's three error-control modes: **ARQ**, **FEC**, and **SFEC**.

---

## Boatboard MF/HF SSB Installation & Troubleshooting Quirks

### 1. Normal Voice-Testing Behavior Aboard a Boat (`3-86N1`)
A 150-watt marine HF SSB transceiver draws only 1–2 amps on standby, yet surges to **25–30 amperes** instantaneously on loud spoken syllables! Because boat DC wiring runs through battery switches and heavy distribution panels, each spoken word creates a brief voltage pulse and strong nearby RF field in the navigation station. Consequently, **a common occurrence when voice-testing an SSB aboard a boat is that voltage panel indicator lamps may glow (or fluctuate/dim/flicker) with each syllable** {{< q "3-86N1" >}}. *(By contrast, the ammeter fluctuates UP—not down—with each word, and the automatic tuner should hold its tuned memory rather than re-cycling on every syllable!)*

### 2. Apparent Low Voltage on Transmit: The Blown Black Negative Fuse Trap! (`3-86N2`)
Most commercial marine HF SSB power harnesses include heavy inline fuses on **both** the red positive (`+12 V`) wire AND the **black negative (`-`) return wire** (protecting against accidental ground-fault currents if a vessel's starter return opens!).

Wait—what happens if the **black negative fuse blows** while the radio is bolted to the boat's metal RF ground strap or connected via coaxial shield to grounded accessories? On *receive* (low 1–2 A draw), the radio still powers up seemingly normally because tiny return current sneaks back through the thin RF chassis ground or coax braid! The instant the captain keys **transmit** (demanding 25–30 A!), that high-resistance sneak ground path drops several volts, making the radio display **apparent low voltage** and reset or fold back power!

Therefore, **a blown black negative fuse might contribute to apparent low voltage on marine SSB transmitting** {{< q "3-86N2" >}} *(whereas a blown red positive fuse would kill power to the radio completely, even on receive!)*.

### 3. Connecting the SSB Automatic Tuner to an Insulated Backstay (`3-86N3`)
Reinforcing Key Topic 80 (`3-80L6`), the output stud of a marine HF automatic antenna tuner develops thousands of volts of high-impedance RF. Never connect it to the yacht's insulated backstay antenna with shielded coax (`RG-8U` / `RG-213`) or ordinary hookup wire—**GTO-15 high-voltage cable** (rated to 15,000 V!) **connects an SSB automatic tuner to an insulated backstay** {{< q "3-86N3" >}}.

---

## SITOR (NBDP) Maritime Telex Modes: ARQ, FEC, and SFEC

Building on the 7-bit constant-ratio (`4 zeros, 3 ones`) SITOR code you learned in Key Topic 84 (`3-84M4`), SITOR operates in three distinct protocols tailored to whether you are holding a private two-way conversation or broadcasting weather/safety notices to every ship at sea:

| Mode | Full Name | Direction & Recipients | How Error Correction Works |
| :--- | :--- | :--- | :--- |
| **ARQ** (SITOR-A) | Automatic Repeat Request | **Two-way communications** (1-to-1 interactive link) | Information Sending Station sends **data groups of 3-character blocks** (`3-86N4`), pauses, and waits for a short acknowledgement (`CS1`/`CS2`) from the receiving station before sending the next 3-character block—automatically repeating any block corrupted by static! |
| **FEC** (SITOR-B / Collective B-Mode) | Forward Error Correction | **One-way communications to ALL stations** (broadcasts like NAVTEX & weather!) | Because dozens of ships listen passively without transmitting back, **two-way communication with the coast station is NOT necessary** (`3-86N6`). Instead, every character is transmitted **twice** separated by a fixed **time-diversity delay** (280 ms / 4 character intervals) so brief static crashes don't wipe out both copies! |
| **SFEC** (Selective B-Mode) | Selective Forward Error Correction | **One-way communications to a SINGLE station** | Uses the exact same one-way time-diversity FEC repetition, preceded by an inverted callsign header so *only* the one addressed ship prints the message (used when a ship must maintain radio silence or cannot transmit back). |

Double-check all three SITOR exam questions against that table:
1. **ARQ Block Size:** **ARQ message transmissions are made in data groups consisting of three-character blocks** {{< q "3-86N4" >}}.
2. **Exact Sequence Mapping (`ARQ, FEC, SFEC`):** **The sequence ARQ, FEC, SFEC best corresponds to: two-way communications, one-way communications to all stations, one-way communications to a single station** {{< q "3-86N5" >}}.
3. **One-Way Nature of FEC Broadcasts:** **Two-way communication with the coast radio station using FEC is not necessary to be able to receive the broadcasts** {{< q "3-86N6" >}}.

{{< diagram src="diagrams/e3-kt86/marine-ssb-wiring-and-sitor-modes.svg" caption="Marine HF SSB 12 V dual-fuse installation, GTO-15 insulated backstay lead, and SITOR ARQ/FEC/SFEC operating modes (3-86N1–3-86N6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Blown Black Negative Fuse vs. Red Fuse (`3-86N2`):** A blown *red* positive fuse kills the radio completely; a **blown black negative fuse** lets the radio turn on via its RF chassis ground yet causes **apparent low voltage when transmitting**!
- **ARQ vs. FEC vs. SFEC (`3-86N4`, `3-86N5`, `3-86N6`):**
  - **ARQ** = **Two-way**, **3-character blocks**, interactive ACK per block.
  - **FEC** = **One-way to ALL stations**, time diversity (each character sent twice), **no two-way link needed**.
  - **SFEC** = **One-way to a SINGLE station**.

{{< pool-quiz >}}
