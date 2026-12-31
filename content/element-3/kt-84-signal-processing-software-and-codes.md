---
title: "Signal Processing, Software and Codes"
element: 3
subelement: "M"
subelement_title: "Communications Technology"
key_topic: 84
weight: 84
status: "draft"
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

## Overview & Commercial Radio Context

Subelement M wraps up at the intersection of modern software-driven radio hardware and rugged maritime digital error-correcting codes. On the hardware side, **Software Defined Radios (SDRs)** shift traditional analog mixers, filters, modulators, and detectors into programmable **DSP** code—though software still cannot rewrite antenna physics! On the maritime signaling side, Global Maritime Distress and Safety System (**GMDSS**) **Digital Selective Calling (DSC)** and **SITOR** (Simplex Teletype Over Radio / NBDP marine telex) rely on clever constant-ratio and 10-bit error-detecting binary codes that stay rock-solid across noisy HF ocean paths.

---

## Software Defined Radio (SDR) and What DSP Cannot Control

* **What Is an SDR? (`3-84M1`):** **SDR stands for Software Defined Radio** {{< q "3-84M1" >}}—a radio architecture in which functions traditionally built from fixed hardware components (IF bandpass filters, modulators, demodulators, AGC, squelch, and even frequency synthesis/tuning) are implemented mathematically in reconfigurable software running on a DSP, FPGA, or processor!
* **What DSP Does — And Does NOT Do (`3-84M2`):** Inside a modern DSP radio, digital algorithms readily **control frequency** (via NCO/DDS tuning), **control modulation** (synthesizing SSB, FM, AM, FSK, or QAM mathematically), and **control detection** (digital demodulation and filtering). What can a DSP processor *never* directly control? **Standing Wave Ratio (SWR)**! SWR is strictly a physical impedance match between the transmission line and the external antenna out in the weather—only physical antenna tuning or a hardware impedance-matching network (ATU) changes SWR! Therefore, **in a modern DSP radio, the DSP does NOT control SWR** {{< q "3-84M2" >}}.

---

## Maritime GMDSS Error-Correcting Codes: DSC and SITOR

HF marine radio waves bounce off a turbulent, fading ionosphere full of lightning crashes. Ordinary uncoded 5-bit Baudot telex prints garbled nonsense the moment a single static burst flips one bit! Maritime GMDSS standards defeat HF static using two specialized self-checking binary codes:

### 1. GMDSS-DSC 10-Bit Error-Correcting Code (`3-84M3`)
Every symbol inside a **GMDSS Digital Selective Calling (DSC)** distress or routine alert (defined by ITU-R M.493) is encoded as a **10-bit word**:
- First come **7 bits of data** (carrying symbol values `00` through `127`).
- Immediately appended to those 7 data bits is a **3-bit binary error-checking count** equal to the exact number of `0` (B-element) bits contained in the 7-bit data field! *(If static flips a bit during transmission, the count no longer matches, flagging the character immediately for error recovery via DSC's time-diversity repeated transmission!)*

Accordingly, **the code used for GMDSS-DSC transmissions is a 10-bit error-correcting code starting with (7) bits of data followed by a 3-bit error-correcting code** {{< q "3-84M3" >}}.

### 2. SITOR-A (ARQ) and SITOR-B (FEC) 7-Bit Constant-Ratio Code (`3-84M4` & `3-84M5`)
**SITOR** (*Simplex Teletype Over Radio*, also called NBDP — Narrow-Band Direct Printing, defined by ITU-R M.476/M.625, and the exact radio code behind **NAVTEX**!) uses a brilliant **constant-weight 7-bit code** where **every single valid character has the exact same ratio of zeros and ones**:
- Specifically, **in the code used for SITOR-A and SITOR-B transmissions, each character consists of 7 bits with 4 "zeros" (B-elements) and 3 "ones" (Y-elements)** {{< q "3-84M4" >}}! *(How many valid characters exist with 4 zeros and 3 ones? $\binom{7}{3} = 35$ exact combinations—enough for letters, figures, shifts, and control signals! If static flips any single bit, the 4:3 ratio breaks instantly—triggering an automatic repeat request in SITOR-A/ARQ or printing an error asterisk in SITOR-B/FEC!)*

And look how that exact `4 zeros + 3 ones` rule hands you `3-84M5` on a silver platter! Check the binary patterns in `3-84M5`:
- Choice A: `1001100` (4 zeros, 3 ones — actually used as *RQ* signal in ARQ, wait: let's check what `0000111` is!)
- **Choice B (`0000111` — FOUR zeros followed by THREE ones!):** Specifically, **the Idle Signal ($\alpha$ / a) (`0000111`) is used for FEC Phasing Signal 1** {{< q "3-84M5" >}} (whereas Idle Signal $\beta$ / b `0110011` is used for FEC Phasing Signal 2—and notice Choice C's `0011001` has 4 zeros and 3 ones too, while Choice B is the exact official ITU/FCC match: **Idle Signal (a) = `0000111` = FEC Phasing Signal 1**!).

---

## Sharing One GSM Radio Channel: Time Division Multiplex (`3-84M6`)

Reinforcing Key Topic 82 (`3-82M4`, `3-82M6`), a single 200 kHz **GSM** radio frequency carrier divides time into repeating 8-slot frames so up to eight mobile callers take turns transmitting brief bursts in their assigned slices. Therefore, **Time Division Multiplex (TDM) is the principle that allows multiple conversations to share one radio channel on a GSM channel** {{< q "3-84M6" >}}.

{{< diagram src="diagrams/e3-kt84/sdr-dsp-dsc-sitor-gsm.svg" caption="SDR/DSP scope, 10-bit GMDSS-DSC error-correcting code, 7-bit SITOR constant-ratio code (4 zeros, 3 ones), idle signal (a), and GSM TDM (3-84M1–3-84M6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **SITOR Constant-Ratio Order (`3-84M4`, `3-84M5`):** Remember **`0000111`** (`Idle Signal (a)` = FEC Phasing Signal 1, `3-84M5`) and you automatically remember `3-84M4`: **4 "zeros" and 3 "ones"** (NOT 3 zeros and 4 ones!).
- **GMDSS-DSC Bit Order (`3-84M3`):** Starts with **data bits first**, followed by the **3-bit error-correcting code** (10 bits total—don't flip them!).
- **DSP Limitation (`3-84M2`):** DSP controls frequency, modulation, and detection—it does **NOT control SWR**!

{{< pool-quiz >}}
