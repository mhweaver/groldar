---
title: "Magnetism"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 2
weight: 2
status: "fact-checked"
summary: "How electric current generates magnetic fields, permeability vs. reluctance, Lenz's law, and self-induced back EMF."
questions:
  - "3-2A1"
  - "3-2A2"
  - "3-2A3"
  - "3-2A4"
  - "3-2A5"
  - "3-2A6"
sources:
  - "FCC Commercial Element 3 Question Pool (Subelement A, Key Topic 2 — 3-2A1 through 3-2A6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Magnetism Fundamentals"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Inductance & Counter-EMF"
---

Every inductor, relay, transformer, and generator in commercial radio equipment operates through the physical link between electric current and magnetic flux. Understanding how moving charges build a magnetic field—and how changing fields induce opposing voltages—explains both shipboard compass-wiring precautions and why coils resist sudden changes in current.

## Current Creates the Magnetic Field

A voltage sitting quietly across open terminals—like a marine battery with the master switch off, or a charged capacitor isolated from a load—stores electric potential, not magnetism. To build a magnetic field around a wire, charges have to move. In practical terms, a magnetic field is generated only when electric current flows through a conductor {{< q "3-2A2" >}}.

Once electrons are moving, concentric magnetic lines of force wrap around the conductor. The intensity of that field scales directly with one quantity: the magnitude of the current {{< q "3-2A1" >}}. Doubling the current doubles the magnetizing force surrounding the wire, regardless of whether the copper is thicker or thinner. That physical fact matters directly in shipboard and aircraft wiring. High-current DC supply leads for radios, alternators, or radar modulators must be routed well clear of magnetic and fluxgate compasses—and twisted as supply/return pairs—so their magnetic fields cancel rather than deflecting navigation headings.

{{< diagram src="diagrams/e3-kt02/conductor-field.svg" caption="Figure 1. Magnetic field intensity around a straight conductor increases with current flow (shown for conventional current out of the page, producing counterclockwise flux by the right-hand rule). High-current power wiring must be kept clear of shipboard and aircraft compasses." >}}

## Core Materials: Permeability and Reluctance

In DC circuits, we care about how easily a material passes electric current (conductance) versus how strongly it opposes it (resistance). Magnetic circuits obey an exact parallel using **permeability** and **reluctance**.

- **Permeability (μ)** describes how effectively a material supports and concentrates magnetic flux when exposed to a magnetizing force. It is defined as the ratio of magnetic flux density (*B*) inside a substance to the magnetizing force (*H*) producing it {{< q "3-2A6" >}}. Slipping a soft-iron or ferrite core inside a coil drastically increases *B* for the same coil current compared with air or vacuum.
- **Reluctance (R)** is the magnetic equivalent of electrical resistance—it is the opposition a path offers to establishing magnetic lines of force {{< q "3-2A4" >}}.

{{< formula label="Permeability & Magnetic Reluctance" note="Where *B* is magnetic flux density, *H* is magnetizing force, *L* is magnetic path length, *A* is cross-sectional area, and μ is permeability." >}}
μ = B / H &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp; R = L / (μ · A)
{{< /formula >}}

Because permeability sits in the denominator of the reluctance equation, the two properties move inversely: ferromagnetic cores with high permeability offer very low reluctance, guiding magnetic flux tightly inside the core instead of letting it leak widely into surrounding space. Widening the cross-sectional area or shortening the magnetic path also reduces reluctance—the same reason transformer and inductor cores are shaped as compact closed loops rather than long, thin rods.

## Changing Fields: Lenz's Law and Back EMF

Steady direct current maintains a steady magnetic field. The moment current begins to rise or fall, however, the magnetic field expands or contracts across nearby conductors—and across the coil's own turns—inducing new currents and voltages.

Nature pushes back against abrupt magnetic change. Whenever an induced current creates a magnetic field that **opposes** the change in the original magnetic field, you are observing **Lenz's law** {{< q "3-2A3" >}}. You can feel this opposition directly if you drop a strong magnet through a thick copper pipe: copper is non-magnetic, yet the falling magnet descends slowly because its moving field induces eddy currents in the tube wall whose own magnetic fields push upward against the magnet's motion.

Inside an inductor or choke, the coil interacts with its own changing field. When an external source tries to push more current through the windings, the expanding flux cuts across adjacent turns and induces an opposing voltage—**back EMF** (back electromotive force). Keep the unit clear: back EMF is strictly an opposing **voltage** that fights the applied EMF, not a current {{< q "3-2A5" >}}. That opposing voltage is why an inductor resists sudden changes in current, forming the basis for RF chokes, power-supply filter coils, [transformers]({{< relref "/element-3/kt-21-transformers.md" >}}), and rotating [motors and generators]({{< relref "/element-3/kt-62-motors-generators.md" >}}) throughout radiotelephone and radar hardware.

{{< diagram src="diagrams/e3-kt02/magnetic-circuits-lenz.svg" caption="Figure 2. Left: Iron cores concentrate magnetic flux by raising permeability (μ) and lowering reluctance (R). Right: Rising current produces an expanding magnetic field that induces an opposing back EMF voltage across an inductor." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| What creates a magnetic field | Moving charge (current in a conductor), not static voltage | {{< q "3-2A2" >}} |
| What sets field strength | Current magnitude directly | {{< q "3-2A1" >}} |
| Permeability (μ) | Ratio of flux density to magnetizing force (μ = B / H) | {{< q "3-2A6" >}} |
| Reluctance (R) | Opposition to creating magnetic lines of force (R = L / (μA)) | {{< q "3-2A4" >}} |
| Lenz's law | Induced current builds a field opposing the original change | {{< q "3-2A3" >}} |
| Back EMF | Self-induced opposing **voltage** (not current) | {{< q "3-2A5" >}} |

{{< pool-quiz >}}
