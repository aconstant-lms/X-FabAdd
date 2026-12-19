---
title: "06_ae — Aero exercise: one AM centre under the authority's rules"
subtitle: "Instructor guide · holds the answers · do not hand out before the session"
---

EXED Polytechnique — Additive Manufacturing — 06 Exercises, Andrei Constantinescu 2027

**All companies, parts and figures are fictional and illustrative. Rules simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise.**

## 0. The exercise at a glance

| | |
|-------------|------------------------------------|
| Aim | Decide how to bring a first metal AM part or repair into service under the authority's rules, pitch it, coach others, and answer the coaching in a report. The morning (polymer 2022 → 2026, chapter 02) trains forecasting; this exercise trains organising: who designs, who approves, what to do when a defect appears. |
| Chapters used | 02 metal technologies (processes, machines, powder, defects); 04 aviation (supplier models, Norsk, FRCE, Catalyst — 04_av slides 17, 27, 43, 46–49), repair (approval chain, business models, maturity — 04_rp slides 20–30), risk (classes of parts — 04_risk slides 7, 11) |
| Audience | Mixed executive group (lawyers, economists, doctors, politicians, a few engineers): 10 groups of 4 |
| Duration | 2 h 15 (2 h if the student handout is sent the day before) + report one week later |
| Subjects | A Ardent Aero (groups 1–5): first printed bracket · B Atelier Orion (groups 6–10): first additive repair, independent shop |
| Deliverables | Decision card (0:55) · 4-minute pitch on the template · 3 coaching cards per group · 2-page report with the response to coaching |
| Marks | 30 % pitch (median of 3 peer cards) · 60 % report (instructor) · 10 % quality of the coaching given |
| Files | Class deck `slides/06_ae_aero_exercise.pptx` (answer slides blank) · instructor deck `slides/06_ae_aero_exercise_instructor.pptx` · template `slides/06_ae_aero_exercise_template.pptx` · student handout `06_ae_aero_exercise_student.docx` · case texts `06_ae_case_ardent_aero_student.docx`, `06_ae_case_atelier_orion_student.docx` · model and tables `tables/06_ae_*` |


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1. Timeline


With 4-minute pitches, a 15-minute pause and a 15-minute discussion the exercise needs **2 h 15**:

| Time | Block | Slides | Notes |
|-------------|------------------------------------|-------------|------------------------------------|
| 0:00–0:13 | Briefing | 1–11 | Groups already seated by subject, roles given on arrival; case texts read beforehand |
| 0:13–0:55 | Group work (42 min) | 12 | Decisions 1–5 on the decision card |
| 0:35 | **Inject**: the defect | 13 | Inject card handed to every group; decision 6 added |
| 0:55 | Decision cards handed in | — | The assistant looks them up in the model during the pitches |
| 0:55–1:45 | **10 pitches × 4 min** + 1 min after each for the 3 reviewing groups to finish their card | 14–15 | Order alternates A and B (student handout, pitch order) |
| 1:45–2:00 | **Pause, 15 min** | 16 | Instructor and assistant collect the 30 cards, enter the scores, pick 3 coaching themes, prepare the results chart |
| 2:00–2:15 | **Discussion, 15 min** | 17–22 | Results 5 min · reference answers and traps 5 min · coaching themes and report instructions 5 min |
| after | Cards returned to the groups; report due one week later | — | |

