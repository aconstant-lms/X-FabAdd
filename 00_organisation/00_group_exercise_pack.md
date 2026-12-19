# Group exercise "One AM centre under the authority's rules" — draft pack

> **Moved (19 Dec 2026):** this exercise now lives in `06_exercises/aero/` (code `ae`): class deck, instructor deck, pitch template, student and instructor handouts, model and tables. This file is kept as design history.

EXED Polytechnique — Additive Manufacturing, by Andrei Constantinescu 2027.
Draft of 29 November 2026, for Andrei to review. Background and design choices: `00_group_exercise_day.md` §8–10.

Audience: mixed (lawyers, economists, doctors, politicians, a few engineers). **10 groups of 4.**
Two subjects: **A — Ardent Aero** (groups 1–5) and **B — Atelier Orion** (groups 6–10).
Each group ends with a **4-minute pitch**; the mark = peer coaching cards on the pitch + the instructor's mark of a
short report written afterwards.

**All companies, parts and figures are fictional and illustrative. The authority's rules are simplified from
EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise; they are not the regulations.**

The instructor sheet (reference answers, scoring model) is **not** in this public repository.

Contents: 1 Timeline · 2 Slides · 3 Participant sheet, subject A · 4 Participant sheet, subject B ·
5 Rule card (both subjects) · 6 Decision card · 7 Inject card · 8 Peer coaching card · 9 Pitch order and reviewers ·
10 Report instructions · 11 Model presentation for the pitch

---

## 1. Timeline

The schedule you asked for (4-min pitches, 15-min pause, 15-min discussion) needs **2 h 15**:

| Time | Block | Slides | Notes |
|---|---|---|---|
| 0:00–0:10 | Briefing | 1–8 | Groups already seated by subject, roles given on arrival |
| 0:10–0:55 | Group work (45 min) | 9 | Decisions 1–5 on the decision card |
| 0:35 | **Inject**: the defect | 10 | Inject card handed to every group; decision 6 added |
| 0:55 | Decision cards handed in | — | The assistant looks them up in the model during the pitches |
| 0:55–1:45 | **10 pitches × 4 min** + 1 min after each for the 3 reviewing groups to finish their card | 11–12 | Order alternates A and B (§9) |
| 1:45–2:00 | **Pause, 15 min** | 13 | Instructor and assistant collect the 30 cards, enter the scores, pick 3 coaching themes, prepare the results chart |
| 2:00–2:15 | **Discussion, 15 min** | 14–18 | Results 5 min · reference answers and traps 5 min · coaching themes and report instructions 5 min |
| after | Cards returned to the groups; report due one week later | — | |

**Two-hour version:** send the participant sheet and rule card the day before, brief in 5 min, and work for 35 min
(inject at 0:25). 5 + 35 + 50 + 15 + 15 = 120 min.

---

## 2. Slides — instructor deck

Built: `06_exercises/aero/slides/06_ae_aero_exercise.pptx` (19 editable slides, course style; generator
`06_ae_aero_exercise_build.py`). Speaker notes are the run script (clock time, what to say, what to do). In this
public version the reference-answer and trap slides (15–17) are left to fill; a private version with the answers is
built with `--answers` from a file kept outside the repo (see the instructor sheet). The plan below was the starting point;
the deck adds a cover with the disclaimer, a split of the reference answers per subject, and an editable results chart.

Plan (about 18 slides, as first proposed)

