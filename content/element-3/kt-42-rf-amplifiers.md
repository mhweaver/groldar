---
title: "RF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 42
weight: 42
status: "fact-checked"
summary: "Preselector front-end selectivity, low-noise GaAsFET RF amplifiers, and balancing RF gain against mixer IMD."
questions:
  - "3-42F1"
  - "3-42F2"
  - "3-42F3"
  - "3-42F4"
  - "3-42F5"
  - "3-42F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain VHF/UHF low-noise RF front-end design)"
---

After leaving the antenna feedline, an incoming radio wave first encounters the **front-end RF amplifier**. Although it might seem intuitive that this stage provides most of a receiver's amplification, modern superheterodyne receivers generate nearly all of their voltage gain downstream in the IF strip. Instead, a well-designed VHF or UHF RF stage establishes a low **noise figure** so faint signals clear the noisy first mixer, pairs with a **preselector** for front-end selectivity and image rejection, and limits gain carefully to prevent intermodulation distortion from strong nearby transmitters.

## Primary Purpose of the Front-End RF Amplifier and LNA Placement

First mixers (such as passive diode-ring mixers or active bipolar mixers) are inherently noisy, with passive diode rings typically introducing $6\text{ dB}$ to $10\text{ dB}$ of conversion loss and comparable noise figure. If a weak microvolt VHF marine or aviation signal went straight from the antenna into a noisy first mixer, it could fall below the mixer's noise floor.

Placing a quiet RF amplifier ahead of the first mixer boosts the weak signal cleanly before it reaches that noisier stage. Therefore:
- **The primary purpose of an RF amplifier in a receiver is to improve the receiver's noise figure** {{< q "3-42F2" >}} (rather than providing most of the receiver's total gain, which belongs to the [IF amplifier stages]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}})).
- Likewise, **in a VHF receiver, a Low-Noise Amplifier (LNA) is most advantageous in the front-end RF stage** {{< q "3-42F6" >}}, right where the signal is weakest and where Friis's formula makes low internal noise count most.

### Modern VHF Preamplifier Technology: GaAsFETs
Building on the transistor gain and high-frequency roll-off characteristics covered in [Transistors-1]({{< relref "/element-3/kt-25-transistors-1.md" >}}) and [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}), VHF, UHF, and microwave front ends (156 MHz marine VHF, 118–137 MHz aviation VHF, 406 MHz EPIRB/satellite links, and 1,575 MHz GPS) benefit from **Gallium Arsenide (GaAs)** field-effect transistors. Electrons travel much faster through GaAs crystal lattices than through ordinary silicon, generating substantially less thermal and channel noise while maintaining strong gain. Consequently, **the advantage of a GaAsFET preamplifier in a modern VHF radio receiver is high gain and a low noise floor** {{< q "3-42F5" >}}.

## Front-End Selectivity: The Preselector

A single broadband RF amplifier passes a wide swath of spectrum—sometimes tens of megahertz wide—allowing strong out-of-band broadcast towers, pagers, and image-frequency signals straight toward the first [mixer]({{< relref "/element-3/kt-44-mixers.md" >}}). To narrow that front-end window *before* mixing occurs, engineers insert a narrow tuned bandpass filter network (LC tuned circuits, helical resonators, or cavity filters) ahead of or tuned with the RF stage, called a **preselector**.

Formally, **selectivity can be achieved in the front-end circuitry of a communications receiver by using a preselector** {{< q "3-42F1" >}}. Audio filters and extra IF stages sit too far downstream to protect the front end, and adding another RF stage without narrow filtering only increases overload risk.

## Balancing RF Amplifier Gain

If front-end gain improves noise figure, raising front-end gain to $30\text{ dB}$ or $40\text{ dB}$ might seem beneficial—yet excessive front-end gain quickly degrades a VHF receiver.

1. **How Much Gain Is Appropriate?** Only enough to clear the first mixer's noise. Specifically, **the RF amplifier stage of a receiver should use sufficient gain to allow weak signals to overcome noise generated in the first mixer stage** {{< q "3-42F3" >}} (typically $10\text{ dB}$ to $15\text{ dB}$ at VHF/UHF, and sometimes $0\text{ dB}$—switched off—on noisy HF bands where atmospheric static already exceeds internal receiver noise).
2. **What Happens With Excessive Front-End Gain?** Every decibel of extra front-end gain amplifies every nearby off-channel signal right alongside the desired weak station. Those amplified strong signals drive the first mixer (or later RF stage) out of its linear region, where two strong transmitters mix internally ($2f_1 - f_2$, $2f_2 - f_1$) and produce phantom interfering signals directly on the operating channel. Therefore, **too much gain in a VHF receiver front end could result in susceptibility to intermodulation interference from nearby transmitters** {{< q "3-42F4" >}}.

{{< diagram src="diagrams/e3-kt42/receiver-frontend-rf-stage.svg" caption="VHF receiver front-end signal chain from preselector through GaAsFET LNA to first mixer, with the optimal RF gain balance bar (3-42F1–3-42F6)." >}}

## Quick Exam Checkpoints

- **RF Stage vs. IF Stage Roles:** The **RF amplifier** primarily **improves the receiver's noise figure**, whereas the **IF strip** provides most of the receiver's total gain and narrow channel selectivity.
- **Controlled Front-End Gain:** Excessive RF front-end gain invites **intermodulation interference** from nearby transmitters; use only **sufficient gain to overcome noise generated in the first mixer stage**.
- **Preselector Purpose:** Front-end selectivity (and image rejection ahead of the mixer) is achieved using a tuned **preselector**.
- **GaAsFET Advantage:** Provides **high gain and a low noise floor** (rather than a high noise floor).

{{< pool-quiz >}}
