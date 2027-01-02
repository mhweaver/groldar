---
title: "Transistors-1"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 25
weight: 25
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain BJT & UJT semiconductor fundamentals)"
---

Evaluating an audio driver stage or a VHF RF preamplifier starts with standard bipolar junction transistor (BJT) parameters: the three terminal currents (**Base**, **Collector**, and **Emitter**), the current-gain ratios **Alpha ($\alpha$)** and **Beta ($\beta$)**, the **beta cutoff frequency**, and **saturation**. Alongside linear BJTs, timing and thyristor trigger circuits also employ the **Unijunction Transistor (UJT)**, a single-junction negative-resistance switching device.

## Bipolar Transistor Terminals, Alpha ($\alpha$), and Beta ($\beta$)

A standard **bipolar junction transistor (BJT)** is a three-layer (`NPN` or `PNP`) semiconductor amplifier whose **three terminals are the base, collector, and emitter** {{< q "3-25C2" >}}. (Contrast that with vacuum tubes—*cathode, plate, grid*—and [FETs]({{< relref "/element-3/kt-05-semi-conductors.md" >}})—*gate, source, drain*.)

Inside an active BJT, the emitter supplies the total current ($I_E$), a tiny control fraction branches out of the base ($I_B$), and the vast majority sweeps across to the collector ($I_C$):

$$I_E = I_B + I_C$$

Two fundamental current-gain ratios describe how efficiently a transistor transfers current from input to output:

### 1. Alpha ($\alpha$) — Common-Base Current Ratio
**Alpha ($\alpha$) is the change of collector current with respect to emitter current** {{< q "3-25C1" >}}:

$$\alpha = \frac{\Delta I_C}{\Delta I_E}$$

Because $I_C$ is always slightly smaller than $I_E$ (by the tiny base current $I_B$), $\alpha$ is always slightly less than $1.0$—typically $0.95$ to $0.995$. (Think **A**lpha = **A**lmost 1, comparing **C**ollector to **E**mitter.)

### 2. Beta ($\beta$ or $h_{fe}$) — Common-Emitter Current Gain
**Beta ($\beta$) is the change of collector current with respect to base current** {{< q "3-25C3" >}}:

$$\beta = \frac{\Delta I_C}{\Delta I_B}$$

Because a small trickle of base current controls a much larger collector current, $\beta$ is comparatively large—ranging from $20$ in heavy RF/power transistors up to $200$–$500$ in small-signal audio transistors. Notice the exact mathematical link between the two parameters:
$$\beta = \frac{\alpha}{1 - \alpha}, \qquad \alpha = \frac{\beta}{\beta + 1}$$
For example, if $\alpha = 0.99$, then $\beta = 0.99 / 0.01 = 99$.

## Beta Cutoff Frequency ($f_\beta$) and Saturation

### Beta Cutoff Frequency
A transistor cannot amplify equally well at arbitrarily high frequencies. Internal junction capacitances and carrier transit times across the base region cause its current gain to roll off as operating frequency rises.

The **beta cutoff frequency ($f_\beta$)** marks the upper frequency boundary where the transistor's **common-emitter current gain ($\beta$) drops by $3\text{ dB}$**—that is, drops to **$\mathbf{0.707}$ ($1/\sqrt{2}$) of its maximum low-frequency value**.

**Note on Exam Terminology:** Pay close attention to three details in how this definition is expressed:
- Gain *decreases* as frequency rises (never increases).
- The cutoff is expressed relative to the low-frequency plateau—**0.707 of maximum**, rather than an absolute gain of $0.707$ (which lies far higher near the unity-gain transition frequency $f_T$).
- In Element 3's phrasing, "emitter current gain" is used as shorthand for *common-emitter* current gain ($\beta$).

On the exam, **$f_\beta$** is defined as the upper frequency where the transistor's *common-emitter* current gain (shortened to "emitter current gain" in the pool wording) has decreased to **0.707 of its maximum** low-frequency value {{< q "3-25C5" >}}.

### Full Saturation
When a bipolar transistor is used as an electronic switch (driving a relay coil, LED, or digital logic gate), engineers drive heavy base current into the base-emitter junction until further increases in base current can no longer raise collector current—limited strictly by the external supply voltage and collector load resistor ($I_{C(\text{sat})} \approx V_{CC} / R_C$).

In that state, **for a transistor to be fully saturated means the collector current is at its maximum value** {{< q "3-25C6" >}}, and the collector-to-emitter voltage ($V_{CE(\text{sat})}$) collapses to roughly $0.1\text{ V}$–$0.2\text{ V}$, mimicking a closed mechanical switch—one of the three operating states analyzed alongside cutoff and Class A active biasing in [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}).

## The Unijunction Transistor (UJT)

Despite sharing the word "transistor," a **Unijunction Transistor (UJT)** is *not* a linear amplifier—it has only **one** P-N junction (hence *uni-junction*) formed along a lightly doped silicon resistance bar with ohmic contacts at each end.

**The three elements (terminals) of a unijunction transistor are Base 1, Base 2, and Emitter** {{< q "3-25C4" >}}.

When voltage at the Emitter stays below a specific intrinsic firing threshold (determined by the voltage divider ratio between Base 1 and Base 2), the emitter junction stays reverse-biased and draws practically zero current. The moment a charging RC timing capacitor pushes the Emitter above that peak-point voltage, the emitter-to-Base-1 region plunges into a sharp **negative-resistance** avalanche, dumping the capacitor's charge out of Base 1 in a crisp voltage spike. That makes UJTs classic drivers for **relaxation oscillators**, timing circuits, and **SCR gate trigger pulse generators** (such as those firing the thyristors in [SCRs, Triacs]({{< relref "/element-3/kt-23-scrs-triacs.md" >}})).

{{< diagram src="diagrams/e3-kt25/bjt-alpha-beta-ujt.svg" caption="BJT terminals and α/β current gain ratios (3-25C1–3-25C3, 3-25C6), the -3 dB (0.707 of maximum) beta cutoff frequency roll-off (3-25C5), and UJT Base 1, Base 2, and Emitter terminals (3-25C4)." >}}

## Quick Exam Checkpoints

- **BJT vs. UJT Terminals:** A bipolar transistor has **base, collector, and emitter** {{< q "3-25C2" >}}, whereas a unijunction transistor (UJT) has **Base 1, Base 2, and Emitter**, with no gate terminal {{< q "3-25C4" >}}.
- **Alpha vs. Beta:** Both ratios put **collector current** in the numerator: **Alpha ($\alpha$)** divides by **emitter** current ($\Delta I_C / \Delta I_E$) {{< q "3-25C1" >}}, whereas **Beta ($\beta$)** divides by **base** current ($\Delta I_C / \Delta I_B$) {{< q "3-25C3" >}}.
- **Beta Cutoff Frequency:** $f_\beta$ is the upper frequency where common-emitter ("emitter") current gain has **decreased** to **0.707 of maximum** ($-3\text{ dB}$) {{< q "3-25C5" >}}.
- **Full Saturation:** Saturation means **collector current is at its maximum value** {{< q "3-25C6" >}} (*not* maximum Alpha or Beta—current gain actually drops in hard saturation).

{{< pool-quiz >}}
