---
title: "Waveguides-1"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 42
weight: 42
status: "fact-checked"
summary: "Hollow rectangular waveguide metals, low loss, skin effect, quarter-wave stubs, J-hook probes, and stripline versus microstrip cross-sections."
questions:
  - "8-42E1"
  - "8-42E2"
  - "8-42E3"
  - "8-42E4"
  - "8-42E5"
  - "8-42E6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Routing a 9.4 GHz X-band radar pulse 60 feet up a mast through ordinary solid-dielectric coaxial cable would dissipate most of the transmitted power as heat inside the dielectric and narrow center conductor. High-power marine radars therefore replace coax on long mast runs with hollow metal pipes called **waveguides** (introduced alongside coaxial lines in [Transmission Lines]({{< relref "/element-8/kt-40-transmission-lines.md" >}})). Key Topic 42 examines waveguide metals, the electromagnetic principles governing waveguide propagation, **J-hook** signal extraction, and planar **stripline** printed-circuit lines.

## Waveguide Construction, Low-Loss Advantage, and Operating Theory

1. **Waveguide metals:** Waveguide walls require high conductivity and smooth, corrosion-resistant inner surfaces (often silver-plated inside to lower RF resistance). Practical waveguides are constructed from **brass, aluminum, or copper**—all three metals are widely used {{< q "8-42E1" >}}.
2. **Low transmission loss at radar frequencies:** By eliminating both solid dielectric insulation (using dry air instead) and the thin, high-resistance center conductor of coaxial cable, waveguides provide **lower transmission losses** than other feedline types at microwave radar frequencies {{< q "8-42E4" >}}, while handling high peak pulse voltages without arcing.
3. **Electromagnetic field theory:**
   - Rather than carrying conventional wire current along a center conductor, waveguide operation rests on the **movement of an electromagnetic field** propagating down the hollow interior {{< q "8-42E3" >}}.
   - Physically, a hollow rectangular guide behaves like a two-wire transmission line supported by an infinite row of **quarter-wave ($\lambda/4$) shorted stubs** along its walls: because a shorted $\lambda/4$ stub presents a high-impedance open circuit at the operating frequency, welding those stubs side-by-side forms a continuous metallic enclosure. At microwave frequencies, **skin effect** confines all wall currents to a microscopic inner surface layer. Waveguide theory is therefore based on the principles of **skin effect and the use of 1/4-wave stubs** {{< q "8-42E5" >}}.
4. **Extracting energy from a waveguide or magnetron:** Expanding on the coupling probes introduced in [Antennas & Waveguides]({{< relref "/element-3/kt-93-antennas-waveguides.md" >}}), the microwave signal is removed from a waveguide or magnetron using a curved thin-wire probe called a **J-hook** {{< q "8-42E6" >}}, which couples directly to the internal field.

## Microwave PCB Transmission Lines: Stripline vs. Microstrip

Inside modern solid-state radar front ends and transceiver boards, designers route microwave signals using flat copper traces etched onto low-loss PTFE or ceramic printed circuit boards rather than bulky hollow pipes. Two planar geometries are standard:

- **Microstrip:** A flat copper signal trace on the *top* surface of a dielectric substrate over a single ground plane underneath.
- **Stripline:** A flat copper center conductor **suspended between two parallel conductive ground planes** (one above and one below, analogous to a flattened coaxial cable providing self-shielding).

A microwave transmission line constructed with a center conductor suspended between parallel conductive ground planes is called **stripline** {{< q "8-42E2" >}}.

{{< diagram src="diagrams/e8-kt42/waveguide-theory-and-stripline.svg" caption="Hollow rectangular waveguide materials, skin effect, λ/4 shorted stubs, and J-hook probe (8-42E1, E3–E6) contrasted with stripline and microstrip cross-sections (8-42E2)." >}}

## Quick Exam Checkpoints

- **Materials and loss advantage:** Hollow waveguides are fabricated from **brass, aluminum, or copper** {{< q "8-42E1" >}} and are used at radar frequencies for **lower transmission losses** {{< q "8-42E4" >}}.
- **Waveguide operating theory:** Based on the **movement of an electromagnetic field** {{< q "8-42E3" >}} together with **skin effect and 1/4-wave stubs** {{< q "8-42E5" >}}; RF energy is extracted with a **J-hook** {{< q "8-42E6" >}}.
- **Stripline geometry:** A center conductor suspended **between parallel conductive ground planes** forms **stripline** (whereas microstrip uses only one ground plane) {{< q "8-42E2" >}}.

{{< pool-quiz >}}
