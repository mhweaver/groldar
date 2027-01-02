---
title: "Counters, Dividers, Converters"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 40
weight: 40
status: "fact-checked"
summary: "RF prescalers, divide-by-10 decade counters, binary and BCD place values (0010 = 2), and ADC vs. DAC signal conversion."
questions:
  - "3-40E1"
  - "3-40E2"
  - "3-40E3"
  - "3-40E4"
  - "3-40E5"
  - "3-40E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 40 — 3-40E1 through 3-40E6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

Digital logic bridges directly into RF test equipment, frequency synthesizers, and digital signal processing. Inside a UHF frequency counter or [PLL synthesizer]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), a high-speed **prescaler** scales down RF signals so standard counters can handle them, chains of **decade counters** divide by ten to drive decimal digits encoded in **BCD (Binary Coded Decimal)**, and **ADCs** and **DACs** translate between continuous analog waveforms and binary data.

## High-Speed Frequency Scaling: Prescalers and Decade Counters

### 1. Prescalers (Dividing High-Frequency RF Down for Counters)
Standard TTL and CMOS counter chips top out around 30 MHz to 100 MHz—too slow to count a 462 MHz UHF transmitter or a 1,090 MHz aviation transponder directly. To bridge that gap, engineers place a high-speed RF frequency divider (built with ultra-fast [flip-flops]({{< relref "/element-3/kt-36-flip-flops.md" >}}) dividing by 10, 64, 100, or 256) at the front end of the counter.

A **prescaler circuit** divides an HF, VHF, or UHF signal so that a low-frequency counter can display the operating frequency {{< q "3-40E1" >}}. By scaling the counter's gate time or display decimal point by the exact same division factor (for example, counting a $\div 10$ prescaled signal for ten times longer), the instrument still displays the true operating frequency directly.

### 2. Decade Counters (Divide-by-10)
Because operators read frequency displays in base-10 (ones, tens, hundreds, kilohertz, megahertz), digital counters group four flip-flops (which naturally count to $2^4 = 16$) with feedback reset logic so the counter wraps cleanly back to zero after the tenth pulse (`0` through `9`).

A **decade counter** digital IC therefore produces one output pulse for every ten input pulses {{< q "3-40E3" >}}, acting as a $\div 10$ frequency divider. Cascading three decade counters in series divides an input frequency by $10 \times 10 \times 10 = 1{,}000$.

## Binary Numbers and Binary Coded Decimal (BCD)

### Reading 4-Bit Binary Place Values (`8 - 4 - 2 - 1`)
Whereas decimal (base-10) uses powers of 10 ($1000, 100, 10, 1$), **binary (base-2)** uses only two digits (`0` and `1`) with place values doubling from right to left ($2^3, 2^2, 2^1, 2^0 = \mathbf{8, 4, 2, 1}$):

| Decimal Quantity | `8` ($2^3$) | `4` ($2^2$) | `2` ($2^1$) | `1` ($2^0$) | 4-Bit Binary Notation |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `0` | `0` | `0000` |
| `1` | `0` | `0` | `0` | `1` | `0001` |
| **`2`** | `0` | `0` | **`1`** | `0` | **`0010`** {{< q "3-40E6" >}} |
| `3` | `0` | `0` | `1` | `1` | `0011` |
| `4` | `0` | `1` | `0` | `0` | `0100` |
| `9` | `1` | `0` | `0` | `1` | `1001` |

Because the digit `2` does not exist in base-2, **in binary numbers, the quantity two is noted as `0010`** {{< q "3-40E6" >}} (one `2` and zero `1`s).

### BCD — Binary Coded Decimal
To drive multi-digit decimal displays (such as `156.800 MHz`) directly from decade counters, each decimal digit (`0` through `9`) is encoded separately as its own 4-bit binary nibble (`0000` through `1001`). For example, decimal `29` in BCD is written as two nibbles (`0010 1001`) rather than pure binary (`11101`). **The term "BCD" means Binary Coded Decimal** {{< q "3-40E2" >}}.

## Analog-to-Digital (ADC) and Digital-to-Analog (DAC) Converters

Modern [digital signal processing]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}}) radios and SDR receivers sit at the boundary between continuous analog waveforms (microphone audio, antenna RF) and discrete binary numbers:

* **ADC (Analog-to-Digital Converter):** Samples a continuous analog voltage at regular clock intervals and quantizes each sample into a binary number. **An ADC is the integrated circuit device that converts an analog signal to a digital signal** {{< q "3-40E4" >}}.
* **DAC (Digital-to-Analog Converter):** Takes binary numbers from a DSP or microcontroller and reconstructs a smooth analog voltage waveform (for speaker audio or transmitter baseband modulation). **A DAC is the integrated circuit device that converts digital signals to analog signals** {{< q "3-40E5" >}}.

{{< diagram src="diagrams/e3-kt40/prescaler-bcd-adc-dac.svg" caption="Frequency counter chain (prescaler and ÷10 decade counter), 4-bit binary/BCD place values showing 0010 = 2, and ADC vs. DAC conversion flow (3-40E1–3-40E6)." >}}

## Quick Exam Checkpoints

- **Prescaler Divides, Never Multiplies:** A prescaler **divides** a high-frequency RF signal down so a slower counter can measure and display the operating frequency.
- **Decade Counter Ratio:** Produces **one output pulse for every ten input pulses** (dividing by 10, *not* producing ten outputs per input).
- **ADC vs. DAC Direction:** **A**nalog-to-**D**igital (**ADC**) converts analog signals to digital; **D**igital-to-**A**nalog (**DAC**) converts digital signals to analog.
- **Binary Digits:** Binary uses only `0` and `1` with place values `8-4-2-1`, so decimal `2` is written **`0010`**.

{{< pool-quiz >}}
