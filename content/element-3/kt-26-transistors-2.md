---
title: "Transistors-2"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 26
weight: 26
status: "fact-checked"
summary: "Silicon NPN 0.7 V turn-on barrier, junction bias states for cutoff, Class A active, and saturation, and CB vs. CE vs. CC (emitter-follower) amplifier strengths."
questions:
  - "3-26C1"
  - "3-26C2"
  - "3-26C3"
  - "3-26C4"
  - "3-26C5"
  - "3-26C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 26 — 3-26C1 through 3-26C6)"
  - "Original engineering synthesis (public-domain BJT biasing & amplifier topology theory)"
---

Following the BJT current-gain and saturation fundamentals in [Transistors-1]({{< relref "/element-3/kt-25-transistors-1.md" >}}), DC voltage measurements across a transistor's pins reveal which operating region a stage occupies. On a silicon NPN device, $V_{BE} \approx 0.7\text{ V}$ with collector voltage near half of $V_{CC}$ confirms linear active biasing, $V_{BE} = 0\text{ V}$ with $V_C = V_{CC}$ indicates cutoff, and $V_{CE} \approx 0.2\text{ V}$ indicates full saturation. Those two P-N junction bias states—combined with how the signal enters and leaves the **Common-Base**, **Common-Emitter**, and **Common-Collector (Emitter-Follower)** terminals—determine whether a stage acts as an open switch, a closed switch, a voltage amplifier, or a current buffer.

## Silicon NPN Turn-On Threshold and the Three Operating Regions

A bipolar transistor consists of two back-to-back semiconductor junctions: the **base-emitter (B-E) junction** and the **collector-base (C-B) junction**. The voltage polarities across those two junctions completely determine which of three operating states the transistor occupies.

### The 0.7-Volt Silicon Turn-On Barrier
Before an NPN silicon transistor can conduct any meaningful current from emitter to collector, its P-type base must overcome the internal silicon diode barrier potential (~0.6 V to 0.7 V) relative to its N-type emitter. Specifically, **for current to flow in an NPN silicon transistor's emitter-collector path, the base must be at least 0.7 volts positive with respect to the emitter** {{< q "3-26C5" >}}. *(By contrast, a PNP silicon transistor requires the base to be at least $0.7\text{ V}$ negative with respect to the emitter, and older germanium transistors turn on around $0.3\text{ V}$.)*

### Comparing Cutoff, Active (Class A), and Saturation

| Operating Region | Base-Emitter (B-E) Junction | Collector-Base (C-B) Junction | Collector-Emitter Current ($I_C$) | Circuit Role |
| :--- | :--- | :--- | :--- | :--- |
| **Cutoff** | Reverse-biased (or $< 0.7\text{ V}$) | Reverse-biased | **Zero** | Open switch (OFF) |
| **Active (Class A)** | **Forward-biased** ($\ge 0.7\text{ V}$) | **Reverse-biased** | Proportional to $I_B$ ($I_C = \beta I_B$) | Linear amplifier |
| **Saturation** | **Forward-biased** | **Forward-biased** | **Maximum** ($I_{C(\text{sat})}$) | Closed switch (ON) |

Walk through all three tested states:
1. **Cutoff (Open Switch):** When the base-emitter junction is zero-biased or reverse-biased, no base current flows and the transistor shuts down completely. Formally, **for a transistor to be cut off means there is no current between emitter and collector** {{< q "3-26C2" >}}. *(Cutoff is fundamentally defined by zero **emitter-collector** conduction, because a reverse-biased B-E junction shuts off the collector-emitter channel so it acts as an open circuit.)*
2. **Active Linear Region (Class A Amplifier):** To amplify a full $360^\circ$ audio or RF sine wave cleanly without clipping top or bottom peaks, an NPN [**Class A**]({{< relref "/element-3/kt-51-amplifiers-1.md" >}}) stage forward-biases its **base-emitter** junction while reverse-biasing its **collector-base** junction {{< q "3-26C6" >}}. For example, on a $12\text{ V}$ supply, an NPN Class A stage might sit at $V_E = 1.0\text{ V}$, $V_B = 1.7\text{ V}$ ($V_{BE} = +0.7\text{ V}$, forward-biased), and $V_C = 6.5\text{ V}$ ($V_{CB} = +4.8\text{ V}$, collector more positive than base, hence reverse-biased).
3. **Saturation (Closed Switch):** If base current is driven so high that collector current hits its external load limit and collector voltage ($V_C$) collapses *below* base voltage ($V_B$)—say $V_E = 0\text{ V}$, $V_B = 0.8\text{ V}$, and $V_C = 0.2\text{ V}$—then the N-type collector becomes *negative* relative to the P-type base. Therefore, **when a transistor is operating in saturation, the base-emitter junction and collector-base junction are both forward biased** {{< q "3-26C4" >}}.

