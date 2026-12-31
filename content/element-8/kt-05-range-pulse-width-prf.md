---
title: "Range, Pulse Width, PRF"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 5
weight: 5
status: "draft"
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

## Overview & Shipboard Context

If a radar transmitter fires its *second* microwave burst before the returning echo from its *first* burst has made it back from a distant coastline, the radar indicator gets fooled—resetting its stopwatch to zero and plotting that distant island falsely right in front of your ship's bow! That physical constraint creates an exact upper speed limit on **Pulse Repetition Frequency (PRF)** for any desired maximum range—while at the opposite extreme, **transmitted pulse width** sets the closest **minimum range** a radar can see!

---

## Maximum Unambiguous PRF Ceiling: The `81,000 ÷ NM` Rule

To let an echo from a target at maximum range $R_{\text{NM}}$ return cleanly *before* the next transmit pulse fires, the Pulse Repetition Interval ($\text{PRI} = 1 / \text{PRF}$) must be **at least as long** as the round-trip travel time ($R_{\text{NM}} \times 12.346\ \mu\text{s/NM}$):

$$\text{PRI} \ge R_{\text{NM}} \times 12.346\ \mu\text{s} \implies \text{PRF} \le \frac{1}{R_{\text{NM}} \times 12.346 \times 10^{-6}\text{ s}}$$

Evaluate the constant numerator once: $\frac{1}{12.346 \times 10^{-6}} = \mathbf{81{,}000\text{ Hz}\cdot\text{NM}}$ (or **$81\text{ kHz}\cdot\text{NM}$**)! That gives you one effortless magic formula for every unambiguous-range PRF calculation in Element 8:

$$\mathbf{\text{PRF}_{\max}\ (\text{in Hz}) = \frac{81{,}000}{R_{\text{NM}}} \qquad \text{or} \qquad \text{PRF}_{\max}\ (\text{in kHz}) = \frac{81}{R_{\text{NM}}}}$$

And remember the inequality direction: **longer range requires SLOWER pulses ("or LESS")!**

### All Four Worked Maximum-Range PRF Problems

1. **Range of $5\text{ nautical miles}$ (`8-5A1`):**
   $$\text{PRF} \le \frac{81\text{ kHz}}{5} = \mathbf{16.2\text{ kHz or less}}$$ {{< q "8-5A1" >}}

2. **Range of $10\text{ nautical miles}$ (`8-5A6`):**
   $$\text{PRF} \le \frac{81\text{ kHz}}{10} = \mathbf{8.1\text{ kHz or less}}$$ {{< q "8-5A6" >}}

3. **Range of $30\text{ nautical miles}$ (`8-5A5`):**
   $$\text{PRF} \le \frac{81\text{ kHz}}{30} = \mathbf{2.7\text{ kHz or less}}$$ {{< q "8-5A5" >}}

4. **Range of $100\text{ nautical miles}$ (`8-5A2`):**
   $$\text{PRF} \le \frac{81{,}000\text{ Hz}}{100} = \mathbf{810\text{ Hz or less}}$$ {{< q "8-5A2" >}}

---

## Minimum Range & Short-Range Radar Pulses

### 1. What Determines Minimum Range? Transmitted Pulse Width (`8-5A3`)
While the magnetron is actively transmitting a pulse of duration $\text{PW}$, the duplexer (TR tube) keeps the receiver completely muted so the receiver isn't destroyed. If a nearby channel buoy sits so close that the leading edge of the pulse bounces off the buoy and arrives back at the ship *before the trailing edge of the transmit pulse finishes leaving the antenna*, that close-in echo hits a deaf receiver and vanishes!

Mathematically, minimum detectable range equals half the physical length of the pulse in space ($R_{\min} = 150\text{ m}/\mu\text{s} \times \text{PW}_{\mu\text{s}}$, e.g., $75\text{ meters}$ for a $0.5\ \mu\text{s}$ pulse, shrinking down to $7.5\text{ meters}$ for a $0.05\ \mu\text{s}$ pulse!). Thus, **transmitted pulse width sets a radar's minimum range** {{< q "8-5A3" >}}.

### 2. Short-Range Radar Pulse Strategy (`8-5A4`)
To shrink minimum range right down to the ship's bow, separate closely spaced harbor buoys cleanly, and paint bright target hits at close range, **short-range RADARs most likely transmit narrow pulses at a fast rate** {{< q "8-5A4" >}}.

{{< diagram src="diagrams/e8-kt05/max-unambiguous-prf-and-min-range.svg" caption="Maximum unambiguous PRF ceiling (81,000 ÷ NM, or less) for 5, 10, 30, and 100 NM (8-5A1, A2, A5, A6) paired with pulse-width minimum range blind-zone geometry (8-5A3, A4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **"OR LESS" — NEVER "OR MORE"! (`8-5A1`, `A2`, `A5`, `A6`):** Every PRF limit for a given range is a **maximum ceiling** (going slower gives *more* listening time, which is fine; going faster causes range ambiguity!). Immediately eliminate every choice saying "or more", and double-check `Hz` vs. `kHz` vs. `MHz`!
- **Minimum Range = Transmitted Pulse Width (`8-5A3`):** PRF sets *maximum* unambiguous range; **transmitted pulse width** sets *minimum* range!

{{< pool-quiz >}}
