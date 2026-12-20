---
title: "06_ae — Case A: Ardent Aero prints its first part"
subtitle: "Case text for groups 1–5 · read before session 1"
---

EXED Polytechnique — Additive Manufacturing — 06 Exercises, Andrei Constantinescu 2027

**Ardent Aero, its people and its figures are fictional and illustrative. The authority's rules are simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise; they are not the regulations. The real cases quoted for context come from the course decks.**

## 1. The company

Ardent Aero is a family-owned equipment maker with two plants and a design office. For thirty years it has machined brackets, fittings and housings in aluminium and titanium for one main customer, a European aircraft maker. Ardent does not only build to drawing: it **designs its parts to the customer's requirements and holds the design approval for them**. That matters for this case, because whoever holds the design approval also carries the qualification of a new process.

Ardent's business is healthy but flat. The customer asks every supplier for lighter parts and shorter lead times, and its purchasing team has told Ardent, politely but clearly, that "the suppliers who print will get the next work packages". The board has given the management team one target: **a first printed metal part in service within 36 months**.

## 2. The people around the table

- **Claire Vasseur, chief executive.** Wants a visible first success and a story for the customer. "If we wait, someone else will take the next package."
- **Marco Rinaldi, finance director.** Has seen a printer bought in 2019 by a competitor gather dust. Asks two questions every time: "What if the volumes halve?" and "Who pays for the tests?"
- **Ingrid Hollen, quality and airworthiness director.** Has read the authority's guidance. Repeats that "the material and the process are part of the approved design, like a drawing", and that a change of machine or powder means new tests.
- **Tomás Ferreira, head of engineering.** Has already designed the structural bracket as one topology-optimised part. Wants to print in-house: "If we do not own the process, we do not own the part."
- **The customer's buyer.** Will buy either part, but pays for weight saved and for parts delivered on time.

Your group plays this management team. The four roles of the exercise (technology and operations; law and regulation; economics and contracts; risk, safety and public affairs) map onto Tomás, Ingrid, Marco and Claire.

## 3. Two candidate parts — or waiting

**The cabin bracket family (class C).** About thirty small brackets that hold ducts and panels in the cabin. If one fails, the effect is minor: a loose panel, a noisy duct (class C on the rule card). Today they are machined from aluminium blocks with long lead times for small batches. Printing them removes tooling and set-up, and the parts can be redesigned freely. The money is modest: **€2.0 M of margin per year if the customer's plan holds, €1.0 M if volumes halve**. Approval part by part takes about **9 months** and **€0.5 M** of tests.

**The structural bracket (class B).** A fitting in the secondary structure, today an assembly of **eight machined titanium parts**, fasteners and sealant. Tomás's design prints it as **one part**, lighter, with no assembly. This is the classic argument for metal AM in aviation: fewer parts, less weight, less fuel (the LEAP fuel nozzle went from 20 parts to 1, the GE Catalyst from 855 to 12 — aviation deck, slides 4 and 42). If it fails, the effect is major, so it is **class B**: long approval, many tests. The money is large: **€8.0 M of margin per year if the plan holds, €4.0 M if volumes halve**. Approval part by part takes about **20 months** and **€3.0 M** of tests.

**Waiting one year.** Learn from others, spend nothing, earn nothing within the 36 months. Claire thinks this means losing the next work package; Marco thinks it is not the worst option.

Margin is only earned once the part is approved: **value = margin per year × share Ardent keeps × (36 − months to approval) / 12**, plus the value of later parts, minus tests, machine, records and the cost of any defect.

## 4. Who makes the part

The aviation deck (slides 46–49) shows three ways to source printed parts. Ardent faces the same three.

**An in-house chain (the GE model).** Ardent buys a machine, trains a team, writes its own process specification and qualifies it. It keeps **100 % of the margin** and pays **100 % of the tests**, plus the machine (decision 4). It also owns the process, so later parts become cheaper — if the process is approved.

**A design-and-build partner (the Divergent–GA-ASI model).** A specialist printer designs and prints the part to Ardent's requirements and shares the qualification. The partner knows its process, so approval comes **3 months sooner**, and Ardent pays only **40 % of the tests** and buys no machine. In return Ardent keeps only **50 % of the margin**.

**A build-to-print bureau.** A service bureau prints Ardent's existing drawing. No machine to buy, but the bureau cannot redesign anything: for the structural bracket, the eight parts would stay a copy of the old geometry, so **the consolidation — the whole point — is lost**. Ardent keeps **80 % of the margin on the cabin bracket but only 30 % on the structural bracket**, pays **80 % of the tests**, and approval takes **2 months longer** because the bureau's process must be approved first. Ingrid adds that "in AM the part maker is also the material maker": the bureau carries machine and powder qualification and will price it in.

