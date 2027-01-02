---
title: "Measurement Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 78
weight: 78
status: "fact-checked"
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

Calibrated bench tools from [Test Equipment]({{< relref "/element-3/kt-75-test-equipment.md" >}}) and [Indicating Meters]({{< relref "/element-3/kt-74-indicating-meters.md" >}}) only yield repeatable results when paired with standardized measurement procedures—such as TIA/EIA-603 land-mobile FM test protocols—and an awareness of where legacy analog meters fail on digital modulation. These procedures include **12 dB SINAD sensitivity testing**, **modulation-acceptance bandwidth testing**, **$\pm 5.0\text{ kHz}$ wideband FM deviation**, **measuring CDMA RF power**, **monitoring Project 25 (P25) digital systems**, and **cable-free infrared radio programming**.

## Standard FM Receiver and Transmitter Alignment Procedures

### 1. Receiver Sensitivity: 12 dB SINAD
While older tests sometimes checked "20 dB quieting" (an unmodulated carrier silencing receiver hiss), quieting alone misses audio distortion caused by a misaligned FM discriminator. The commercial two-way FM standard (TIA-603) injects a $1\text{ kHz}$ tone at standard test deviation (typically $\pm 3\text{ kHz}$ for wideband FM) and lowers the RF generator level until the SINAD meter drops to **$12\text{ dB}$** (representing roughly a 25% noise-plus-distortion floor, still intelligible voice).

Accordingly, **the common method for determining the exact sensitivity specification of a receiver is to measure the recovered audio for 12 dB of SINAD** {{< q "3-78L4" >}}—for example, a commercial VHF marine radio typically specifies $0.25\ \mu\text{V}$ for $12\text{ dB}$ SINAD.

### 2. Modulation-Acceptance Bandwidth Test
To verify that a receiver's IF bandpass filter has not drifted off-center or narrowed too tightly to pass full voice deviation peaks, a technician begins with a signal $6\text{ dB}$ above the 12 dB SINAD sensitivity level and increases the RF generator's FM deviation until the recovered audio degrades back to $12\text{ dB}$ SINAD. That maximum accepted deviation directly measures how wide the receiver's IF passband is.

Therefore, **a communications technician performs a modulation-acceptance bandwidth test to determine the effective bandwidth of a communications receiver** {{< q "3-78L5" >}}.

### 3. Wideband VHF/UHF FM Maximum Deviation: $\pm 5.0\text{ kHz}$
Before Part 90 land-mobile narrowbanding ($\pm 2.5\text{ kHz}$ on $12.5\text{ kHz}$ channels), standard **25 kHz wideband VHF and UHF FM channels** used **$\pm 5.0\text{ kHz}$** maximum voice deviation—a limit still used on **VHF Marine channels** (156–162 MHz) and typical amateur VHF/UHF FM repeaters.

For these systems, **the maximum FM deviation for voice operation of a normal wideband channel on VHF and UHF is 5.0 kHz** {{< q "3-78L6" >}}; exceeding that limit causes adjacent-channel splatter and clips audio on the receiver's IF filter skirts.

## Modern Digital Radio Measurement and Programming Realities

### 1. Measuring CDMA RF Power on an Analog Meter
Traditional analog diode-detector RF wattmeters (such as a Bird Model 43) are calibrated for constant-envelope **continuous-wave (CW) or analog FM** sine waves, where the peak-to-average ratio is fixed (consistent with the sinusoidal RMS conversions in [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}})). A **CDMA (Code Division Multiple Access)** digital signal, by contrast, is a rapidly fluctuating, noise-like wideband spread-spectrum waveform with high, varying peak-to-average power ratios that cause standard diode-rectifier analog wattmeters to misread. Measuring CDMA accurately requires a true thermal (bolometer or thermocouple) or digital RMS average power sensor.

Consequently, **the RF power reading on a CDMA radio is not accurate on an analog power meter** {{< q "3-78L2" >}}.

### 2. Monitoring Project 25 (P25) Digital Public-Safety Systems
**APCO Project 25 (P25)** is the North American digital trunked and conventional two-way radio standard used by police, fire, Coast Guard, and federal agencies (using IMBE/AMBE digital voice encoding). Tuning an ordinary analog FM scanner to a P25 channel produces only digital data noise; listening to unencrypted P25 voice requires a receiver with a compatible digital P25 vocoder/decoder.

Thus, **a P25 radio system can be monitored with a scanner if the scanner has P25 decoding** {{< q "3-78L1" >}} (assuming the talkgroup is unencrypted).

### 3. Wireless / Non-Wired Radio Programming
Field radios sealed tightly for waterproof marine or hazardous-location service often avoid exposed programming jacks that could corrode or compromise explosive-atmosphere seals. Historically (in the 2009 FCC pool era, prior to widespread Bluetooth), **a common method used to program radios without using a "wired" connection was infra-red (IR) communication** {{< q "3-78L3" >}}, holding an IR programming transceiver or cloning pod against an optical window on the radio chassis.

{{< diagram src="diagrams/e3-kt78/sinad-dev-and-digital-testing.svg" caption="Commercial bench procedures: 12 dB SINAD sensitivity, modulation-acceptance bandwidth, ±5.0 kHz wideband FM deviation, and digital/CDMA testing notes (3-78L1–3-78L6)." >}}

## Quick Exam Checkpoints

- **12 dB SINAD Sensitivity:** The universal receiver sensitivity standard measures recovered audio for **12 dB of SINAD** (rather than 10 dB SINAD or 10 dB quieting) {{< q "3-78L4" >}}.
- **Wideband vs. Narrowband FM Deviation:** A **normal wideband channel** on VHF and UHF uses **5.0 kHz** maximum deviation {{< q "3-78L6" >}}, whereas 2.5 kHz applies to narrowband channels.
- **Wireless Programming:** Cable-free field programming in this standard uses **infra-red communication** {{< q "3-78L3" >}}.

{{< pool-quiz >}}
