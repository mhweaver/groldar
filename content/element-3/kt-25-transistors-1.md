---
title: "Transistors-1"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 25
weight: 25
status: "ai-reviewed"
summary: "BJT terminals, alpha and beta current gain ratios, the -3 dB (0.707) beta cutoff frequency, full saturation, and unijunction transistor (UJT) terminals."
questions:
  - "3-25C1"
  - "3-25C2"
  - "3-25C3"
  - "3-25C4"
  - "3-25C5"
  - "3-25C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 25 — 3-25C1 through 3-25C6)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"

---

Evaluating an audio driver stage or a VHF RF preamplifier starts with standard bipolar junction transistor (BJT) parameters: the three terminal currents (**Base**, **Collector**, and **Emitter**), the current-gain ratios **Alpha ($\alpha$)** and **Beta ($\beta$)**, the **beta cutoff frequency**, and **saturation**. Alongside linear BJTs, timing and thyristor trigger circuits also employ the **Unijunction Transistor (UJT)**, a single-junction negative-resistance switching device.

## Bipolar Transistor Terminals, Alpha ($\alpha$), and Beta ($\beta$)

A standard **bipolar junction transistor (BJT)** is a three-layer (`NPN` or `PNP`) semiconductor amplifier whose three terminals are the **base, collector, and emitter** {{< q "3-25C2" >}}. (Contrast that with vacuum tubes—*cathode, plate, grid*—and [FETs]({{< relref "/element-3/kt-05-semi-conductors.md" >}})—*gate, source, drain*.)

Inside an active BJT, the emitter supplies the total current ($I_E$), a tiny control fraction branches out of the base ($I_B$), and the vast majority sweeps across to the collector ($I_C$):

$$I_E = I_B + I_C$$

Two fundamental current-gain ratios describe how efficiently a transistor transfers current from input to output:

### 1. Alpha ($\alpha$) — Common-Base Current Ratio
**Alpha ($\alpha$)** measures the change of collector current with respect to **emitter current** {{< q "3-25C1" >}}:

$$\alpha = \frac{\Delta I_C}{\Delta I_E}$$

Because $I_C$ is always slightly smaller than $I_E$ (by the tiny base current $I_B$), $\alpha$ is always slightly less than $1.0$—typically $0.95$ to $0.995$. (Think **A**lpha = **A**lmost 1, comparing **C**ollector to **E**mitter.)

### 2. Beta ($\beta$ or $h_{fe}$) — Common-Emitter Current Gain
**Beta ($\beta$)** measures the change of collector current with respect to **base current** {{< q "3-25C3" >}}:

$$\beta = \frac{\Delta I_C}{\Delta I_B}$$

Because a small trickle of base current controls a much larger collector current, $\beta$ is comparatively large—ranging from $20$ in heavy RF/power transistors up to $200$–$500$ in small-signal audio transistors. Notice the exact mathematical link between the two parameters:
$$\beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}$$
For example, if $\alpha = 0.99$, then $\beta = 0.99 / 0.01 = 99$.

## Frequency Limits, Saturation & Pulse Triggering

### Beta Cutoff Frequency ($f_\beta$)
A transistor cannot amplify equally well at arbitrarily high frequencies. Internal junction capacitances and carrier transit times across the base region cause its current gain to roll off as operating frequency rises. The **beta cutoff frequency ($f_\beta$)** marks the upper frequency where common-emitter current gain ($\beta$) drops by $3\text{ dB}$—down to **0.707 of its maximum** low-frequency value {{< q "3-25C5" >}}.

*(Note: "Emitter current gain" in the pool wording is shorthand for common-emitter current gain $\beta$, measured relative to its low-frequency plateau rather than an absolute gain of $0.707$.)*

### Full Saturation
When a bipolar transistor serves as an electronic switch (driving a relay coil, LED, or digital logic gate), heavy base current drives the device until further increases can no longer raise collector current—limited strictly by supply voltage and collector load resistance ($I_{C(\text{sat})} \approx V_{CC} / R_C$). At **full saturation**, collector current reaches its **maximum value** {{< q "3-25C6" >}}, and $V_{CE(\text{sat})}$ collapses to roughly $0.1\text{ V}$–$0.2\text{ V}$, mimicking a closed switch—one of three operating states analyzed alongside cutoff and Class A active biasing in [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}).

### Switching Contrast: The Unijunction Transistor (UJT)
A saturated BJT switches cleanly when driven by an external logic or bias signal, whereas timing and trigger circuits often need a device that fires *on its own* once a capacitor reaches a threshold. Despite sharing the word "transistor," a **Unijunction Transistor (UJT)** is not a linear amplifier—it contains only **one** P-N junction (*uni-junction*) along a lightly doped silicon resistance bar, giving it three terminals: **Base 1, Base 2, and Emitter** {{< q "3-25C4" >}}.

While Emitter voltage stays below the bar's intrinsic divider threshold, the junction remains reverse-biased and draws virtually zero current. The instant a charging RC capacitor pushes the Emitter past that peak-point voltage, the emitter-to-Base-1 region plunges into a sharp **negative-resistance** avalanche, dumping the capacitor's charge out of Base 1 in a crisp pulse—making UJTs classic drivers for **relaxation oscillators**, timing circuits, and **SCR gate trigger generators** (as in [SCRs, Triacs]({{< relref "/element-3/kt-23-scrs-triacs.md" >}})).

{{< diagram src="diagrams/e3-kt25/bjt-alpha-beta-ujt.svg" caption="BJT terminals and α/β current gain ratios (3-25C1–3-25C3, 3-25C6), the -3 dB (0.707 of maximum) beta cutoff frequency roll-off (3-25C5), and UJT Base 1, Base 2, and Emitter terminals (3-25C4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Alpha ($\alpha$) | $\Delta I_C / \Delta I_E$ (always slightly $< 1$) | {{< q "3-25C1" >}} |
| BJT terminals | **Base, collector, and emitter** | {{< q "3-25C2" >}} |
| Beta ($\beta$) | $\Delta I_C / \Delta I_B$ (common-emitter current gain) | {{< q "3-25C3" >}} |
| UJT terminals | **Base 1, Base 2, and Emitter** (no gate) | {{< q "3-25C4" >}} |
| Beta cutoff frequency ($f_\beta$) | Gain drops to **0.707 of maximum** ($-3\text{ dB}$) | {{< q "3-25C5" >}} |
| Full saturation | **Collector current at maximum** ($V_{CE} \approx 0.1\text{–}0.2\text{ V}$) | {{< q "3-25C6" >}} |

{{< pool-quiz >}}
