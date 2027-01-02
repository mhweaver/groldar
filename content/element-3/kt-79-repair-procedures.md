---
title: "Repair Procedures"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 79
weight: 79
status: "fact-checked"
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

High-reliability marine and aviation circuit boards use multi-layer fiberglass substrates, thin copper plated-through holes, fine-pitch surface-mount (SMT) ICs, and silver-plated Teflon hookup wires. Once [troubleshooting]({{< relref "/element-3/kt-81-troubleshooting.md" >}}) isolates a failed stage, improper rework—nicking wire strands with a knife, forcing a pick into a plated-through via, overheating pads, or leaving sharp plastic cable-tie stubs—turns a routine part replacement into board damage or personal injury.

## Bench Safety First and ESD Wrist Straps

### 1. Wearing Safety Glasses During PCB Repair
Clipping component leads sends sharp metal clippings across the bench at eye level, and molten rosin-core solder can spit flux droplets unexpectedly when touching damp or contaminated pads. For this reason, **your top safety priority during PCB rework is always wearing safety glasses** {{< q "3-79L6" >}}, alongside the broader shop precautions reviewed in [Safety Steps]({{< relref "/element-3/kt-100-safety-steps.md" >}}).

### 2. CMOS Soldering and ESD Wrist Strap Resistance
As discussed in [Devices]({{< relref "/element-3/kt-28-devices.md" >}}), CMOS integrated circuits are acutely vulnerable to electrostatic discharge from a technician's body. Wearing a grounded anti-static **wrist strap** continuously drains static charges harmlessly to earth ground and works safely alongside anti-static mats on both CMOS and TTL assemblies.
- **2009 FCC Pool Specification:** In the Element 3 pool, **for CMOS electronics assembly and soldering, the anti-static wrist strap is specified at less than 100,000 ohms of resistance to drain static electricity** {{< q "3-79L1" >}}.
- *Practical Shop Safety Note:* Modern ANSI/ESD S20.20 wrist straps incorporate a built-in **$1\text{ M}\Omega$ ($1{,}000{,}000\ \Omega$) current-limiting resistor** to protect the wearer from electric shock if they accidentally contact live AC mains—far lower than insulative plastics and synthetic fibers, yet high enough to limit fault current at AC mains voltages to a few hundred microamps. Keep that modern shock-safety standard in mind on the bench while noting that *less than 100,000 ohms* is the 2009 FCC pool criterion.

## High-Reliability Soldering, Desoldering, Wire Stripping, and Cable Ties

### 1. Clearing Plated-Through Holes: Use a Vacuum Device
Multi-layer printed circuit boards rely on a thin electroplated copper barrel lining the inside wall of each component hole (**plated-through hole**) to interconnect top, inner, and bottom copper layers. Poking a metal pick into the hole can tear that copper barrel out, cranking an iron above $900^\circ\text{F}$ delaminates copper pads, and blowing compressed air sprays molten solder bridges across adjacent traces.

Instead, **the preferred method of cleaning solder from plated-through circuit-board holes is to use a vacuum device** {{< q "3-79L2" >}}—such as a temperature-controlled vacuum desoldering station or spring-loaded solder sucker pulling molten solder cleanly out of the barrel.

### 2. Surface-Mount Rework: Hot Gas Bonder
Modern commercial transceivers pack multi-pin surface-mount ICs (QFPs, BGAs, LCCs) whose leads cannot all be melted simultaneously with a conventional soldering iron tip without lifting pads. A **"hot gas bonder"** (hot-air or hot-nitrogen rework station) directs a focused, temperature-regulated jet of hot gas evenly over the leads to reflow solder without mechanical contact. Accordingly, **a "hot gas bonder" is used for non-contact melting of solder** {{< q "3-79L5" >}}.

### 3. Ideal Wire Insulation Removal: The Thermal Stripper
In aviation and aerospace harnesses, nicking even a single strand of fine multi-stranded wire with a knife or misadjusted mechanical blade creates a stress riser that can fracture under vibration. A **thermal wire stripper** melts cleanly through polymer, PVC, or Teflon insulation using heated jaws that do not score the underlying copper conductors. Therefore, **for nick-free aerospace-grade stripping, the thermal stripper is the ideal tool** {{< q "3-79L4" >}}—used with proper fume extraction when stripping fluoropolymer insulation.

### 4. Cutting Plastic Wire Ties Properly
Reaching inside a marine console or aircraft radio rack where a diagonal stub was left on a nylon zip tie risks severe cuts on exposed skin and wiring abrasion. Trimming nylon cable ties completely smooth against the locking head eliminates sharp barbs; thus, **the proper way to cut plastic wire ties is with flush-cut diagonal pliers and cut flush** {{< q "3-79L3" >}} (or a dedicated flush-cutting tension tool).

{{< diagram src="diagrams/e3-kt79/pcb-rework-and-bench-safety.svg" caption="Electronics repair best practices: safety glasses, vacuum desoldering, hot gas bonder reflow, thermal wire stripper, flush-cut pliers, and ESD wrist strap (3-79L1–3-79L6)." >}}

## Quick Exam Checkpoints

- **Thermal vs. Mechanical Stripper:** Although mechanical strippers are common in general shops, the ideal method for nick-free stripping is **the thermal stripper** {{< q "3-79L4" >}}.
- **Flush-Cut Pliers:** Plastic wire ties must be trimmed **with flush-cut diagonal pliers and cut flush** rather than semi-flush {{< q "3-79L3" >}}.
- **Hot Gas Bonder:** Used specifically **for non-contact melting of solder** rather than curing adhesives or soldering both sides of a board simultaneously {{< q "3-79L5" >}}.

{{< pool-quiz >}}
