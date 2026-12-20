---
title: "06_ae — Case B: Atelier Orion repairs with additive"
subtitle: "Case text for groups 6–10 · read before session 1"
---

EXED Polytechnique — Additive Manufacturing — 06 Exercises, Andrei Constantinescu 2027

**Atelier Orion, its people and its figures are fictional and illustrative. The authority's rules are simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise; they are not the regulations. The real cases quoted for context come from the course decks.**

## 1. The company

Atelier Orion is an **independent engine repair shop**. It is approved to perform maintenance and repairs on several engine types (a Part-145-type approval in the case) and works for a handful of regional airlines. It does **not** hold the engines' type certificates: the engine maker (the OEM) owns the design and its data, and publishes the repair manuals. Today Orion can only perform repairs that someone else has designed and approved.

Orion's customers have a problem Orion would like to solve: worn parts wait months for spares, and some are getting scarce. Additive repair — adding material only where a part is worn, then machining it back — is now routine in some places: blade tips on more than ten million blades refurbished by DED users, Pratt & Whitney rolling out a DED case repair across its GTF shops, Siemens repairing burner tips since 2013 (repair deck, slides 20 and 30). The owners want Orion to have **its first additive repair in service within 36 months**.

## 2. The people around the table

- **Hélène Marchetti, managing director.** Wants Orion to stop being "a pair of hands for other people's repairs" and to own something.
- **Aïcha Benali, finance director.** Notes that the OEM sells new parts and has no flight-hour contract with Orion's airlines: "Every part we repair is a part they do not sell. Do not expect a gift."
- **Peter Novak, quality director.** Knows the approval chain by heart: the type certificate holder, a design organisation, the repair shop, the operator. "There is no generic approval. Each repair is qualified through whoever holds its design approval."
- **Jonas Berg, technical director.** Has run trials with cold spray and DED. Thinks Orion could do the structural housing repair "if we just had the standards".
- **The airlines.** Will pay for shorter turnaround and for parts they cannot buy, but will not accept a repair without approved data.

Your group plays this management team. The four roles of the exercise (technology and operations; law and regulation; economics and contracts; risk, safety and public affairs) map onto Jonas, Peter, Aïcha and Hélène.

## 3. Three candidate repairs

**Functional repair of gearbox housings by cold spray (class D).** Corrosion eats the protective layer of magnesium and aluminium housings. Cold spray rebuilds the layer without melting the part; the housing itself still carries all the loads, so a failed deposit has **no safety effect: class D** on the rule card. (Careful: Airbus calls this kind of repair "class B, functional" in its own repair scheme — repair deck, slide 23. On the rule card it is class D.) **€1.5 M of margin per year if the plan holds, €0.9 M if volumes halve**; approval part by part in about **8 months**, **€0.4 M** of tests.

**Blade-tip repair by DED (class B in this case).** Compressor blade tips wear; DED rebuilds them bead by bead, then they are machined to shape. This is the most mature additive repair in the world. In this case it is treated as **class B** (major). **€7.0 M of margin per year if the plan holds, €3.5 M if volumes halve**; approval in about **18 months**, **€2.5 M** of tests.

**Structural repair of housings by cold spray (class B).** Rebuild a damaged housing so that the deposit carries loads. The prize is the biggest — **€9.0 M per year if the plan holds, €4.5 M if volumes halve** — but structural cold-spray repairs are still in test and **there is no public standard yet** (repair deck, slides 23 and 30). Approval is estimated at **40 months** and **€3.5 M** of tests.

Margin is only earned once the repair is approved: **value = margin per year × share Orion keeps × (36 − months to approval) / 12**, plus the value of later repairs, minus tests, machine, records and the cost of any defect.

## 4. Who holds the design approval of the repair

The repair deck (slide 29) shows three business models. Orion must choose one.

**Its own design approval (the independent-MRO model, like Lufthansa Technik or Delta TechOps).** Orion obtains its own design approval and designs the repair itself. It keeps **100 % of the margin**, but it has no OEM data: it must reverse-engineer the part and test more. Approval takes **4 months longer** and Orion pays **140 % of the normal test cost**. Orion buys the machine (decision 4).

**A licence from the engine maker.** The OEM designs and approves the repair; Orion performs it with approved data and its own machine. Approval time as in section 3; Orion pays **50 % of the tests** — but the OEM charges a royalty and Orion keeps only **60 % of the margin**. Aïcha expects a hard negotiation.

