---
title: "Range, Pulse Width, PRF"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 5
weight: 5
status: "fact-checked"
summary: "Maximum unambiguous range PRF ceiling (81,000 ÷ NM), pulse-width minimum range blind zone, and short-range narrow/fast pulse design."
questions:
  - "8-5A1"
  - "8-5A2"
  - "8-5A3"
  - "8-5A4"
  - "8-5A5"
  - "8-5A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain unambiguous range PRF ceiling & minimum range physics)"
---

If a radar transmitter fires its *second* microwave burst before the returning echo from its *first* burst arrives back from a distant coastline, the display resets its range timer to zero and plots that distant island falsely at close range. That physical constraint sets an exact upper limit on **Pulse Repetition Frequency (PRF)** for any chosen maximum range, while **transmitted pulse width** establishes the closest **minimum range** a radar can detect—building on the duty-cycle math in [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}) and the range-scale trade-offs in [Range, Pulse Width & Repetition Rate]({{< relref "/element-3/kt-92-range-pulse-width-repetition-rate.md" >}}).

## Maximum Unambiguous PRF Ceiling: The 81,000 ÷ NM Rule

To allow an echo from a target at maximum range $R_{\text{NM}}$ to return cleanly *before* the next transmit pulse fires, the Pulse Repetition Interval ($\text{PRI} = 1 / \text{PRF}$) must be **at least as long** as the round-trip travel time ($R_{\text{NM}} \times 12.346\ \mu\text{s/NM}$):

$$\text{PRI} \ge R_{\text{NM}} \times 12.346\ \mu\text{s} \implies \text{PRF} \le \frac{1}{R_{\text{NM}} \times 12.346 \times 10^{-6}\text{ s}}$$

Evaluating the constant numerator once gives $\frac{1}{12.346 \times 10^{-6}} = \mathbf{81{,}000\text{ Hz}\cdot\text{NM}}$ (or **$81\text{ kHz}\cdot\text{NM}$**), providing a single formula for every unambiguous-range PRF calculation in Element 8:

$$\mathbf{\text{PRF}_{\max}\ (\text{in Hz}) = \frac{81{,}000}{R_{\text{NM}}} \qquad \text{or} \qquad \text{PRF}_{\max}\ (\text{in kHz}) = \frac{81}{R_{\text{NM}}}}$$

Note the direction of the inequality: longer ranges require *slower* pulse repetition rates (**or less**).

### Worked Maximum-Range PRF Problems

1. **Range of $5\text{ nautical miles}$:**
   $$\text{PRF} \le \frac{81\text{ kHz}}{5} = \mathbf{16.2\text{ kHz or less}}$$ {{< q "8-5A1" >}}

2. **Range of $10\text{ nautical miles}$:**
   $$\text{PRF} \le \frac{81\text{ kHz}}{10} = \mathbf{8.1\text{ kHz or less}}$$ {{< q "8-5A6" >}}

3. **Range of $30\text{ nautical miles}$:**
   $$\text{PRF} \le \frac{81\text{ kHz}}{30} = \mathbf{2.7\text{ kHz or less}}$$ {{< q "8-5A5" >}}

4. **Range of $100\text{ nautical miles}$:**
   $$\text{PRF} \le \frac{81{,}000\text{ Hz}}{100} = \mathbf{810\text{ Hz or less}}$$ {{< q "8-5A2" >}}

## Minimum Range and Short-Range Radar Pulses

### Minimum Range and Transmitted Pulse Width
While the magnetron is actively transmitting a pulse of duration $\text{PW}$, the duplexer keeps the receiver muted to protect its front end. If a nearby channel buoy sits close enough that the leading edge of the pulse reflects off the buoy and returns *before* the trailing edge of the transmit pulse finishes leaving the antenna, that close-in echo arrives at a muted receiver and goes undetected.

Mathematically, minimum detectable range equals half the physical length of the pulse in space ($R_{\min} = 150\text{ m}/\mu\text{s} \times \text{PW}_{\mu\text{s}}$, or $75\text{ meters}$ for a $0.5\ \mu\text{s}$ pulse and $7.5\text{ meters}$ for a $0.05\ \mu\text{s}$ pulse). Thus, **transmitted pulse width** determines a radar's minimum range {{< q "8-5A3" >}}.

### Short-Range Radar Pulse Strategy
To keep minimum range close to the bow, separate closely spaced harbor buoys cleanly, and paint frequent target hits at close range, short-range radars typically transmit **narrow pulses at a fast rate** {{< q "8-5A4" >}}—an inverse pairing between pulse width and repetition rate examined alongside PRI conversions in [Pulse Width - Pulse Repetition Rates]({{< relref "/element-8/kt-06-pulse-width-pulse-repetition-rates.md" >}}).

{{< diagram src="diagrams/e8-kt05/max-unambiguous-prf-and-min-range.svg" caption="Maximum unambiguous PRF ceiling (81,000 ÷ NM, or less) for 5, 10, 30, and 100 NM (8-5A1, A2, A5, A6) paired with pulse-width minimum range blind-zone geometry (8-5A3, A4)." >}}

## Quick Exam Checkpoints

- **Maximum Unambiguous PRF Ceiling ("or less"):** For any given range, $\text{PRF}_{\max} = 81{,}000 / R_{\text{NM}}$ defines an *upper limit*—a slower rate allows extra listening time, whereas a faster rate creates range ambiguity ($5\text{ NM} \le \mathbf{16.2\text{ kHz}}$ {{< q "8-5A1" >}}; $10\text{ NM} \le \mathbf{8.1\text{ kHz}}$ {{< q "8-5A6" >}}; $30\text{ NM} \le \mathbf{2.7\text{ kHz}}$ {{< q "8-5A5" >}}; $100\text{ NM} \le \mathbf{810\text{ Hz}}$ {{< q "8-5A2" >}}). Check `Hz` versus `kHz` units carefully.
- **Minimum Range vs. Maximum Range:** **Transmitted pulse width** determines *minimum* range {{< q "8-5A3" >}}, whereas **PRF** limits *maximum* unambiguous range.
- **Short-Range Pulse Pairing:** Short-range radars transmit **narrow pulses at a fast rate** for close-in resolution {{< q "8-5A4" >}}.

{{< pool-quiz >}}