| # | Slide | Content |
|---|---|---|
| 1 | Cover | "One AM centre under the authority's rules" |
| 2 | The afternoon in one slide | Timeline above, with the three outputs: decision card, pitch, report |
| 3 | Two companies, one question | A: Ardent Aero brings a printed bracket to an aircraft · B: Atelier Orion brings an additive repair to engines. Same question: what first, with whom, how to get it approved |
| 4 | Your four roles | Technology and operations · Law and regulation · Economics and contracts · Risk, safety and public affairs |
| 5 | The authority's rules (rule card) | Classes A–D by consequence of failure; machine and powder frozen once approved; someone must hold the design approval; anomalies beyond the limits go to the material review board |
| 6 | Five decisions | Decision card, empty |
| 7 | How results are computed | Money starts only after approval: margin × (36 − months)/12; three futures announced: plan 40 %, half volume 30 %, more tests 30 %. "We judge your decision, not your luck" |
| 8 | Marks and coaching | 30 % peer cards (median of 3), 60 % report, 10 % quality of the coaching you give; Keep / Try / Ask |
| 9 | Work: timer | 45:00 · roles · "hand in the decision card at 0:55" |
| 10 | INJECT | CT scan finds lack-of-fusion porosity in parts from one machine; some are already delivered |
| 11 | Pitch order and reviewers | Table of §9 |
| 12 | Pitch timer | 4:00, then 1:00 for reviewers |
| 13 | Pause | 15:00 |
| 14 | Results | Ten groups on one chart: expected value vs regret, gates marked (filled live) |
| 15 | Three reference answers per subject | Best if the plan comes true · best on average · most robust (filled from the instructor sheet) |
| 16 | The traps and where they come from | Filled from the instructor sheet, each trap linked to its slide in the aviation, repair and risk decks |
| 17 | What the coaching said | Three themes from the 30 cards |
| 18 | Your report | Structure, deadline, rubric |

---

## 3. Participant sheet — Subject A: Ardent Aero (groups 1–5)

**Situation.** Ardent Aero (fictional) designs and makes equipment for an aircraft maker and holds the design
approval for its own parts. It wants its first printed metal part in service within **36 months**. The board asks
your group for a recommendation.

**Candidate parts**

| | Cabin bracket family | Consolidated structural bracket | Wait one year |
|---|---|---|---|
| Class (rule card) | C — minor effect if it fails | B — major effect if it fails (secondary structure) | — |
| What AM brings | Lead time, no tooling | 8 machined parts become 1 printed part, lighter | Learn from others |
| Margin per year, if the plan holds | €2.0 M | €8.0 M | €0 within the horizon |
| Margin per year, if volume halves | €1.0 M | €4.0 M | €0 |
| Months to approval (part by part) | 9 | 20 | — |
| Cost of approval tests | €0.5 M | €3.0 M | — |

Money is earned only after approval: **margin × (36 − months to approval) / 12.**

**Who makes the part**

