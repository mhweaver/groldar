---
title: "Miscellaneous"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 28
weight: 28
status: "draft"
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

## Overview & Shipboard Context

Subelement C concludes by introducing one more powerful radar signal-processing tool—**Moving Target Indicator (MTI)** Doppler filtering (and its classic malfunction symptom called **"glint"**)—while reinforcing three indispensable receiver front-end facts: the exact job of the **AFC discriminator**, the exact placement of the **RF attenuator**, and the protective mission of the **ion-discharge TR cell**.

---

## Moving Target Indicator (MTI) Filtering & "Glint"

Imagine operating a harbor surveillance or shipboard radar surrounded by massive bridges, breakwaters, cliffs, and shoreline buildings. Stationary land reflections can clutter the display so heavily that a moving vessel or fast patrol craft crossing near shore blends right into the shoreline!

An **MTI (Moving Target Indicator)** circuit exploits the **Doppler effect**:
- Echoes bouncing off **stationary objects** (bridges, mountains, anchored breakwaters) return at the *exact same phase/frequency* pulse after pulse—so subtracting one pulse's stored return from the next pulse's return **cancels stationary targets completely to zero**!
- Echoes bouncing off **moving targets** (ships, boats, aircraft) experience a tiny Doppler frequency/phase shift from pulse to pulse—so they survive the subtraction filter cleanly and shine brightly on the display!

Master all three Element 8 MTI questions:
1. **What MTI Does (`8-28C2`):** **The MTI circuit is a filter that blocks out stationary targets, allowing only moving targets to be detected** {{< q "8-28C2" >}}.
2. **Display Result With MTI Active (`8-28C6`):** **With an active MTI circuit, only moving targets remain on the display** {{< q "8-28C6" >}}.
3. **Fault Symptom — "Glint" (`8-28C4`):** What happens if the MTI cancellation filter drifts out of alignment or malfunctions? Residual clutter returns fail to cancel cleanly from pulse to pulse and appear to jump/shift erratically across the screen! Accordingly, **"glint" (clutter shifting from pulse to pulse) typically points to a malfunctioning MTI filter** {{< q "8-28C4" >}}.

---

## Receiver Front-End Review: AFC Discriminator, RF Attenuator, and TR Cell

Three quick, rock-solid capstone reviews tie Subelement C directly back to **Fig. 8A1**:

1. **Purpose of the Discriminator in a RADAR Set (`8-28C1`):** Do *not* confuse a radar discriminator with an FM voice radio's audio demodulator (Choice D)! In a pulse radar, **the purpose of the discriminator circuit is to generate a corrective voltage for controlling the frequency of the klystron local oscillator** {{< q "8-28C1" >}}.
2. **Where the RF Attenuator Lives (`8-28C3`):** Recall **Block 47 in Fig. 8A1**! To prevent the multi-kilowatt magnetron transmit pulse from instantly frying the delicate 3 mA AFC crystal mixer diode, **an RF attenuator is used between the magnetron and the AFC section of the receiver** {{< q "8-28C3" >}} *(NEVER between the magnetron and the antenna, where it would throw away your transmitter power!)*.
3. **Purpose of the Ion-Discharge TR Cell (`8-28C5`):** When the magnetron fires, the ionized gas inside the TR tube shorts the receiver waveguide branch cleanly to ground. Therefore, **the ion-discharge TR cell shields the receiver mixer while the transmitter fires** {{< q "8-28C5" >}}.

{{< diagram src="diagrams/e8-kt28/mti-glint-tr-and-afc-attenuator.svg" caption="Receiving systems capstone: MTI moving-target Doppler cancellation and glint fault (8-28C2, C4, C6), discriminator LO control (8-28C1), RF attenuator placement (8-28C3), and ion-discharge TR cell protection (8-28C5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Radar Discriminator ≠ FM Voice Demodulator (`8-28C1`):** Watch out for Choice D (*"demodulate or remove intelligence from the FM signal"*)—that's for a VHF marine voice radio! In a **RADAR set**, the discriminator **generates a corrective voltage to control the klystron LO**!
- **RF Attenuator Location (`8-28C3`):** Strictly **between the magnetron and the AFC section of the receiver** (never between magnetron and antenna, and never between antenna and main receiver!).
- **MTI & Glint (`8-28C2`, `C4`, `C6`):** MTI = **Moving** Target Indicator (displays **only moving targets**); **Glint** = shifting clutter caused by an **improperly functioning MTI filter**.

{{< pool-quiz >}}
