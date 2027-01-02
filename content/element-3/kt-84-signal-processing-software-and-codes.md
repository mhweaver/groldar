---
title: "Signal Processing, Software and Codes"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 84
weight: 84
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain SDR/DSP architecture, ITU-R M.493 DSC coding, ITU-R M.476 SITOR coding, and GSM TDM)"
---

Modern commercial and maritime radios combine reconfigurable software architectures with structured digital error-control codes. On the hardware side, **Software Defined Radios (SDRs)** move traditional analog mixers, filters, modulators, and detectors into programmable **DSP** algorithms, though software still cannot alter external antenna impedance. On the maritime signaling side, Global Maritime Distress and Safety System (**GMDSS**) **Digital Selective Calling (DSC)** and **SITOR** (Simplex Teletype Over Radio / NBDP marine telex) rely on 10-bit error-checking and 7-bit constant-ratio binary codes to remain reliable across noisy HF ocean paths.

## Software Defined Radio (SDR) and What DSP Cannot Control

* **Software Defined Radio:** **SDR** stands for **Software Defined Radio** {{< q "3-84M1" >}}—an architecture in which functions traditionally built from fixed analog hardware (IF bandpass filters, modulators, demodulators, AGC, squelch, and frequency tuning) are implemented mathematically in software running on a DSP, FPGA, or processor across the ADC/DAC interface introduced in [Counters, Dividers, Converters]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}).
* **Capabilities and Limits of DSP:** Alongside receiver audio filtering and noise subtraction (examined in [Audio & Squelch Circuits]({{< relref "/element-3/kt-49-audio-squelch-circuits.md" >}})), digital signal processing algorithms readily **control frequency** (via NCO/DDS tuning), **control modulation** (synthesizing SSB, FM, AM, FSK, or QAM waveforms), and **control detection** (digital demodulation). What DSP *cannot* directly control is **Standing Wave Ratio (SWR)**, because SWR depends strictly on the physical impedance match between the transmission line and the external antenna—only physical antenna adjustments or a hardware impedance-matching network (ATU) can change SWR. Thus, in a modern DSP radio, the DSP does *not* control SWR {{< q "3-84M2" >}}.

## Maritime GMDSS Error-Correcting Codes: DSC and SITOR

HF marine signals reflect off a turbulent, fading ionosphere filled with atmospheric static. Uncoded 5-bit Baudot telex prints corrupted characters whenever a noise burst flips a single bit, so maritime GMDSS standards use two self-checking binary codes:

### 1. GMDSS-DSC 10-Bit Error-Correcting Code
Every symbol inside a **GMDSS Digital Selective Calling (DSC)** alert (defined by ITU-R M.493) is encoded as a **10-bit word**:
- First come **7 bits of data** (carrying symbol values `00` through `127`).
- Immediately appended to those 7 data bits is a **3-bit binary error-checking count** equal to the exact number of `0` (B-element) bits contained in the 7-bit data field. If static flips a bit during transmission, the count no longer matches, flagging the character for recovery through DSC's repeated time-diversity transmission.

Accordingly, **GMDSS-DSC** transmissions use a **10-bit error-correcting code** starting with 7 bits of data followed by a 3-bit error-correcting code {{< q "3-84M3" >}}.

### 2. SITOR-A (ARQ) and SITOR-B (FEC) 7-Bit Constant-Ratio Code
**SITOR** (*Simplex Teletype Over Radio*, also called NBDP — Narrow-Band Direct Printing, defined by ITU-R M.476/M.625 and used for **NAVTEX** broadcasts) employs a **constant-weight 7-bit code** in which every valid character shares the same ratio of zeros and ones—supporting the ARQ, FEC, and SFEC operating modes covered in [MF-HF, SSB-SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}}):
- Specifically, in the code used for **SITOR-A** and **SITOR-B** transmissions, each character consists of **7 bits with 4 "zeros" (B-elements) and 3 "ones" (Y-elements)** {{< q "3-84M4" >}}. Because there are $\binom{7}{3} = 35$ valid 4:3 combinations, any single bit flip breaks the constant ratio immediately—triggering an automatic repeat request in SITOR-A (ARQ) or printing an error asterisk in SITOR-B (FEC).

In SITOR-B (FEC) mode, the transmitting station sends alternating phasing signals before traffic begins so receiving teleprinters lock onto the 7-bit character boundaries and the 280 ms time-diversity offset. Within that constant-ratio alphabet, **Idle Signal (a) (`0000111`)**—four zeros followed by three ones—is used for **FEC Phasing Signal 1** {{< q "3-84M5" >}}, paired with Idle Signal ($\beta$) as FEC Phasing Signal 2.

| SITOR Control Signal | Primary Role |
| :--- | :--- |
| **Idle Signal ($\alpha$)** (`0000111`) | **FEC Phasing Signal 1** (and ARQ standby/control-signal idle) |
| **Idle Signal ($\beta$)** | **FEC Phasing Signal 2** (alternated with $\alpha$ during phasing, and idle fill in ARQ blocks) |
| **Signal Repetition (`RQ`)** | ARQ repeat request when a block fails the 4:3 constant-ratio check |
| **Control Signal 1 (`CS1`)** | ARQ acknowledgement requesting **Block 1** (`CS2` requests Block 2) |

## Sharing One GSM Radio Channel: Time Division Multiplex

Building on the channel-sharing principles in [Types of Transmissions]({{< relref "/element-3/kt-82-types-of-transmissions.md" >}}), a single 200 kHz **GSM** radio frequency carrier divides time into repeating 8-slot frames so up to eight mobile callers take turns transmitting brief bursts in their assigned slices. Accordingly, **Time Division Multiplex (TDM)** is the principle that allows multiple conversations to share one GSM radio channel {{< q "3-84M6" >}}.

{{< diagram src="diagrams/e3-kt84/sdr-dsp-dsc-sitor-gsm.svg" caption="SDR/DSP scope, 10-bit GMDSS-DSC error-correcting code, 7-bit SITOR constant-ratio code (4 zeros, 3 ones), idle signal (a), and GSM TDM (3-84M1–3-84M6)." >}}

## Quick Exam Checkpoints

- **SITOR Constant-Ratio Order:** Remembering **`0000111`** (`Idle Signal (a)` = FEC Phasing Signal 1) confirms the SITOR character ratio: **4 "zeros" and 3 "ones"** (not 3 zeros and 4 ones).
- **GMDSS-DSC Bit Order:** **7 data bits first**, followed by the **3-bit error-correcting code** (10 bits total).
- **DSP Limitation:** DSP controls frequency, modulation, and detection—it does *not* control **SWR**.

{{< pool-quiz >}}
