---
title: "Receiver Performance"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 50
weight: 50
status: "ai-reviewed"
summary: "Low-pass filter placement, cross-modulation, ignition EMI suppression, and AVC signal-strength monitoring (Figure 3F15)."
questions:
  - "3-50F1"
  - "3-50F2"
  - "3-50F3"
  - "3-50F4"
  - "3-50F5"
  - "3-50F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

A receiver that measures cleanly on a shielded laboratory bench must still operate reliably in vehicles, aircraft, and vessels—mounted near high-voltage spark-plug ignition wiring, powered from noisy DC charging buses, and exposed to overpowering nearby transmitters. Evaluating and troubleshooting real-world receiver performance centers on four practical areas: **low-pass filter** placement inside the chassis, monitoring signal strength on the AVC/AGC line of **Figure 3F15**, diagnosing **cross-modulation interference**, and suppressing engine **ignition pulse noise**.

## Low-Pass Filters Inside a Receiver: AVC and Power Supply

As classified in [Filters]({{< relref "/element-3/kt-47-filters.md" >}}), a **low-pass filter** passes DC and low frequencies while blocking higher-frequency AC, ripple, or RF energy. Inside a superheterodyne receiver, low-pass filtering serves two primary circuits:
1. **In the AVC / AGC Circuit:** Automatic Volume Control (AVC), also called Automatic Gain Control (AGC), rectifies the IF carrier to generate a DC control voltage that lowers receiver gain on strong stations and raises it on weak ones. A **low-pass RC filter** in the AVC line removes fast voice-modulation fluctuations and IF carrier ripple so the AVC bias tracks only the steady average carrier level.
2. **In the Power Supply:** A **low-pass LC or RC filter** passes $0\text{ Hz}$ DC supply voltage cleanly while attenuating 120 Hz rectifier ripple, alternator whine, and stray RF on the power rails.
3. **Why Not in the Oscillator Stage:** A local oscillator depends on a frequency-selective **band-pass** resonant LC tank or quartz crystal to sustain a single RF frequency, rather than a low-pass filter.

A low-pass filter normally belongs in both the **AVC circuit** and the **power supply**—not in the oscillator stage {{< q "3-50F1" >}}.

## Monitoring Signal Strength on Figure 3F15

Because the filtered DC voltage on a receiver's **AVC / AGC line** rises smoothly in proportion to incoming carrier strength—and typically drives the front-panel S-meter—bench technicians connect a high-impedance **DC voltmeter** to the AVC line while peaking RF front-end coils and IF transformers for maximum indication.

Returning to official FCC **Figure 3F15** (introduced alongside the local oscillator at point `2` in [Oscillators]({{< relref "/element-3/kt-43-oscillators.md" >}})), **point `4`** sits directly on the filtered **AVC / AGC DC feedback stage** returning from the detector to the two IF amplifier stages (many receivers extend this line to the RF stage as well). Connect a DC voltmeter at **point `4`** to monitor signal strength {{< q "3-50F5" >}}.

## Cross-Modulation Interference

Suppose a receiver tuned to an aviation or marine channel suddenly reproduces the distorted audio of a powerful nearby AM broadcast or commercial transmitter on top of the desired station, even though the interfering station operates far off frequency.

This happens when an intense off-channel signal drives the front-end RF amplifier or mixer into nonlinearity. Its amplitude envelope modulates the active stage's gain, imposing unwanted station **modulation** right on top of (**superimposed on**) the desired signal—a condition called **cross-modulation interference** {{< q "3-50F3" >}} {{< q "3-50F4" >}}.

Contrast cross-modulation with the adjacent-channel **desensitizing** covered in [Receiver Theory]({{< relref "/element-3/kt-41-receiver-theory.md" >}}): desensitizing reduces receiver sensitivity without superimposing an unwanted voice, intermodulation mixes two strong signals to produce phantom carriers (such as $2f_1 - f_2$), and FM capture effect lets a stronger co-channel FM signal replace a weaker one—whereas **cross-modulation** superimposes the unwanted station's modulation directly onto the desired signal.

## Suppressing Engine Ignition Pulse Interference

Not all interference comes from other transmitters; mobile and marine radios also sit feet away from broadband electrical noise generated inside the vehicle or vessel itself. Gasoline engines fire tens of thousands of volts across spark-plug gaps thousands of times per minute, radiating RF impulse noise whose ticking repetition rate tracks engine RPM. Two hardware measures suppress this ignition interference at the source before it reaches the receiver antenna:

1. **Resistive Spark-Plug Wiring:** Adding resistance in series with high-tension ignition leads—using carbon-core resistive spark-plug wires or resistor spark plugs, typically $5\text{–}10\text{ k}\Omega$—damps the rapid RF oscillation of the spark discharge without weakening combustion ignition. **Series resistances** in the **spark-plug leads** cut ignition noise directly in mobile receivers {{< q "3-50F6" >}}.
2. **Ferrite Beads on Primary and Secondary Ignition Leads:** Slipping high-permeability **ferrite beads** over ignition wiring adds high-frequency inductive impedance ($X_L = 2\pi f L$) and RF core loss that choke off HF and VHF ringing spikes while passing low-frequency ignition pulses. Install them in the **primary and secondary ignition leads** {{< q "3-50F2" >}} (never in the antenna lead, where they would attenuate desired RF signals).

{{< diagram src="diagrams/e3-kt50/interference-and-avc-monitoring.svg" caption="Receiver performance diagnostics: low-pass filter placement, Figure 3F15 point 4 AVC voltage monitoring, cross-modulation, and ignition EMI suppression (3-50F1–3-50F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Low-pass filter placement | AVC circuit and power supply (not oscillator) | {{< q "3-50F1" >}} |
| Figure 3F15 signal strength | Connect DC voltmeter at point `4` (AVC/AGC line) | {{< q "3-50F5" >}} |
| Cross-modulation | Unwanted modulation superimposed on desired signal | {{< q "3-50F3" >}}, {{< q "3-50F4" >}} |
| Spark-plug noise fix | Series resistances in the spark-plug leads | {{< q "3-50F6" >}} |
| Ferrite bead placement | Primary and secondary ignition leads (never antenna) | {{< q "3-50F2" >}} |

{{< pool-quiz >}}
