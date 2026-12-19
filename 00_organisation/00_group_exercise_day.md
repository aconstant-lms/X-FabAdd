# Group exercise day: forecasting in the morning, organising in the afternoon

> **Moved (19 Dec 2026):** this exercise now lives in `06_exercises/aero/` (code `ae`): class deck, instructor deck, pitch template, student and instructor handouts, model and tables. This file is kept as design history.

EXED Polytechnique — Additive Manufacturing, by Andrei Constantinescu 2027.
Proposal of 29 November 2026 (prospective, nothing built yet). For Andrei to choose and adjust.

Audience: executive master, technology major (see `claude/am-course-assessment.md` in the claude.ai project).
Assumption to confirm: 20–30 participants, one room plus wall space, about 7 hours of contact time.

---

## 1. Idea of the day

The two exercises answer two questions a technology leader faces, in that order:

| | Morning | Afternoon |
|---|---|---|
| Question | **Which technology will be ready, and when?** | **How do we organise to use it safely and profitably?** |
| Material | Polymers (chapter 02, existing exercise "Polymer AM 2022 → 2026") | Metals (chapter 02) + aviation, repair, space, risk (chapter 04) |
| Skill trained | Forecasting: maturity index, bets, Brier score | Organising: roles, shared resources, qualification, crisis, board decision |
| Unit of work | Team studies outside companies | Team **is** a business unit of one company |
| Output | Bets and a maturity wall | A programme plan, a crisis response and a board decision |

Thread between the two: the polymer debrief ends on Takeuchi & Nonaka (1986), overlapping phases and
self-organising teams. The afternoon puts the same teams inside one organisation and tests that idea on
metal parts, where a wrong part can hurt people (risk deck, classes of parts).

**Same teams all day.** Morning teams keep their names and roles; the afternoon gives each team a business unit.

---

## 2. Subjects proposed for the afternoon

Five candidate subjects. Each draws on existing decks, so little new content is needed.

### S1. "One plant, three business units" — recommended core
A fictional company with an aviation unit, a repair (MRO) unit and a space unit shares **one metal AM
centre** and **one budget**. Each unit brings a candidate part; together they must agree on the machine
fleet, the powder contracts, the qualification staff and the way the AM centre is organised.
- Uses: aviation (applications, qualified machine fleets), repair (DED, cold spray, repair qualification),
  space (make-or-buy ladder, cadence risk), metal deck part 7 (powders, machine prices, China), risk deck
  (classes A–D, consequence of failure).
- Why it fits: it is an organisation exercise by construction — competing priorities, shared assets,
  governance, not only a technical choice.

### S2. "The undetectable defect" — crisis inject (risk deck)
Mid-afternoon, a fictional quality alert hits the AM centre: porosity found by CT in parts from one machine,
or one powder lot out of oxygen specification after many reuse cycles. Teams must trace what is affected,
decide ground / inspect / continue, and say who informs whom (customer, authority, press).
- Uses: risk deck part 3 (Sioux City, Qantas 32, Eschede: one hidden defect, many consequences; lessons on
  undetectable defects), metal deck part 6 (defects, fatigue) and powder reuse.
- Why it fits: the best way to show that traceability and the digital thread are organisation questions.
  Works as a 20–25 min inject inside S1, not as a separate exercise.

### S3. "Repair instead of replace" — repair-led alternative
An operator (airline, navy or rail) faces long lead times or obsolete parts: new casting, machined
replacement, DED repair, cold-spray repair or a digital warehouse. Teams choose a route per part family and
a qualification path for repairs.
- Uses: repair deck, metal supply redistribution items (DED machines, scrap-to-powder), the existing
  Deutsche Bahn workshop (`04_industries/rail/04_rl_db_workshop.md`).
- Fallback if the room has few aerospace profiles; can also be the repair unit's case inside S1.

