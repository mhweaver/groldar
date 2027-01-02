---
title: "Batteries-1"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 60
weight: 60
status: "fact-checked"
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

Commercial marine and fixed radio stations rely on storage batteries to sustain emergency communications and bridge lighting when primary AC generators fail, complementing the regulatory reserve mandates detailed in [Power Sources]({{< relref "/element-1/kt-20-power-sources.md" >}}). Technicians routinely inspect flooded lead-acid banks, maintain Nickel-Cadmium (NiCad) portable packs, size trickle-charging resistors, and calculate reserve ampere-hour (Ah) capacity before handing off to load-budget modeling in [Batteries-2]({{< relref "/element-3/kt-61-batteries-2.md" >}}).

## Battery Chemistry: Cell Voltages & Lead-Acid Charging Safety

### 1. Lead-Acid Storage Cells (2.06 V Fully Charged) & Hydrogen Gas Hazard
Flooded **lead-acid storage batteries** remain the workhorse for shipboard 12 V (6 cells in series) and 24 V (12 cells in series) reserve radio banks because they deliver high surge currents reliably at reasonable cost.
- **Fully Charged Single-Cell Voltage:** Each healthy, fully charged lead-acid storage cell settles at roughly **2.06 V** on average {{< q "3-60I5" >}} (so a 6-cell 12 V lead-acid battery computes to $6 \times 2.06 = 12.36\text{ V}$ at this pool benchmark, and typically rests near $12.6\text{ V}$—about $2.10\text{ V}$ per cell—once surface charge dissipates).
- **Personnel Safety Hazard During Charging:** As a lead-acid battery approaches full charge or overcharges, electrical current electrolyzes water ($\text{H}_2\text{O}$) in the sulfuric acid electrolyte into oxygen and **explosive hydrogen gas ($\text{H}_2$)**. Hydrogen is colorless, odorless, and lighter than air—collecting near the ceiling of enclosed battery lockers—and can ignite violently from a relay spark, loose clamp, or open flame, spraying sulfuric acid across nearby personnel. For personnel safety, technicians must guard against **hydrogen gas** released during charging {{< q "3-60I1" >}}. Always ventilate battery compartments continuously, turn the charger off before disconnecting clamps, and follow workshop PPE and spark-prevention practices covered in [Safety Steps]({{< relref "/element-3/kt-100-safety-steps.md" >}}).

### 2. Nickel-Cadmium (NiCad) Cells (1.25 V) & Series Packs
**Nickel-Cadmium (NiCad)** rechargeable cells are widely used in rugged portable marine VHF handsets, aviation emergency packs, and legacy industrial transceivers because they tolerate deep discharges and cold temperatures well.
- **Single-Cell Operating Voltage:** Under normal discharge, an individual NiCad cell delivers approximately **1.25 V** {{< q "3-60I6" >}}, noticeably lower than the 1.5 V nominal voltage of a standard alkaline primary cell.
- **Series Battery Pack Calculation:** Connecting cells in **series** adds their individual voltages directly while keeping ampere-hour capacity equal to that of a single cell. For a series string of 12 nickel-cadmium cells, the total terminal voltage is:
  $$V_{\text{total}} = 12 \times 1.25\text{ V} = \mathbf{15\text{ volts}}$$ {{< q "3-60I4" >}}

## Battery Bench Calculations: Trickle Charging & 6-Hour Reserve Sizing

### 1. Sizing a Series Trickle-Charge Resistor
Suppose you need to trickle-charge a battery whose terminal voltage is **$12.5\text{ volts}$** at a steady **$0.5\text{ A}$** rate from a **$110\text{-V DC}$** shipboard line. When charging a battery, the battery's own voltage **opposes** the DC charger voltage—so the series dropping resistor only needs to drop the *difference* between the two voltages:

1. **Net voltage dropped across the series resistor:**
   $$V_R = V_{\text{line}} - V_{\text{battery}} = 110\text{ V} - 12.5\text{ V} = 97.5\text{ V}$$
2. **Apply Ohm's Law ($R = V_R / I$):**
   $$R_{\text{series}} = \frac{97.5\text{ V}}{0.5\text{ A}} = \mathbf{195\text{ ohms}}$$ {{< q "3-60I2" >}}

*(Bench Note: That resistor dissipates $97.5\text{ V} \times 0.5\text{ A} = 48.75\text{ W}$ as heat, requiring a heavy 100 W wirewound power resistor in practice.)*

### 2. Calculating Required Reserve Battery Capacity in Ampere-Hours
Battery storage capacity is rated in **Ampere-Hours (Ah)**: $\text{Capacity (Ah)} = \text{Total Current (A)} \times \text{Operating Time (hours)}$.

**Worked Example:** Find the storage-battery capacity needed to operate a 50-watt transmitter for **6 hours**, assuming a continuous transmitter load equal to **70% of the $40\text{ A}$ key-locked demand** and an **emergency light load of $1.5\text{ A}$**:

*(Note: The 50-watt transmitter rating is descriptive context; the electrical current draws are already provided directly in amperes.)*

1. **Continuous transmitter current draw:**
   $$I_{\text{TX}} = 0.70 \times 40\text{ A} = 28.0\text{ A}$$
2. **Add the emergency bridge light load:**
   $$I_{\text{total}} = 28.0\text{ A} + 1.5\text{ A} = 29.5\text{ A}$$
3. **Multiply by the 6-hour reserve duration:**
   $$\text{Capacity} = 29.5\text{ A} \times 6\text{ hours} = \mathbf{177\text{ ampere-hours}}$$ {{< q "3-60I3" >}}

*(Avoid skipping the 70% duty factor: using the full $40\text{ A}$ key-locked demand gives $(40 + 1.5) \times 6 = 249\text{ Ah}$, which overstates the required reserve capacity.)*

{{< diagram src="diagrams/e3-kt60/battery-cells-trickle-capacity.svg" caption="Lead-acid (2.06 V, hydrogen hazard) and NiCad (1.25 V) cell specs, 195 Ω trickle-charge resistor, and 177 Ah 6-hour reserve sizing (3-60I1–3-60I6)." >}}

## Quick Exam Checkpoints

- **Hydrogen gas vs. sulfation:** Internal plate sulfation degrades the *battery*, whereas the direct hazard to *personnel* during charging is **emission of hydrogen gas** {{< q "3-60I1" >}}.
- **Cell voltages and series strings:** A fully charged lead-acid cell averages **2.06 V** {{< q "3-60I5" >}}, while a NiCad cell operates near **1.25 V** {{< q "3-60I6" >}}, giving **15 V** for 12 NiCad cells in series {{< q "3-60I4" >}}.
- **Battery opposes charger voltage:** Subtract $12.5\text{ V}$ from $110\text{ V}$ first ($97.5\text{ V} / 0.5\text{ A} = \mathbf{195\ \Omega}$) rather than dividing $110\text{ V} / 0.5\text{ A} = 220\ \Omega$ {{< q "3-60I2" >}}.
- **Apply the 70% duty factor:** Taking $70\%$ of $40\text{ A}$ gives $28\text{ A}$, plus $1.5\text{ A} = 29.5\text{ A} \times 6\text{ h} = \mathbf{177\text{ Ah}}$ rather than $249\text{ Ah}$ {{< q "3-60I3" >}}.

{{< pool-quiz >}}
