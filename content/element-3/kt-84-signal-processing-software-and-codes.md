---
title: "Signal Processing, Software and Codes"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 84
weight: 84
status: "ai-reviewed"
summary: "Software Defined Radio (SDR) and DSP boundaries, 10-bit GMDSS-DSC error coding, 7-bit SITOR constant-ratio code, idle signal (a), and GSM TDM."
questions:
  - "3-84M1"
  - "3-84M2"
  - "3-84M3"
  - "3-84M4"
  - "3-84M5"
  - "3-84M6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 80 — Stations in the Maritime Services (eCFR)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"
  - "USCG NAVCEN — GMDSS Digital Selective Calling (DSC) and SITOR/NBDP Documentation"

---

Modern commercial and maritime radios combine reconfigurable software architectures with structured bit-level framing. On the hardware side, **Software Defined Radios (SDRs)** move traditional analog mixers, filters, modulators, and detectors into programmable **DSP** algorithms, though software still cannot alter external antenna impedance. On the air interface, those digital processors handle both **error-control coding**—protecting **GMDSS-DSC** and **SITOR** links across noisy HF ocean paths—and **channel sharing**, slicing a single **GSM** carrier into repeating time slots so multiple callers share one RF channel without colliding.

## Software Defined Radio (SDR) and What DSP Cannot Control

**SDR** stands for **Software Defined Radio** {{< q "3-84M1" >}}—an architecture in which functions traditionally built from fixed analog hardware (IF bandpass filters, modulators, demodulators, AGC, squelch, and frequency tuning) are implemented mathematically in software running on a DSP, FPGA, or processor across the ADC/DAC interface introduced in [Counters, Dividers, Converters]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}).

Alongside receiver audio filtering and noise subtraction (examined in [Audio & Squelch Circuits]({{< relref "/element-3/kt-49-audio-squelch-circuits.md" >}})), DSP algorithms readily control **frequency** (via NCO/DDS tuning), **modulation** (synthesizing SSB, FM, AM, FSK, or QAM waveforms), and **detection** (digital demodulation). What DSP *cannot* directly control is **Standing Wave Ratio (SWR)** {{< q "3-84M2" >}}, because SWR depends strictly on the physical impedance match between the transmission line and the external antenna—only physical antenna adjustments or a hardware impedance-matching network (ATU) can alter SWR.

## Framing Bits for Noise Immunity and Shared Channels

Once signals live inside digital hardware as streams of ones and zeros, two closely related framing jobs keep real-world radio links dependable: adding **error-control structure** so noisy HF paths cannot silently corrupt distress messages, and organizing **time slots** so multiple cellular subscribers share a single carrier cleanly.

### 1. GMDSS-DSC 10-Bit Error-Correcting Code
HF marine signals reflect off a turbulent, fading ionosphere filled with atmospheric static, where uncoded 5-bit Baudot telex prints garbled characters whenever a noise burst flips a bit. Every symbol inside a **GMDSS Digital Selective Calling (DSC)** alert (defined by ITU-R M.493) is encoded as a **10-bit word**: **7 data bits** (symbol values `00` through `127`) followed immediately by a **3-bit error-correcting code** equal to the exact count of `0` (B-element) bits inside those 7 data bits {{< q "3-84M3" >}}. If static flips a bit in transit, the count no longer matches, flagging the character for recovery through DSC's repeated time-diversity transmission.

### 2. SITOR-A (ARQ) and SITOR-B (FEC) 7-Bit Constant-Ratio Code
**SITOR** (*Simplex Teletype Over Radio*, also called NBDP—Narrow-Band Direct Printing, defined by ITU-R M.476/M.625 and used for **NAVTEX** broadcasts) takes a different self-checking approach to support the ARQ, FEC, and SFEC modes covered in [MF-HF, SSB-SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}}). Each SITOR-A and SITOR-B character uses a **7-bit constant-ratio code** containing **4 "zeros" (B-elements) and 3 "ones" (Y-elements)** {{< q "3-84M4" >}}. Because only $\binom{7}{3} = 35$ combinations satisfy that 4:3 weight, any single bit flip breaks the ratio immediately—triggering a repeat request in SITOR-A (ARQ) or printing an error asterisk in SITOR-B (FEC).

In SITOR-B (FEC) mode, the transmitting station sends alternating phasing signals before traffic begins so receiving teleprinters lock onto 7-bit character boundaries and the 280 ms time-diversity offset. Within that alphabet, **Idle Signal ($\alpha$)**—written as `(a)` in legacy pool text (`0000111`, four zeros followed by three ones)—serves as **FEC Phasing Signal 1** {{< q "3-84M5" >}}, paired with **Idle Signal ($\beta$)** as FEC Phasing Signal 2.

| SITOR Control Signal | Primary Role |
| :--- | :--- |
| **Idle Signal ($\alpha$)** (`0000111`) | **FEC Phasing Signal 1** (and ARQ standby/control-signal idle) |
| **Idle Signal ($\beta$)** | **FEC Phasing Signal 2** (alternated with $\alpha$ during phasing, and idle fill in ARQ blocks) |
| **Signal Repetition (`RQ`)** | ARQ repeat request when a block fails the 4:3 constant-ratio check |
| **Control Signal 1 (`CS1`)** | ARQ acknowledgement requesting **Block 1** (`CS2` requests Block 2) |

### 3. From Protected Frames to Shared Cellular Slots: GSM TDM
The same disciplined bit timing that keeps SITOR and DSC synchronized over HF also lets cellular systems pack multiple callers onto one RF channel. Connecting directly to the TDMA principles introduced in [Types of Transmissions]({{< relref "/element-3/kt-82-types-of-transmissions.md" >}}), **GSM** divides each 200 kHz radio carrier into repeating 8-slot frames so up to eight subscribers take turns transmitting brief bursts in assigned slices—an arrangement known as **Time Division Multiplex (TDM)** {{< q "3-84M6" >}}.

{{< diagram src="diagrams/e3-kt84/sdr-dsp-dsc-sitor-gsm.svg" caption="SDR/DSP scope, 10-bit GMDSS-DSC error-correcting code, 7-bit SITOR constant-ratio code (4 zeros, 3 ones), idle signal α, and GSM TDM (3-84M1–3-84M6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| SDR acronym | **Software Defined Radio** | {{< q "3-84M1" >}} |
| DSP limitation | Controls freq, mod, detect — **not SWR** | {{< q "3-84M2" >}} |
| GMDSS-DSC code | **10-bit**: 7 data bits + 3-bit error check | {{< q "3-84M3" >}} |
| SITOR-A / -B code | **7-bit constant ratio**: 4 "zeros", 3 "ones" | {{< q "3-84M4" >}} |
| SITOR Idle Signal ($\alpha$) | `0000111` = **FEC Phasing Signal 1** *(pool: `(a)`)* | {{< q "3-84M5" >}} |
| GSM channel sharing | **Time Division Multiplex (TDM)** (links to KT 82 TDMA) | {{< q "3-84M6" >}} |

{{< pool-quiz >}}

