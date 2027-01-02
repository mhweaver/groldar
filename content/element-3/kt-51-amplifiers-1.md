---
title: "Amplifiers-1"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 51
weight: 51
status: "fact-checked"
summary: "Amplifier Classes A, AB, B, and C: bias points relative to cutoff, conduction angles, linearity, and efficiency trade-offs."
questions:
  - "3-51G1"
  - "3-51G2"
  - "3-51G3"
  - "3-51G4"
  - "3-51G5"
  - "3-51G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

Inside a commercial marine or aviation transceiver, different amplifier stages require very different biasing strategies. An audio preamplifier or a 150-watt HF single-sideband (SSB) linear amplifier must preserve the exact shape and amplitude envelope of a voice signal without splattering distortion across neighboring channels. By contrast, a 25-watt VHF FM marine transmitter radiates a constant-amplitude carrier, so its final RF power amplifier does not need to reproduce amplitude swings and can be biased to convert DC supply power into RF output with minimal wasted heat. Engineers organize these biasing trade-offs into four standard operating classes—**Class A**, **Class AB**, **Class B**, and **Class C**—building on the semiconductor biasing states covered in [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}).

## Defining Amplifier Classes by Bias Point and Conduction Angle

Every analog amplifier class is defined by **where the transistor or tube's DC resting (quiescent) bias point sits** on its input-output transfer curve, which directly determines what fraction of a $360^\circ$ input sine-wave cycle produces output current (the **conduction angle** or **operating angle**):

### 1. Class A — Full $360^\circ$ Conduction, Maximum Linearity
A **Class A amplifier** biases the active device squarely in the middle of its straight-line (linear) active region so collector or plate current flows continuously at all times, even with zero input signal.
- **Continuous Output Without Cutoff:** A **Class A** amplifier is distinguished by continuous output current throughout the entire signal cycle, because the input signal never drives the active device into the cutoff region {{< q "3-51G1" >}}.
- **Conduction Angle:** Output current flows for the full **$360^\circ$** of the input signal cycle {{< q "3-51G2" >}}.
- **Linearity:** Because the waveform stays on the straightest portion of the device's transfer curve without clipping at cutoff or saturation, **Class A** provides the highest linearity and least distortion {{< q "3-51G3" >}}.
- **Trade-Off:** The cost of continuous conduction is low efficiency. Because full quiescent current flows constantly even during silent pauses, typical Class A efficiency sits around 20%–35% (50% theoretical maximum with transformer coupling), restricting Class A to low-level audio stages, receiver RF/IF stages, and low-power linear drivers rather than high-power finals.

### 2. Class AB — The Linear Power Amplifier Compromise ($180^\circ$ to $360^\circ$)
Sliding the DC bias point down close to cutoff—leaving only a small resting idling current—allows the device to conduct through the entire positive half-cycle plus a small portion of the negative half-cycle.
- **Conduction Angle:** A **Class AB** amplifier operates with a conduction angle of **more than $180^\circ$ but less than $360^\circ$** when driven by a sine-wave signal {{< q "3-51G6" >}}.
- **Role in SSB Amplifiers:** Wired in a push-pull pair (two devices handling opposite halves of the waveform), Class AB eliminates zero-crossing distortion while delivering higher efficiency (~50%–65%) than Class A, making it the standard topology for HF SSB linear power amplifiers and audio output stages.

### 3. Class B — Biased Right at Cutoff ($180^\circ$)
Biased right at the cutoff threshold with zero resting current at idle, a **Class B** device conducts for one half-cycle ($180^\circ$) and remains off for the other half-cycle. This raises theoretical efficiency to 78.5% (typically ~60%–65% in practice) while requiring push-pull pairs or a resonant tank circuit to reconstruct the missing half-cycle, as examined with exact conduction intervals and power budgets in [Amplifiers-2]({{< relref "/element-3/kt-52-amplifiers-2.md" >}}).

### 4. Class C — Biased Well Beyond Cutoff, Highest Efficiency
Setting the DC bias point well beyond cutoff keeps the transistor or vacuum tube turned off until only the highest positive crest of the input RF drive exceeds the turn-on threshold.
- **Deep Cutoff Bias:** A **Class C** amplifier is distinguished by having its bias set well beyond cutoff {{< q "3-51G5" >}}.
- **Efficiency:** Because the device conducts only in brief current pulses (less than $180^\circ$, typically $90^\circ$–$140^\circ$) while its collector-to-emitter voltage swings lowest, internal heat dissipation ($V \times I$) drops sharply. Consequently, **Class C** provides the highest efficiency among the four analog classes {{< q "3-51G4" >}} (commonly 70%–85% or higher in RF transmitters).
- **Limitation:** Those brief current pulses are highly nonlinear and rich in harmonics, so a Class C amplifier cannot amplify SSB or low-level AM directly. It is reserved for constant-envelope modes (**FM**, **CW**, **FSK**) or high-level modulated AM finals, always paired with a resonant output tank circuit whose flywheel action restores a clean sine wave and suppresses harmonics.

### Master Amplifier Class Comparison Table

| Class | DC Bias Point | Conduction Angle | Typical Efficiency | Linearity / Distortion | Classic Commercial Radio Role |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Class A** | Midpoint of linear region (never hits cutoff) | **$360^\circ$** | Lowest (~25%–50%) | **Highest linearity / least distortion** | Audio amps, receiver RF/IF, SSB drivers |
| **Class AB** | Slightly above cutoff (small idle current) | **$>180^\circ$ and $<360^\circ$** | Moderate (~50%–65%) | High linearity (in push-pull) | **SSB linear power amplifiers**, push-pull audio |
| **Class B** | Right at cutoff (zero idle current) | **$180^\circ$** | Good (~60%–75%) | Good (in push-pull / tuned RF) | High-power linear RF push-pull finals |
| **Class C** | **Well beyond cutoff** | **$<180^\circ$** | **Highest** (~70%–85%+) | Nonlinear (needs tank flywheel) | **FM, CW, FSK** RF finals; high-level AM finals |

{{< diagram src="diagrams/e3-kt51/amplifier-classes-bias-angles.svg" caption="Amplifier Classes A, AB, B, and C bias points, conduction angles, linearity, and efficiency trade-offs (3-51G1–3-51G6)." >}}

## Quick Exam Checkpoints

- **Linearity vs. Efficiency:** Among Classes A, AB, B, and C, **Class A** achieves the highest linearity and least distortion, whereas **Class C** achieves the highest efficiency.
- **Conduction Angle Progression:** **Class A** conducts for the full $360^\circ$ without entering cutoff; **Class AB** conducts for more than $180^\circ$ and less than $360^\circ$; **Class B** conducts for $180^\circ$; and **Class C** is biased well beyond cutoff and conducts for less than $180^\circ$.

{{< pool-quiz >}}
