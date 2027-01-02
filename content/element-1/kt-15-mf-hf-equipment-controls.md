---
title: "MF-HF Equipment Controls"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 15
weight: 15
status: "fact-checked"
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

Beyond line-of-sight VHF, vessels rely on medium- and high-frequency (MF/HF) transceivers for regional and oceanic communications (see [Equipment Requirements]({{< relref "/element-1/kt-01-equipment-requirements.md" >}})). Operating these long-range sets properly requires matching the emission mode, power level, and receiver tuning to the [frequencies and channel types]({{< relref "/element-1/kt-16-mf-hf-frequency-emission-selection.md" >}}) in use.

## Choosing the Right Emission Mode: Voice vs. Telex (NBDP)

An MF/HF marine transceiver serves two distinct communications modes on the same bands—spoken **radiotelephony** and printed **narrow-band direct-printing (NBDP / SITOR) telex**. Selecting the wrong emission mode prevents intelligible reception at the receiving station.

- **Voice calls to a coast station (or ship):** Select **`J3E`** (single-sideband suppressed-carrier telephony, upper sideband in maritime service) {{< q "1-15C3" >}}.
- **Telex / NBDP / SITOR calls to a coast station:** Select **`F1B` or `J2B`**, depending on the transceiver manufacturer {{< q "1-15C5" >}}. `F1B` uses direct frequency-shift keying (FSK), while `J2B` injects audio FSK into a suppressed-carrier SSB transmitter to send digital teleprinter text.
- **Receiving high-seas traffic lists:** High-seas shore stations broadcast periodic lists of vessels for which they hold messages using either spoken **SSB** voice or **FEC** (Forward Error Correction, a one-way broadcast SITOR mode rather than two-way ARQ). Select **SSB and FEC** modes to copy traffic lists {{< q "1-15C1" >}}.

## Distress Channels, Power Discipline, and Fine Tuning

Across the MF and HF maritime bands, six dedicated distress-and-safety **bands** exist (2, 4, 6, 8, 12, and 16 MHz), each with its own separate simplex frequencies for radiotelephony, NBDP telex, and DSC alerting:

| Band | Radiotelephony (`J3E`) | NBDP / SITOR (`F1B`/`J2B`) | DSC Alerting (`F1B`/`J2B`) |
| :--- | :--- | :--- | :--- |
| **2 MHz (MF)** | `2182 kHz` | `2174.5 kHz` | `2187.5 kHz` |
| **4 MHz (HF)** | `4125 kHz` | `4177.5 kHz` | `4207.5 kHz` |
| **6 MHz (HF)** | `6215 kHz` | `6268 kHz` | `6312 kHz` |
| **8 MHz (HF)** | `8291 kHz` | `8376.5 kHz` | `8414.5 kHz` |
| **12 MHz (HF)** | `12290 kHz` | `12520 kHz` | `12577 kHz` |
| **16 MHz (HF)** | `16420 kHz` | `16695 kHz` | `16804.5 kHz` |

All MF/HF Distress, Urgency, and Safety communications operate **exclusively in simplex** on those assigned band frequencies for two reasons {{< q "1-15C2" >}}: non-GMDSS vessels can hear *both sides* of rescue coordination, and GMDSS/DSC-equipped vessels can shift straight from a DSC distress alert to the paired simplex voice or telex frequency so surrounding ships catch the follow-on traffic (see [MF-HF Frequency & Emission Selection]({{< relref "/element-1/kt-16-mf-hf-frequency-emission-selection.md" >}})).

Because MF and HF sky waves carry thousands of miles across oceans, running full transmitter power when 50 watts clears the link wastes fuel or battery capacity and causes unnecessary interference far away. Always set MF/HF power to the **lowest level necessary** for effective communications {{< q "1-15C4" >}}.

Finally, because single-sideband (`J3E`) omits the carrier, even a small frequency offset between two stations turns speech into a high-pitched squeal or muddy bass. Use the **RIT (Receiver Incremental Tuning)** or **Clarifier** knob to fine-tune the **receive frequency only** {{< q "1-15C6" >}}, clearing up the incoming voice without drifting your own transmit frequency off channel.

{{< diagram src="diagrams/e1-kt15/mf-hf-modes-and-rit.svg" caption="Figure 1. MF/HF emission selection (J3E voice, F1B/J2B telex, SSB + FEC traffic lists), receive-only RIT/Clarifier tuning, and the six simplex distress bands (2, 4, 6, 8, 12, and 16 MHz)." >}}

> **Go deeper:** For the protocol details of ARQ, FEC, and SFEC error correction, see [Element 3 MF-HF, SSB-SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Modes to receive high-seas traffic lists | **SSB and FEC** (FEC = one-way broadcast, not ARQ) | {{< q "1-15C1" >}} |
| Why MF/HF distress uses 6 simplex frequencies | Maximizes reception for **both non-GMDSS and GMDSS/DSC** ships | {{< q "1-15C2" >}} |
| Emission for MF/HF voice call | **`J3E`** (single-sideband telephony) | {{< q "1-15C3" >}} |
| Proper MF/HF power setting | **Lowest level necessary** for effective comms | {{< q "1-15C4" >}} |
| Emission for MF/HF telex / NBDP call | **`F1B` or `J2B`** (depends on manufacturer) | {{< q "1-15C5" >}} |
| Purpose of RIT / "Clarifier" control | Fine-tunes the **receive frequency *only*** | {{< q "1-15C6" >}} |

{{< pool-quiz >}}
