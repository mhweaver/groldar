---
title: "Types of Transmissions"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 82
weight: 82
status: "ai-reviewed"
summary: "Frequency-hopping and direct-sequence spread spectrum, TDMA time slots, PCS CDMA/GSM techniques, and J3E SSB voice emission."
questions:
  - "3-82M1"
  - "3-82M2"
  - "3-82M3"
  - "3-82M4"
  - "3-82M5"
  - "3-82M6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 80 — Stations in the Maritime Services (eCFR)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"
  - "USCG NAVCEN — GMDSS Digital Selective Calling (DSC) and SITOR/NBDP Documentation"

---

Modern commercial radio systems share crowded allocations by shifting from fixed single-user channels to **spread-spectrum** techniques (**Direct Sequence** and **Frequency Hopping**), **Time-Division Multiple Access (TDMA)** digital two-way radios, and **Personal Communications Systems (PCS)** cellular standards (**CDMA** and **GSM**), operating alongside enduring analog emissions such as HF marine **J3E** single-sideband voice.

## Spread-Spectrum Systems: Direct Sequence and Frequency Hopping

As introduced in [Technology]({{< relref "/element-3/kt-56-technology.md" >}}), **spread-spectrum communication** describes a wide-bandwidth transmission method in which the RF carrier shifts frequencies according to a predetermined sequence {{< q "3-82M1" >}}, distributing signal energy across far more spectrum than the raw information requires in order to resist narrowband interference, multipath fading, and unauthorized interception.

Across commercial wireless links, GPS, Bluetooth, and tactical radios, most RF applications use two spread-spectrum architectures—**Direct Sequence** and **Frequency Hopping** {{< q "3-82M2" >}}:

1. **Frequency-Hopping Spread Spectrum (FHSS):** The transmitter rapidly shifts its narrowband carrier center frequency many times per second according to a pseudo-random channel list, while the synchronized receiver hops in lockstep {{< q "3-82M3" >}}.
2. **Direct-Sequence Spread Spectrum (DSSS):** Instead of hopping a carrier across channels, the transmitter multiplies its slower digital data bits directly by a much faster pseudo-random binary "chipping" sequence (PN code), spreading the signal continuously across a wide band (the core mechanism behind GPS and CDMA).

## Multiple Access & PCS Cellular Techniques: TDMA, CDMA, and GSM

Because radio spectrum is scarce, commercial two-way radio networks and cellular Personal Communications Systems (PCS) carry multiple simultaneous callers on shared RF channels using **multiple-access** schemes:

* **TDMA (Time-Division Multiple Access):** A **TDMA** radio uses separate repeating time slots to carry multiple conversations sequentially on a single RF channel {{< q "3-82M4" >}}—User 1 transmits during Slot 1, User 2 during Slot 2, and so on, fast enough that every listener hears continuous real-time speech (used in GSM cellular, DMR, and Phase 2 P25 digital two-way radios).
* **PCS Cellular Call-Separation Standards:** In classic North American **Personal Communications Systems (PCS)** (1,850–1,990 MHz), the two most common coding and multiple-access techniques used to separate different calls are **CDMA** and **GSM** {{< q "3-82M6" >}}:
  - **CDMA (Code Division Multiple Access):** Uses Direct-Sequence spread spectrum with unique orthogonal spreading codes so multiple callers transmit simultaneously across the same wide frequency band.
  - **GSM (Global System for Mobile Communications):** Pairs **TDMA** (8 time slots per 200 kHz channel) with FDMA frequency channels.

## Enduring Analog Emission: `J3E` SSB Voice

Alongside those digital multiple-access and spread-spectrum links, commercial maritime and aviation HF circuits still rely on analog voice—identified under international ITU and FCC rules by a standardized 3-character **emission designator** (`Modulation Type` + `Nature of Modulating Signal` + `Type of Information`):

- **`A3E`:** Double-sideband full-carrier AM (`A`), single analog channel (`3`), telephony/voice (`E`) — e.g., aviation VHF voice.
- **`F3E`:** Frequency modulation (`F`), single analog channel (`3`), telephony/voice (`E`) — e.g., marine VHF FM (see [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}})).
- **`A1A`:** On-off keyed double-sideband AM (`A`), single digital channel without modulating subcarrier (`1`), aural telegraphy/CW Morse (`A`).
- **`J3E`:** Single-sideband **suppressed-carrier** (`J`), single analog channel (`3`), telephony/voice (`E`).

In commercial and maritime HF service—as operated on shipboard transceivers in [MF-HF Equipment Controls]({{< relref "/element-1/kt-15-mf-hf-equipment-controls.md" >}}) and analyzed in [SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}})—SSB voice transmissions normally use **J3E** emissions, which consist of one sideband and a suppressed carrier {{< q "3-82M5" >}}.

{{< diagram src="diagrams/e3-kt82/spread-spectrum-tdma-and-j3e.svg" caption="Modern transmission methods: FHSS vs. DSSS spread spectrum, TDMA time slots, PCS CDMA/GSM standards, and J3E SSB emission (3-82M1–3-82M6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Spread spectrum | Carrier shifts frequencies on a **predetermined sequence** | {{< q "3-82M1" >}} |
| Main spread-spectrum types | **Direct Sequence** (DSSS) and **Frequency Hopping** (FHSS) | {{< q "3-82M2" >}} |
| Frequency-hopping link | Synchronized transmitter & receiver hop together across channels | {{< q "3-82M3" >}} |
| TDMA | Multiple conversations share one RF channel via **time slots** | {{< q "3-82M4" >}} |
| SSB voice emission | **`J3E`** (single sideband, suppressed carrier, voice) | {{< q "3-82M5" >}} |
| PCS call separation | **CDMA** and **GSM** | {{< q "3-82M6" >}} |

{{< pool-quiz >}}