**The OEM's own repair network.** The OEM does the repair; Orion only collects the parts from its airlines and handles the work. Approval **2 months faster**, **no tests and no machine to pay** — and only **20 % of the margin** for Orion.

## 5. How to get approval

**Part by part.** Each repair is approved on its own, with the figures above — the way military depots work, "bottom up" (repair deck, slide 29).

**Process approval first** (not possible in the OEM network). Qualify material, process and machine once, then approve repairs against that process: **€1.2 M more now**, **3 months** more on the first repair, but later repairs worth **€3.0 M (plan), €1.5 M (half volume), €2.5 M (more tests)** within the 36 months.

**Step by step.** Approve the functional repair first, then a class B repair. The class B repair comes **4 months later**, but the early repairs bring **€0.8 M (plan), €0.5 M (half volume), €0.8 M (more tests)**, and if the authority becomes demanding, its extra delay on the class B repair drops to **3 months**. This is the Airbus ladder: cosmetic, then functional, then structural, one step at a time, each with more data (repair deck, slide 23).

## 6. Which machine, and what records

**Machine (own approval or licence).** A **Western DED or cold-spray machine already qualified** costs **€1.5 M**. A **Chinese machine** costs **€0.8 M**, but must be qualified first: **+6 months and +€0.8 M**.

**Records.** Every worn part is different: the repair digital chain is inspect, scan, plan, deposit and monitor, finish, verify — and record for traceability (repair deck, slide 15). Orion can record per build (no extra cost) or keep a **record per part** — part serial number, damage, machine, powder lot, parameters, monitoring data, inspection — for **€0.3 M**.

## 7. Session 1: what can go wrong, and who checks it

Before the business decision, the owners want to know what can go wrong on a repaired part and who will catch it. Peter has listed the defect types (lack of fusion between beads, pores, rough surfaces, distortion, surface cracks, bad powder, wrong heat treatment, a nozzle event during deposition, and the one that matters most in repair: **a deposit that does not bond to the worn part**); Jonas has quotes for the checks (3D scan, X-ray CT, penetrant, ultrasound, test bars, monitoring, powder tests, proof tests, cutting up one part in ten). The figures are on your student handout ("Session 1").

- **Volumes per year:** functional housing repairs **300**; blade tips **1 500**; structural cold-spray repairs **100**.
- **Inspection budget per part:** **€600** for a class B repair, **€160** for a class D repair.
- **The department** that would run the repair cell: people **€600k per year**, equipment **€1.5 M**; whoever performs a repair may not release it.
- Jonas wants to fit a camera that watches the melt pool or the heat of each deposit and to skip CT on most blades. Peter answers that the authority will want proof. Your group may propose this — or any other idea — on the open card; the authority desk will rule on it.

## 8. What could happen

The owners have agreed on three possibilities:

- **The plan holds (40 %).** Volumes and dates as above.
- **Volume halves (30 %).** Fewer shop visits (an airline retires aircraft): margins per year are halved.
- **The authority asks for more tests (30 %).** The blade tip takes **10 months longer**, the structural cold-spray repair **12 months longer**, the functional repair **3 months longer** (only 3 months more on a class B repair with step by step).

You will be ranked on all three: the **average value** and the **regret** (how far you fall behind the best choice in your worst future). And two gates apply whatever the money: no class A or B repair with an unresolved defect may stay in service; no repair may be released without a design approval holder, nothing may change machine or powder without new approval, and production may not decide a defect alone.

## 9. What the owners want from you

A recommendation on the decision card, presented on 3–5 pre-formatted slides in 4 minutes (decision; what can go wrong and how you check; your AM department; optionally the defect and your own idea), then a report one week later:

1. Which repair first: functional, blade tip, or structural cold spray?
2. Who holds the design approval: Orion, the OEM under licence, or the OEM network?
3. How to get approval: part by part, process first, or step by step?
4. Which machine, if you repair yourselves?
5. Records per build or per part?
6. And later in the session, a surprise you will have to handle.

Plus a **forecast**: the month of the first approval and the value over 36 months if the plan holds. Use the figures in this text and on your participant sheet (they are the same); say which future each number belongs to. The best presentations will not promise the biggest prize — they will show the owners what they keep if things go wrong.
