---
title: "RF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 42
weight: 42
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

After leaving the antenna feedline, an incoming radio wave first encounters the **front-end RF amplifier**. Although it might seem intuitive that this stage provides most of a receiver's amplification, modern superheterodyne receivers generate nearly all of their voltage gain downstream in the IF strip. Instead, a well-designed VHF or UHF RF stage establishes a low **noise figure** so faint signals clear the noisy first mixer, pairs with a **preselector** for front-end selectivity and image rejection, and limits gain carefully to prevent intermodulation distortion from strong nearby transmitters.

## Front-End Selectivity: The Preselector

Before a weak antenna signal ever hits an active stage, a receiver has to narrow out-of-band spectrum—strong broadcast towers, pagers, and image-frequency energy—that would otherwise flood the front end and first [mixer]({{< relref "/element-3/kt-44-mixers.md" >}}). Tuned bandpass networks (LC tuned circuits, helical resonators, or cavity filters) ahead of or tuned with the RF stage handle that job: front-end **selectivity** comes from using a **preselector** {{< q "3-42F1" >}}. Audio filters and extra IF stages sit too far downstream to protect the front end, and adding another RF stage without narrow filtering only increases overload risk.

## The Front-End RF Amplifier and LNA Placement

Right behind the preselector sits the active **RF amplifier**. First mixers (such as passive diode rings or active bipolar mixers) are inherently noisy, with diode rings typically introducing $6\text{ dB}$ to $10\text{ dB}$ of conversion loss and comparable noise figure. Placing a quiet RF stage ahead of that mixer boosts weak signals before they hit the mixer's noise floor: its primary job is improving the receiver's **noise figure** {{< q "3-42F2" >}} (rather than supplying total gain, which belongs to the [IF strip]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}})). For the same reason, Friis's formula makes a **Low-Noise Amplifier (LNA)** most advantageous right at the **front-end RF stage** of a VHF receiver {{< q "3-42F6" >}}.

### Modern VHF Preamplifier Technology: GaAsFETs
Building on the transistor gain and high-frequency roll-off characteristics covered in [Transistors-1]({{< relref "/element-3/kt-25-transistors-1.md" >}}) and [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}), VHF, UHF, and microwave front ends (156 MHz marine VHF, 118–137 MHz aviation VHF, 406 MHz EPIRB/satellite links, and 1,575 MHz GPS) benefit from **Gallium Arsenide (GaAs)** field-effect transistors. Electrons travel much faster through GaAs crystal lattices than through ordinary silicon, generating substantially less thermal and channel noise while maintaining strong gain. A **GaAsFET preamplifier** brings **high gain** and a **low noise floor** {{< q "3-42F5" >}} to modern VHF receivers.

## Balancing RF Amplifier Gain

If front-end gain improves noise figure, raising front-end gain to $30\text{ dB}$ or $40\text{ dB}$ might seem beneficial—yet excessive front-end gain quickly degrades a VHF receiver.

1. **How Much Gain Is Appropriate?** Only enough to clear the first mixer's noise—just enough **gain to overcome first-mixer noise** {{< q "3-42F3" >}} (typically $10\text{ dB}$ to $15\text{ dB}$ at VHF/UHF, and sometimes $0\text{ dB}$—switched off—on noisy HF bands where atmospheric static already exceeds internal receiver noise).
2. **What Happens With Excessive Front-End Gain?** Every decibel of extra front-end gain amplifies every nearby off-channel signal right alongside the desired weak station. Those amplified strong signals drive the first mixer (or later RF stage) out of its linear region, where two strong transmitters mix internally ($2f_1 - f_2$, $2f_2 - f_1$) and produce phantom interfering signals directly on the operating channel. Too much VHF front-end gain invites **intermodulation interference** from nearby transmitters {{< q "3-42F4" >}}.

{{< diagram src="diagrams/e3-kt42/receiver-frontend-rf-stage.svg" caption="VHF receiver front-end signal chain from preselector through GaAsFET LNA to first mixer, with the optimal RF gain balance bar (3-42F1–3-42F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Front-end selectivity | Achieved with a tuned preselector ahead of mixing | {{< q "3-42F1" >}} |
| Primary RF amp role | Improves noise figure (IF strip provides bulk gain) | {{< q "3-42F2" >}} |
| LNA placement | Most advantageous in the VHF front-end RF stage | {{< q "3-42F6" >}} |
| GaAsFET advantage | High gain paired with a low noise floor | {{< q "3-42F5" >}} |
| Appropriate RF gain | Enough to overcome noise generated in the first mixer | {{< q "3-42F3" >}} |
| Excessive RF gain | Causes intermodulation interference from nearby transmitters | {{< q "3-42F4" >}} |

{{< pool-quiz >}}
