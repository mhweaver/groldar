---
title: "VHF"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 85
weight: 85
status: "ai-reviewed"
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
  - "USCG NAVCEN — Global Maritime Distress and Safety System (GMDSS), EPIRB, SART, and NAVTEX Documentation"

---

Commercial tugs, ferries, cargo vessels, and coastal craft rely on the **VHF Marine Band** ($156\text{–}162\text{ MHz}$) for harbor traffic control, bridge-to-bridge navigation safety, weather bulletins, and emergency alerting. Unlike land-mobile public safety systems that migrated to narrowband $12.5\text{ kHz}$ channels, international maritime VHF retains standardized wideband FM parameters worldwide so any vessel can communicate reliably with coast stations and passing ships. While [VHF equipment controls]({{< relref "/element-1/kt-13-vhf-equipment-controls.md" >}}) and [VHF channel selection]({{< relref "/element-1/kt-14-vhf-channel-selection.md" >}}) cover watchstanding procedures, technician-level installation and bench alignment center on channel spacing, FM deviation limits, protected distress channels, mode switching, and DSC position verification.

## Core RF Channel Parameters: 25 kHz Spacing and ±5 kHz Deviation

Under FCC Part 80 and ITU maritime radio regulations, marine VHF voice channels operate with frequency-modulated voice (`F3E`) on a fixed international channel grid:

* **Channel Spacing:** Marine VHF channels sit on a **25 kHz** grid {{< q "3-85N1" >}}, placing adjacent assignments such as Channel 68 ($156.425\text{ MHz}$) and Channel 09 ($156.450\text{ MHz}$) $25\text{ kHz}$ apart.
* **Peak FM Deviation Limit:** Matching the wideband FM alignment covered in [Measurement Procedures]({{< relref "/element-3/kt-78-measurement-procedures.md" >}}), marine VHF transmitters are capped at **±5 kHz** peak deviation {{< q "3-85N4" >}}. Over-deviating past $\pm 5\text{ kHz}$ clips audio inside neighboring receivers' $15\text{ kHz}$ IF filters and splatters into adjacent harbor channels.

## The Two Protected Distress Channels: Channel 16 and Channel 70

Two frequencies inside the VHF marine band are reserved internationally for emergency alerting and initial calling:

1. **Channel 16 ($156.800\text{ MHz}$) — Voice Distress, Safety, and Calling:** VHF **Channel 16** serves voice **distress and calling** {{< q "3-85N2" >}}. Vessels maintain continuous watch on Channel 16 (unless exempted under GMDSS rules), initiate MAYDAY, PAN-PAN, SECURITE, or brief ship-to-ship calls on this frequency, and shift to an authorized working channel once contact is established.
2. **Channel 70 ($156.525\text{ MHz}$) — Digital Selective Calling (DSC) Only:** VHF **Channel 70** is reserved exclusively for **Digital Selective Calling (DSC)** and acknowledgement {{< q "3-85N3" >}}, and voice transmissions are prohibited. Under [ship station equipment rules]({{< relref "/element-1/kt-01-equipment-requirements.md" >}}), modern DSC marine radios include a dedicated internal Channel 70 watch receiver that monitors digital distress alerts, selective calls, and Coast Guard acknowledgements continuously while the crew listens to voice traffic on another channel.

## Operational Controls and Installation Checks

### The `USA / INT` (International) Channel-Bank Switch

Outside the United States, many marine VHF channels (such as Channels 01, 05, 07, 18, 19, 20, 21, 22, 23, 63, 65, 66, 78, 79, and 80) operate as **duplex** channels—the ship transmits near $156\text{–}157\text{ MHz}$ and receives on a paired coast-station frequency $4.6\text{ MHz}$ higher (near $161\text{–}162\text{ MHz}$) for port operations, ship movement, or public correspondence. (In U.S. waters, Channel 20 remains available as duplex alongside simplex Channel 20A.)

Because U.S. domestic coastal waters repurpose many of those marine-operator duplex pairs for ship-to-ship, Coast Guard working, and port operations (marked with an **"A"** suffix in U.S. mode, such as **21A** or **22A**), switching the **USA-INT** control from International (`INT`) to U.S. (`USA`) mode changes certain normally **duplex channels into simplex** channels {{< q "3-85N5" >}} transmitting and receiving on the lower ship frequency alone. Leaving a U.S. vessel accidentally in `INT` mode breaks communication on U.S. simplex channels such as Coast Guard Channel 22A—one of the first settings a technician checks during a harbor service call.

### Verifying GPS Data to a Marine DSC VHF Radio

Once a vessel's GPS NMEA 0183 or NMEA 2000 feed is wired into a DSC VHF transceiver, never press and hold the red distress button to test the interface—doing so transmits a live distress alert. Verify proper GPS reception safely by checking the VHF display for **latitude and longitude** (along with speed or time data) {{< q "3-85N6" >}}. *(For MMSI activation and related bench commissioning steps, see [Troubleshooting]({{< relref "/element-3/kt-81-troubleshooting.md" >}}).)*

{{< diagram src="diagrams/e3-kt85/marine-vhf-channels-and-modes.svg" caption="Marine VHF band standards: 25 kHz spacing, ±5 kHz deviation, Ch. 16 voice distress, Ch. 70 DSC, USA-INT duplex-to-simplex switch, and GPS display check (3-85N1–3-85N6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Channel spacing | **25 kHz** marine VHF grid | {{< q "3-85N1" >}} |
| Channel 16 | Voice **distress and calling** (156.800 MHz) | {{< q "3-85N2" >}} |
| Channel 70 | **DSC and acknowledgement** only (156.525 MHz) | {{< q "3-85N3" >}} |
| Peak FM deviation | **±5 kHz** wideband limit | {{< q "3-85N4" >}} |
| USA-INT control | Changes some **duplex** channels to **simplex** | {{< q "3-85N5" >}} |
| DSC GPS check | Read **latitude and longitude** on display (no distress press) | {{< q "3-85N6" >}} |

{{< pool-quiz >}}

