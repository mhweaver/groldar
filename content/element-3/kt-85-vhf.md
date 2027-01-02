---
title: "VHF"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 85
weight: 85
status: "fact-checked"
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

Commercial tugs, ferries, cargo vessels, and coastal craft rely on the **VHF Marine Band** ($156\text{–}162\text{ MHz}$) for harbor traffic control, bridge-to-bridge navigation safety, weather bulletins, and emergency alerting. Unlike land-mobile public safety systems that migrated to narrowband $12.5\text{ kHz}$ channels, international maritime VHF retains standardized wideband FM parameters worldwide so any vessel can communicate reliably with coast stations and passing ships. While [VHF equipment controls]({{< relref "/element-1/kt-13-vhf-equipment-controls.md" >}}) and [VHF channel selection]({{< relref "/element-1/kt-14-vhf-channel-selection.md" >}}) cover watchstanding procedures, technician-level installation and bench alignment center on channel spacing, FM deviation limits, protected distress channels, mode switching, and DSC position verification.

## Core RF Channel Parameters: 25 kHz Spacing and ±5 kHz Deviation

Under FCC Part 80 and ITU maritime radio regulations, marine VHF voice channels operate with frequency-modulated voice (`F3E`) on a fixed international channel grid:

* **Channel Spacing:** Marine VHF radio channels use **25 kHz channel spacing** {{< q "3-85N1" >}}, placing adjacent assignments such as Channel 68 ($156.425\text{ MHz}$) and Channel 09 ($156.450\text{ MHz}$) $25\text{ kHz}$ apart.
* **Peak FM Deviation Limit:** Consistent with standard wideband FM alignment covered in [Measurement Procedures]({{< relref "/element-3/kt-78-measurement-procedures.md" >}}), marine VHF transmitters are limited to **±5 kHz peak deviation** {{< q "3-85N4" >}}. Over-deviating past $\pm 5\text{ kHz}$ clips audio inside neighboring receivers' $15\text{ kHz}$ IF filters and splatters into adjacent harbor channels.

## The Two Protected Distress Channels: Channel 16 and Channel 70

Two specific frequencies inside the VHF marine band are reserved internationally for emergency alerting and initial calling:

1. **Channel 16 ($156.800\text{ MHz}$) — Voice Distress, Safety, and Calling:** VHF **Channel 16** is assigned for **distress and calling** {{< q "3-85N2" >}}. Vessels maintain continuous watch on Channel 16 (unless exempted under GMDSS rules), initiate voice MAYDAY, PAN-PAN, SECURITE, or brief ship-to-ship calls on this frequency, and shift to an authorized working channel once contact is established.
2. **Channel 70 ($156.525\text{ MHz}$) — Digital Selective Calling (DSC) Only:** VHF **Channel 70** is dedicated to **Digital Selective Calling (DSC) and acknowledgement** {{< q "3-85N3" >}}, and voice transmissions are prohibited on this channel. Under [ship station equipment rules]({{< relref "/element-1/kt-01-equipment-requirements.md" >}}), modern DSC marine radios include a dedicated internal Channel 70 watch receiver that continuously monitors digital distress alerts, selective calls, and Coast Guard acknowledgements while the crew listens to voice traffic on another channel.

## Operational Controls and Installation Checks

### The `USA / INT` (International) Channel-Bank Switch

Outside the United States, many marine VHF channels (such as Channels 01, 05, 07, 18, 19, 20, 21, 22, 23, 63, 65, 66, 78, 79, and 80) operate as **duplex** channels—the ship transmits near $156\text{–}157\text{ MHz}$ and receives on a paired coast-station frequency $4.6\text{ MHz}$ higher (near $161\text{–}162\text{ MHz}$) for port operations, ship movement, or public correspondence. (In U.S. waters, Channel 20 remains available as duplex alongside simplex Channel 20A.)

Because U.S. domestic coastal waters repurpose many of those marine-operator duplex pairs for ship-to-ship, Coast Guard working, and port operations (marked with an **"A"** suffix in U.S. mode, such as **21A** or **22A**), switching a marine VHF radio from International (`INT`) to U.S. (`USA`) mode converts those paired duplex channels into **single-frequency simplex** channels that transmit and receive on the lower ship frequency alone.

Specifically, the **USA-INT** control **changes some channels that are normally duplex channels into simplex channels** {{< q "3-85N5" >}}. Leaving a U.S. vessel accidentally in `INT` mode breaks communication on U.S. simplex channels such as Coast Guard Channel 22A—one of the first settings a technician checks during a harbor service call.

### Verifying GPS Data to a Marine DSC VHF Radio

Once a vessel's GPS NMEA 0183 or NMEA 2000 cable is wired into a DSC VHF transceiver, never press and hold the red distress button to test the interface, as doing so sends a live distress alert. Instead, an installer verifies a correct GPS sentence by **looking for latitude and longitude—along with speed or time data—on the VHF display** {{< q "3-85N6" >}}.

{{< diagram src="diagrams/e3-kt85/marine-vhf-channels-and-modes.svg" caption="Marine VHF band standards: 25 kHz spacing, ±5 kHz deviation, Ch. 16 voice distress, Ch. 70 DSC, USA-INT duplex-to-simplex switch, and GPS display check (3-85N1–3-85N6)." >}}

## Quick Exam Checkpoints

- **Channel 16 vs. Channel 70:** **Channel 16** is for voice **distress and calling** {{< q "3-85N2" >}}; **Channel 70** is exclusively for **Digital Selective Calling (DSC) and acknowledgement** {{< q "3-85N3" >}}.
- **USA-INT Mode Direction:** The **USA-INT** control changes certain normally **duplex** channels into **simplex** channels (not the reverse) {{< q "3-85N5" >}}.
- **25 kHz Spacing and ±5 kHz Deviation:** Marine VHF retains **25 kHz** channel spacing {{< q "3-85N1" >}} and **±5 kHz** peak FM deviation {{< q "3-85N4" >}}, rather than land-mobile narrowband $12.5\text{ kHz}$ / $\pm 2.5\text{ kHz}$ parameters.
- **DSC GPS Verification:** Confirm NMEA reception by checking for **latitude and longitude** (plus speed/time) on the front-panel display rather than pressing the distress button {{< q "3-85N6" >}}.

{{< pool-quiz >}}
