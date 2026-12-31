---
title: "Repair Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 79
weight: 79
status: "draft"
summary: "PCB safety glasses, vacuum desoldering, hot gas bonder reflow, thermal wire strippers, flush-cut pliers, and CMOS ESD wrist straps."
questions:
  - "3-79L1"
  - "3-79L2"
  - "3-79L3"
  - "3-79L4"
  - "3-79L5"
  - "3-79L6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain IPC/NASA electronics rework, soldering, and bench safety standards)"
---

## Overview & Commercial Radio Context

High-reliability marine and aviation circuit boards use multi-layer fiberglass substrates, microscopic copper plated-through holes, fine-pitch surface-mount (SMT) ICs, and silver-plated Teflon hookup wires. Ham-fisted rework tools—scratching a wire with a pocket knife, jamming a dental pick into a plated-through via, overheating pads at $900^\circ\text{F}$, or leaving razor-sharp tails on plastic zip ties—turn an easy component swap into a ruined board or a bleeding forearm inside a tight avionics bay! Key Topic 79 covers six professional electronics rework and bench-safety standards.

---

## Bench Safety First & ESD Wrist Straps

### 1. Always Wear Safety Glasses During PCB Repair (`3-79L6`)
Clipping component leads sends sharp metal wire clippings shooting across the bench at eye level, and molten rosin-core solder pops microscopic flux droplets unexpectedly when touching damp or contaminated pads! Therefore, **your top safety priority during PCB rework is always wearing safety glasses** {{< q "3-79L6" >}}.

### 2. CMOS Soldering & ESD Wrist Strap Resistance (`3-79L1`)
As you learned in Key Topic 28 (`3-28C2`), CMOS integrated circuits are acutely vulnerable to invisible static charges from a technician's body. Wearing a grounded anti-static **wrist strap** continuously drains static charges harmlessly to earth ground (and pairs seamlessly with anti-static floor mats and works safely on TTL devices too!).
- **FCC Exam Pool Specific Answer (`3-79L1`):** Look closely at the four official choices in the 2009 FCC pool: the three distractors falsely claim a wrist strap cannot be used on TTL, must ground to a water pipe, or conflicts with anti-static mats—leaving Choice A as the official FCC key: **for CMOS electronics assembly and soldering, the anti-static wrist strap is specified at less than 100,000 ohms of resistance to drain static electricity** {{< q "3-79L1" >}}.
- *(Practical Real-World Shop Safety Note: Modern ANSI/ESD S20.20 wrist straps actually incorporate a built-in **$1\text{ M}\Omega$ ($1{,}000{,}000\ \Omega$) safety current-limiting resistor** specifically so the wearer isn't electrocuted if they accidentally brush live AC mains—far lower than the gigaohms of dry skin, yet high enough to limit shock current to microamps! Keep that real-world shock-safety standard in mind on the bench, while remembering Choice A (`less than 100,000 ohms`) is the exact official answer graded on the 2009 FCC Element 3 exam!)*

---

## High-Reliability Soldering, Desoldering, Wire Stripping & Cable Ties

### 1. Clearing Plated-Through Holes: Use a Vacuum Device (`3-79L2`)
Multi-layer printed circuit boards rely on a paper-thin electroplated copper barrel lining the inside wall of each component hole (**plated-through hole**) to connect top, inner, and bottom copper layers. Poking a metal dental pick inside tears that copper barrel right out (destroying the board!), cranking an iron above $900^\circ\text{F}$ delaminates copper pads instantly, and blowing compressed air sprays molten solder bridges across neighboring chips!

Therefore, **the preferred method of cleaning solder from plated-through circuit-board holes is to use a vacuum device** {{< q "3-79L2" >}} (a temperature-controlled vacuum desoldering station or spring-loaded solder sucker pulling molten solder straight out cleanly).

### 2. Surface-Mount Rework: Hot Gas Bonder (`3-79L5`)
Modern commercial transceivers pack dozens of tiny multi-pin surface-mount ICs (QFPs, BGAs, LCCs) whose leads cannot all be melted simultaneously by a single metal soldering iron tip without ripping pads off the board. A **"hot gas bonder"** (hot-air / hot-nitrogen rework station) directs a focused, temperature-regulated jet of hot inert gas or air evenly over the leads to reflow solder cleanly without mechanical pressure. Formally, **a "hot gas bonder" is used for non-contact melting of solder** {{< q "3-79L5" >}}.

### 3. Ideal Wire Insulation Removal: The Thermal Stripper (`3-79L4`)
In aviation and aerospace electronics harnesses (such as NASA/FAA high-reliability wiring standards), nicking even a single microscopic strand of fine multi-stranded silver-plated wire with a knife or misadjusted mechanical blade creates a stress riser that snaps cleanly under aircraft vibration! A **thermal wire stripper** melts cleanly through polymer/PVC/Teflon insulation using heated tweezer jaws that **never cut or nick the underlying copper strands**! Therefore, **for nick-free aerospace-grade stripping, the thermal stripper is the ideal tool** {{< q "3-79L4" >}}. *(Remember to use proper fume extraction when thermally stripping fluoropolymer/Teflon insulation!)*

### 4. Cutting Plastic Wire Ties Properly (`3-79L3`)
Anyone who has ever reached deep inside a marine console or aircraft radio rack and sliced their wrist open on a razor-sharp diagonal stub left on a nylon zip tie knows this rule by heart! Always trim nylon cable ties completely smooth against the locking head—never leave a jagged barb sticking out! Formally, **the proper way to cut plastic wire ties is with flush-cut diagonal pliers and cut flush** {{< q "3-79L3" >}} (or a dedicated flush-cutting tension tool).

{{< diagram src="diagrams/e3-kt79/pcb-rework-and-bench-safety.svg" caption="Electronics repair best practices: safety glasses, vacuum desoldering, hot gas bonder reflow, thermal wire stripper, flush-cut pliers, and ESD wrist strap (3-79L1–3-79L6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Thermal vs. Mechanical Stripper (`3-79L4`):** Although mechanical strippers are common in everyday shops, the exam asks for the **ideal** (zero-nick, aerospace/high-reliability) method: **The thermal stripper**.
- **Flush-Cut (Not Semi-Flush!) (`3-79L3`):** Look closely at Choice C (*semi-flush*) vs. Choice D (**with flush-cut diagonal pliers and cut flush**).
- **Hot Gas Bonder (`3-79L5`):** Strictly **for non-contact melting of solder** (not curing adhesives or soldering both board sides at once!).

{{< pool-quiz >}}