## 5. How to get approval

**Part by part.** Each part is approved on its own, with the figures above. This is how the US Navy's FRCE depot certified its first three printed aluminium parts in under six months — each with its own qualification (aviation deck, slide 27).

**Process approval first.** Ardent first qualifies material, process and machine, then approves parts against that process. It costs **€1.5 M more now** and adds **3 months** to the first part, but later parts become cheap. Norsk Titanium's lesson for the Boeing 787 was exactly this: "until the process is approved, every new part is certified one by one" (aviation deck, slide 17). Within the 36 months, the value of the later parts that process approval unlocks for the structural bracket is about **€6.0 M if the plan holds, €3.0 M if volumes halve and €4.5 M if the authority asks for more tests** for an in-house chain; **€2.4 / 1.2 / 1.8 M** with a partner (who shares the process); **€1.6 / 0.8 / 1.2 M** with a bureau. For the cabin bracket, take 30 % of these values.

**Step by step.** Approve a cabin part first, learn, then approve the structural bracket. The structural bracket comes **5 months later**, but the cabin parts made on the way bring **€1.0 M (plan), €0.5 M (half volume), €1.0 M (more tests)**, and the experience pays off if the authority becomes demanding: its extra delay on the structural bracket drops from 12 months to **3 months**. Airbus Defence and Space climbs the same kind of ladder for cold-spray repairs, one class at a time (repair deck, slide 23).

## 6. Which machine, and what records

**Machine (only for the in-house chain).** Tomás has two quotes. A **Western machine already qualified in aerospace** costs **€3.0 M**. A **Chinese large-format machine** costs **€1.8 M** — Chinese makers lead the world in units and bed size and undercut Western prices at every size (metal deck, slides 36 and 38). But it has no aerospace track record, so the machine itself must be qualified: **+10 months and +€1.5 M for the structural bracket, +3 months and +€0.3 M for the cabin bracket**. "China leads in units, the West in qualified fleets" (aviation deck, slide 33).

**Records.** Ardent can record per build (no extra cost) or keep a **record per part** — machine, build and position, powder lot and reuse count, parameters and melt-pool data, inspection results — for **€0.4 M**. Norsk Titanium logs more than 600 melt-pool measurements per second on each machine (aviation deck, slide 17). Ingrid wants per-part records; Marco asks what they are for.

## 7. Session 1: what can go wrong, and who checks it

Before the business decision, the board wants to know what can go wrong on the part and who will catch it. Ingrid has listed ten defect types from the engineering literature (lack of fusion, pores, rough surfaces, distortion, cracks at supports, trapped powder, bad powder, wrong heat treatment, a machine event in one layer); Tomás has quotes for the checks (3D scan, X-ray CT, penetrant, ultrasound, test bars, monitoring on the machine, powder tests, proof tests, cutting up one part in ten). The figures are on your student handout ("Session 1").

- **Volumes per year:** cabin bracket family **2 000 parts**; structural bracket **400 parts**.
- **Inspection budget per part:** **€600** for a class B part, **€160** for a class C part.
- **The department** that would run the line: people **€600k per year**, equipment **€1.5 M**; whoever builds a part may not release it.
- Ingrid has heard that an engine maker watches every layer with a camera on the machine and stopped CT-scanning one printed part. Tomás is sceptical: "show me what it misses." Your group may propose this — or any other idea — on the open card; the authority desk will rule on it.

## 8. What could happen

Nobody knows the future, but the board has agreed on three possibilities:

- **The plan holds (40 %).** Volumes and dates as above.
- **Volume halves (30 %).** The customer's programme slows down: margins per year are halved.
- **The authority asks for more tests (30 %).** The structural bracket takes **12 months longer** (only 3 with step by step), the cabin bracket **3 months longer**.

You will be ranked on all three: the **average value** and the **regret** (how far you fall behind the best choice in your worst future). And two gates apply whatever the money: no class A or B part with an unresolved defect may stay in service; no part may move to another machine or powder without new approval, and production may not decide a defect alone.

## 9. What the board wants from you

A recommendation on the decision card, presented on 3–5 pre-formatted slides in 4 minutes (decision; what can go wrong and how you check; your AM department; optionally the defect and your own idea), then a report one week later:

1. Which part first: cabin bracket, structural bracket, or wait?
2. Who makes it: in-house, partner or bureau?
3. How to get approval: part by part, process first, or step by step?
4. Which machine, if you print yourselves?
5. Records per build or per part?
6. And later in the session, a surprise you will have to handle.

Plus a **forecast**: the month of the first approval and the value over 36 months if the plan holds. Use the figures in this text and on your participant sheet (they are the same); say which future each number belongs to. The best presentations will not have the biggest number — they will show the board what happens if things go wrong.