### S4. "Boreal Launch scales up" — space-led alternative
Extends space exercise 2 (Boreal Launch, make-or-buy) to the whole organisation: in-house line vs bureau,
large-format LPBF vs several mid-size machines, cadence at plan and at half plan, then a pre-mortem.
- Uses: space deck parts 2–3 and exercises 2–3 as they are.
- Risk: overlaps with the space workshop if both are taught; better as the space unit's case inside S1.

### S5. "Western or Chinese machines?" — sourcing and sovereignty debate
A structured debate: buy cheaper large-format Chinese LPBF or qualified Western machines, with powder
sourcing and export questions.
- Uses: metal deck part 7 (machine price vs build volume, tier estimates for Chinese machines, China
  shipments, powder makers).
- Short (30 min) and lively; good as one decision inside S1 rather than a full afternoon.

**Proposal:** S1 as the frame, with S2 as the inject, and S3, S4, S5 feeding the three units' cases and one
shared decision. One afternoon, one story, every chapter-04 deck used.

---

## 3. The company (S1), sketch

Fictional company, name to choose (all names, parts and figures fictional and marked "illustrative").

| Unit | Candidate part (example) | Class of part (risk deck) | Likely processes | Main tension |
|---|---|---|---|---|
| Aviation | Titanium bracket or fuel-system part, LPBF, a few thousand per year | B (or A if primary structure) | LPBF; plasma-wire DED for large Ti | Qualification time vs entry into service date |
| Repair (MRO) | Blade-tip or housing repair, a few hundred per year | B–C | Powder DED, hybrid DED + milling, cold spray | Repair approval; variable incoming parts |
| Space | Thrust chamber for an expendable small launcher, tens per year | A for the mission, no humans on board | Large-format LPBF (copper, nickel alloys) | Cadence uncertainty; large machine needed |
| Optional 4th: Rail / industrial | Obsolete spare parts, low volume, many references | C–D | LPBF, binder jetting, WAAM, polymer | Many parts, little revenue per part |

Shared AM centre: budget for a limited number of machines (e.g. one large-format LPBF *or* two mid-size LPBF
+ one DED cell), one powder contract per alloy family, a fixed number of quality engineers, one CT scanner.
Figures to be built from the metal deck tables (`02_technologies/tables/`): machine prices, powder prices,
machine hour, and marked illustrative.

### Roles inside each team (5–6 people)
- **Unit head** — owns the pitch and the final choice.
- **Engineering / process** — process and machine choice, build rate, design for AM.
- **Quality and certification** — class of part, qualification plan, inspection, traceability.
- **Supply chain** — machines, powder (origin, reuse, price), make / partner / buy.
- **Finance** — cost over three years, at plan and at half plan (space deck lesson).
- **Risk officer** (6th person, or held by quality) — failure scenarios, the inject.

Two cross-team roles, played by the instructor or volunteers: **AM centre manager** (allocates machine
hours) and **CFO** (holds the budget). A guest from industry can chair the board.

---

## 4. Proposed run of the day

### Morning — polymers, forecasting (existing material)
As in the polymer instructor guide (claude.ai doc, see `claude/am-polymer-exercise-status.md`):

| Time | Block |
|---|---|
| 9:00–10:00 | Polymer lecture (deck parts 2–7: processes, prices, box, clocks, interface, physics, maturity index) |
| 10:00–10:15 | Teams formed for the day; roles given |
| 10:15–10:30 | Break |
| 10:30–12:15 | Exercise "Polymer AM 2022 → 2026": canvas, bets, research, wall, duels |
| 12:15–12:30 | Debrief: 2026 status, Brier scores, Takeuchi & Nonaka → "this afternoon you become one organisation" |

### Afternoon — metals, organising (new)

