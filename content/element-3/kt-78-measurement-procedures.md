---
title: "Measurement Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 78
weight: 78
status: "draft"
summary: "12 dB SINAD sensitivity, modulation-acceptance bandwidth, ±5.0 kHz wideband FM deviation, CDMA power pitfalls, P25 monitoring, and IR programming."
questions:
  - "3-78L1"
  - "3-78L2"
  - "3-78L3"
  - "3-78L4"
  - "3-78L5"
  - "3-78L6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain TIA-603 FM receiver testing, P25/CDMA metrology, and radio programming)"
---

## Overview & Commercial Radio Context

Owning calibrated RF instruments is only half the job—following standardized measurement procedures (such as TIA/EIA-603 land-mobile FM test protocols) and knowing where legacy analog meters break down on modern digital modulation separates a skilled GROL technician from a guesser. This Key Topic walks through **12 dB SINAD sensitivity testing**, **modulation-acceptance bandwidth testing**, standard **$\pm 5.0\text{ kHz}$ wideband FM deviation**, **measuring CDMA RF power**, **monitoring Project 25 (P25) digital systems**, and **cable-free infrared radio programming**.

---

## Standard FM Receiver & Transmitter Alignment Procedures

### 1. Receiver Sensitivity: 12 dB SINAD (`3-78L4`)
While older tests sometimes checked "20 dB quieting" (unmodulated carrier silencing hiss), quieting alone misses audio distortion inside a misaligned FM discriminator! The universal commercial two-way FM standard (TIA-603) injects a $1\text{ kHz}$ tone at standard test deviation (typically $\pm 3\text{ kHz}$ for wideband FM) and lowers the RF generator microvolt level until the SINAD meter drops to exactly **$12\text{ dB}$** (representing roughly a 25% noise-plus-distortion floor—still crisp, copyable voice!).

Accordingly, **the common method for determining the exact sensitivity specification of a receiver is to measure the recovered audio for 12 dB of SINAD** {{< q "3-78L4" >}}. *(For example, a quality commercial VHF marine radio typically specifies `$0.25\ \mu\text{V}$ for $12\text{ dB}$ SINAD`.)*

### 2. Modulation-Acceptance Bandwidth Test (`3-78L5`)
How do you verify on the bench that a receiver's IF bandpass filter hasn't drifted off-center or narrowed too tightly to accept full voice deviation peaks cleanly? You start with a signal $6\text{ dB}$ above the 12 dB SINAD sensitivity level, then progressively crank up the RF generator's FM deviation until the recovered audio degrades back down to $12\text{ dB}$ SINAD! That maximum accepted deviation directly measures how wide the receiver's IF passband truly is.

Therefore, **a communications technician performs a modulation-acceptance bandwidth test in order to determine the effective bandwidth of a communications receiver** {{< q "3-78L5" >}}.

### 3. Wideband VHF/UHF FM Maximum Deviation: $\pm 5.0\text{ kHz}$ (`3-78L6`)
Before narrowbanding ($\pm 2.5\text{ kHz}$ on $12.5\text{ kHz}$ land-mobile channels), standard **25 kHz wideband VHF and UHF FM channels**—including all **VHF Marine channels** (156–162 MHz) and amateur VHF/UHF FM—were aligned for **$\pm 5.0\text{ kHz}$** maximum voice deviation.

Accordingly, **the maximum FM deviation for voice operation of a normal wideband channel on VHF and UHF is 5.0 kHz** {{< q "3-78L6" >}}. *(Setting deviation higher causes adjacent-channel splatter and trips the receiver's IF filter skirts, clipping loud audio!)*

---

## Modern Digital Radio Measurement & Programming Realities

### 1. Measuring CDMA RF Power on an Analog Meter (`3-78L2`)
Traditional analog diode-detector RF wattmeters (like a classic Bird 43) are calibrated specifically for constant-envelope **continuous-wave (CW) or analog FM** sine waves, where Peak-to-Average ratio is fixed. A **CDMA (Code Division Multiple Access)** digital signal, by contrast, is a rapidly fluctuating, noise-like wideband spread-spectrum waveform with high, constantly shifting Peak-to-Average power ratios—causing standard diode-rectifier analog wattmeters to misread badly! Measuring CDMA accurately requires a true thermal (bolometer/thermocouple) or digital RMS average power sensor.

Therefore, **the true statement is that the RF power reading on a CDMA radio is NOT accurate on an analog power meter** {{< q "3-78L2" >}}.

### 2. Monitoring Project 25 (P25) Digital Public-Safety Systems (`3-78L1`)
**APCO Project 25 (P25)** is the North American digital trunked/conventional two-way radio standard used by police, fire, Coast Guard, and federal agencies (using IMBE/AMBE digital voice encoding). Tune an ordinary analog FM scanner to a P25 channel and you hear only harsh "motorboating" digital data hash—you can only listen to unencrypted P25 voice if your receiver contains a compatible digital P25 vocoder/decoder!

Accordingly, **a P25 radio system CAN be monitored with a scanner, yes—if the scanner has P25 decoding** {{< q "3-78L1" >}} (assuming the talkgroup is unencrypted!).

### 3. Wireless / Non-Wired Radio Programming (`3-78L3`)
Field radios sealed tightly for waterproof marine or hazardous-location service often avoid exposed programming jacks that could corrode or compromise explosive-atmosphere seals. Historically (in the 2009 FCC pool era, prior to ubiquitous Bluetooth), **a common method used to program radios without using a "wired" connection is infra-red (IR) communication** {{< q "3-78L3" >}}—holding an IR programming transceiver or cloning pod right up to an optical window on the radio chassis!

{{< diagram src="diagrams/e3-kt78/sinad-dev-and-digital-testing.svg" caption="Commercial bench procedures: 12 dB SINAD sensitivity, modulation-acceptance bandwidth, ±5.0 kHz wideband FM deviation, and digital/CDMA testing notes (3-78L1–3-78L6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **12 dB SINAD (Not 10 dB!) (`3-78L4`):** Memorize the exact universal receiver sensitivity number: **12 dB of SINAD** (watch out for distractors `10 dB of SINAD` and `10 dB of quieting`!).
- **Wideband vs. Narrowband FM Deviation (`3-78L6`):** Notice the stem specifies a **normal wideband channel** $\implies$ **5.0 kHz** (whereas 2.5 kHz is *narrowband*!).
- **Wireless Programming (`3-78L3`):** Choose **Infra-red communication** (eliminate ultraviolet, banding, and satellite!).

{{< pool-quiz >}}
