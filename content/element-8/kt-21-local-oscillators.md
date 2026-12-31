---
title: "Local Oscillators"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 21
weight: 21
status: "draft"
summary: "RADAR receiver local oscillators: reflex klystron (Fig. 8A1 Block 48) and Gunn diode, coarse cavity tuning, and fine repeller voltage AFC tracking."
questions:
  - "8-21C1"
  - "8-21C2"
  - "8-21C3"
  - "8-21C4"
  - "8-21C5"
  - "8-21C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

## Overview & Shipboard Context

Because a high-power marine magnetron heats up, cools down, and changes operating frequency slightly with ambient temperature and load SWR, the radar receiver's microwave **Local Oscillator (LO)** must be nimble enough to track every tiny magnetron frequency drift automatically so the beat difference stays parked squarely inside the 30 MHz or 60 MHz IF passband! Key Topic 21 drills the two classic radar local oscillator devices (**reflex klystron** and **Gunn diode**), identifies **Block 48 in Fig. 8A1**, and locks in how the **AFC discriminator error voltage** steers the klystron's **repeller**.

---

## Klystron & Gunn Diode Local Oscillators (Plus Fig. 8A1 Block 48)

1. **Classic Vacuum-Tube RADAR LO (`8-21C2`):** **In a classic RADAR unit, the local oscillator is a klystron** {{< q "8-21C2" >}} (specifically a low-power, single-cavity *reflex klystron*!).
2. **Both Classic & Solid-State LO Choices (`8-21C4`):** Modern solid-state shipboard radars replaced glass/metal klystron tubes with compact low-voltage **Gunn diode** cavity oscillators (Key Topic 8). Therefore, **both a klystron and a Gunn diode can serve as the local oscillator** in a marine radar receiver {{< q "8-21C4" >}}! *(Watch out: single-device distractors name only one of the two—always choose the combined pair!)*
3. **Identifying Block 48 in Official Fig. 8A1 (`8-21C3`):** Completing our check of the central injection source in **Fig. 8A1** (which feeds microwave LO energy into both the main crystal mixer and the AFC mixer!), **block 48 in Fig. 8A1 represents the Klystron (local oscillator)** {{< q "8-21C3" >}}.

---

## Keeping the LO Locked on Frequency: Coarse Cavity vs. Fine Repeller AFC

A reflex klystron's oscillation frequency is controlled by two completely independent adjustments—one mechanical (large/coarse) and one electronic (small/fine):

* **Mechanical Coarse Tuning & Electronic Fine Tuning (`8-21C6`):**
  - **Large changes** in frequency (initial factory or bench band-setting) are made mechanically by **adjusting the physical size of the resonant cavity** (turning a tuning screw that flexes the flexible metal diaphragm wall of the cavity).
  - **Small changes** in frequency (fine tuning and continuous automatic tracking) are made electronically by **adjusting the negative DC voltage on the repeller (reflector) plate**!
  - Put together cleanly: **small changes in klystron frequency can be made by adjusting the repeller voltage, and large changes can be made by adjusting the size of the resonant cavity** {{< q "8-21C6" >}}.

* **Continuous Automatic Frequency Control (`8-21C5` & `8-21C1`):**
  If a bridge officer had to twist a manual fine-tuning knob every few minutes as the magnetron warmed up in icy seas, targets would constantly fade off the screen! Instead:
  - **The AFC loop continuously locks the klystron local oscillator on frequency** {{< q "8-21C5" >}}.
  - Inside that AFC feedback loop, a frequency **discriminator** senses any drift in the 30/60 MHz IF and outputs a proportional DC error voltage: **the error voltage from the discriminator is applied directly to the repeller (reflector) of the klystron** {{< q "8-21C1" >}} to steer the LO instantaneously right back onto exact center IF!

{{< diagram src="diagrams/e8-kt21/radar-lo-klystron-gunn-afc.svg" caption="Reflex klystron local oscillator cross-section (Fig. 8A1 Block 48) contrasting coarse resonant cavity tuning with fine AFC repeller voltage control, alongside Gunn diode solid-state option (8-21C1–8-21C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Pick BOTH Devices in `8-21C4`:** When both "Klystron" and "Gunn diode" appear as separate choices alongside **"Klystron and a Gunn Diode"**, always choose the combined answer **C**!
- **Discriminator Error Voltage Target (`8-21C1`):** Goes straight to the **repeller (reflector) of the klystron**—never to the magnetron or IF grids!
- **Fig. 8A1 Block 48 (`8-21C3`):** Block `48` = **Klystron (local oscillator)**.

{{< pool-quiz >}}
