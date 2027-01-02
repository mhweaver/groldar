---
title: "Miscellaneous"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 28
weight: 28
status: "fact-checked"
summary: "Receiving systems capstone: MTI moving-target Doppler cancellation, glint fault, discriminator LO control, RF attenuator placement, and ion-discharge TR cell protection."
questions:
  - "8-28C1"
  - "8-28C2"
  - "8-28C3"
  - "8-28C4"
  - "8-28C5"
  - "8-28C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

Rounding out the receiver topics, **Moving Target Indicator (MTI)** processing uses pulse-to-pulse phase comparison to suppress stationary land returns while isolating moving vessels—along with its characteristic failure symptom, **glint**. Alongside MTI, three front-end principles tie the receiver back to **Fig. 8A1**: the control role of the **AFC discriminator**, the placement of the **RF attenuator**, and the protective action of the **ion-discharge TR cell**.

## Moving Target Indicator (MTI) Filtering and Glint

In harbors, narrow channels, and coastal waters, strong fixed echoes from cliffs, bridges, and breakwaters can obscure moving vessels near shore. An **MTI (Moving Target Indicator)** circuit applies Doppler phase comparison across consecutive transmit pulses to separate motion from fixed clutter:
- Echoes from *stationary* objects return with the same phase from pulse to pulse, so subtracting one pulse's stored return from the next cancels stationary clutter.
- Echoes from *moving* targets shift slightly in phase and frequency between pulses, surviving subtraction to remain visible on screen.

This Doppler filtering mechanism explains three core MTI concepts:
1. **Filter function:** **The MTI circuit is a filter that blocks out stationary targets so only moving targets are detected** {{< q "8-28C2" >}}.
2. **Display presentation:** **When a radar receiver employs an MTI circuit, only moving targets are displayed** {{< q "8-28C6" >}}, rather than increasing gain with time or disabling AGC.
3. **Glint fault symptom:** If the MTI cancellation loop loses calibration or malfunctions, stationary clutter fails to cancel uniformly and shifts position erratically from pulse to pulse. **This shifting clutter condition, known as glint, can be caused by an improperly functioning MTI filter** {{< q "8-28C4" >}}.

## Receiver Front-End Review: Discriminator, RF Attenuator, and TR Cell

Three front-end relationships connect Subelement C back to the radar duplexer and **Fig. 8A1**:

1. **Purpose of the radar discriminator:** Unlike an FM voice receiver where a discriminator recovers audio modulation, in a pulse radar set **the discriminator generates a corrective voltage to control the frequency of the klystron local oscillator** {{< q "8-28C1" >}}, closing the [AFC]({{< relref "/element-8/kt-24-automatic-frequency-control-afc.md" >}}) tracking loop.
2. **Placement of the RF attenuator:** Referring to Block 47 in **Fig. 8A1**, **an RF attenuator is placed between the magnetron and the AFC section of the receiver** {{< q "8-28C3" >}} so a tiny, safe sample of the multi-kilowatt transmit pulse reaches the AFC crystal mixer without damaging it—never in the main antenna path where it would waste transmitted power.
3. **Ion-discharge TR cell protection:** As covered in [TR and ATR duplexer operation]({{< relref "/element-8/kt-15-tr-atr-circulators-directional-couplers-1.md" >}}), high transmit power ionizes the gas inside the TR tube and shorts the receiver branch during each pulse. **An ion-discharge TR cell therefore protects the receiver [mixer]({{< relref "/element-8/kt-20-mixers.md" >}}) during the transmit pulse** {{< q "8-28C5" >}}.

{{< diagram src="diagrams/e8-kt28/mti-glint-tr-and-afc-attenuator.svg" caption="Receiving systems capstone: MTI moving-target Doppler cancellation and glint fault (8-28C2, C4, C6), discriminator LO control (8-28C1), RF attenuator placement (8-28C3), and ion-discharge TR cell protection (8-28C5)." >}}

## Quick Exam Checkpoints

- **MTI and glint:** An **MTI circuit** filters out stationary targets so **only moving targets are displayed** {{< q "8-28C2" >}} {{< q "8-28C6" >}}; pulse-to-pulse shifting clutter (**glint**) points to an **improperly functioning MTI filter** {{< q "8-28C4" >}}.
- **Radar discriminator role:** In a RADAR set, the discriminator **generates a corrective voltage to control the klystron local oscillator** {{< q "8-28C1" >}}, rather than demodulating FM voice intelligence.
- **RF attenuator and TR cell:** The **RF attenuator** sits **between the magnetron and the AFC section of the receiver** {{< q "8-28C3" >}}, while the **ion-discharge TR cell** **protects the receiver mixer during the transmit pulse** {{< q "8-28C5" >}}.

{{< pool-quiz >}}
