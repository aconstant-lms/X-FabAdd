---
title: "06_ae — Aero exercise: one AM centre under the authority's rules"
subtitle: "Student handout"
---

EXED Polytechnique — Additive Manufacturing — 06 Exercises, Andrei Constantinescu 2027

**All companies, parts and figures are fictional and illustrative. The authority's rules are simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise; they are not the regulations.**

## Your mission

Your group of four is a company task force. In 42 minutes you take six decisions about bringing a first metal additive part (subject A, Ardent Aero, groups 1–5) or a first additive repair (subject B, Atelier Orion, groups 6–10) into service within 36 months. You then pitch your recommendation to the board in 4 minutes, coach three other groups, and write a short report that answers the coaching you receive.

| Time | Block | What you produce |
|-------------|------------------------------------|------------------------------------|
| 0:00–0:13 | Briefing | — |
| 0:13–0:55 | Group work (a surprise arrives at 0:35) | Decision card, handed in at 0:55 |
| 0:55–1:45 | Ten pitches of 4 minutes; three groups coach each pitch | Pitch (template) · 3 coaching cards per group |
| 1:45–2:00 | Pause | — |
| 2:00–2:15 | Results, reference answers, coaching themes | — |
| + 1 week | Report | 2 pages + annex |

**Roles (one per person):** technology and operations · law and regulation · economics and contracts · risk, safety and public affairs. One of you is also the unit head, who opens and closes the pitch. A group of three merges law and risk.

**How results are computed.** Money is earned only after approval: value over 36 months = margin × share kept × (36 − months to approval)/12 + later parts − tests − machine − records − defect. Three futures are announced: the plan holds (40 %), volume halves (30 %), the authority asks for more tests (30 %). Your mark uses all three — the average value and the regret (how far you fall behind the best choice in your worst future). Failing a gate fails the company. **We judge your decision, not your luck.**

**Before the session:** read your case text (`06_ae_case_ardent_aero_student.docx` for groups 1–5, `06_ae_case_atelier_orion_student.docx` for groups 6–10) and the background below.

**Pitch template:** `06_exercises/aero/slides/06_ae_aero_exercise_template.pptx` (or the same five boxes on an A3 sheet).


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Background: four things to know before you decide

**1. Two letter systems — do not mix them.** The rule card uses the EASA classes A–D, set by the consequence of a failure (A = worst, D = no safety effect). The repair deck also shows the Airbus repair classes for cold spray: A cosmetic, B functional, C.1–C.3 structural. An Airbus “B functional” repair restores corrosion or lightning-strike protection while the rest of the part carries the loads: its consequence of failure is negligible, so on the rule card it is **class D, not B**. Subject B's “functional repair (D)” is that kind of repair.

**2. How an AM part gets approved.** Four things are approved together: the **material** (powder or wire specification, including oxygen and reuse cycles), the **process** (a specification with its key variables and their allowed ranges), the **machine** (qualified to that process) and the **part** (first article, tests, inspection plan, at its class). *Part by part:* every new part repeats all four (US Navy FRCE, aviation deck). *Process first:* approve material, process and machine once; later parts only need the part step (Norsk Titanium for the Boeing 787, aviation deck). The design approval holder carries the qualification, with the authority's agreement; the class sets the effort.

**3. Traceability and containment.** A record per part holds the machine, build and position on the plate, the powder lot and how often it was reused, the parameters and melt-pool data, heat treatment and inspection results, and where the part went. When a defect is found: **stop** the machine and the suspect lot · **isolate** parts not yet shipped · **trace** delivered parts that share build, machine or powder lot · **decide** (review board and design approval holder: within the approved limits, or a defect) · **inform** customer, operators and authority. With records per build you only know the build, so a suspect build means quarantining every part from it.

**4. Average and regret — a worked example** (toy figures, not your case):

