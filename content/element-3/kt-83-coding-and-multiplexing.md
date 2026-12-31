---
title: "Coding and Multiplexing"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 83
weight: 83
status: "draft"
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
  - "Original engineering synthesis (public-domain digital voice vocoders, ASCII encoding, and ISO/OSI networking layers)"
---

## Overview & Commercial Radio Context

Sending uncompressed studio-quality digital audio over a narrow 12.5 kHz VHF/UHF public-safety channel or a crowded cellular TDMA slot is impossible—raw digitized voice takes 64,000 bits per second, whereas a narrow digital radio channel only carries 4,800 to 13,000 bps! Modern digital radios squeeze clear, intelligible (and optionally encrypted!) human speech into tiny bitrates using specialized voice **CODECs** (such as **RPE** in GSM and **AMBE** in P25 Phase 2), exchange computer text universally via **ASCII**, and structure packet-radio data networks around the **ISO 7-layer OSI reference model**.

---

## Digital Voice CODECs: Definition, GSM (RPE), and P25 Phase 2 (AMBE)

### 1. What Is a CODEC? (`3-83M1`)
The word **CODEC** is a contraction of **CO**der-**DEC**oder (or **CO**mpressor-**DEC**ompressor). On transmit, a voice CODEC digitizes and mathematically compresses microphone speech into a compact binary stream (ready for error correction and optional encryption); on receive, it decodes that binary stream back into audible speech!

In the exact wording of the FCC Element 3 pool, **a CODEC is a coder/decoder IC or circuitry that converts a voice signal into a predetermined digital format for encrypted transmission** {{< q "3-83M1" >}}.

### 2. GSM Digital Mobile CODEC: Regular-Pulse Excited (RPE) (`3-83M2`)
The original **GSM (Global System for Mobile Communications)** full-rate digital cellular standard modeled the human vocal tract using a 13 kbps **RPE-LTP** (*Regular-Pulse Excitation — Long-Term Prediction*) vocoder. Accordingly, **GSM uses a Regular-Pulse Excited (RPE) CODEC for digital mobile radio system communications** {{< q "3-83M2" >}}.

### 3. P25 Phase 2 Public-Safety CODEC: AMBE (`3-83M5`)
APCO Project 25 public-safety radios evolved from Phase 1 (FDMA, 12.5 kHz channel, using the IMBE vocoder) to **Phase 2** (2-slot TDMA packing *two* simultaneous voice channels inside that exact same 12.5 kHz channel!). To fit clean, intelligible emergency voice into half the bitrate, Phase 2 upgraded to the **AMBE+2** (*Advanced Multi-Band Excitation*) vocoder! Accordingly, **the AMBE CODEC is used in Phase 2 P25 radios** {{< q "3-83M5" >}}.

---

## Computer Data Exchange Code: ASCII

While 5-bit **Baudot** code powered legacy radioteletype (RTTY) and **Morse** served manual CW operators, modern computers, serial GPS receivers (NMEA 0183 sentences!), and packet-radio terminals standardized on the 7-bit **ASCII** (*American Standard Code for Information Interchange*) character set—mapping 128 uppercase/lowercase letters, numerals, punctuation, and control characters uniformly across every computer platform on Earth. Therefore, **ASCII is the code that has gained the widest acceptance for exchange of data from one computer to another** {{< q "3-83M3" >}}.

---

## The ISO 7-Layer OSI Reference Model (Packet Radio)

To let radios, modems, TNCs (Terminal Node Controllers), and computers from different manufacturers talk seamlessly over packet-radio networks, the **International Organization for Standardization (ISO)** created the seven-layer **OSI (Open Systems Interconnection)** reference model (from bottom Layer 1 up to top Layer 7):

1. **Layer 1 — Physical Layer:** The bottom-most hardware layer—voltage levels, cables, RF modulation, bit timing, and hardware handshaking signals (`RTS`/`CTS`, carrier detect). Formally, **the physical layer is the level responsible for the actual transmission of data and handshaking signals** {{< q "3-83M4" >}}.
2. **Layer 2 — Data Link Layer (Link Layer):** Takes raw bitstreams from the Physical Layer, bundles them into structured **frames** with addresses and CRC error-checking checksums (such as AX.25 packet radio frames), and regulates **data flow** and retransmission! Formally, **the link layer arranges the bits into frames and controls data flow** {{< q "3-83M6" >}}.
3. *(Layers 3–7 for complete context: Layer 3 = Network [routing], Layer 4 = Transport [end-to-end reliability], Layer 5 = Session, Layer 6 = Presentation, Layer 7 = Application.)*

{{< diagram src="diagrams/e3-kt83/codecs-ascii-and-osi-layers.svg" caption="ISO 7-layer OSI stack highlighting Physical and Link layers alongside GSM RPE and P25 Phase 2 AMBE CODECs and ASCII text exchange (3-83M1–3-83M6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **OSI Layer 1 vs. Layer 2 (`3-83M4` vs. `3-83M6`):**
  - Actual transmission of data & **handshaking signals** $\rightarrow$ **Physical layer** (Layer 1, `3-83M4`).
  - Arranges bits into **frames** & **controls data flow** $\rightarrow$ **Link layer** (Layer 2, `3-83M6`).
- **Two CODEC Acronyms (`3-83M2`, `3-83M5`):** **GSM** uses **RPE** (*Regular-Pulse Excited*); **Phase 2 P25** uses **AMBE** (remember Phase 1 used IMBE, Phase 2 upgraded to **AMBE**!).

{{< pool-quiz >}}
