---
title: "Types of Transmissions"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 82
weight: 82
status: "draft"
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
  - "Original engineering synthesis (public-domain ITU emission designators, spread-spectrum, TDMA, and PCS wireless standards)"
---

## Overview & Commercial Radio Context

Subelement M shifts from individual analog components up to complete modern **digital and RF communications systems**—bridging classic HF marine **J3E single-sideband voice** with modern **spread-spectrum** techniques (**Direct Sequence** and **Frequency Hopping**), **Time-Division Multiple Access (TDMA)** digital two-way radios, and commercial **Personal Communications Systems (PCS)** cellular standards (**CDMA** and **GSM**).

---

## Spread-Spectrum Systems: Direct Sequence and Frequency Hopping

Recall from Key Topic 56 (`3-56G4`) that **spread spectrum communication is the wide-bandwidth communications system in which the RF carrier frequency varies according to some predetermined sequence** {{< q "3-82M1" >}}—spreading energy over a far wider bandwidth than the raw information requires in order to resist interference, multipath fading, and unauthorized interception.

Across commercial wireless links, GPS, Bluetooth, Wi-Fi, and secure tactical radios, **the two types of spread spectrum systems used in most RF communications applications are Direct Sequence and Frequency Hopping** {{< q "3-82M2" >}}:

1. **Frequency-Hopping Spread Spectrum (FHSS):** The transmitter rapidly jumps its narrowband carrier from one frequency channel to another dozens or hundreds of times every second following a secret shared list of channels, while the synchronized receiver hops in exact lockstep! Formally, **frequency hopping is the term used to describe a spread spectrum communications system where the center frequency of a conventional carrier is altered many times per second in accordance with a pseudo-random list of channels** {{< q "3-82M3" >}}.
2. **Direct-Sequence Spread Spectrum (DSSS):** Instead of hopping a carrier across channels, the transmitter multiplies its slow digital data bits directly by a much faster pseudo-random binary "chipping" sequence (PN code), spreading the signal smoothly across a wide chunk of spectrum simultaneously (the core mechanism behind GPS and CDMA!).

---

## Multiple Access & PCS Cellular Techniques: TDMA, CDMA, and GSM

Radio spectrum is scarce and expensive, so commercial two-way radio networks and cellular Personal Communications Systems (PCS) pack multiple simultaneous callers onto shared RF channels using **multiple-access** schemes:

* **TDMA (Time-Division Multiple Access):** Slices one single RF channel into repeating microsecond or millisecond slices so User 1 transmits during Slot 1, User 2 during Slot 2, User 3 during Slot 3, and so on—so fast that every user hears continuous real-time speech! Formally, **a TDMA radio uses separate time slots to carry multiple conversations sequentially** {{< q "3-82M4" >}} (used in GSM cellular, DMR/MotoTRBO, and Phase 2 P25 digital two-way radios!).
* **PCS Cellular Call-Separation Standards (`3-82M6`):** In classic North American **Personal Communications Systems (PCS)** (1,850–1,990 MHz digital cellular), **the two most-used PCS coding/access techniques used to separate different calls are CDMA and GSM** {{< q "3-82M6" >}}:
  - **CDMA (Code Division Multiple Access):** Uses Direct-Sequence spread spectrum with unique orthogonal mathematical codes so dozens of callers transmit simultaneously on the exact same wide frequency band!
  - **GSM (Global System for Mobile Communications):** Uses **TDMA** (8 time slots per 200 kHz channel) paired with FDMA frequency channels!

---

## ITU Emission Designator for SSB Voice: `J3E`

Under international ITU and FCC radio regulations, every radio transmission is tagged with a standardized 3-character **emission designator** (`Modulation Type` + `Nature of Modulating Signal` + `Type of Information`):
- **`A3E`:** Double-sideband full-carrier AM (`A`), single analog channel (`3`), telephony/voice (`E`) — e.g., aviation VHF voice.
- **`F3E`:** Frequency modulation (`F`), single analog channel (`3`), telephony/voice (`E`) — e.g., marine VHF FM.
- **`A1A`:** Unmodulated on-off keyed AM (`A`), single digital channel without subcarrier (`1`), aural telegraphy/CW Morse (`A`).
- **`J3E`:** Single-sideband **suppressed-carrier** (`J`), single analog channel (`3`), telephony/voice (`E`)!

Therefore, **the correct statement about SSB voice transmissions is that they normally use J3E emissions, which consist of one sideband and a suppressed carrier** {{< q "3-82M5" >}}.

{{< diagram src="diagrams/e3-kt82/spread-spectrum-tdma-and-j3e.svg" caption="Modern transmission methods: FHSS vs. DSSS spread spectrum, TDMA time slots, PCS CDMA/GSM standards, and J3E SSB emission (3-82M1–3-82M6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Emission Designators (`3-82M5`):** Memorize the big four: **`J3E` = SSB suppressed-carrier voice**; `A3E` = AM voice; `F3E` = FM voice; `A1A` = CW Morse.
- **Spread Spectrum Pair (`3-82M2`):** **Direct Sequence and Frequency Hopping** (don't pick QPSK/QAM—those are digital modulation constellations, not spread-spectrum types!).
- **PCS Pair (`3-82M6`):** **CDMA and GSM** (again, not QPSK/QAM!).

{{< pool-quiz >}}