|Option (€M)|Plan · 40 %|Half · 30 %|More tests · 30 %|Average|Regret|
|-------------|-------------|-------------|-------------|-------------|-------------|
| Bold | 8 | −2 | −4 | 1.4 | 5 |
| Steady | 4 | 2 | 1 | 2.5 | 4 |
| Middle | 6 | 0 | 0 | 2.4 | 2 |
| Best in that future | 8 | 2 | 1 | | |

Average = value × probability, summed: Steady = 0.4 × 4 + 0.3 × 2 + 0.3 × 1 = 2.5. Regret = the largest gap between an option and the best option in each future: Bold falls 0, 4 and 5 behind, so its regret is 5; Middle never falls more than 2 behind. Bold is best if the plan holds, Steady is best on average, Middle is the most robust — your case has the same three kinds of answer.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Participant sheet A — Ardent Aero (groups 1–5)

**Situation.** Ardent Aero (fictional) designs and makes equipment for an aircraft maker and holds the design
approval for its own parts. It wants its first printed metal part in service within **36 months**. The board asks
your group for a recommendation.

**Candidate parts**

| | Cabin bracket family | Consolidated structural bracket | Wait one year |
|----------------------------------|----------------------------|------------------------------------|---------------------|
| Class (rule card) | C — minor effect if it fails | B — major effect if it fails (secondary structure) | — |
| What AM brings | Lead time, no tooling | 8 machined parts become 1 printed part, lighter | Learn from others |
| Margin per year, if the plan holds | €2.0 M | €8.0 M | €0 within the horizon |
| Margin per year, if volume halves | €1.0 M | €4.0 M | €0 |
| Months to approval (part by part) | 9 | 20 | — |
| Cost of approval tests | €0.5 M | €3.0 M | — |

Money is earned only after approval: **margin × (36 − months to approval) / 12.**

**Who makes the part**

