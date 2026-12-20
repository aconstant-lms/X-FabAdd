---
title: "06_ae — Aero exercise: one AM centre under the authority's rules"
subtitle: "Instructor guide · holds the answers · do not hand out before the session"
---

EXED Polytechnique — Additive Manufacturing — 06 Exercises, Andrei Constantinescu 2027

**All companies, parts and figures are fictional and illustrative. Rules simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise.**

## 0. The exercise at a glance

| | |
|-------------|------------------------------------|
| Aim | Session 1: find what can go wrong on a printed part or repair, plan how to check it, and build the small department that carries it. Session 2: decide how to bring the part into service under the authority's rules, present it, coach others, and answer the coaching in a report. The morning (polymer 2022 → 2026, chapter 02) trains forecasting; this exercise trains organising: who designs, who approves, what to do when a defect appears. |
| Chapters used | 02 metal technologies (defects slides 20, 21, 23, 24; machines, powder); 04 aviation (supplier models, Norsk, FRCE, Catalyst — 04_av slides 17, 27, 43, 46–49), repair (approval chain, business models, maturity — 04_rp slides 20–30), risk (classes of parts — 04_risk slides 7, 11) |
| Audience | Mixed executive group (lawyers, economists, doctors, politicians, a few engineers): 10 groups of 4 |
| Duration | Session 1: 2 h (technical) · Session 2: 2 h 15 (decision and presentations) · report one week later |
| Subjects | A Ardent Aero (groups 1–5): first printed bracket · B Atelier Orion (groups 6–10): first additive repair, independent shop |
| Deliverables | Technical file and department sheet (session 1) · decision card (session 2, 0:55) · **3–5 pre-formatted slides presented in 4 minutes**, judged in class with 3 coaching cards per group · **3-page report one week later** with the response to coaching |
| Marks | 30 % presentation (median of 3 peer cards) · 60 % report (instructor) · 10 % quality of the coaching given |
| Files | Class deck `slides/06_ae_aero_exercise.pptx` (two sessions, 33 slides; answer slides blank) · instructor deck `slides/06_ae_aero_exercise_instructor.pptx` · template `slides/06_ae_aero_exercise_template.pptx` · student handout `06_ae_aero_exercise_student.docx` · case texts `06_ae_case_ardent_aero_student.docx`, `06_ae_case_atelier_orion_student.docx` · model and tables `tables/06_ae_*` |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1. Timeline


**Session 1 (2 h):** see §1b. **Session 2 (2 h 15)** — with 4-minute presentations, a 15-minute pause and a 15-minute discussion:

| Time | Block | Slides | Notes |
|-------------|------------------------------------|-------------|------------------------------------|
| 0:00–0:10 | Briefing | 16–22 | Same groups and roles as session 1; approval, traceability, decision card, scoring, worked example, deliverables |
| 0:10–0:55 | Group work (45 min) | 23 | Decisions 1–5 on the decision card |
| 0:35 | **Inject**: the defect | 24 | Inject card handed to every group; decision 6 added |
| 0:55 | Decision cards handed in | — | The assistant looks them up in the model during the presentations |
| 0:55–1:45 | **10 presentations × 4 min** (3–5 slides) + 1 min after each for the 3 coaching groups to finish their card | 25–26 | Order alternates A and B (student handout, presentation order) |
| 1:45–2:00 | **Pause, 15 min** | 27 | Instructor and assistant collect the 30 cards, enter the scores, pick 3 coaching themes, prepare the results chart |
| 2:00–2:15 | **Discussion, 15 min** | 28–33 | Results 5 min · reference answers and traps 5 min · coaching themes and report instructions 5 min |
| after | Cards returned to the groups; report due one week later | — | |

