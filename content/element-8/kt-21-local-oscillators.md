---
title: "Local Oscillators"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 21
weight: 21
status: "fact-checked"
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

Because a high-power marine magnetron shifts slightly in operating frequency with warm-up, ambient temperature, and antenna load SWR, the receiver's microwave **Local Oscillator (LO)** must track every magnetron drift automatically so the beat difference remains centered inside the 30 MHz or 60 MHz IF passband. Building on the device physics introduced in [Components - 2]({{< relref "/element-8/kt-08-components-2.md" >}}), this chapter examines the two primary radar local oscillator devices (**reflex klystron** and **Gunn diode**), locates **Block 48 in Fig. 8A1**, and traces how the discriminator error voltage steers the klystron's repeller.

## Klystron & Gunn Diode Local Oscillators

1. **Classic vacuum-tube RADAR LO:** **In a classic RADAR unit, the local oscillator is a klystron** {{< q "8-21C2" >}}, specifically a low-power, single-cavity *reflex klystron*.
2. **Classic and solid-state LO devices:** Modern solid-state shipboard radars replaced glass-and-metal klystron tubes with compact, low-voltage **Gunn diode** cavity oscillators. Across marine radar receivers in service, **both a klystron and a Gunn diode** can serve as the local oscillator {{< q "8-21C4" >}}—whereas a thyratron is a high-power modulator switch, not a microwave LO.
3. **Identifying Block 48 in Fig. 8A1:** As shown in the five-block microwave front-end diagram introduced in [Components - 1]({{< relref "/element-8/kt-07-components-1.md" >}}), the central source feeding LO energy into both the main crystal mixer and the AFC mixer is **block 48 in Fig. 8A1, which represents the Klystron (local oscillator)** {{< q "8-21C3" >}}.

## Coarse Cavity Tuning vs. Fine Repeller AFC

A reflex klystron's oscillation frequency is governed by two independent adjustments—one mechanical for wide band-setting and one electronic for fine tracking:

* **Mechanical coarse tuning and electronic fine tuning:**
  - **Large changes** in frequency (initial bench or factory alignment) are made mechanically by **adjusting the physical size of the resonant cavity**, typically with a tuning screw that flexes one cavity wall.
  - **Small changes** in frequency (fine tuning and continuous tracking) are made electronically by **adjusting the negative DC voltage on the repeller (reflector) plate**, which alters the electron turnaround transit time.
  - Together, **small changes in klystron frequency can be made by adjusting the repeller voltage, and large changes can be made by adjusting the size of the resonant cavity** {{< q "8-21C6" >}}.

* **Continuous Automatic Frequency Control:**
  Manual fine tuning cannot keep pace with magnetron warm-up drift at sea. Instead:
  - **The Automatic Frequency Control (AFC) circuit continuously holds the klystron local oscillator on frequency** {{< q "8-21C5" >}}.
  - Inside that [AFC feedback loop]({{< relref "/element-8/kt-24-automatic-frequency-control-afc.md" >}}), a frequency **discriminator** senses any deviation from the 30 MHz or 60 MHz center IF and feeds a proportional DC correction voltage directly to the **repeller (reflector) of the klystron** {{< q "8-21C1" >}}, returning the beat frequency to the center of the IF passband.

{{< diagram src="diagrams/e8-kt21/radar-lo-klystron-gunn-afc.svg" caption="Reflex klystron local oscillator cross-section (Fig. 8A1 Block 48) contrasting coarse resonant cavity tuning with fine AFC repeller voltage control, alongside Gunn diode solid-state option (8-21C1–8-21C6)." >}}

## Quick Exam Checkpoints

- **Valid LO devices:** Both a **klystron and a Gunn diode** are used as radar local oscillators {{< q "8-21C2" >}} {{< q "8-21C4" >}}; a thyratron is a transmitter modulator switch, not an LO.
- **Fig. 8A1 Block 48:** Block `48` represents the **klystron (local oscillator)** {{< q "8-21C3" >}}.
- **Two-tier klystron tuning:** **Repeller voltage** makes small frequency changes, while **resonant cavity size** makes large frequency changes {{< q "8-21C6" >}}.
- **AFC feedback target:** The **AFC circuit** holds the klystron on frequency {{< q "8-21C5" >}} by feeding the discriminator's DC error voltage directly to the **repeller (reflector)** of the klystron {{< q "8-21C1" >}}.

{{< pool-quiz >}}
