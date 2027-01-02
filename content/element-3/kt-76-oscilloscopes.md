---
title: "Oscilloscopes"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 76
weight: 76
status: "fact-checked"
summary: "Time-domain oscilloscopes vs. frequency-domain spectrum analyzers, 10:1 divider probes, bandwidth limits, and SSB envelope checks."
questions:
  - "3-76L1"
  - "3-76L2"
  - "3-76L3"
  - "3-76L4"
  - "3-76L5"
  - "3-76L6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain oscilloscope architecture, 10:1 probes, and time- vs. frequency-domain analysis)"
---

An **oscilloscope** plots instantaneous voltage vertically against time horizontally, allowing a technician to inspect SSB voice envelopes, measure phase shifts between AC waveforms, verify digital clock edges, and check switching-regulator ripple. Obtaining accurate scope measurements depends on using a **10:1 divider probe** to limit circuit loading, knowing which internal stage sets the instrument's **maximum frequency response**, distinguishing a time-domain **oscilloscope** from a frequency-domain **spectrum analyzer**, and recognizing the limits of what a scope can measure.

## Reducing Circuit Loading: The 10:1 Divider Probe

A standard oscilloscope input jack presents $1\text{ M}\Omega$ in parallel with $15\text{–}30\text{ pF}$ of input capacitance, and a plain `1:1` coax probe cable adds another $60\text{–}100\text{ pF}$. Touching a $100\text{ pF}$ `1:1` probe directly onto a high-impedance VHF oscillator tank or CMOS clock pin introduces heavy parasitic capacitance that can detune the oscillator, stop oscillation, or round off fast digital edges—altering the circuit under test.

Switching to a compensated **10:1 divider probe** places a $9\text{ M}\Omega$ resistor (in parallel with a small compensating trimmer capacitor) in series at the probe tip, raising total input resistance tenfold to **$10\text{ M}\Omega$** and cutting effective tip capacitance down to roughly **$10\text{–}15\text{ pF}$** while dividing signal amplitude by 10. Accordingly, **a 10:1 divider probe is used to decrease circuit loading when using an oscilloscope** {{< q "3-76L1" >}}.

## Oscilloscope Internals: Vertical Amplifier and Sweep Oscillator Limits

Inside a cathode-ray or digital oscilloscope, two orthogonal channels drive the displayed waveform:
- **Vertical Deflection Channel (Y-axis — Voltage):** Incoming signals pass through an input attenuator and high-speed **vertical amplifier**. Because this amplifier handles the full RF or fast digital input signal directly, **the vertical amplifier stage determines the maximum frequency response of an oscilloscope** {{< q "3-76L3" >}} (commonly specified as the scope's $-3\text{ dB}$ analog bandwidth, such as $100\text{ MHz}$ or $500\text{ MHz}$).
- **Horizontal Sweep Channel (X-axis — Time):** A calibrated **sweep oscillator** (time-base generator) sweeps the trace smoothly left to right at calibrated microseconds or nanoseconds per division, synchronized by trigger circuitry so repetitive waves hold steady on screen.

Across both axes, **the factors that limit the accuracy, frequency response, and stability of an oscilloscope are sweep oscillator quality and deflection amplifier bandwidth** {{< q "3-76L4" >}}. *(By contrast, the voltage increments printed on the tube-face graticule and the deflection amplifier's output impedance do not set the instrument's overall bandwidth or time-base stability.)*

## Time Domain vs. Frequency Domain — And What an Oscilloscope Measures

### 1. Oscilloscope vs. Spectrum Analyzer
These two core RF bench instruments provide complementary views of the same electrical signal (explored further in [Specialized Instruments]({{< relref "/element-3/kt-77-specialized-instruments.md" >}})):
- **Oscilloscope (Time Domain):** Horizontal axis = **Time**; Vertical axis = **Voltage**. Best suited for inspecting pulse shapes, rise times, modulation envelopes, and phase relationships.
- **Spectrum Analyzer (Frequency Domain):** Horizontal axis = **Frequency**; Vertical axis = **Amplitude (dBm)**. Best suited for identifying harmonics, spurious sidebands, intermodulation products, and occupied bandwidth.

Specifically, **the oscilloscope displays electrical signals in the time domain while the spectrum analyzer displays electrical signals in the frequency domain** {{< q "3-76L2" >}}.

### 2. Checking SSB Signal Quality
Extending the two-tone linearity test covered in [SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}}), **an oscilloscope is used to check the signal quality of a single-sideband radio transmission** {{< q "3-76L6" >}}, allowing visual inspection of the live RF voice or two-tone envelope for smooth rounded peaks versus flat-topping overdrive distortion or carrier leak.

### 3. Capabilities and Limitations
An oscilloscope can perform all three of these standard bench measurements:
- **Measure electrical voltage** directly from its vertical Volts/Div grid.
- **Measure phase difference between two signals** using dual-trace time offset (as shown in [Waveforms]({{< relref "/element-3/kt-12-waveforms.md" >}})) or Lissajous X-Y patterns.
- **Measure electron flow (current) with the aid of a known series resistor** ($I = V / R$, by reading the voltage drop across a precision sense resistor).

By contrast, **an oscilloscope can accomplish all of these tasks *except* measuring the velocity of light with the aid of a light-emitting diode** {{< q "3-76L5" >}}.

{{< diagram src="diagrams/e3-kt76/oscilloscope-vs-spectrum-analyzer.svg" caption="Oscilloscope (time domain) vs. spectrum analyzer (frequency domain), bandwidth limits, and 10:1 low-loading divider probe (3-76L1–3-76L6)." >}}

## Quick Exam Checkpoints

- **Time Domain vs. Frequency Domain:** An **oscilloscope** plots signals in the **time domain**, whereas a **spectrum analyzer** plots signals in the **frequency domain** {{< q "3-76L2" >}}.
- **Maximum Frequency Response:** The horizontal sweep oscillator controls sweep speed, while the **vertical amplifier** stage determines the oscilloscope's maximum input frequency bandwidth {{< q "3-76L3" >}}.
- **Scope Capabilities:** Measuring current across a known series resistor ($I = V/R$) and measuring phase difference are valid oscilloscope measurements; **measuring the velocity of light with an LED** is not {{< q "3-76L5" >}}.

{{< pool-quiz >}}