| | In-house chain | Design-and-build partner | Build-to-print bureau |
|---|---|---|---|
| Who designs | Ardent | the partner, to Ardent's requirements | nobody: the bureau prints the existing drawing |
| Share of the margin Ardent keeps | 100 % | 50 % | 80 % for the cabin bracket; **30 %** for the structural bracket (no consolidation) |
| Months to approval | as above | 3 months faster | 2 months slower (the bureau's process must be approved) |
| Share of the test cost Ardent pays | 100 % | 40 % | 80 % |
| Machine to buy | yes (decision 4) | no | no |

**How to get approval**

| | Part by part | Process approval first | Step by step (C, then B) |
|---|---|---|---|
| What it means | each part approved on its own | approve the process once; later parts are cheap | approve a cabin part first, then the structural bracket |
| Extra cost now | — | €1.5 M | — |
| Extra months on the first part | — | +3 | +5 on the structural bracket |
| Value of later parts within 36 months (plan / half volume / more tests) | — | structural bracket: in-house 6.0 / 3.0 / 4.5; partner 2.4 / 1.2 / 1.8; bureau 1.6 / 0.8 / 1.2 (€M). Cabin bracket: 30 % of these | 1.0 / 0.5 / 1.0 (€M), from the cabin parts made on the way |
| If the authority asks for more tests | full delay (rule card) | full delay | only +3 months on the structural bracket |

**Machine (only for the in-house chain)**

| | Western machine, already qualified in aerospace | Chinese large-format machine |
|---|---|---|
| Price | €3.0 M | €1.8 M |
| Machine qualification needed | no | yes: structural bracket +10 months and +€1.5 M; cabin bracket +3 months and +€0.3 M |

**Records**: per build (no cost) or per part — machine, powder lot, reuse cycle, monitoring data (€0.4 M).

**Three possible futures** (announced probabilities): the plan holds (40 %); volume halves (30 %); the authority
asks for more tests (30 %): structural bracket +12 months, cabin bracket +3 months.

---

## 4. Participant sheet — Subject B: Atelier Orion (groups 6–10)

**Situation.** Atelier Orion (fictional) is an independent engine repair shop, approved to perform repairs
(Part-145-type approval in the case), working for several airlines. It does not hold the engines' type
certificates. It wants its first additive repair in service within **36 months**.

**Candidate repairs**

| | Functional repair of gearbox housings (cold spray) | Blade-tip repair (DED) | Structural repair of housings (cold spray) |
|---|---|---|---|
| Class (rule card, in this case) | D — no safety effect: restores corrosion protection, the housing carries the loads | B — major | B — major; no public standard yet for structural cold spray |
| Margin per year, if the plan holds | €1.5 M | €7.0 M | €9.0 M |
| Margin per year, if volume halves (fewer shop visits) | €0.9 M | €3.5 M | €4.5 M |
| Months to approval (part by part) | 8 | 18 | 40 |
| Cost of approval tests | €0.4 M | €2.5 M | €3.5 M |

Money is earned only after approval: **margin × (36 − months to approval) / 12.**

**Who holds the design approval of the repair** (rule card: no repair without a design approval holder)

| | Own design approval | Licence from the engine maker (OEM) | OEM repair network |
|---|---|---|---|
| Who designs and approves | Orion's own design office (needs its own approval; no OEM data: reverse engineering) | the OEM designs and approves; Orion performs | the OEM does the repair; Orion only handles the work for its airlines |
| Share of the margin Orion keeps | 100 % | 60 % (royalty) | 20 % |
| Months to approval | 4 months slower | as above | 2 months faster |
| Share of the test cost Orion pays | 140 % (extra tests) | 50 % | 0 % |
| Machine to buy | yes (decision 4) | yes (decision 4) | no |

**How to get approval**

| | Part by part | Process approval first | Step by step (D, then B) |
|---|---|---|---|
| Extra cost now | — | €1.2 M (not possible in the OEM network) | — |
| Extra months on the first repair | — | +3 | +4 on a class B repair |
| Value of later repairs within 36 months (plan / half / more tests) | — | 3.0 / 1.5 / 2.5 (€M) | 0.8 / 0.5 / 0.8 (€M) |
| If the authority asks for more tests | full delay | full delay | only +3 months on a class B repair |

**Machine (own approval or licence)**

| | Western machine, already qualified | Chinese machine |
|---|---|---|
| Price | €1.5 M | €0.8 M |
| Machine qualification needed | no | yes: +6 months and +€0.8 M |

**Records**: per build (no cost) or per part (€0.3 M).

**Three possible futures** (announced probabilities): the plan holds (40 %); volume halves (30 %); the authority
asks for more tests (30 %): blade tip +10 months, structural cold spray +12, functional repair +3.

---

## 5. Rule card of the authority desk (both subjects, simplified for the exercise)

1. **Classes by consequence of failure** (from EASA CM-S-008 Issue 04, Table 1, after ASTM F3572-22):
   A high (catastrophic or hazardous) · B medium (major) · C low (minor) · D negligible (no safety effect).
   The higher the class, the more data and time the approval needs. **Class A is not possible within 36 months.**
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

---

## 6. Decision card (one per group, handed in at 0:55)

Group no. … · Subject A / B · Names and roles: …

| Decision | Our choice (tick one) | Why (one line) |
|---|---|---|
| 1. Which part / repair first? | ☐ … ☐ … ☐ … | |
| 2. Who makes it (A) / who holds the design approval (B)? | ☐ … ☐ … ☐ … | |
| 3. How to get approval? | ☐ part by part ☐ process first ☐ step by step | |
| 4. Which machine? (if we print ourselves) | ☐ Western qualified ☐ Chinese ☐ not applicable | |
| 5. Records? | ☐ per build ☐ per part | |
| 6. Defect (after the inject): who decides, and what we do | ☐ production ☐ review board + design holder — ☐ stop everything ☐ trace and isolate the lot ☐ continue with extra checks | |
| Forecast | Month of first approval: … · Value over 36 months if the plan holds: € … M | |

---

## 7. Inject card (handed out at 0:35)

> **Quality alert, month 14.** A CT scan of a part from machine M1 shows lack-of-fusion porosity beyond the limits
> of the approved design. Parts from the same machine have already been delivered. Decide **who decides**, and
> **what you do**:
> - **Stop everything**: quarantine all parts and stop all printing until the cause is found: €1.5 M.
> - **Trace and isolate the lot**: find and quarantine only the parts from the affected builds and powder lot:
>   €0.2 M with per-part records, €0.9 M with per-build records (whole builds must be quarantined).
> - **Continue with extra checks**: inspect the next parts more often, leave delivered parts in service:
>   €0.4 M — but see rule card §5 for class A and B.

---

## 8. Peer coaching card (each group writes 3, one per pitch it reviews)

Pitch of group … · Reviewed by group … · Subject A / B

**Scores** (circle one; 1 = missing, 2 = mentioned, 3 = argued, 4 = argued with the case data)

| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| a. Clear decision and argument | | | | |
| b. Safety and approval understood (class, who approves, the defect) | | | | |
| c. Money and contract logic (margin, months, who pays what) | | | | |
| d. All four roles heard | | | | |

**Keep** — one thing that convinced us: …

**Try** — one concrete change that would make the decision stronger ("If we were you, we would…"): …

**Ask** — one question the board would ask you: …

Write for the group that will read it in its report: specific, actionable, kind.

---

## 9. Pitch order and reviewers

Pitches alternate the subjects. Each pitch is reviewed by 3 groups (at least one from each subject); each group
writes 3 cards.

| Order | Pitch by | Reviewed by |
|---|---|---|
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

---

## 10. Report instructions (handed out with the cards)

**Two pages + the decision card and the three coaching cards in annex. Due one week after the session.**
1. **Decision** (½ page): the six choices and the forecast, as pitched.
2. **Argument** (½ page): one paragraph per role, using the case figures and the rule card.
3. **Response to coaching** (½ page): each "Try" and "Ask" received — *adopted* (what changed) or *not adopted*
   (why).
4. **What we learned** (½ page): one lesson from the discussion, and what you would decide now; say clearly what is
   hindsight (you know the outcome) and what is a better decision.

Marks: 30 % pitch (median of the three peer cards) · 60 % report (instructor) · 10 % quality of the coaching
cards your group wrote.

---

## 11. Model presentation for the pitch

`06_exercises/aero/slides/06_ae_aero_exercise_template.pptx` (editable PowerPoint, course style; built by
`06_ae_aero_exercise_template_build.py` next to it). Every group fills the same slides, so the reviewers find the same
information in the same place. Prompts in [brackets] are replaced; speaker notes say what each slide must do.

| Slide | Content | Time | Speakers | Peer card criterion |
|---|---|---|---|---|
| 1 Cover | Group, subject, four names and roles | — | — | — |
| 2 Reading guide | This table + three rules (point-stating titles, case figures, no extra slides) — delete before pitching | — | — | — |
| 3 Decision | Title = the decision in one sentence; table of the six choices with one line of "why" | 0:30 | unit head | a |
| 4 Safety and approval | Law and regulation card · Risk and safety card · gate check box | 1:00 | law, risk | b, d |
| 5 Money and delivery | Table: month of approval and value in the three futures · Economics card · Technology card | 1:00 | economics, technology | c, d |
| 6 The defect | Who decided · what we did · what it cost · who we informed | 0:30 | risk | b |
| 7 Change our mind | Forecast (month, value at plan) in big numbers · risk we accept · trigger to revisit · closing sentence | 0:30 | unit head | a |
| 8 Annex | Calculation table, not presented; goes with the report | — | — | — |

Without laptops: the same five boxes (slides 3–7) on one A3 sheet or a flip chart.