**Two-hour version:** send the case texts, participant sheet and rule card the day before, brief in 5 min (slides 2, 3, 5, 8, 9, 11; the approval, traceability and worked-example slides are in the student handout's background), and work for 35 min (inject at 0:25). 5 + 35 + 50 + 15 + 15 = 120 min.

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
| 0:00–0:13 | Briefing (slides 1–11: subjects, roles, rule card with the two letter systems, approval, traceability, decision card, scoring, worked example, marks). Stress: fictional figures, simplified rules, "we judge the decision" | Hands out sheets and rule cards; checks each group has four roles |
| 0:13–0:55 | Authority desk: answers written questions only from the rule card (same answer to every group asking the same) | Timekeeper |
| 0:35 | Inject card to all groups at once | |
| 0:55 | Collect decision cards | Looks up the ten cards in `tables/06_ae_scores_ardent_aero.csv` / `06_ae_scores_atelier_orion.csv`; checks the compliance gate by hand; fills the results chart |
| 0:55–1:45 | Chairs pitches; notes one strength and one point per group for the report mark | Timer 4:00 + 1:00; makes sure the three reviewing groups write |
| 1:45–2:00 | Reads the 30 cards: picks three coaching themes (one praise, two improvements), spots outlier scores | Types scores: median of the three cards per group; marks cards that are not specific |
| 2:00–2:15 | Results (5 min) → references and traps (5 min) → coaching themes and report (5 min) | Returns the cards to each group |

Debrief questions: Who was closest to "best if the plan holds", and why did it fail in two futures? What did the
groups that chose a partner or a licence give away, and what did they get? Who decided the defect, and how fast?
Which coaching comment would you most like to receive?

## 7. Marks

- **Pitch (30 %)**: for each group, the median over its three cards of the card total (4 criteria × 1–4, so 4–16),
  converted to 20. Instructor may set aside a card that is clearly out of line (say so to the group).
- **Report (60 %)**, rubric 0–4 per line, 24 points → 20:
  1. Decision quality against the model: gates passed; EV and regret against the references of its subject
     (compare within the subject: values in A and B are not on the same scale).
  2. Argument: uses the case figures and the rule card; all four roles.
  3. Regulation and risk understood: class, frozen recipe, design approval holder, review board.
  4. **Response to coaching**: each Try and Ask handled, reasons given when not adopted.
  5. Lessons: honest separation of hindsight and better decision.
  6. Clarity and length (two pages).
- **Coaching given (10 %)**, 0–4 per card written, averaged: specific to the pitch, actionable, kind, scores
  consistent with the comments.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8. Critique of the design (and the fixes chosen)

1. **Time.** 10 pitches × 4 min + changeovers = 50 min; with a 15-min pause and 15-min discussion, the whole
   exercise is 2 h 15. Fix: send sheets the day before for the 2-hour version.
2. **Attention.** Fifty minutes of pitches is long and five pitches per subject repeat each other. Fixes: alternate
   subjects; fixed pitch format ending on "what would change our mind"; only three groups write per pitch, the
   others listen for the debrief.
3. **The pause is busy.** Thirty cards and ten decision cards in 15 minutes is too much for one person: an assistant
   is needed, decision cards are handed in before the pitches, and scores are typed during the pitches if possible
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

## 9. To check before use

- **Two letter systems** (class deck slide 5, student handout background): the repair deck (04_rp slides 20, 23) labels Airbus functional cold-spray repairs "class B" in Airbus's own scheme (A cosmetic, B functional, C.1–C.3 structural). On the rule card that repair is class D. Say it in the briefing: a group that reads "B" may wrongly think "continue with extra checks" fails the gate for subject B's functional repair.
- The review-board rule (rule 4) is on 04_rp slide 28 only in the speaker notes; the rule card states it in full.

- Rule card wording against EASA CM-S-008 Issue 04 and FAA AC 33.15-3 (kept "simplified for the exercise").
- Class B for the blade-tip repair is an assumption of the case, not a statement about real blade-tip repairs.
- Re-run `tables/06_ae_model.py` after any change to the case figures and update §3–4 (and rebuild the instructor deck).

## 10. Rebuilding the material

- Case figures and answers: edit `tables/06_ae_model.py`, run it; it rewrites every `tables/06_ae_*.csv`.
- Decks: `python 06_exercises/aero/slides/06_ae_aero_exercise_build.py` (class deck) and `--instructor` (answers from the CSVs); template: `06_ae_aero_exercise_template_build.py`; then `python tools/xfab.py restyle DECK` twice and `sync DECK --check`.
- This guide and the student handout: edit the `.md` next to the `.docx` and convert with pandoc (`06_ae_reference.docx` holds the course fonts).
- Slide 17 of the decks: type each group's average value and regret in the table and in the chart (right-click › Edit Data).
