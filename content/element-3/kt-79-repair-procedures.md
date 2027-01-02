---
title: "Repair Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 79
weight: 79
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 3 — Introduction to Circuit Protection, Control, and Measurement (NAVEDTRA 14175)"
  - "U.S. Navy NEETS Module 4 — Introduction to Electrical Conductors, Wiring Techniques, and Schematic Reading (NAVEDTRA 14176)"
  - "U.S. Navy NEETS Module 16 — Introduction to Test Equipment (NAVEDTRA 14188)"

---

High-reliability marine and aviation circuit boards use multi-layer fiberglass substrates, thin copper plated-through holes, fine-pitch surface-mount (SMT) ICs, and silver-plated Teflon hookup wires. Once [troubleshooting]({{< relref "/element-3/kt-81-troubleshooting.md" >}}) isolates a failed stage, disciplined bench technique prevents turning a routine part replacement into board damage or personal injury.

## 1. Protect Eyes & Static-Sensitive ICs

Before heating an iron or picking up diagonal cutters, protect both the technician and the semiconductors on the board. Clipping component leads sends sharp metal projectiles across the bench at eye level, and molten rosin-core solder can spit flux droplets when touching damp or contaminated pads. Wearing **safety glasses** is always the top safety priority during PCB rework {{< q "3-79L6" >}}, alongside the broader shop precautions reviewed in [Safety Steps]({{< relref "/element-3/kt-100-safety-steps.md" >}}).

With eye protection on, address electrostatic discharge. As covered in [Devices]({{< relref "/element-3/kt-28-devices.md" >}}), CMOS integrated circuits are acutely vulnerable to static discharge from a technician's body. A grounded **anti-static wrist strap** drains static charges harmlessly to earth ground and works alongside anti-static mats on both CMOS and TTL assemblies. Traditional CMOS bench specifications call for a wrist strap resistance of **less than 100,000 ohms** to drain static charge reliably {{< q "3-79L1" >}}.

*(Note: Modern ANSI/ESD S20.20 wrist straps include a built-in $1\text{ M}\Omega$ current-limiting resistor to protect the wearer from accidental AC mains contact, whereas the older < 100,000 Ω figure reflects legacy static-drain guidance.)*

## 2. Remove & Reflow Components

Safe component removal protects the circuit board's copper pads and internal layers. Multi-layer boards rely on a thin electroplated copper barrel lining each **plated-through hole** to link top, inner, and bottom copper traces. Poking a metal pick into the barrel can tear it out, overheating an iron delaminates pads, and blowing compressed air sprays molten solder bridges across nearby traces. Clearing solder cleanly calls for a **vacuum device** {{< q "3-79L2" >}}—either a temperature-controlled vacuum desoldering station or a spring-loaded solder sucker.

Once through-hole pads are clear, fine-pitch surface-mount ICs (QFPs, BGAs, LCCs) present a different challenge: their dozens of leads cannot be melted together with a single iron tip without lifting copper pads. A **hot gas bonder** (hot-air or hot-nitrogen rework station) directs a focused, temperature-regulated jet of hot gas evenly across the leads for **non-contact melting** of solder {{< q "3-79L5" >}}.

## 3. Finish Harnesses Cleanly

After replacing and reflowing board components, wiring harnesses must be dressed so they withstand vibration without endangering technicians. In aviation and aerospace looms, nicking even one strand of fine multi-stranded wire with a knife or misadjusted mechanical blade creates a stress riser that can fracture under vibration. A **thermal stripper** melts cleanly through polymer, PVC, or Teflon insulation using heated jaws without scoring the copper strands beneath {{< q "3-79L4" >}} (pair it with fume extraction whenever stripping fluoropolymer insulation).

Finally, bundle harnesses safely inside racks and consoles. A diagonal stub left on a nylon zip tie acts like a razor blade when a technician reaches inside a tight marine console and chafes adjacent wiring insulation. Always trim plastic wire ties using **flush-cut diagonal pliers**, cutting completely **flush** against the locking head {{< q "3-79L3" >}}.

{{< diagram src="diagrams/e3-kt79/pcb-rework-and-bench-safety.svg" caption="Electronics repair best practices: safety glasses, vacuum desoldering, hot gas bonder reflow, thermal wire stripper, flush-cut pliers, and ESD wrist strap (3-79L1–3-79L6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| CMOS wrist strap | **Less than 100,000 Ω** *(modern ANSI/ESD uses 1 MΩ for shock safety)* | {{< q "3-79L1" >}} |
| Plated-through holes | Clear molten solder with a **vacuum device** | {{< q "3-79L2" >}} |
| Plastic wire ties | Trim with **flush-cut pliers**, cut flush against head | {{< q "3-79L3" >}} |
| Aerospace wire stripping | **Thermal stripper** removes insulation nick-free | {{< q "3-79L4" >}} |
| Hot gas bonder | **Non-contact melting** of solder for SMT rework | {{< q "3-79L5" >}} |
| Top PCB rework PPE | Always wear **safety glasses** | {{< q "3-79L6" >}} |

{{< pool-quiz >}}

