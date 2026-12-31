---
title: "MF-HF Equipment Controls"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 15
weight: 15
status: "draft"
summary: "Selecting J3E voice vs. F1B/J2B telex modes, receiving traffic lists (SSB/FEC), simplex distress frequencies, power discipline, and RIT/Clarifier tuning."
questions:
  - "1-15C1"
  - "1-15C2"
  - "1-15C3"
  - "1-15C4"
  - "1-15C5"
  - "1-15C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 15 — 1-15C1 through 1-15C6)"
  - "47 CFR § 80.207, § 80.369, § 80.1101 — Maritime emission designators and MF/HF distress frequencies (eCFR)"
---

## Choosing the Right Emission Mode: Voice vs. Telex (NBDP)

An MF/HF marine transceiver serves two very different communications worlds on the same bands—spoken **radiotelephony** and printed **narrow-band direct-printing (NBDP / SITOR) telex**. Selecting the wrong emission mode guarantees unreadable noise at the receiving end.

- **Voice calls to a coast station (or ship):** Select **`J3E`** (single-sideband suppressed-carrier telephony, upper sideband in maritime service) {{< q "1-15C3" >}}.
- **Telex / NBDP / SITOR calls to a coast station:** Select **`F1B` or `J2B`** (depending on the transceiver manufacturer) {{< q "1-15C5" >}}. Both produce frequency-shift keying (FSK) suited for digital teleprinter text.
- **Receiving high-seas traffic lists:** High-seas shore stations broadcast periodic lists of vessels for which they hold messages using either spoken **SSB** voice or **FEC** (Forward Error Correction, broadcast one-way SITOR mode—*not* ARQ, which requires a two-way handshake with a single station). Therefore, select **SSB and FEC** modes {{< q "1-15C1" >}}.

## Why MF/HF Distress Uses Six Assigned Simplex Frequencies

Across the MF and HF maritime bands, six dedicated radiotelephony/NBDP distress-and-safety frequencies exist (one in MF at 2 MHz—`2182 kHz`—plus five in HF: 4, 6, 8, 12, and 16 MHz). All MF/HF Distress, Urgency, and Safety communications operate **exclusively in simplex mode on those six assigned frequencies** for two complementary reasons {{< q "1-15C2" >}}:

- **For non-GMDSS ships:** Restricting emergency traffic to six known simplex channels maximizes the chance that nearby listening vessels hear the distress call and *both sides* of rescue coordination.
- **For GMDSS / DSC-equipped ships:** Following a DSC distress alert of the appropriate priority, shifting immediately to the paired simplex voice/telex distress frequency maximizes the chance that other vessels hear the follow-on distress traffic.

## Power Discipline on Long-Range Bands

Unlike line-of-sight VHF, MF and HF sky waves bounce thousands of miles across oceans. Cranking the transmitter to full power when 50 watts clears the link simply wastes fuel/battery capacity and blasts interference across entire ocean basins. Set MF/HF transmitter power **to the lowest level necessary for effective communications** {{< q "1-15C4" >}}.

## Receiver Incremental Tuning (RIT / "Clarifier")

Because single-sideband (`J3E`) omits the carrier, even a tiny frequency offset between two stations turns normal speech into a high-pitched "Donald Duck" squeal or muddy bass. The **RIT (Receiver Incremental Tuning)** or **"Clarifier"** knob acts as a **fine-tune control strictly on the *receive* frequency** {{< q "1-15C6" >}}. Adjusting it cleans up the incoming voice without shifting your own transmit frequency off channel (which would force the other operator to chase you up and down the dial).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Modes to receive high-seas traffic lists | **SSB and FEC** (FEC = one-way broadcast, not ARQ) | {{< q "1-15C1" >}} |
| Why MF/HF distress uses 6 simplex frequencies | Maximizes reception for **both non-GMDSS AND GMDSS/DSC** ships | {{< q "1-15C2" >}} |
| Emission for MF/HF voice call | **`J3E`** (single-sideband telephony) | {{< q "1-15C3" >}} |
| Proper MF/HF power setting | **Lowest level necessary** for effective comms | {{< q "1-15C4" >}} |
| Emission for MF/HF TELEX / NBDP call | **`F1B` or `J2B`** (depends on manufacturer) | {{< q "1-15C5" >}} |
| Purpose of RIT / "Clarifier" control | Fine-tunes the **receive frequency ONLY** | {{< q "1-15C6" >}} |

{{< pool-quiz >}}
