---
title: "Counters, Dividers, Converters"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 40
weight: 40
status: "draft"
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

## Overview & Commercial Radio Context

Subelement E closes by connecting digital logic directly to everyday RF test instruments and Software Defined Radios (SDRs). Inside a UHF frequency counter, an ultra-fast **prescaler** scales down gigahertz RF signals so economical counter chips can measure them, chains of **decade counters** divide by powers of ten to drive human-readable decimal digits encoded in **BCD (Binary Coded Decimal)**, and **ADCs** and **DACs** form the twin bridges between continuous analog RF/audio waveforms and digital signal processors.

---

## High-Speed Frequency Scaling: Prescalers and Decade Counters

### 1. Prescalers (Dividing High-Frequency RF Down for Counters)
Standard TTL/CMOS counter chips top out around 30 MHz to 100 MHz—far too slow to count a 462 MHz UHF marine/business transmitter or a 1,090 MHz aviation transponder directly! To bridge that gap, engineers place a high-speed RF frequency divider (built with ultra-fast ECL or GaAs/SiGe flip-flops, dividing by 10, 64, 100, or 256) right at the front end of the counter.

Formally, **the purpose of a prescaler circuit is to divide an HF (or VHF/UHF) signal so that a low-frequency counter can display the operating frequency** {{< q "3-40E1" >}}. *(The counter's gate time or display decimal point is simply scaled by the exact same factor—for instance, counting a $\div 10$ prescaled signal for 10× longer—so the front panel still displays the true full operating frequency directly!)*

### 2. Decade Counters (Divide-by-10)
Because humans read frequency displays in base-10 (ones, tens, hundreds, kilohertz, megahertz), digital counters group four flip-flops (which naturally count up to $2^4 = 16$) with feedback reset logic so the counter wraps neatly back to zero on the tenth pulse (`0` through `9`).

Therefore, **the function of a decade counter digital IC is to produce one output pulse for every ten input pulses** {{< q "3-40E3" >}} (a $\div 10$ frequency divider!). Stacking three decade counters in series divides an input frequency cleanly by $10 \times 10 \times 10 = 1{,}000$!

---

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

Notice that the digit `2` literally does not exist in binary! **In binary numbers, the quantity TWO is noted as `0010`** {{< q "3-40E6" >}} (one `2` and zero `1`s).

### BCD — Binary Coded Decimal
To connect decade counters effortlessly to multi-digit 7-segment LED frequency displays (like `156.800 MHz`), each single decimal digit (`0` through `9`) is encoded separately as its own 4-bit binary nibble (`0000` through `1001`). For example, decimal `29` in BCD is written as two nibbles: `0010 1001` (rather than pure binary `11101`).

**The term "BCD" means Binary Coded Decimal** {{< q "3-40E2" >}}.

---

## Analog-to-Digital (ADC) and Digital-to-Analog (DAC) Converters

Modern DSP radios, SDR receivers, and digital voice codecs live at the border between continuous analog signals (microphone voice, antenna RF waveforms) and discrete binary numbers:

* **ADC (Analog-to-Digital Converter):** Samples a continuous analog voltage at regular clock intervals and quantizes each sample into a binary number. **An ADC is the integrated circuit device that converts an analog signal to a digital signal** {{< q "3-40E4" >}}.
* **DAC (Digital-to-Analog Converter):** Takes binary numbers from a DSP or microcontroller and reconstructs a smooth analog voltage waveform (for speaker audio or transmitter baseband modulation). **A DAC is the integrated circuit device that converts digital signals to analog signals** {{< q "3-40E5" >}}.

{{< diagram src="diagrams/e3-kt40/prescaler-bcd-adc-dac.svg" caption="Frequency counter chain (prescaler and ÷10 decade counter), 4-bit binary/BCD place values showing 0010 = 2, and ADC vs. DAC conversion flow (3-40E1–3-40E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Prescaler DIVIDES, Never Multiplies (`3-40E1`):** A prescaler **divides** a high-frequency signal down so a slower counter can read it (don't pick "multiplies"!).
- **Decade Counter Ratio (`3-40E3`):** Produces **one output pulse for every ten input pulses** (divides by 10—NOT ten outputs per input!).
- **ADC vs. DAC Direction (`3-40E4`, `3-40E5`):** Read the first and last letters directly: **A**nalog-to-**D**igital = **ADC**; **D**igital-to-**A**nalog = **DAC**.
- **Binary Digits (`3-40E6`):** Any option containing the digit `2` (`0002`, `2000`, `0020`) is instantly impossible in binary—leaving only **`0010`**!

{{< pool-quiz >}}