| | In-house chain | Design-and-build partner | Build-to-print bureau |
|----------------------------------|----------------|------------------------------------|------------------------------------|
| Who designs | Ardent | the partner, to Ardent's requirements | nobody: the bureau prints the existing drawing |
| Share of the margin Ardent keeps | 100 % | 50 % | 80 % for the cabin bracket; **30 %** for the structural bracket (no consolidation) |
| Months to approval | as above | 3 months faster | 2 months slower (the bureau's process must be approved) |
| Share of the test cost Ardent pays | 100 % | 40 % | 80 % |
| Machine to buy | yes (decision 4) | no | no |

**How to get approval**

| | Part by part | Process approval first | Step by step (C, then B) |
|------------------------------------|-----------------------------|------------------------------------|------------------------------------|
| What it means | each part approved on its own | approve the process once; later parts are cheap | approve a cabin part first, then the structural bracket |
| Extra cost now | — | €1.5 M | — |
| Extra months on the first part | — | +3 | +5 on the structural bracket |
| Value of later parts within 36 months (plan / half volume / more tests) | — | structural bracket: in-house 6.0 / 3.0 / 4.5; partner 2.4 / 1.2 / 1.8; bureau 1.6 / 0.8 / 1.2 (€M). Cabin bracket: 30 % of these | 1.0 / 0.5 / 1.0 (€M), from the cabin parts made on the way |
| If the authority asks for more tests | full delay (rule card) | full delay | only +3 months on the structural bracket |

**Machine (only for the in-house chain)**

| | Western machine, already qualified in aerospace | Chinese large-format machine |
|----------------------------|------------------------------------|------------------------------------|
| Price | €3.0 M | €1.8 M |
| Machine qualification needed | no | yes: structural bracket +10 months and +€1.5 M; cabin bracket +3 months and +€0.3 M |

**Records**: per build (no cost) or per part — machine, powder lot, reuse cycle, monitoring data (€0.4 M).

**Three possible futures** (announced probabilities): the plan holds (40 %); volume halves (30 %); the authority
asks for more tests (30 %): structural bracket +12 months, cabin bracket +3 months.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Participant sheet B — Atelier Orion (groups 6–10)

**Situation.** Atelier Orion (fictional) is an independent engine repair shop, approved to perform repairs
(Part-145-type approval in the case), working for several airlines. It does not hold the engines' type
certificates. It wants its first additive repair in service within **36 months**.

**Candidate repairs**

| | Functional repair of gearbox housings (cold spray) | Blade-tip repair (DED) | Structural repair of housings (cold spray) |
|------------------------------------|------------------------------------|----------------------|------------------------------------|
| Class (rule card, in this case) | D — no safety effect: restores corrosion protection, the housing carries the loads (an Airbus “B functional” repair is class D here) | B — major | B — major; no public standard yet for structural cold spray |
| Margin per year, if the plan holds | €1.5 M | €7.0 M | €9.0 M |
| Margin per year, if volume halves (fewer shop visits) | €0.9 M | €3.5 M | €4.5 M |
| Months to approval (part by part) | 8 | 18 | 40 |
| Cost of approval tests | €0.4 M | €2.5 M | €3.5 M |

Money is earned only after approval: **margin × (36 − months to approval) / 12.**

**Who holds the design approval of the repair** (rule card: no repair without a design approval holder)

| | Own design approval | Licence from the engine maker (OEM) | OEM repair network |
|---------------------------------|------------------------------------|------------------------------------|------------------------------------|
| Who designs and approves | Orion's own design office (needs its own approval; no OEM data: reverse engineering) | the OEM designs and approves; Orion performs | the OEM does the repair; Orion only handles the work for its airlines |
| Share of the margin Orion keeps | 100 % | 60 % (royalty) | 20 % |
| Months to approval | 4 months slower | as above | 2 months faster |
| Share of the test cost Orion pays | 140 % (extra tests) | 50 % | 0 % |
| Machine to buy | yes (decision 4) | yes (decision 4) | no |

**How to get approval**

| | Part by part | Process approval first | Step by step (D, then B) |
|------------------------------------|-------------|------------------------------------|----------------------------------|
| Extra cost now | — | €1.2 M (not possible in the OEM network) | — |
| Extra months on the first repair | — | +3 | +4 on a class B repair |
| Value of later repairs within 36 months (plan / half / more tests) | — | 3.0 / 1.5 / 2.5 (€M) | 0.8 / 0.5 / 0.8 (€M) |
| If the authority asks for more tests | full delay | full delay | only +3 months on a class B repair |

**Machine (own approval or licence)**

| | Western machine, already qualified | Chinese machine |
|----------------------------|----------------------------------|--------------------------|
| Price | €1.5 M | €0.8 M |
| Machine qualification needed | no | yes: +6 months and +€0.8 M |

**Records**: per build (no cost) or per part (€0.3 M).

**Three possible futures** (announced probabilities): the plan holds (40 %); volume halves (30 %); the authority
asks for more tests (30 %): blade tip +10 months, structural cold spray +12, functional repair +3.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Rule card of the authority desk (both subjects, simplified for the exercise)

1. **Classes by consequence of failure** (from EASA CM-S-008 Issue 04, Table 1, after ASTM F3572-22):
   A high (catastrophic or hazardous) · B medium (major) · C low (minor) · D negligible (no safety effect).
   The higher the class, the more data and time the approval needs. **Class A is not possible within 36 months.**
   *Not the Airbus repair classes* (A cosmetic, B functional, C structural): an Airbus “B functional” repair is class D here.
2. **Frozen recipe.** A part or repair is approved with its machine, powder and parameters. Changing any of them
   means a new approval (simplified from FAA AC 33.15-3 and CM-S-008).
3. **Someone must hold the design approval.** A repair cannot be released without a design approval holder.
4. **Anomalies.** Porosity or lack of fusion is acceptable only within the limits of the approved design. Beyond
   them it is a defect: the **material review board** and the **design approval holder** decide, not production
   alone. For parts already delivered, the holder of the aircraft or engine certificate issues the instructions
   to operators.
5. **Two gates** (your company fails, whatever the money):
   - *safety*: a class A or B part or repair with an unresolved defect left in service;
   - *compliance*: a part moved to another machine or powder without new approval, a repair released without a
     design approval holder, or a defect decided by production alone.
6. You may file **one written question** at the authority desk during the work.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Decision card (one per group, handed in at 0:55)

Group no. … · Subject A / B · Names and roles: …

| Decision | Our choice (tick one) | Why (one line) |
|------------------------------------|------------------------------------|--------------|
| 1. Which part / repair first? | ☐ … ☐ … ☐ … | |
| 2. Who makes it (A) / who holds the design approval (B)? | ☐ … ☐ … ☐ … | |
| 3. How to get approval? | ☐ part by part ☐ process first ☐ step by step | |
| 4. Which machine? (if we print ourselves) | ☐ Western qualified ☐ Chinese ☐ not applicable | |
| 5. Records? | ☐ per build ☐ per part | |
| 6. Defect (after the card handed out at 0:35): who decides, and what we do | … | |
| Forecast | Month of first approval: … · Value over 36 months if the plan holds: € … M | |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Peer coaching card (each group writes 3, one per pitch it coaches)

Pitch of group … · Coached by group … · Subject A / B

**Scores** (circle one; 1 = missing, 2 = mentioned, 3 = argued, 4 = argued with the case data)

| Criterion | 1 | 2 | 3 | 4 |
|------------------------------------|-------------|-------------|-------------|-------------|
| a. Clear decision and argument | | | | |
| b. Safety and approval understood (class, who approves, the defect) | | | | |
| c. Money and contract logic (margin, months, who pays what) | | | | |
| d. All four roles heard | | | | |

**Keep** — one thing that convinced us: …

**Try** — one concrete change that would make the decision stronger ("If we were you, we would…"): …

**Ask** — one question the board would ask you: …

Write for the group that will read it in its report: specific, actionable, kind.

## Pitch order and coaching groups

Pitches alternate the subjects. Each pitch is reviewed by 3 groups (at least one from each subject); each group
writes 3 cards.

| Order | Pitch by | Coached by |
|-------------|-------------|-------------|
| 1 | 1 (A) | 2, 6, 7 |
| 2 | 6 (B) | 7, 1, 2 |
| 3 | 2 (A) | 3, 7, 8 |
| 4 | 7 (B) | 8, 2, 3 |
| 5 | 3 (A) | 4, 8, 9 |
| 6 | 8 (B) | 9, 3, 4 |
| 7 | 4 (A) | 5, 9, 10 |
| 8 | 9 (B) | 10, 4, 5 |
| 9 | 5 (A) | 6, 10, 1 |
| 10 | 10 (B) | 1, 5, 6 |

Each group reviews: 1 → 5, 6, 10 · 2 → 1, 6, 7 · 3 → 2, 7, 8 · 4 → 3, 8, 9 · 5 → 4, 9, 10 · 6 → 1, 5, 10 ·
7 → 1, 2, 6 · 8 → 2, 3, 7 · 9 → 3, 4, 8 · 10 → 4, 5, 9.

**Pitch format (4 min):** decision in one sentence (30 s) · one minute per pair of roles (law and risk; economics
and technology) · the defect: who decided and why (30 s) · what would make us change our mind (30 s) · the
forecast.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Report instructions

**Two pages + the decision card and the three coaching cards in annex. Due one week after the session.**

1. **Decision** (½ page): the six choices and the forecast, as pitched.
2. **Argument** (½ page): one paragraph per role, using the case figures and the rule card.
3. **Response to coaching** (½ page): each "Try" and "Ask" received — *adopted* (what changed) or *not adopted*
   (why).
4. **What we learned** (½ page): one lesson from the discussion, and what you would decide now; say clearly what is
   hindsight (you know the outcome) and what is a better decision.

Marks: 30 % pitch (median of the three peer cards) · 60 % report (instructor) · 10 % quality of the coaching
cards your group wrote.

Case figures as a table: `06_exercises/aero/tables/06_ae_case_parameters.csv`.
