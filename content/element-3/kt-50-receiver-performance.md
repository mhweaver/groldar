---
title: "Receiver Performance"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 50
weight: 50
status: "draft"
summary: "Low-pass filter placement, cross-modulation, ignition EMI suppression, and AVC signal-strength monitoring (Figure 3F15)."
questions:
  - "3-50F1"
  - "3-50F2"
  - "3-50F3"
  - "3-50F4"
  - "3-50F5"
  - "3-50F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain mobile/marine EMI suppression, AVC/AGC, and cross-modulation interference)"
---

## Overview & Commercial Radio Context

A receiver that measures spotless on a quiet shielded laboratory bench still has to survive the real world: mounted in a vehicle or powerboat inches from high-voltage spark-plug ignition coils, wired to noisy DC charging systems, and sitting near overpowering local transmitters that threaten to bleed their voices right across every channel on the dial! The final Key Topic of Subelement F focuses on real-world **receiver performance and interference troubleshooting**: where **low-pass filters** belong inside a receiver, how to recognize **cross-modulation interference**, how to track signal strength on the AVC/AGC line of **Figure 3F15**, and how to silence engine-speed-related **ignition pulse noise** with resistor spark-plug wiring and ferrite beads.

---

## Low-Pass Filters Inside a Receiver: AVC & Power Supply

Where do engineers place **low-pass filters** inside a superheterodyne receiver?
1. **In the AVC / AGC Circuit:** Automatic Volume Control (AVC) — also called Automatic Gain Control (AGC) — rectifies the IF carrier to generate a steady DC bias voltage that automatically turns receiver gain down on strong stations and up on weak stations. A **low-pass RC filter** inside the AVC line is vital to smooth away fast voice audio fluctuations and IF ripples; without it, the AVC would try to cancel out the voice modulation itself!
2. **In the Power Supply:** A **low-pass LC/RC filter** passes $0\text{ Hz}$ DC power cleanly while stripping out 120 Hz AC hum, alternator whine, and RF hash from the supply rails.
3. *(Why NOT in the Oscillator stage?)* A local oscillator relies on a **band-pass** resonant LC tank or crystal to select a single crisp RF frequency, not a low-pass filter!

Therefore, **you would normally find a low-pass filter in the AVC circuit AND in the power supply, but NOT in the oscillator stage** {{< q "3-50F1" >}}.

---

## Monitoring Signal Strength on Figure 3F15 (AVC / AGC Test Point 4)

Because the smoothed DC voltage on a receiver's **AVC / AGC line** rises smoothly in proportion to the received carrier's strength (in fact, that exact DC voltage drives a radio's front-panel S-meter!), bench technicians routinely clip a high-impedance **DC voltmeter** straight onto the AVC/AGC line while peaking RF front-end coils and IF alignment transformers for maximum reading!

Returning to official FCC **Figure 3F15** (introduced in Key Topic 43):
- Point `2` is the Local Oscillator (`3-43F6`).
- **Point `4`** sits directly on the filtered **AVC / AGC DC feedback line** returning from the detector to the RF/IF amplifier stages.

Accordingly, **in Figure 3F15, a DC voltmeter could be used to monitor signal strength at point `4`** {{< q "3-50F5" >}}.

---

## Cross-Modulation Interference

Suppose you are tuned to a legitimate marine or aviation station on 122.8 MHz, and suddenly you start hearing the distorted audio voice of a massive nearby AM broadcast tower or commercial transmitter riding right *on top* of your desired station—even though that interfering station is nowhere near 122.8 MHz!

How does an off-channel transmitter's audio hijack your desired signal? When a super-strong unwanted signal hits a nonlinear receiver front-end RF amplifier or mixer, its amplitude envelope modulates the transistor's gain—effectively transferring its own audio modulation directly onto the carrier of your desired signal!

Both exam questions test this exact phenomenon from opposite directions:
- **Cross-modulation interference is the term used to refer to the condition where the signals from a very strong station are superimposed on other signals being received** {{< q "3-50F3" >}}.
- Explicitly, **cross-modulation interference is modulation from an unwanted signal heard in addition to the desired signal** {{< q "3-50F4" >}}.

*(Contrast with the three other receiver interference terms in Subelement F: **Desensitizing** reduces sensitivity without superimposing voices; **Intermodulation** mixes two strong signals to create phantom carriers at $2f_1 - f_2$; **Capture effect** is an FM trait where the stronger co-channel FM signal completely replaces the weaker one; **Cross-modulation** superimposes an unwanted station's modulation right onto the desired signal!)*

---

## Suppressing Engine Ignition Pulse Interference

Gasoline engines in patrol vehicles, airport tugs, and powerboats fire tens of thousands of volts across spark-plug gaps thousands of times per minute. Each high-voltage spark discharge acts like an old-fashioned spark-gap broadband RF transmitter, radiating sharp ticking/popping pulses whose repetition rate speeds up and slows down directly with engine RPM!

Two proven hardware fixes suppress this ignition EMI right at the source before it ever radiates into the radio antenna:

1. **Resistive Spark-Plug Wiring (Damping Current Spikes):** Adding resistance in series with high-tension ignition leads (carbon-core resistive spark-plug wires or resistor spark plugs, typically $5\text{–}10\text{ k}\Omega$) damps the rapid ringing oscillation of the spark discharge without weakening combustion ignition. Installing **series resistances in the spark-plug leads** is therefore an effective way to quiet engine-RPM-linked ticking noise in mobile receivers {{< q "3-50F6" >}}.
2. **Ferrite Beads on Primary and Secondary Ignition Leads:** Slipping high-permeability **ferrite beads** (or snap-on RF chokes) over ignition wiring adds high-frequency inductive RF impedance ($X_L = 2\pi f L$) and RF core losses that choke off VHF/HF ringing spikes while letting low-frequency ignition pulses pass freely! Thus, **ferrite beads can be used to suppress ignition noise by installing them in the primary and secondary ignition leads** {{< q "3-50F2" >}}. *(Never put ferrite beads in the antenna lead—that would choke your desired RF signal too!)*

{{< diagram src="diagrams/e3-kt50/interference-and-avc-monitoring.svg" caption="Receiver performance diagnostics: low-pass filter placement, Figure 3F15 point 4 AVC voltage monitoring, cross-modulation, and ignition EMI suppression (3-50F1–3-50F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Read Choice D on `3-50F1`!** Both AVC circuit (A) and Power Supply (C) use low-pass filters, so don't rush and click A—choose **D ("A and C, but not B")**!
- **Cross-Modulation vs. Intermodulation (`3-50F3`, `3-50F4`):** Superimposing a strong station's modulation so it is *heard in addition to the desired signal* is **cross-modulation interference** (not intermodulation distortion or audio rectification!).
- **Ignition Suppression Locations (`3-50F2`, `3-50F6`):**
  - **Ferrite beads:** Install in the **primary and secondary ignition leads** (`3-50F2`)—never the antenna lead!
  - **Resistors:** Install **in series with spark plug wires** (`3-50F6`)—never in series with the battery!

{{< pool-quiz >}}
