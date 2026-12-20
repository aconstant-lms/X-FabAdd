# Chapter 06 · Exercises across chapters

Exercises that combine several chapters (technologies, materials, industries, economics).
Exercises confined to one chapter stay in that chapter (`02_technologies/exercise/`,
`04_industries/rail/`, the space deck …).

One subfolder per exercise, each with `slides/`, `figures/` (+ `index.csv`), `tables/`, and a
two-letter code in every file name:

| Section | Code | Folder | Files |
|---|---|---|---|
| Aero exercise — “One AM centre under the authority's rules” (two sessions: technical — what can go wrong, how to check, who carries it — then decision; 10 groups of 4, two subjects, 3–5 slides in class with peer coaching, report one week later) | `ae` | `aero/` | `slides/06_ae_aero_exercise.pptx` (+ PDF; class deck, answer slides blank), `slides/06_ae_aero_exercise_instructor.pptx`, `slides/06_ae_aero_exercise_template.pptx` (pitch template for the groups), `06_ae_aero_exercise_student.docx`, case texts `06_ae_case_ardent_aero_student.docx` (groups 1–5) and `06_ae_case_atelier_orion_student.docx` (groups 6–10), `06_ae_aero_exercise_instructor.docx`, `tables/06_ae_*.csv` + `06_ae_model.py` |

Names: `06_<code>_<what>[_student|_instructor|_template].<ext>`; figures `06_ae_<what>.png`,
tables `06_ae_<what>.csv`. Figures from other chapters are linked where they are (alt text =
their repo path), not copied.

## Files with answers — do not hand to students before the session

`aero/`: `06_ae_aero_exercise_instructor.docx`, `slides/06_ae_aero_exercise_instructor.pptx`,
`tables/06_ae_reference_answers.csv`, `tables/06_ae_traps.csv`, `tables/06_ae_scores_ardent_aero.csv`,
`tables/06_ae_scores_atelier_orion.csv`, `tables/06_ae_model.py`, `tables/06_ae_batches.csv` and `tables/06_ae_technical.py` (session-1 seeded batches and checker). Students get the class deck, the student handout,
the two case texts (send them a few days before), the template, `tables/06_ae_case_parameters.csv` and the session-1 cards
(`06_ae_defects.csv`, `06_ae_methods.csv`, `06_ae_roles.csv`, `06_ae_equipment.csv`, `06_ae_tasks.csv`).

## Rebuilding (aero)

`python 06_exercises/aero/tables/06_ae_model.py` (decision tables) and `06_ae_technical.py` (session-1 cards and keys) → `slides/06_ae_aero_exercise_build.py` (class deck) and
`--instructor` → `slides/06_ae_aero_exercise_template_build.py` → `python tools/xfab.py restyle DECK` (twice) and
`sync DECK --check`. Handouts: edit the `.md` next to each `.docx`, then
`pandoc X.md -o X.docx --reference-doc=06_ae_reference.docx` (course fonts).
Figures are linked from chapter 04 (alt text = repo path): `04_industries/aviation/figures/04_av_topology_optimised_aircraft_brackets.jpg`,
`04_industries/repair/figures/04_pw_gtf_case_repair.jpg`.
