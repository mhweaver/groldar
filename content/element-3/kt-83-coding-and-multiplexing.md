---
title: "Coding and Multiplexing"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 83
weight: 83
status: "ai-reviewed"
summary: "Digital voice CODECs (GSM RPE, P25 Phase 2 AMBE), ASCII text exchange, and ISO 7-layer OSI Physical and Link layers."
questions:
  - "3-83M1"
  - "3-83M2"
  - "3-83M3"
  - "3-83M4"
  - "3-83M5"
  - "3-83M6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 80 — Stations in the Maritime Services (eCFR)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"
  - "USCG NAVCEN — GMDSS Digital Selective Calling (DSC) and SITOR/NBDP Documentation"

---

Uncompressed toll-quality telephony digital audio (8 kHz, 8-bit PCM) requires 64,000 bits per second, far exceeding the 4,800 to 13,000 bps capacity of a narrow 12.5 kHz VHF/UHF public-safety channel or a cellular TDMA slot. Modern digital radios fit clear, intelligible speech into these narrow allocations using specialized voice **CODECs** (such as **RPE** in GSM and **AMBE** in P25 Phase 2), exchange computer text via **ASCII**, and organize packet-radio networks around the **ISO 7-layer OSI reference model**.

## Digital Voice CODECs: Definition, GSM (RPE), and P25 Phase 2 (AMBE)

### 1. Voice CODEC Fundamentals
The term **CODEC** contracts **CO**der-**DEC**oder (or **CO**mpressor-**DEC**ompressor). On transmit, a voice CODEC digitizes and compresses microphone speech into a compact binary stream ready for error correction and optional encryption; on receive, it decodes that stream back into audible speech. Put simply, a **CODEC** is a coder/decoder IC or circuit block that converts a voice signal into a predetermined digital format for encrypted transmission {{< q "3-83M1" >}}.

### 2. GSM Digital Mobile CODEC: Regular-Pulse Excited (RPE)
The original **GSM (Global System for Mobile Communications)** full-rate digital cellular standard modeled the human vocal tract with a 13 kbps **RPE-LTP** (*Regular-Pulse Excitation — Long-Term Prediction*) vocoder, making **Regular-Pulse Excited (RPE)** the classic GSM digital mobile radio CODEC {{< q "3-83M2" >}}.

### 3. P25 Phase 2 Public-Safety CODEC: AMBE
APCO Project 25 public-safety radios evolved from Phase 1 (12.5 kHz FDMA using the IMBE vocoder) to **Phase 2**, which uses two-slot TDMA—applying the time-division multiplexing concepts introduced in [Pulse Modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}})—to pack two simultaneous voice channels inside the same 12.5 kHz channel. To deliver intelligible emergency voice at half the per-slot bitrate, Phase 2 P25 radios use the **AMBE** (*Advanced Multi-Band Excitation*) CODEC {{< q "3-83M5" >}}.

## Computer Data Exchange Code: ASCII

Digital radios carry plain text and telemetry right alongside compressed speech—from GPS position strings to dispatch messages. While 5-bit **Baudot** code served legacy radioteletype (RTTY) and **Morse** served manual CW operators—with maritime radio telex later adding error-protected framing in [MF-HF, SSB-SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}})—modern computers, serial GPS receivers (NMEA 0183 sentences), and packet-radio terminals standardized on the 7-bit **ASCII** (*American Standard Code for Information Interchange*) character set. Mapping 128 uppercase and lowercase letters, numerals, punctuation marks, and control characters uniformly across platforms, **ASCII** has gained the widest acceptance for exchanging data between computers {{< q "3-83M3" >}}.

## The ISO 7-Layer OSI Reference Model

To let radios, modems, TNCs (Terminal Node Controllers), and computers from different manufacturers interoperate over packet-radio networks, the **International Organization for Standardization (ISO)** defined the seven-layer **OSI (Open Systems Interconnection)** reference model (from Layer 1 at the hardware interface up to Layer 7 at the user application):

1. **Layer 1 — Physical Layer:** The bottom hardware layer defining voltage levels, cables, RF modulation, bit timing, and hardware handshaking signals (`RTS`/`CTS`, carrier detect). In this model, the **physical layer** governs the actual transmission of raw data and handshaking signals {{< q "3-83M4" >}}.
2. **Layer 2 — Data Link Layer (Link Layer):** Accepts bitstreams from the Physical Layer, packages them into structured **frames** with addresses and CRC error-checking checksums (such as AX.25 packet-radio frames), and manages retransmission and flow control. At this layer, the **link layer** organizes bits into frames and regulates data flow {{< q "3-83M6" >}}.
3. *(Layers 3–7 for complete context: Layer 3 = Network [routing], Layer 4 = Transport [end-to-end reliability], Layer 5 = Session, Layer 6 = Presentation, Layer 7 = Application.)*

{{< diagram src="diagrams/e3-kt83/codecs-ascii-and-osi-layers.svg" caption="ISO 7-layer OSI stack highlighting Physical and Link layers alongside GSM RPE and P25 Phase 2 AMBE CODECs and ASCII text exchange (3-83M1–3-83M6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Voice CODEC | Converts voice to a **digital format** for encrypted links | {{< q "3-83M1" >}} |
| GSM CODEC | **Regular-Pulse Excited (RPE)** vocoder | {{< q "3-83M2" >}} |
| Computer text exchange | **ASCII** (7-bit standard across computers & NMEA 0183) | {{< q "3-83M3" >}} |
| OSI Physical layer (L1) | Actual data transmission & **handshaking signals** | {{< q "3-83M4" >}} |
| P25 Phase 2 CODEC | **AMBE** (*Advanced Multi-Band Excitation*) | {{< q "3-83M5" >}} |
| OSI Link layer (L2) | Groups bits into **frames** & controls **data flow** | {{< q "3-83M6" >}} |

{{< pool-quiz >}}