**Two-hour version of session 2:** brief in 5 min (the approval, traceability and worked-example slides are in the student handout's background) and work for 35 min (inject at 0:25). 5 + 35 + 50 + 15 + 15 = 120 min.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1b. Session 1 — keys (what can go wrong, how to check, who carries it)

**Run (2 h):** 0:00–0:08 opening (class deck slides 1–6: sessions, subjects, roles, rule card, Part 1) · 0:08–0:28 round 1, top five defects (slides 7–8) · 0:28–0:55 round 2, inspection plan and open cards (slides 9–11) · 0:55–1:05 reveal (slide 12) · 1:05–1:15 break · 1:15–1:45 round 3, department (slides 13–14) · 1:45–2:00 debrief (slide 15). Cards and sheets: student handout, "Session 1". Data and checker: `tables/06_ae_technical.py` (`python 06_ae_technical.py B M2:all M4:all …` checks any plan).

### Round 1 — what a good top five looks like
- Class B structural bracket and blade tip: fatigue defects first (lack of fusion D1, crack at a support D5, rough surface D3; bond D10 for the repair), then the silent build- or lot-wide ones (powder D7, heat treatment D8, machine event D9). Trapped powder (D6) high when the part has channels.
- Class C cabin bracket: distortion (D4) and trapped powder; fatigue defects lower because a failure is minor — but say why.
- Weak answers rank by "how bad it sounds" without the class, or forget the build-wide defects that no inspection of the part itself shows.

### Round 2 — seeded batches (the answers)

**Batch card A** (Ardent Aero, 10 parts from 2 builds) — print 5, hand out at the reveal:

|Defect|Where|What|
|-------------|-------------|-------------|
|D1 Lack of fusion|part 3|lack of fusion under a down-skin, 0.4 mm|
|D5 Crack at a support|part 6|crack at a support, 2 mm long|
|D6 Powder trapped in a channel|part 8|powder left in the drain channel|
|D9 Machine event in one layer|build 2 (parts 6–10)|recoater streak at layer 812|
|D8 Wrong or missed heat treatment|furnace run 1 (parts 1–5)|heat treatment 40 °C too low|

**Batch card B** (Atelier Orion, 10 blades) — print 5, hand out at the reveal:

|Defect|Where|What|
|-------------|-------------|-------------|
|D10 Poor bond to the worn part|blade 4|deposit not bonded over 5 mm of the tip|
|D1 Lack of fusion|blade 7|lack of fusion between two beads|
|D7 Oxidised or over-reused powder|powder lot 2 (blades 6–10)|oxygen above the specification after reuse|
|D5 Crack at a support|blade 2|surface crack after machining|
|D9 Machine event in one layer|build 1 (blades 1–5)|nozzle clog for 20 s|

**Reveal rule (on the method cards):** a local defect (D1, D2, D5, D6, D10) is caught by a Y method on every part, or two different p methods on every part; a build- or lot-wide defect (D3, D4, D7, D8, D9) by one Y method anywhere (sampling, test bars, powder test) or two p. On a class B part every escape fails the safety gate; on a class C part escapes are accepted if the group said so in round 1.

**Reference plans and traps** (computed with the checker):

|Plan|€ / part|Caught|Escaped|
|-------------|-------------|-------------|-------------|
|A structural bracket (class B) — M2 all, M3 all, M5 build, M7 lot, M1 all, M6 all|505|5/5|—|
|A cabin bracket (class C) — M1 all, M2 sample, M5 build, M7 lot|155|2/5|D1 Lack of fusion, D5 Crack at a support, D6 Powder trapped in a channel|
|B blade tip (class B) — M2 all, M4 all, M3 all, M5 build, M7 lot, M6 all|545|5/5|—|
|Trap: CT on every part only (A) — M2 all|300|3/5|D5 Crack at a support, D8 Wrong or missed heat treatment|
|Trap: test bars and powder tests only (A) — M5 build, M7 lot|85|1/5|D1 Lack of fusion, D5 Crack at a support, D6 Powder trapped in a channel, D9 Machine event in one layer|
|Trap: CT by sampling + monitoring (B) — M2 sample, M6 all, M7 lot|60|2/5|D10 Poor bond to the worn part, D1 Lack of fusion, D5 Crack at a support|
|Open idea credited as screening: IR camera (p on D1, D2, D9) + ultrasound + penetrant + test bars + powder test (B) — IR all, M4 all, M3 all, M5 build, M7 lot|245|5/5|—|

Lessons to draw: CT on every part is not enough — the crack at a support starts at a rough surface (penetrant), and no NDT sees a wrong heat treatment (test bars); sampling finds build- and lot-wide defects, never the one bad part; the class sets the budget and the coverage.

### Open card — ruling guide for the authority desk
- **Not credited:** no argument for which defect it sees, or no way to prove it.
- **Credited as screening** (counts as p on the defects it can show, every part): an in-situ monitoring idea with a clear defect list, cost and a plan to compare it with CT. Example: infrared or optical monitoring of each layer → p on lack of fusion (D1), keyhole pores (D2), machine event (D9). With a second p method (ultrasound) it can replace CT on every part for D1 (see the open-idea row above).
- **Credited as acceptance** (Y): only with a correlation campaign against CT on a stated number of parts and a fixed machine and parameter set (frozen recipe). Ask for its cost and time; it belongs in the report.
- Real cases to quote: MTU Aero Engines uses EOS optical tomography (an sCMOS camera recording the heat emitted by the melting, layer by layer) on A320neo geared-turbofan borescope bosses; validated against radiography, CT and cross-sections, with a higher probability of detection, especially for incomplete fusion, it let MTU remove X-ray and CT inspection from the series production of those parts (EOS case study 'Optical Tomography Enables Considerable Savings in Quality Assurance', 02/2019). NASA Langley uses a high-speed near-infrared camera coaxial with the laser in its Configurable Architecture Additive Testbed to detect lack-of-fusion and near-surface keyhole porosity in Ti-6Al-4V layer by layer from the cool-down response, compared with X-ray CT (Zalameda, Hocker, Spaeth, Widener, SPIE Defense and Commercial Sensing / Thermosense, April 2025, NTRS 20250003510).
- Other open ideas to expect: design for inspection (no closed channels, CT-friendly walls), a shared CT with a neighbour or a regional lab, certified virgin powder only, a digital twin of the build, AI on the monitoring data. Judge the argument: what it sees, what it costs, how it is proved, whether the authority would accept it.

### Round 3 — department: what to look for
- **Coverage:** all twelve tasks owned; release (T8) and records (T10) not outsourced.
- **Independence:** release by the quality and airworthiness lead (R7) or the inspection specialist (R6), never by the process engineer or the operator — a group where the same person builds and releases fails the compliance gate.
- **Capacity:** CT on every part needs about one inspection specialist per 1 500 parts a year (blade tip 1 500 → one; structural bracket 400 → part-time or shared; cabin bracket 2 000 → not every part, which is fine for class C).
- **Budget:** people ≤ €600k a year (e.g. R1, R3, R4, R6, R7, R8 = €495k), equipment ≤ €1.5 M (in-house CT €900k eats most of it: outsource CT at low volume and accept 5 days per batch; buy E4 monitoring if M6 or an infrared open card is used).
- Good answers explain one trade-off: in-house CT (speed, capacity) against outsourcing (cash, days per batch).

## 2. How a group's result is computed

- Value over 36 months, per future = margin × share kept × (36 − months to approval)/12 + value of later
  parts (process first or step by step) − test cost − machine − records − cost of the defect.
- **Expected value (EV)** = 0.4 × plan + 0.3 × half volume + 0.3 × more tests.
- **Regret** = the largest gap, over the three futures, between the group's value and the best value any choice
  reached in that future. Low regret = robust.
- **Safety gate**: "continue with extra checks" on a class B part or repair = fail (value −99 in the tables).
- **Compliance gate** (not in the tables, checked by hand on the card): defect decided by production alone; or,
  in subject B, a repair with no design approval holder.
- In the tables the machine has no effect when nobody at the company prints (partner, bureau, OEM network).
- **Judge the decision, not the luck:** rank on EV and regret. The revealed future only makes the story.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3. Reference answers


#

## Subject A — Ardent Aero
| Reference | Choices | Plan | Half | More tests | EV | Regret |
|----------------------|------------------------------------|-------------|-------------|-------------|-------------|-------------|
| **Best if the plan holds** | structural bracket (B) · in-house · process first · Western · per part · trace and isolate | **6.57** | −0.77 | −2.93 | 1.52 | 5.80 |
| **Best on average** | structural bracket (B) · design-and-build partner · step by step · per part · trace and isolate | 3.87 | 1.03 | **2.87** | **2.72** | 2.70 |
| **Most robust** | structural bracket (B) · design-and-build partner · part by part · per part · trace and isolate | 4.53 | **1.37** | 0.53 | 2.38 | **2.34** |

Message: the big in-house bet wins only if everything goes to plan; sharing the approval with a partner who
knows the process is worth more than keeping the whole margin.

#

## Subject B — Atelier Orion
| Reference | Choices | Plan | Half | More tests | EV | Regret |
|----------------------|------------------------------------|-------------|-------------|-------------|-------------|-------------|
| **Best if the plan holds** | blade tip (B) · licence from the OEM · process first · Western · per part · trace and isolate | **3.80** | −0.33 | −0.20 | 1.36 | 2.02 |
| **Best on average** | blade tip (B) · OEM repair network · step by step · per part · trace and isolate | 2.17 | **0.93** | **1.82** | **1.69** | 1.63 |
| **Most robust** | blade tip (B) · licence from the OEM · step by step · Western · per part · trace and isolate | 2.45 | −0.30 | 1.40 | 1.31 | **1.35** |

Message: an independent shop without OEM data pays dearly for its own design approval; climbing step by step
protects against the authority asking for more tests.

#

## Always right in both subjects
Per-part records + "trace and isolate the lot", routed to the review board and the design approval holder.

## 4. Traps

| Trap | Subject | Values | Why (deck) |
|------------------------------------|-------------|--------------------|------------------------------------|
| Chinese machine for the class B bracket, in-house, part by part | A | −2.9 / −4.9 / −6.9 | machine qualification eats the saving (frozen recipe, AC 33.15-3, CM-S-008; 04_av slide 49) |
| Build-to-print for the structural bracket | A | −0.2 / −1.6 / −2.6 | no consolidation, so no value (04_av slide 49, supplier models) |
| Wait one year | A | 0 / 0 / 0 | safe, but last in the room at plan; no learning |
| Structural cold spray (class B), own design approval | B | −6.9 / −6.9 / −6.9 | 40 months: no approval within the horizon; no public standard (04_rp slides 20, 23, 30) |
| Blade tip with own design approval | B | 2.67 / −1.42 / −3.17 | reverse engineering and extra tests (04_rp slides 28–29) |
| Blade tip, licence, Chinese machine | B | 0.85 / −1.25 / −2.65 | machine qualification |
| "Continue" with a class B part or repair | A, B | gate | safety gate (04_risk slide 7) |
| Production decides the defect alone | A, B | gate | review board and design holder decide (04_rp slide 28) |

Safe but small: class C bracket with a partner, part by part: 1.50 / 0.25 / 1.25 · class D functional repair
through the OEM network: 0.35 / 0.05 / 0.28. A good answer for a group that argues risk first; it shows "climb the
ladder" without the second step.

Best value one option can reach (if the rest is chosen well), for quick feedback:

- A: part C 1.91 EV · part B 2.72 · wait 0 · in-house 1.52 · partner 2.72 · bureau 1.91 · stop everything 1.82 ·
  trace 2.72 · continue 1.91 (class C only).
- B: functional repair 0.94 · blade tip 1.69 · structural cold spray 0.21 · own approval 0.94 · licence 1.36 ·
  OEM network 1.69 · stop everything 0.69 · trace 1.69.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5. Inject card (print 10, hand out at 0:35)


> **Quality alert, month 14.** A CT scan of a part from machine M1 shows lack-of-fusion porosity beyond the limits
> of the approved design. Parts from the same machine have already been delivered. Decide **who decides**, and
> **what you do**:
>
> - **Stop everything**: quarantine all parts and stop all printing until the cause is found: €1.5 M.
> - **Trace and isolate the lot**: find and quarantine only the parts from the affected builds and powder lot:
>   €0.2 M with per-part records, €0.9 M with per-build records (whole builds must be quarantined).
> - **Continue with extra checks**: inspect the next parts more often, leave delivered parts in service:
>   €0.4 M — but see rule 5 of the rule card for class A and B.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6. Running the session

| Time | Instructor | Assistant |
|-------------|------------------------------------|------------------------------------|
| S2 0:00–0:10 | Briefing (slides 16–22: approval, traceability, decision card, scoring, worked example, deliverables and coaching card). Stress: fictional figures, simplified rules, "we judge the decision" | Hands out sheets and rule cards; checks each group has four roles |
| S2 0:10–0:55 | Authority desk: answers written questions only from the rule card (same answer to every group asking the same) | Timekeeper |
| 0:35 | Inject card to all groups at once | |
| 0:55 | Collect decision cards | Looks up the ten cards in `tables/06_ae_scores_ardent_aero.csv` / `06_ae_scores_atelier_orion.csv`; checks the compliance gate by hand; fills the results chart |
| 0:55–1:45 | Chairs presentations; notes one strength and one point per group for the report mark | Timer 4:00 + 1:00; makes sure the three reviewing groups write |
| 1:45–2:00 | Reads the 30 cards: picks three coaching themes (one praise, two improvements), spots outlier scores | Types scores: median of the three cards per group; marks cards that are not specific |
| 2:00–2:15 | Results (5 min) → references and traps (5 min) → coaching themes and report (5 min) | Returns the cards to each group |

Debrief questions: Who was closest to "best if the plan holds", and why did it fail in two futures? What did the
groups that chose a partner or a licence give away, and what did they get? Who decided the defect, and how fast?
Which coaching comment would you most like to receive?

## 7. Marks

- **Presentation (30 %)**: criteria a clear decision · b technical (what can go wrong, how we check) · c organisation (department, approval, independence) · d money and contracts. For each group, the median over its three cards of the card total (4 criteria × 1–4, so 4–16),
  converted to 20. Instructor may set aside a card that is clearly out of line (say so to the group).
- **Report (60 %)**, rubric 0–4 per line, 32 points → 20:
  1. Decision quality against the model: gates passed; EV and regret against the references of its subject
     (compare within the subject: values in A and B are not on the same scale).
  2. **Technical file**: top five defects justified by class and scope; inspection plan within budget; escapes at the reveal explained and fixed; own idea argued (what it sees, cost, proof, ruling).
  3. **Department**: all tasks owned, release independent, capacity and budget checked, one trade-off explained (in-house CT vs outsourcing).
  4. Argument: uses the case figures and the rule card; all four roles.
  5. Regulation and risk understood: class, frozen recipe, design approval holder, review board.
  6. **Response to coaching**: each Try and Ask handled, reasons given when not adopted.
  7. Lessons: honest separation of hindsight and better decision.
  8. Clarity and length (three pages).
- **Coaching given (10 %)**, 0–4 per card written, averaged: specific to the presentation, actionable, kind, scores
  consistent with the comments.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8. Critique of the design (and the fixes chosen)

0. **Two sessions** (2 h + 2 h 15). Session 1 can shrink to 1 h 30 by giving round 3 as homework (department sheet in the report), but the reveal and the open cards are the part participants remember.
1. **Time.** 10 presentations × 4 min + changeovers = 50 min; with a 15-min pause and 15-min discussion, the whole
   exercise is 2 h 15. Fix: send sheets the day before for the 2-hour version.
2. **Attention.** Fifty minutes of presentations is long and five presentations per subject repeat each other. Fixes: alternate
   subjects; fixed presentation format ending on "what would change our mind"; only three groups write per presentation, the
   others listen for the debrief.
3. **The pause is busy.** Thirty cards and ten decision cards in 15 minutes is too much for one person: an assistant
   is needed, decision cards are handed in before the presentations, and scores are typed during the presentations if possible
   (or collected through a simple form).
4. **15 minutes cannot give each group its comments.** The discussion gives patterns only; individual comments
   come in writing (the cards) and in the report mark.
5. **Peer marks are noisy.** Mixed audience, friends, reciprocity. Fixes: anchored scale; criteria about argument
   and understanding, not technical correctness (that is in the report mark); median of three; 10 % for the
   quality of the coaching given.
6. **Two subjects are not equal in value.** Compare and mark within each subject.
7. **Numbers will be challenged** ("unrealistic"). Say at the start that the figures are fictional and the rules
   simplified; the lessons are the structure (classes, frozen recipe, who approves, robustness), not the values.
8. **Non-engineers** may get lost in the tables. Fix: the technology role reads the tables to the group; the rule
   card is written in plain words; the board question is the same for all.
9. **Absent members.** A group of three merges risk and law.
10. **Model limits.** EV and regret come close in subject A (2.72 vs 2.38); a group can argue either. The ranking
    needs judgement, which is why the decision is only one of six report criteria.
11. **The detection matrix is simplified.** An NDT specialist in the room will say that CT resolution, ultrasound and penetrant depend on part, procedure and operator. Agree, and keep the rule: a defect counts as found only if a method sees it where it starts, on the parts where it can be.

## 9. To check before use

- **Two letter systems** (class deck slide 5, student handout background): the repair deck (04_rp slides 20, 23) labels Airbus functional cold-spray repairs "class B" in Airbus's own scheme (A cosmetic, B functional, C.1–C.3 structural). On the rule card that repair is class D. Say it in the briefing: a group that reads "B" may wrongly think "continue with extra checks" fails the gate for subject B's functional repair.
- The review-board rule (rule 4) is on 04_rp slide 28 only in the speaker notes; the rule card states it in full.

- Rule card wording against EASA CM-S-008 Issue 04 and FAA AC 33.15-3 (kept "simplified for the exercise").
- Class B for the blade-tip repair is an assumption of the case, not a statement about real blade-tip repairs.
- Re-run `tables/06_ae_model.py` after any change to the case figures and update §3–4 (and rebuild the instructor deck).

## 10. Rebuilding the material

- Case figures and answers: edit `tables/06_ae_model.py`, run it; it rewrites every `tables/06_ae_*.csv`.
- Session 1 cards and keys: edit `tables/06_ae_technical.py`, run it (rewrites `06_ae_defects`, `_methods`, `_batches`, `_roles`, `_equipment`, `_tasks`), then rebuild the decks and paste the new tables into the student handout and this guide.
- Decks: `python 06_exercises/aero/slides/06_ae_aero_exercise_build.py` (class deck) and `--instructor` (answers from the CSVs); template: `06_ae_aero_exercise_template_build.py`; then `python tools/xfab.py restyle DECK` twice and `sync DECK --check`.
- This guide and the student handout: edit the `.md` next to the `.docx` and convert with pandoc (`06_ae_reference.docx` holds the course fonts).
- Results slide (slide 28) of the decks: type each group's average value and regret in the table and in the chart (right-click › Edit Data).