## Comparing Common-Base and Emitter-Follower (Common-Collector) Amplifiers

Alongside the common-emitter topology introduced in [Semi-conductors]({{< relref "/element-3/kt-05-semi-conductors.md" >}}), two other BJT amplifier configurations appear throughout RF and audio stages:

### 1. Common-Base (CB) Amplifier
In a **common-base** stage, the base is bypassed to AC ground, the input signal is driven into the **emitter** (very low input impedance, typically 10–50 $\Omega$), and the output is taken from the **collector** (very high output impedance, kilohms to tens of kilohms).
- Because $I_C = \alpha I_E$ ($\alpha < 1$), its current gain is slightly **less than 1**.
- However, pushing nearly that exact same current through a large collector load resistance produces a large voltage swing ($A_v \approx R_C / r_e$), and the grounded base electrostatically shields input from output (eliminating Miller capacitance for superior VHF/UHF stability).
- In amplifier comparisons, **a common base amplifier has more voltage gain than common emitter or common collector** {{< q "3-26C1" >}}. *(By contrast, common-base has the lowest current gain, lower power gain than common-emitter, and the lowest—not highest—input impedance.)*

### 2. Emitter-Follower (Common-Collector, CC) Amplifier
In a **common-collector** stage—commonly called an **emitter follower** because the output voltage at the emitter tracks ("follows") the input voltage at the base minus a constant $0.7\text{ V}$ drop—the collector sits at AC ground, input enters the **base** (very high input impedance), and output leaves the **emitter** (very low output impedance).
- Its **voltage gain is slightly less than 1** (unity voltage gain, no phase inversion).
- However, because the emitter carries *both* collector current and base current ($I_E = I_C + I_B = (\beta + 1)I_B$), the **emitter-follower** delivers higher **current gain** than either common-emitter or common-base topologies {{< q "3-26C3" >}} ($\beta + 1$ versus $\beta$ for common-emitter and $<1$ for common-base).
- This combination of high input impedance, low output impedance, and high current gain makes emitter followers indispensable **impedance-matching buffers** between high-impedance oscillators or filters and low-impedance loads.

{{< diagram src="diagrams/e3-kt26/bjt-bias-regions-and-configs.svg" caption="NPN junction biasing states with bench voltages for cutoff, Class A linear active, and saturation (3-26C2, 3-26C4–3-26C6) and gain comparison across CB, CE, and CC amplifiers (3-26C1, 3-26C3)." >}}

## Quick Exam Checkpoints

- **BJT Biasing Trio:** In **cutoff**, both junctions are reverse-biased and **no current flows between emitter and collector** {{< q "3-26C2" >}}. In **Class A** linear operation, the B-E junction is **forward-biased** and the C-B junction is **reverse-biased** {{< q "3-26C6" >}}. In **saturation**, **both** B-E and C-B junctions are **forward-biased** {{< q "3-26C4" >}}.
- **Silicon NPN Turn-On:** For emitter-collector current to flow, the base must be **at least 0.7 volts positive** with respect to the emitter {{< q "3-26C5" >}}.
- **CB vs. CC Gain Strengths:** A **common-base** stage provides higher **voltage gain** than common-emitter or common-collector stages {{< q "3-26C1" >}}, whereas an **emitter-follower (common-collector)** stage provides higher **current gain** {{< q "3-26C3" >}}.

{{< pool-quiz >}}
