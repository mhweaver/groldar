---
title: "Automatic Frequency Control - AFC"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 24
weight: 24
status: "fact-checked"
summary: "Closed-loop RADAR AFC servo tracker: discriminator comparing magnetron vs. klystron (Fig. 8A1 Block 50) and repeller polarity rule for tracking drift."
questions:
  - "8-24C1"
  - "8-24C2"
  - "8-24C3"
  - "8-24C4"
  - "8-24C5"
  - "8-24C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

A high-power cavity magnetron has no electronic fine-tuning electrode, so its operating frequency drifts by several megahertz during warm-up, aging, or antenna SWR changes. Rather than trying to pull the magnetron back on frequency, the receiver steers its [local oscillator]({{< relref "/element-8/kt-21-local-oscillators.md" >}})—typically a reflex klystron or Gunn diode—to track that drift and hold the difference frequency $|f_{\text{LO}} - f_{\text{mag}}|$ centered on the $30\text{ MHz}$ or $60\text{ MHz}$ IF passband. That closed-loop tracking circuit is the **Automatic Frequency Control (AFC)** system.

## How the RADAR AFC Loop Works

Trace one trip around the AFC servo loop shown in **Fig. 8A1** (introduced in [Components - 1]({{< relref "/element-8/kt-07-components-1.md" >}})):

1. Each time the magnetron fires, a small attenuated sample of its transmitted RF pulse (stepped down by **RF Attenuator Block 47**) beats against the **Klystron Local Oscillator (Block 48)** inside a dedicated AFC crystal mixer.
2. The resulting beat pulse passes through an AFC IF amplifier into a center-tuned **frequency discriminator**—shown as **block 50** in Fig. 8A1 {{< q "8-24C6" >}}. That **discriminator** develops the AFC control voltage {{< q "8-24C2" >}} by comparing the **magnetron and klystron** frequencies through their intermediate difference $|f_{\text{klystron}} - f_{\text{magnetron}}|$ {{< q "8-24C3" >}}.
3. When $|f_{\text{LO}} - f_{\text{mag}}|$ sits at the exact center IF ($60.0\text{ MHz}$), the discriminator outputs $0\text{ V}$. Any frequency drift swings the discriminator output positive or negative, feeding a proportional DC error voltage back to adjust the **klystron** {{< q "8-24C1" >}}—keeping the receiver locked on the transmitted pulse by steering the **local oscillator** frequency {{< q "8-24C4" >}} rather than the magnetron. When an AFC crystal diode fails and breaks this feedback loop, the hunting AFC circuit produces flashing pie sections on the PPI, as described in [Equipment Faults-2]({{< relref "/element-8/kt-45-equipment-faults-2.md" >}}).

## Repeller Polarity Physics and Drift Tracking

Consider a high-side injection arrangement in which the magnetron transmitter operates at $3.000\text{ GHz}$ and the reflex klystron local oscillator operates at $3.060\text{ GHz}$, producing a $60\text{ MHz}$ IF ($3.060 - 3.000 = 0.060\text{ GHz}$). If the magnetron drifts *higher* in frequency (for instance, toward $3.005\text{ GHz}$), maintaining the $60\text{ MHz}$ IF separation requires the klystron local oscillator to move *higher* in frequency as well (toward $3.065\text{ GHz}$).

Inside a reflex klystron, electrons pass through the resonant cavity and are turned back by the negatively charged **repeller (reflector) plate**. Making the repeller voltage **more negative** exerts a stronger repulsive force on those electrons, returning them toward the cavity in a shorter round-trip transit time $T$. Because a shorter transit time shifts oscillation upward within the klystron's operating mode, when a $3.0\text{ GHz}$ magnetron drifts higher against a $3.060\text{ GHz}$ high-side reflex klystron, AFC drives the repeller plate **more negative** {{< q "8-24C5" >}}.

{{< diagram src="diagrams/e8-kt24/radar-afc-servo-loop.svg" caption="Closed-loop RADAR AFC servo tracker with discriminator (Fig. 8A1 Block 50) steering the klystron LO repeller plate and worked 3.000/3.060 GHz polarity rule (8-24C1–8-24C6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| AFC controlled stage | Steers frequency of the **klystron**, not magnetron | {{< q "8-24C1" >}} |
| Error-voltage circuit | **Discriminator** develops the AFC voltage | {{< q "8-24C2" >}} |
| Frequencies compared | Discriminator compares **magnetron and klystron** | {{< q "8-24C3" >}} |
| Receiver tracking method | Keeps tuned by varying **local oscillator** frequency | {{< q "8-24C4" >}} |
| Upward drift repeller polarity | $3.0 \uparrow$ vs. $3.060$ high-side LO → repeller **more negative** | {{< q "8-24C5" >}} |
| Fig. 8A1 block 50 | Represents the **discriminator** | {{< q "8-24C6" >}} |

{{< pool-quiz >}}
