---
title: "Modulation"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 13
weight: 13
status: "draft"
summary: "Line-type marine radar pulse modulators: PFN pulse duration and shape, SCR and thyratron switching, step-up pulse transformer cathode drive, and FCC modulation frequency spec."
questions:
  - "8-13B1"
  - "8-13B2"
  - "8-13B3"
  - "8-13B4"
  - "8-13B5"
  - "8-13B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain line-type radar pulse modulators)"
---

## Overview & Shipboard Context

In a voice radio, a modulator impresses speech onto a continuous RF carrier. In a marine pulse radar, **the purpose of the modulator in the transmitter section is to provide the correct high-voltage waveform to the transmitter (magnetron)** {{< q "8-13B6" >}}—turning the magnetron sharply ON for a fraction of a microsecond and snapping it cleanly OFF for the listening period. Almost all commercial shipboard marine radars use a **line-type pulse modulator** pairing a **Pulse Forming Network (PFN)**, a fast **thyratron or SCR switch**, and a **step-up pulse transformer**.

---

## Inside the Line-Type RADAR Pulse Modulator

Trace the hardware path of a classic line-type marine radar modulator:

1. **Modulation Type (`8-13B3`):** When a **shipboard RADAR uses a PFN driving a magnetron cathode through a step-up pulse transformer, this results in pulse modulation** {{< q "8-13B3" >}} (turning the microwave RF carrier completely ON during each brief high-voltage pulse and completely OFF between pulses!).
2. **What Sets Pulse Shape and Width (`8-13B1` & `8-13B4`):** Whether the modulator switch is an older gas-filled thyratron tube or a modern solid-state SCR, the switch simply starts the discharge—it does *not* decide how long the pulse lasts! Instead:
   - **Inside a solid-state RADAR modulator, the pulse forming network (PFN) sets the exact transmitted pulse duration** {{< q "8-13B1" >}}.
   - **In a pulse-modulated magnetron, the Pulse Forming Network (PFN) determines the shape and width of the pulse** {{< q "8-13B4" >}}.
3. **The Modulator Switching Device (`8-13B5`):** Switching tens or hundreds of peak amperes at thousands of volts in nanoseconds requires a rugged high-current latching switch that snaps shut on a tiny trigger pulse and turns itself off automatically the instant the PFN finishes discharging to zero! Therefore, **a thyratron or a silicon-controlled rectifier (SCR) may act as the modulator switch of a RADAR system** {{< q "8-13B5" >}}.
   - *(Historical evolution: Classic high-power shipboard radars used hydrogen **thyratrons**—gas-filled triode switching tubes—while modern solid-state modulators replaced fragile tubes with rugged high-voltage **SCRs** [and in newer designs, IGBTs/MOSFETs]!)*

---

## Exam Pool Frequency Note: Radar Modulation Frequency (`8-13B2`)

Pay special attention to Question **`8-13B2`** in the official 2009 FCC Element 8 Question Pool!
- **Exam Pool Topic:** *Typical modulation frequency range for most RADAR systems*
- **Official FCC Answer Key:** **A. 60 and 500 Hz** {{< q "8-13B2" >}}!

*(Context & Study Tip: Remember that earlier in Element 3 Key Topic 90, normal marine shipboard PRRs were listed as 500–2,000 pps, and short-range radars run up to 2,000–3,000 Hz. However, classic long-range search radars and AC-line-synchronized/low-PRF radar modulators operate in the lower **60 to 500 Hz** band—and the official 2009 FCC Element 8 answer key explicitly grades **A. 60 and 500 Hz** for `8-13B2`! Notice how the other three choices start at 1,000 Hz, 1,500 Hz, and 3,000 Hz—all far too high for long-range search radar PRRs! Flag `8-13B2 → 60 and 500 Hz` cleanly in your mental checklist so you never hesitate on exam day!)*

{{< diagram src="diagrams/e8-kt13/line-type-pulse-modulator.svg" caption="Line-type RADAR pulse modulator schematic showing PFN duration/shape control (8-13B1, 8-13B4), thyratron or SCR switch (8-13B5), step-up pulse transformer cathode pulse modulation (8-13B3, 8-13B6), and the 60–500 Hz pool frequency specification (8-13B2)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **PFN vs. Switch (`8-13B1`, `B4`, `B5`):** The **Thyratron or SCR** acts as the **modulator switch** (`8-13B5`), while the **Pulse Forming Network (PFN)** determines the **pulse shape and duration/width** (`8-13B1`, `8-13B4`).
- **Memorize `8-13B2` Specifically:** Official Element 8 key for typical RADAR modulation frequency is **60 and 500 Hz** (Choice A)!

{{< pool-quiz >}}
