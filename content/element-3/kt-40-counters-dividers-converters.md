---
title: "Counters, Dividers, Converters"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 40
weight: 40
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 13 — Introduction to Number Systems and Logic (NAVEDTRA 14185)"
  - "U.S. Navy NEETS Module 22 — Introduction to Digital Computers (NAVEDTRA 14194)"

---

Digital logic bridges directly into RF test equipment, frequency synthesizers, and digital signal processing. Inside a UHF frequency counter or [PLL synthesizer]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), a high-speed **prescaler** scales down RF signals so standard counters can handle them, chains of **decade counters** divide by ten to drive decimal digits encoded in **BCD (Binary Coded Decimal)**, and **ADCs** and **DACs** translate between continuous analog waveforms and binary data.

## High-Speed Frequency Scaling: Prescalers and Decade Counters

### 1. Prescalers (Dividing High-Frequency RF Down for Counters)
Standard TTL and CMOS counter chips top out around 30 MHz to 100 MHz—too slow to count a 462 MHz UHF transmitter or a 1,090 MHz aviation transponder directly. To bridge that gap, engineers place a high-speed RF frequency divider (built with ultra-fast [flip-flops]({{< relref "/element-3/kt-36-flip-flops.md" >}}) dividing by 10, 64, 100, or 256) at the front end of the counter.

A **prescaler circuit** divides an HF, VHF, or UHF signal so that a low-frequency counter can display the operating frequency {{< q "3-40E1" >}}. By scaling the counter's gate time or display decimal point by the exact same division factor (for example, counting a $\div 10$ prescaled signal for ten times longer), the instrument still displays the true operating frequency directly.

### 2. Decade Counters (Divide-by-10)
Because operators read frequency displays in base-10 (ones, tens, hundreds, kilohertz, megahertz), digital counters group four flip-flops (which naturally count to $2^4 = 16$) with feedback reset logic so the counter wraps cleanly back to zero after the tenth pulse (`0` through `9`).

A **decade counter** IC produces **one output pulse** for every **ten input pulses** {{< q "3-40E3" >}}, acting as a $\div 10$ frequency divider. Cascading three decade counters in series divides an input frequency by $10 \times 10 \times 10 = 1{,}000$.

## Binary Numbers and Binary Coded Decimal (BCD)

Because each decade counter stores its count (`0` through `9`) across four internal flip-flops, it outputs a 4-bit binary **nibble** to drive a single decimal digit on the radio's display. Reading those four bits requires base-2 place values.

### Reading 4-Bit Binary Place Values (`8 - 4 - 2 - 1`)
Whereas decimal (base-10) uses powers of 10 ($1000, 100, 10, 1$), **binary (base-2)** uses only two digits (`0` and `1`) with place values doubling from right to left ($2^3, 2^2, 2^1, 2^0 = \mathbf{8, 4, 2, 1}$):

| Decimal Quantity | `8` ($2^3$) | `4` ($2^2$) | `2` ($2^1$) | `1` ($2^0$) | 4-Bit Binary Notation |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `0` | `0` | `0000` |
| `1` | `0` | `0` | `0` | `1` | `0001` |
| **`2`** | `0` | `0` | **`1`** | `0` | **`0010`** |
| `3` | `0` | `0` | `1` | `1` | `0011` |
| `4` | `0` | `1` | `0` | `0` | `0100` |
| `9` | `1` | `0` | `0` | `1` | `1001` |

Because the digit `2` does not exist in base-2, the quantity two is written in binary as **`0010`** {{< q "3-40E6" >}} (one `2` and zero `1`s).

### BCD — Binary Coded Decimal
To drive multi-digit decimal displays (such as `156.800 MHz`) directly from decade counters, each decimal digit (`0` through `9`) is encoded separately as its own 4-bit binary nibble (`0000` through `1001`). For example, decimal `29` in BCD is written as two nibbles (`0010 1001`) rather than pure binary (`11101`). **BCD** stands for **Binary Coded Decimal** {{< q "3-40E2" >}}.

## Analog-to-Digital (ADC) and Digital-to-Analog (DAC) Converters

Modern [digital signal processing]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}}) radios and SDR receivers sit at the boundary between continuous analog waveforms and discrete binary numbers:

* **ADC (Analog-to-Digital Converter):** Samples a continuous analog voltage at regular clock intervals and quantizes each sample into binary data—converting **analog to digital** {{< q "3-40E4" >}}.
* **DAC (Digital-to-Analog Converter):** Performs the reverse translation already introduced at the [microcontroller boundary]({{< relref "/element-3/kt-39-microprocessors.md" >}}), converting **digital to analog** {{< q "3-40E5" >}} for audio, tuning, or modulation outputs.

{{< diagram src="diagrams/e3-kt40/prescaler-bcd-adc-dac.svg" caption="Frequency counter chain (prescaler and ÷10 decade counter), 4-bit binary/BCD place values showing 0010 = 2, and ADC vs. DAC conversion flow (3-40E1–3-40E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Prescaler | Divides RF down so a slower counter can display frequency | {{< q "3-40E1" >}} |
| Decade counter | One output pulse for every ten input pulses ($\div 10$) | {{< q "3-40E3" >}} |
| Binary notation for `2` | `8-4-2-1` place values → `0010` | {{< q "3-40E6" >}} |
| BCD acronym | Binary Coded Decimal (one 4-bit nibble per digit) | {{< q "3-40E2" >}} |
| ADC | Converts analog signals to digital | {{< q "3-40E4" >}} |
| DAC | Converts digital signals to analog | {{< q "3-40E5" >}} |

{{< pool-quiz >}}
