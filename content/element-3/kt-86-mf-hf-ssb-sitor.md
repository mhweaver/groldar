---
title: "MF-HF, SSB-SITOR"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 86
weight: 86
status: "fact-checked"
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

Once a vessel sails more than 20 to 30 nautical miles offshore beyond VHF line-of-sight, **MF/HF Single-Sideband (SSB)** voice and **SITOR** (*Simplex Teletype Over Radio*, also called NBDP—Narrow-Band Direct Printing) provide long-range ionospheric communications across open ocean. While [MF-HF Equipment Controls]({{< relref "/element-1/kt-15-mf-hf-equipment-controls.md" >}}) and [MF-HF Frequency & Emission Selection]({{< relref "/element-1/kt-16-mf-hf-frequency-emission-selection.md" >}}) cover bridge operation, servicing a 150-watt marine HF installation demands familiarity with shipboard DC power-bus behavior, high-voltage antenna feed wiring, and SITOR's three error-control modes: **ARQ**, **FEC**, and **SFEC**.

## Shipboard MF/HF SSB Installation and Diagnostics

### Normal Voice-Testing Behavior Aboard a Vessel

A 150-watt marine HF SSB transceiver draws only 1–2 amperes on standby, yet surges to **25–30 amperes** on loud speech peaks—reflecting the voice-driven envelope behavior of [SSB modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}}). Because boat DC wiring runs through battery switches and distribution panels, those heavy current swings create brief voltage transients plus a strong local RF field near the navigation station:

- **Normal indicator behavior:** **Voltage panel indicator lamps glowing or flickering with each syllable** is a common occurrence when voice-testing an SSB aboard a vessel {{< q "3-86N1" >}}, caused by DC bus voltage sag and/or local RF pickup.
- **Why other symptoms are wrong:** The 25–30 A speech peaks cause a *noticeable* DC bus drop rather than minimal voltage drop; the DC ammeter deflects *upward* rather than downward on speech peaks; and an automatic antenna tuner holds its stored match instead of re-cycling on every word.

### Apparent Low Voltage on Transmit: The Blown Black Negative Fuse

Most commercial marine HF SSB power harnesses include heavy inline fuses on both the red positive (`+12 V`) wire and the **black negative (`-`) return** wire to protect against ground-fault currents if a vessel's starter return opens.

If the **black negative fuse** blows while the transceiver chassis remains bonded to the vessel's RF ground strap or connected through coaxial shielding to grounded accessories, the radio still powers up normally on receive because the small 1–2 A standby current returns through the RF ground or coax braid. As soon as the operator keys transmit and demands 25–30 A, that higher-resistance sneak ground path drops several volts, causing the transceiver to display **apparent low voltage** and reset or fold back power. A **blown black negative fuse** can therefore contribute to apparent low voltage specifically during marine SSB transmission {{< q "3-86N2" >}}, whereas a blown red positive fuse removes all DC power even on receive.

### Connecting the SSB Automatic Tuner to an Insulated Backstay

As noted in [Installation Codes & Procedures]({{< relref "/element-3/kt-80-installation-codes-procedures.md" >}}), the output stud of a marine HF automatic antenna tuner develops thousands of volts of high-impedance RF energy. Rather than shielded coax (`RG-8U` or `RG-213`) or ordinary hookup wire, **GTO-15 high-voltage cable** (rated to 15,000 V) connects an SSB automatic tuner to an insulated backstay antenna {{< q "3-86N3" >}}.

## SITOR (NBDP) Maritime Telex Modes: ARQ, FEC, and SFEC

Building on the 7-bit constant-ratio (`4 zeros, 3 ones`) SITOR code introduced in [Signal Processing, Software and Codes]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}}), SITOR operates in three distinct protocols tailored to interactive two-way telex links or one-way broadcasts to ships at sea:

| Mode | Full Name | Direction & Recipients | How Error Correction Works |
| :--- | :--- | :--- | :--- |
| **ARQ** (SITOR-A) | Automatic Repeat Request | **Two-way communications** (1-to-1 interactive link) | The Information Sending Station sends **three-character data blocks**, pauses for an acknowledgement (`CS1`/`CS2`) from the receiving station, and automatically repeats any block corrupted by static. |
| **FEC** (SITOR-B / Collective B-Mode) | Forward Error Correction | **One-way communications to all stations** (broadcasts such as NAVTEX and weather) | Because ships listen passively without transmitting back, two-way communication with the coast station is unnecessary. Every character is transmitted twice with a fixed **time-diversity delay** (280 ms, or 4 character intervals) so brief static bursts do not corrupt both copies. |
| **SFEC** (Selective B-Mode) | Selective Forward Error Correction | **One-way communications to a single station** | Uses the same one-way time-diversity FEC repetition preceded by the addressed station's inverted selective call number and with subsequent message characters inverted, so *only* the addressed vessel re-inverts and prints the message (useful when a ship must maintain radio silence or cannot transmit). |

Three operational rules follow directly from these protocols:
1. **ARQ Block Size:** ARQ message transmissions are sent in data groups consisting of **three-character blocks** {{< q "3-86N4" >}}.
2. **Sequence Mapping (`ARQ, FEC, SFEC`):** The sequence **ARQ, FEC, SFEC** corresponds to **two-way communications**, **one-way communications to all stations**, and **one-way communications to a single station** {{< q "3-86N5" >}}.
3. **One-Way Nature of FEC Broadcasts:** **Two-way communication with the coast radio station is not necessary** to receive FEC broadcasts {{< q "3-86N6" >}}.

{{< diagram src="diagrams/e3-kt86/marine-ssb-wiring-and-sitor-modes.svg" caption="Marine HF SSB 12 V dual-fuse installation, GTO-15 insulated backstay lead, and SITOR ARQ/FEC/SFEC operating modes (3-86N1–3-86N6)." >}}

## Quick Exam Checkpoints

- **Blown Black Negative Fuse vs. Red Fuse:** A blown red positive fuse kills the radio completely, whereas a **blown black negative fuse** lets the transceiver turn on via its RF chassis ground yet causes **apparent low voltage when transmitting** {{< q "3-86N2" >}}.
- **Voice-Test Flicker and Backstay Feed:** Voltage panel indicator lamps flickering with each syllable is normal during SSB voice tests {{< q "3-86N1" >}}, and **GTO-15** high-voltage lead connects the automatic tuner to an insulated backstay {{< q "3-86N3" >}}.
- **ARQ vs. FEC vs. SFEC:** **ARQ** uses two-way **three-character blocks** {{< q "3-86N4" >}}; **FEC** is one-way to **all stations** with no two-way coast link required {{< q "3-86N6" >}}; and **SFEC** is one-way to a **single station** {{< q "3-86N5" >}}.

{{< pool-quiz >}}
