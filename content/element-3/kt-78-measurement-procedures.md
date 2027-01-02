---
title: "Measurement Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 78
weight: 78
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 3 — Introduction to Circuit Protection, Control, and Measurement (NAVEDTRA 14175)"
  - "U.S. Navy NEETS Module 4 — Introduction to Electrical Conductors, Wiring Techniques, and Schematic Reading (NAVEDTRA 14176)"
  - "U.S. Navy NEETS Module 16 — Introduction to Test Equipment (NAVEDTRA 14188)"

---

Calibrated bench tools from [Test Equipment]({{< relref "/element-3/kt-75-test-equipment.md" >}}) and [Indicating Meters]({{< relref "/element-3/kt-74-indicating-meters.md" >}}) only yield repeatable results when paired with standardized test protocols—such as TIA/EIA-603 land-mobile FM procedures—and an awareness of where legacy analog meters fail on digital waveforms.

## Analog FM Bench Alignment: Sensitivity, Passband, and Deviation

Checking a commercial FM transceiver begins at the receiver input. While older bench tests sometimes checked "20 dB quieting" (an unmodulated carrier silencing receiver hiss), quieting alone misses audio distortion caused by a misaligned discriminator. The standard TIA-603 method injects a $1\text{ kHz}$ tone at standard test deviation (typically $\pm 3\text{ kHz}$ for wideband FM) and lowers the RF generator until the recovered audio drops to **12 dB SINAD**—roughly a 25% noise-plus-distortion floor that remains intelligible {{< q "3-78L4" >}}. A typical commercial VHF marine receiver hits that benchmark around $0.25\ \mu\text{V}$.

Once baseline sensitivity is established, the technician checks whether the receiver's IF bandpass filter has drifted off-center or narrowed too tightly to pass full voice peaks. Raising the RF generator $6\text{ dB}$ above the 12 dB SINAD level and increasing FM deviation until recovered audio degrades back to 12 dB SINAD—a **modulation-acceptance bandwidth** test—measures the receiver's **effective bandwidth** directly {{< q "3-78L5" >}}.

On the transmit side, standard 25 kHz wideband VHF and UHF FM channels—still used on marine VHF (156–162 MHz) and typical amateur FM repeaters—cap maximum voice deviation at **$\pm 5.0\text{ kHz}$** {{< q "3-78L6" >}}. *(Later Part 90 land-mobile narrowbanding tightened 12.5 kHz channels to $\pm 2.5\text{ kHz}$.)* Exceeding the $\pm 5.0\text{ kHz}$ wideband limit causes adjacent-channel splatter and clips peaks against the receiver's IF filter skirts.

## Why Analog RF Wattmeters Fail on CDMA Signals

Standard analog diode-detector RF wattmeters (such as a Bird Model 43) are calibrated for constant-envelope **CW or analog FM** sine waves, whose peak-to-average ratio stays fixed (matching the sinusoidal RMS relationships in [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}})). A **CDMA** spread-spectrum signal behaves very differently: its envelope fluctuates rapidly like band-limited noise, with a high, constantly shifting peak-to-average power ratio. Diode rectifiers misread that waveform, so a CDMA radio's RF power **is not accurate** on an **analog power meter** {{< q "3-78L2" >}}. True thermal (bolometer or thermocouple) or digital RMS average power sensors are required instead.

## Working With Modern Sealed & Digital Radios

Digital modulation and ruggedized enclosures also change how technicians monitor and configure field radios away from the bench:

- **Monitoring P25 Digital Systems:** **APCO Project 25 (P25)** public-safety and federal networks digitize speech with an IMBE/AMBE vocoder rather than transmitting analog FM. An ordinary analog scanner hears only data noise, so monitoring an unencrypted P25 channel requires a scanner equipped with **P25 decoding** {{< q "3-78L1" >}}.
- **Cable-Free Field Programming:** Waterproof marine and hazardous-location radios avoid exposed programming jacks that corrode or compromise explosive-atmosphere seals. Holding an optical programming transceiver or cloning pod against a chassis window lets technicians configure sealed units via **infra-red (IR)** communication {{< q "3-78L3" >}} *(Note: later radio designs added Bluetooth and Wi-Fi alongside legacy IR optical windows.)*

{{< diagram src="diagrams/e3-kt78/sinad-dev-and-digital-testing.svg" caption="Commercial bench procedures: 12 dB SINAD sensitivity, modulation-acceptance bandwidth, ±5.0 kHz wideband FM deviation, and digital/CDMA testing notes (3-78L1–3-78L6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| P25 monitoring | Scanner needs **P25 decoding** (unencrypted traffic) | {{< q "3-78L1" >}} |
| CDMA RF power | **Not accurate** on an analog diode-detector wattmeter | {{< q "3-78L2" >}} |
| Cable-free programming | **Infra-red (IR)** optical link avoids exposed jacks | {{< q "3-78L3" >}} |
| Receiver sensitivity | Recovered audio measured for **12 dB SINAD** | {{< q "3-78L4" >}} |
| Modulation-acceptance test | Measures receiver **effective bandwidth** | {{< q "3-78L5" >}} |
| Wideband VHF/UHF deviation | Maximum **$\pm 5.0\text{ kHz}$** voice deviation (25 kHz channel) | {{< q "3-78L6" >}} |

{{< pool-quiz >}}