| Time | Block | Content | Source decks |
|---|---|---|---|
| 13:30–14:20 | Metal essentials | Four processes, physics short, defects, machines, powders, prices, China, market | Metal deck parts 2, 6, 7 |
| 14:20–14:30 | Briefing | The company, the AM centre, the budget, the rules; case sheet per unit | New |
| 14:30–15:15 | **Round 1 — unit plan** | Each unit fills an A3 canvas: part and class, process and machine, powder, qualification path and time, cost at plan and half plan, make / partner / buy. Teams may reuse their morning maturity index for metal processes | Aviation, repair, space, risk |
| 15:15–15:30 | Break | | |
| 15:30–16:00 | **Round 2 — shared AM centre** | Units negotiate the machine fleet, machine hours, powder contracts and quality staff within the budget; choose how the AM centre is organised: central, embedded in units, or outsourced to a bureau. One sourcing decision: Western or Chinese large-format machine (S5) | Metal deck part 7, space make-or-buy ladder |
| 16:00–16:25 | **Inject — the defect** | Quality alert (S2). Each unit: which of its parts are affected, what it does now, who it informs, what it costs. The AM centre manager must also decide for the machine | Risk deck part 3 |
| 16:25–16:55 | **Board** | 3-minute pitch per unit + one joint proposal for the AM centre; board questions; decision on budget split and organisation model | Space deck board format |
| 16:55–17:20 | Debrief | What the organisation chose and why; link to the morning (maturity ≠ readiness to organise); pre-mortem "It is 2029, our AM centre was closed. Why?" (space exercise 3 format, 6 min); takeaways | Space deck, risk deck |
| 17:20–17:30 | Exit ticket | One decision to revisit, one question for your team, one person to call | Space deck close |

Short version (2 h 30 afternoon): skip the metal essentials if the metal lecture was given before, merge
rounds 1 and 2, keep the inject and a 20-min board.

---

## 5. Scoring and debrief
- **Board rubric** (to build, 12 points like the polymer canvas): part choice matches class of part;
  process and machine justified by physics and volume; qualification path and time realistic; supply risks
  named (powder, machine origin); cost robust at half plan; organisation model argued.
- **Inject score**: time to identify affected parts (traceability), quality of the decision, communication.
- **Link with the morning**: units that used the maturity index for metal processes vs those that did not.
- Takeaways to aim for: the class of part decides the pace; qualification is the long pole and an
  organisational project; one shared AM centre needs a clear owner and rules for machine hours; traceability
  is decided before the defect, not after; choose the plan that survives half the volume.

---

## 6. Materials to build (if Andrei chooses S1 + S2)
1. Case sheets: company, AM centre, budget; one page per unit (part, volumes, dates, constraints) —
   all figures illustrative, built from `02_technologies/tables/`.
2. A3 canvas for round 1; negotiation sheet for round 2 (machine hours, budget).
3. Inject cards (2–3 variants: machine porosity, powder lot, cracked repair) with timed follow-up messages.
4. Board rubric and inject score sheet.
5. Slides: a short claude.ai deck in the EXED Additive Manufacturing design system (mission, company,
   rounds, inject, board, debrief), exported as an editable `.pptx` (brief §3a). Probable folder:
   `02_technologies/` (metal exercise) or a new `04_industries/` topic — to decide.
6. Instructor guide (claude.ai doc) with the answer hints; answers stay out of the public repo.
7. Optional: the chapter 05 cost calculator (exercise A) as a tool for the finance roles.

## 7. Questions for Andrei
1. Hours available, and is the metal lecture given the same afternoon or earlier?
2. Number of participants and their industries (decides 3 or 4 units, and S1 vs S3).
3. One fictional company (proposed) or a real company setting (e.g. Deutsche Bahn for rail)?
4. Is a guest from industry available to chair the board?
5. Keep the space workshop separately? If yes, the space unit's case must not repeat Boreal Launch.

---

## 8. Two-hour version with a decision model (29 Nov 2026, 22:30)

Context (Andrei): 2 hours; metals and parts of aviation, repair and space already presented.
Problem with sections 2–4: free negotiation gives the instructor no clear way to analyse the results or say
which choice was best. The fix: **teams pick from a short menu, and a pre-computed model scores their choices.**

