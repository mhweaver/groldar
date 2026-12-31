---
title: "Batteries-1"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 60
weight: 60
status: "draft"
summary: "Lead-acid and NiCad cell voltages, hydrogen charging safety, series trickle-charge resistors, and reserve battery sizing."
questions:
  - "3-60I1"
  - "3-60I2"
  - "3-60I3"
  - "3-60I4"
  - "3-60I5"
  - "3-60I6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Under FCC Part 80 and SOLAS maritime safety regulations, compulsorily equipped vessels must carry an independent **reserve emergency battery bank** capable of running the radio installation and emergency bridge lighting for at least **6 hours** if the ship's main electrical generators fail during a storm or engine-room fire! Commercial technicians routinely inspect lead-acid battery rooms, test Nickel-Cadmium (NiCad) handheld and emergency packs, calculate charging circuits, and verify ampere-hour (Ah) reserve capacity. This Key Topic covers battery room safety (**hydrogen gas**), single-cell nominal voltages (**lead-acid** vs. **NiCad**), series battery pack voltages, trickle-charge dropping resistors, and 6-hour reserve capacity sizing.

---

## Battery Chemistry: Cell Voltages & Lead-Acid Charging Safety

### 1. Lead-Acid Storage Cells (2.06 V Fully Charged) & Hydrogen Gas Hazard
Flooded **lead-acid storage batteries** remain the workhorse for shipboard 12 V (6 cells in series) and 24 V (12 cells in series) reserve radio banks because they deliver massive surge currents reliably at reasonable cost.
- **Fully Charged Single-Cell Voltage:** Each healthy, fully charged lead-acid storage cell settles at roughly **2.06 V** on average {{< q "3-60I5" >}} (so a 6-cell "12 V" lead-acid battery rests around $6 \times 2.06 = 12.36\text{–}12.6\text{ V}$ once off the charger!).
- **Critical Human Safety Hazard During Charging:** As a lead-acid battery approaches full charge (or overcharges), electrical current electrolyzes water ($\text{H}_2\text{O}$) in the sulfuric acid electrolyte into oxygen and **explosive hydrogen gas ($\text{H}_2$)**! Hydrogen is colorless, odorless, lighter than air (collecting in the ceiling of enclosed shipboard battery lockers), and explodes violently from a single relay spark, loose battery clamp, or cigarette—spraying blinding sulfuric acid across anyone nearby! For personnel safety, technicians must guard against **hydrogen gas** released during charging {{< q "3-60I1" >}}. *(Always ventilate battery compartments thoroughly, turn the charger OFF before disconnecting clamps, and prohibit open flames or smoking!)*

### 2. Nickel-Cadmium (NiCad) Cells (1.25 V) & Series Packs
**Nickel-Cadmium (NiCad)** rechargeable cells are widely used in rugged portable marine VHF handsets, aviation emergency batteries, and legacy industrial transceivers because they tolerate deep discharges and cold temperatures well.
- **Single-Cell Operating Voltage:** Under normal discharge, an individual NiCad cell delivers approximately **1.25 V** {{< q "3-60I6" >}} (notice how much lower than a 1.5 V alkaline primary cell this is!).
- **Series Battery Pack Calculation (`3-60I4`):** Connecting batteries in **series** adds their voltages directly while keeping ampere-hour capacity unchanged. Thus, **when 12 Nickel-Cadmium batteries (cells) are connected in series, the total voltage is**:
  $$V_{\text{total}} = 12 \times 1.25\text{ V} = \mathbf{15\text{ volts}}$$ {{< q "3-60I4" >}}

---

## Battery Bench Calculations: Trickle Charging & 6-Hour Reserve Sizing

### 1. Sizing a Series Trickle-Charge Resistor (`3-60I2`)
Suppose you need to trickle-charge a battery whose terminal voltage is **$12.5\text{ volts}$** at a steady **$0.5\text{ A}$** rate from a **$110\text{-V DC}$** shipboard line. Remember that when charging a battery, the battery's own voltage **opposes** the DC charger voltage—so the series dropping resistor only needs to drop the *difference* between the two voltages!

1. **Net voltage dropped across the series resistor:**
   $$V_R = V_{\text{line}} - V_{\text{battery}} = 110\text{ V} - 12.5\text{ V} = 97.5\text{ V}$$
2. **Apply Ohm's Law ($R = V_R / I$):**
   $$R_{\text{series}} = \frac{97.5\text{ V}}{0.5\text{ A}} = \mathbf{195\text{ ohms}}$$ {{< q "3-60I2" >}}

*(Bench Note: That resistor would dissipate $97.5\text{ V} \times 0.5\text{ A} = 48.75\text{ W}$ as heat—so you would use a heavy 100 W wirewound power resistor in an emergency jury-rig!)*

### 2. Calculating Required Reserve Battery Capacity in Ampere-Hours (`3-60I3`)
Battery storage capacity is rated in **Ampere-Hours (Ah)**: $\text{Capacity (Ah)} = \text{Total Current (A)} \times \text{Operating Time (hours)}$.

**Worked Exam Problem (`3-60I3`):** What capacity does a storage battery need in order to operate a 50-watt transmitter for **6 hours**, assuming:
- A continuous transmitter load of **70% of the key-locked demand of $40\text{ A}$**, AND
- An **emergency light load of $1.5\text{ A}$**?

*(Note: The "50 watt transmitter" label is descriptive context—the exact electrical current draws are already given directly in amperes!)*

1. **Continuous transmitter current draw:**
   $$I_{\text{TX}} = 0.70 \times 40\text{ A} = 28.0\text{ A}$$
2. **Add the emergency bridge light load:**
   $$I_{\text{total}} = 28.0\text{ A} + 1.5\text{ A} = 29.5\text{ A}$$
3. **Multiply by the 6-hour reserve duration:**
   $$\text{Capacity} = 29.5\text{ A} \times 6\text{ hours} = \mathbf{177\text{ ampere-hours}}$$ {{< q "3-60I3" >}}

*(Watch out for distractor `249 ampere-hours`—that is what you get if you forget to apply the 70% factor and mistakenly use the full 40 A: $(40 + 1.5) \times 6 = 249\text{ Ah}$!)*

{{< diagram src="diagrams/e3-kt60/battery-cells-trickle-capacity.svg" caption="Lead-acid (2.06 V, hydrogen hazard) and NiCad (1.25 V) cell specs, 195 Ω trickle-charge resistor, and 177 Ah 6-hour reserve sizing (3-60I1–3-60I6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Hydrogen Gas vs. Sulfation (`3-60I1`):** Internal plate sulfation harms the *battery*, not humans! The hazard **to humans** during charging is **emission of hydrogen gas** (explosive!).
- **Battery Opposes Charger Voltage (`3-60I2`):** Subtract $12.5\text{ V}$ from $110\text{ V}$ first ($97.5\text{ V} / 0.5\text{ A} = \mathbf{195\ \Omega}$)—don't divide $110 / 0.5 = 220\ \Omega$!
- **Don't Skip the 70% Duty Factor (`3-60I3`):** $70\%$ of $40\text{ A} = 28\text{ A}$, plus $1.5\text{ A} = 29.5\text{ A} \times 6\text{ h} = \mathbf{177\text{ Ah}}$ (NOT $249\text{ Ah}$!).

{{< pool-quiz >}}