### 8.1 Principle: closed menus, open arguments
- Each choice is picked from a list of 3–4 options. Teams argue *why* in three lines on a decision card.
- Every combination of options can be computed in advance (a few hundred). The instructor then knows the
  reference answers before the session.
- The case figures are tuned (illustrative) so that three reference answers **differ**:
  1. **best if the plan comes true** (highest value at the planned volumes),
  2. **most robust** (least regret across the scenarios),
  3. **best expected value** with the announced probabilities.
  This is the Boreal Launch lesson ("optimal on paper, robust in practice"), applied to the whole company.
- Deliberate traps, each tied to a lecture: a cheap large machine that cannot be qualified in time for a
  class B aviation part; a large space machine that only pays at full cadence; skipping traceability, which
  looks cheap until the defect.

### 8.2 Decisions (menu, to be finalised)
| Step | Who | Options (examples) |
|---|---|---|
| D1 Route per unit | each unit | aviation: in-house LPBF / qualified supplier / delay one year; repair: powder DED / hybrid DED + milling / cold spray / buy new parts; space: large-format LPBF in-house / bureau / several mid-size machines |
| D2 Machine fleet of the AM centre | all units together | F1 one large-format LPBF · F2 two mid-size LPBF + one DED cell · F3 one Western + one Chinese large-format · F4 bureau only, no machines |
| D3 Organisation | all units | central AM centre · embedded in units · outsourced |
| D4 Traceability | all units | basic (per build) · full digital thread (per part: machine, powder lot, reuse cycle, monitoring data) |
| D5 Forecast | each unit | predicted cost and date of first qualified part (scored at the reveal, link to the morning's Brier score) |
| D6 Response to the defect | each unit | quarantine everything · trace and quarantine the affected lot · keep flying with extra inspection |

### 8.3 Scoring (objective, computed live)
1. **Safety gate:** a class A or B part with an unresolved defect left in service → the company fails,
   whatever its money result. Safety is a gate, not a weighted term (risk deck lesson).
2. **Value over three years** (€M, illustrative) at the revealed scenario, and the expected value over all scenarios.
3. **Time to the first qualified part** per unit, against the unit's deadline.
4. **Cost of the defect**: depends on D4 × D6. Full traceability lets "trace and quarantine" work;
   basic traceability makes it a gamble.
5. **Forecast accuracy** (D5): distance between predicted and computed figures.
6. **Argument quality**: 0–3 per decision card, small weight, instructor's judgement with a rubric.

**Judge the decision, not the luck:** the ranking uses expected value and regret; the revealed scenario is
used for the story only. That keeps a team that gambled and won from beating a team that decided well.

### 8.4 Run of the two hours
| Time | Block |
|---|---|
| 0:00–0:10 | Briefing: company, AM centre, menu, scoring rules (case sheets sent the day before) |
| 0:10–0:35 | Round 1: units choose D1 and D5 |
| 0:35–0:55 | Round 2: the company chooses D2, D3, D4 (one delegate per unit at the central table; others advise) |
| 0:55–1:10 | Inject: the defect; units choose D6 |
| 1:10–1:20 | Reveal: instructor enters the cards in the model, draws the scenario, shows results |
| 1:20–1:50 | Debrief: each team against the three reference answers; regret chart; the traps; what the organisation choice changed |
| 1:50–2:00 | Takeaways and exit ticket |

With several companies (two or three teams of units in parallel, same case), the debrief compares companies:
same data, different organisations, different results.

### 8.5 Instructor tools (answers out of the public repo)
- **Decision model** as a claude.ai spreadsheet: case data, all combinations enumerated, the three reference
  answers, a sheet to type each team's cards, results and regret chart on screen.
- Instructor guide (claude.ai doc): reference answers with the reasoning, the traps, debrief questions.
- In the repo: case sheets, cards, deck (editable `.pptx`, brief §3a) — no answers.

---

## 9. Recheck against the FAA–EASA material of the aviation, repair and risk decks (29 Nov 2026, 22:45)

Slides reread: aviation `supplier-models`, `supplier-chain`, `ex-787`, `ex-frce`, `ex-etihad`, `catalyst-2`,
`state-2026`; repair (claude.ai deck) `approval-chain`, `airbus-classes`, `repair-models`, `digital-chain`,
`state-2026`, `where-scale`; risk `cls-aviation`, `cls-space`. Regulatory texts named there: FAA AC 33.15-3
(2023), EASA CM-S-008 Issue 04 (Sept 2025), ASTM F3572-22, EASA Part 21 Subpart M, Part-145, FAA Order
8110.37, Part 43, CS-25 / AC 25.1309-1B, NASA NPR 8705.4A, 14 CFR 460.45.

### 9.1 What the decks say that the plan in §8 got wrong or left out
| Lesson in the decks | Where | Consequence for the exercise |
|---|---|---|
| **Key process variables are frozen.** A new machine, powder or parameter set means requalification (AC 33.15-3, CM-S-008) | aviation `supplier-models` | A "shared fleet" cannot move a qualified part freely between machines. Each part is qualified on one machine + powder + parameter set. Moving it, or changing powder supplier, costs a requalification. The fleet choice (D2) and the powder contract are **binding**, not a flexible pool |
| **Material and process specs are part of the approved design; the part maker is the material maker** (FAA, NIAR) | aviation `supplier-models` | The supplier model decides who carries the qualification. Replace "make / partner / buy" with the deck's **three supplier models**: in-house chain (GE), design-and-build partner (Divergent for GA-ASI), build-to-print. Build-to-print cannot consolidate parts |
| **Certification effort is proportionate to criticality**: part classes A–D (CM-S-008 Table 1, from ASTM F3572-22) | risk `cls-aviation`, repair `airbus-classes` | Use the four classes formally in the model: qualification time and cost per class. Class A is out of reach within the exercise horizon |
| **Climb the classes one step at a time**: Airbus DS cold-spray repairs are class D today, then C, B, A, each step needing a stricter quality level and data | repair `airbus-classes` | New option "start at class D and climb" vs "go straight to class B". The same lesson as the space make-or-buy ladder ("climb, do not jump") |
| **Process approval as an investment**: Norsk Titanium parts approved one by one until the process is approved, then new parts need no individual certification. Each FRCE part needed its own qualification (three parts in under six months) | aviation `ex-787`, `ex-frce` | New decision: qualify **part by part** or invest first in **process qualification** (expensive up front, cheap for later parts). The model can show the break-even in number of parts |
| **Time scale**: Catalyst certified about ten years after launch, with more than 20 new Part 33 requirements | aviation `catalyst-2` | Qualification is the long pole: the dates in the case must respect it; a unit that plans a new engine part in two years is unrealistic |
| **No generic approval for a repair.** TC holder → design organisation (EASA DOA, Part 21 Subpart M; FAA DER / ODA, Order 8110.37) qualifies the process and approves each repair → CVE validates test plans → Part-145 shop performs → operator applies | repair `approval-chain` | The repair unit must say **who holds the design approval**: the OEM's network, its own DOA as an independent MRO (partial data, reverse engineering), or a military depot (repair deck `repair-models`) |
| **Who gains from repair depends on the contract**: under flight-hour or uptime deals the OEM gains from repairing; selling parts, repairs cut into new-part sales | repair `repair-models` | Contract model becomes a case parameter for the repair unit; it changes which option is best |
| **Anomalies (porosity, lack of fusion) are acceptable only within the type-design limits; beyond, they are defects for the material review board (MRB)** | repair `approval-chain` notes | The inject must be routed: production does not decide alone; the MRB and the design holder decide; the TC holder issues the continued-airworthiness instructions. Routing becomes a scored item |
| **Repair maturity**: blade-tip DED routine (10 M+ blades), P&W rolling out GTF case repair; structural cold spray still in test, no public standards; ~10 % penetration (Optomec, 2022) | repair `state-2026`, `where-scale` | Structural cold-spray repair is a trap if chosen for class B within the horizon; class D functional repair is safe but small |
| **Space is regulated differently**: risk accepted per mission; FAA licenses launches for public safety; no occupant safety level certified (14 CFR 460.45); payload classes A–D (NPR 8705.4A) pair a class A payload with a launcher with a long record | risk `cls-space` | The space unit is not gated by a part certificate but by **customers**: a launch failure costs the manifest (space deck: a first success keeps doors open). Different gate, same organisation |

### 9.2 Revised exercise: "One AM centre under the authority's rules"
Same frame (one fictional company, aviation / repair / space units, one metal AM centre, two hours, closed
menus, pre-computed model). Three changes:

1. **The instructor plays the authority** (an "EASA / FAA desk", fictional and simplified) and, for space, the
   customers' insurer. The desk applies a **published rule card** handed out at the start:
   - qualification time and cost per part class (D, C, B; A not available in the horizon);
   - first part on a new process pays process qualification; with process approval, later parts pay less;
   - any change of machine, powder supplier or parameter set on a qualified part = requalification;
   - a repair needs a design approval holder; an MRO without design data pays extra tests (reverse engineering);
   - anomalies beyond the type-design limits go to the MRB; production cannot release them.
   Because the rules are published, every outcome is computable and explainable at the debrief.
2. **Roles inside each unit mirror the approval chain**: design organisation (design authority, DOA),
   production (process, machine, powder), quality / MRB, supply chain, finance. For the repair unit, the
   Part-145 shop replaces production. The unit head keeps the pitch.
3. **Decisions revised:**

| Step | Options |
|---|---|
| D1 Part and class, per unit | aviation: cabin or bracket part (C or D) / secondary-structure part (B) / delay. Repair: functional repair class D (e.g. corrosion protection) / DED blade-tip repair with OEM data (B) / structural cold-spray repair (C–B, trap). Space: printed chamber in-house / bureau / several mid-size machines |
| D2 Process, machine, powder | fixed for each qualified part (frozen variables); a Western qualified fleet machine or a cheaper Chinese large-format machine |
| D3 Supplier model | in-house chain · design-and-build partner · build-to-print |
| D4 Qualification strategy | part by part · process qualification first · class ladder (D → C → B) |
| D5 Traceability and monitoring | per build · per part (machine, powder lot, reuse cycle, melt-pool data) |
| D6 Forecast | cost and date of the first qualified part (scored at the reveal) |
| D7 Response to the defect | routing (who decides: production, MRB, design holder, TC holder) + action (quarantine all / trace and quarantine the lot / continue with inspection) |

### 9.3 Scoring, revised
1. **Two gates** (fail whatever the money): (a) safety — a class A or B part with an unresolved defect left in
   service; (b) compliance — a qualified part moved to another machine or powder without requalification, or a
   repair released without a design approval holder.
2. Value over three years (expected and at the revealed scenario) and regret, as in §8.
3. Time to the first qualified part, per unit, against its deadline.
4. Defect: correct routing (MRB → design holder → TC holder) + cost of the action (depends on D5).
5. Forecast accuracy (D6).
6. Argument quality 0–3 per card.

Expected reference answers to build into the figures (to check in the model):
- **Best if the plan comes true:** aviation goes to class B with process qualification first; a large machine.
- **Most robust:** class ladder (D → C → B), qualified Western machine for aviation, per-part traceability,
  repair through the OEM's design approval.
- **Trap answers:** Chinese machine for the aviation part (full machine qualification eats the saving); structural
  cold-spray repair for class B; build-to-print for a part whose value is consolidation; per-build traceability.

### 9.4 Run of the two hours (unchanged in time, new content)
| Time | Block |
|---|---|
| 0:00–0:10 | Briefing + rule card of the authority desk |
| 0:10–0:35 | Round 1: D1, D3, D4, D6 per unit; units may file one question at the authority desk |
| 0:35–0:55 | Round 2: D2 and D5 for the AM centre (machines and powder are now binding) |
| 0:55–1:10 | Inject: CT finds lack-of-fusion porosity on one machine; units choose D7 |
| 1:10–1:20 | Reveal: model results, gates, scenario |
| 1:20–1:50 | Debrief against the three reference answers; one slide per lesson from §9.1 |
| 1:50–2:00 | Takeaways and exit ticket |

### 9.5 To check before building
- The rule card simplifies CM-S-008 Issue 04 and AC 33.15-3: wording to check against the texts, and label it
  "simplified for the exercise".
- Exact EASA subpart for repair design approval (the deck says Part 21 Subpart M) and the FAA routes (DER / ODA,
  Order 8110.37; minor repairs Part 43): as in the repair deck; check against the regulations.
- Continued airworthiness and occurrence reporting steps in the inject: keep generic unless checked.

---

## 10. Mixed audience, 10 groups of 4, report and peer coaching (29 Nov 2026, 22:45)

Input (Andrei, 22:39–22:41): the public is very mixed — lawyers, economists, doctors, politicians, a few engineers.
**10 groups of 4.** Each group writes a **short report**. The mark = **peer review of the presentation during the
exercise + instructor mark of the report**, and the report must show the peer comments. The peer review should
work as **coaching**, not only as a mark.

Note: this differs from the "technology major" audience in `claude/am-course-assessment.md` and is closer to the
mixed group of `00_executive_day.md`. The exercise below is written for the mixed group.

### 10.1 What changes for a mixed audience
- **One case for all ten groups.** Every group is the same company's task force facing the same decision, so the
  model compares ten answers to the same question (the best debrief chart). Option: two cases (5 groups each,
  e.g. aviation part and repair) if more variety is wanted.
- **Fewer, plain-language decisions** (five instead of seven), each with 3 options written as business choices,
  no process jargon. The technical facts are in the case sheet, not in the options.
- **Roles by profession, one per person** (the group of 4 is mixed by the instructor):

| Role | Natural profile | Owns in the case |
|---|---|---|
| Operations and technology | engineer, or anyone at ease with it | which part, which route, what is realistic in time |
| Law and regulation | lawyer | who must approve, liability, design approval, the authority's rule card |
| Economics and contracts | economist, finance | cost, contracts (selling parts vs flight hours), supplier model |
| Risk, safety and public affairs | doctor, politician | class of part and consequence of failure (doctors know device classes), sovereignty (Chinese machine), communication when the defect appears |

- The **authority desk** (instructor) and the **rule card** stay: they suit lawyers and politicians, and they keep
  every outcome computable.

### 10.2 Decisions (plain language, to finalise)
1. **Which part first?** low-risk part (class D/C), medium-risk part (class B), or wait one year.
2. **Who makes it and holds the approval?** ourselves, a partner who designs and builds, or a supplier who only
   builds to our drawing.
3. **How to get approval?** part by part, approve the process first, or climb step by step (D → C → B).
4. **Which machine and powder?** qualified Western machine, cheaper Chinese machine, or no machine (bureau).
5. **What if a defect is found?** (inject at mid-work) who decides and what we do: stop everything, trace and
   isolate the lot, or continue with extra checks.
Plus a forecast: cost and date of the first approved part.

### 10.3 Run of the two hours
| Time | Block |
|---|---|
| 0:00–0:10 | Briefing: company, rule card, roles, how marks work, coaching card |
| 0:10–0:50 | Group work (40 min): decisions 1–4 and forecast on a decision card; one question may be filed at the authority desk |
| 0:30 | Inject during the work: the defect; decision 5 added (10 min inside the block) |
| 0:50–1:20 | **Pitches in two pods of 5 groups, in parallel** (two circles in the room; instructor in one, an assistant or volunteer timekeeper in the other). Per group: 3 min pitch + 2 min written coaching by the 4 other groups. 5 × 5 = 25 min + changeover |
| 1:20–1:45 | Reveal and debrief: ten decision cards in the model, gates, three reference answers, the traps; chart of the ten groups |
| 1:45–2:00 | Coaching cards handed to each group; report instructions; exit ticket |

Each group gives 4 coaching cards and receives 4.

### 10.4 Coaching card (peer review written as coaching)
One card per pitch, filled by the reviewing group together in 2 minutes. Scores are anchored, the words are
feed-forward.

| Part | Content |
|---|---|
| Scores 1–4 on four criteria | (a) clear decision and argument; (b) risks and approvals understood (class of part, who approves); (c) money and contract logic; (d) all four roles visible in the pitch |
| **Keep** | one thing that convinced us |
| **Try** | one concrete change that would make the decision stronger ("If we were you, we would…") |
| **Ask** | one question the board would ask you |
| Reviewing group | name (cards are not anonymous to the instructor; shown to the group without scores of individual reviewers if preferred) |

Anchors for the 1–4 scale given on the card (1 = missing, 2 = mentioned, 3 = argued, 4 = argued with the case data).
"Keep / Try / Ask" are the coaching vision: each comment points to the next version, the report.

### 10.5 The report (after the session)
Short: **2 pages + the decision card as annex**, due e.g. one week later. Structure:
1. **Decision** (half a page): the five choices and the forecast, as presented.
2. **Argument** (half a page): why, using the case data and the rule card; one paragraph per role.
3. **Response to coaching** (half a page): the four "Try" and "Ask" comments received, and for each:
   *adopted* (what changed) or *not adopted* (why). The four coaching cards go in the annex.
4. **What we learned** (half a page): one lesson from the debrief and what the group would decide now, saying
   clearly what is hindsight (outcome known) and what is a better decision.

### 10.6 Marks (weights to confirm)
| Component | Weight (proposal) | Who | How |
|---|---|---|---|
| Pitch, peer score | 30 % | the 4 reviewing groups | median of the four card totals (median limits friends and grudges); instructor may correct an outlier |
| Report | 60 % | instructor | rubric below |
| Quality of the coaching the group gave | 10 % | instructor | the 4 cards the group wrote: specific, actionable, kind (rewards good coaching; discourages "all 4s") |

Report rubric (instructor, 0–4 each): decision quality against the model (gates passed, robust vs trap choices,
judged on the decision not the luck); argument and use of the case data; regulation and risk understood;
**response to coaching** (each comment handled, reasons given); lessons and honest separation of hindsight; clarity
and length respected.

### 10.7 Materials to build (replaces §6 and §8.5)
1. Case sheet (2 pages, plain language) + rule card of the authority desk (1 page, "simplified for the exercise").
2. Decision card (one page, five choices + forecast).
3. Inject card.
4. Coaching card (A5, 40+ copies) and pod plan (which group in which pod, pitch order).
5. Decision model (claude.ai spreadsheet): ten cards in, gates, value, regret, three reference answers, chart of the
   ten groups; peer marks sheet (median, coaching mark) and report marks. Answers out of the public repo.
6. Report template (doc) and report rubric.
7. Short deck (editable `.pptx`, brief §3a): briefing, rule card, pod plan, debrief.
8. Instructor guide (doc): reference answers, traps, debrief questions, how to mark.

---

## 11. Draft pack (29 Nov 2026, 23:30)

Timeline, slide plan, participant sheets (two subjects, 5 groups each), rule card, decision, inject and peer coaching cards, pitch order and report instructions: `00_group_exercise_pack.md`. Instructor sheet and scoring model: private (claude.ai project), not in this repository.
