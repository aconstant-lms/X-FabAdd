# Deutsche Bahn spare parts — instructor sheet

EXED Polytechnique — Additive Manufacturing — 04 Industries, by Andrei Constantinescu 2027.
Version of 2 Dec 2026. Companion to [`04_rl_db_workshop.md`](04_rl_db_workshop.md): answer keys and debrief questions.
Data: [`tables/04_rl_db_milestones.csv`](tables/04_rl_db_milestones.csv). Cost figures in Ex. 4 are invented teaching values, not DB data.

## Ex. 1 — Napkin numbers

1. **Average saving per part:** EUR 20 M / 200,000 parts ≈ **EUR 100 per part**. Small per part: the value is in avoided downtime and avoided stock, not in a cheaper unit price.
2. **Adoption:** use the full series, 10k (Jan 2020) → 26k (Oct 2021) → 100k (May 2023) → 200k (Nov 2025).
    - 2020–2021: about 9,000 parts a year.
    - 2021–2023: the take-off, about 48,000 parts a year.
    - 2023–2025: about 40,000 parts a year.

    The pace has been steady at 40,000–50,000 parts a year since 2021, so relative growth is slowing. Good discussion: a maturing programme, or the easy parts running out?
3. **Warehouse target:** 9,000 new models / 7 years ≈ **1,300 new models a year**. Growth rate: 10× in 7 years, 10^(1/7) ≈ 1.39, so about **39 % a year**.
4. **Why a coat hook first:** low risk, easy approval, visible to staff and passengers, and it builds the workflow (files, partners, sign-off) before harder parts.

**Bonus key**

- **Stencil:** 8,700 seat numbers × 5 minutes saved = 43,500 minutes ≈ **725 hours**, matching DB's ~730.
- **Warehouse on track?** Reaching 10,000 by 2030 from "over 1,000" at the end of 2025 needs about 9,000 models in roughly 4 years, **over 2,000 a year**, against little visible growth since 2023. Either the growth is hidden behind "over 1,000", or the target needs much faster reverse engineering and approval.

## Ex. 2 — Which parts should we print?

| Part | Verdict | Why |
| --- | --- | --- |
| Gearbox housing | Yes (DB did this, 2023) | Obsolete, locos idle without it; printed sand mould + casting |
| Wheelset bearing cover | Yes (DB did this) | Small batches, slow supplier, steel feasible |
| Coat hook | Yes (DB's first part, 2015) | Discontinued, low risk, quick win |
| Assembly template | Yes (DB uses one for ICE L fit-out) | Tool, not a train part, so minimal approval |
| Ventilation grille | Maybe | Feasible if a fire-rated material is qualified |
| Headrest clip | No | High volume; moulding is cheaper |
| Brake disc, wheel | No | Safety-critical, high load, standardised supply |

**Debrief:** the "no" answers matter as much as the "yes" ones. AM wins on low volume and sourcing pain, not on everything.

## Ex. 3 — Match the process

| Part | Likely process | Post-processing / test |
| --- | --- | --- |
| Coat hook, template | Material extrusion | Deburr; pull test |
| Ventilation grille | Material extrusion or polymer powder-bed fusion, fire-rated polymer | Fire-safety test to the rail standard |
| Bearing cover | Metal laser powder-bed fusion | Heat treatment, machining of fits; dimensional check |
| Gearbox housing | Binder-jetted sand mould, then conventional casting | Machining; NDT of the casting |

Accept other answers if justified, e.g. WAAM for a large, simple steel part.

## Ex. 4 — Does it pay?

| Item | Conventional re-tooling | AM on demand |
| --- | --- | --- |
| One-off | 3,000 | 1,500 |
| Parts | 50 × 40 = 2,000 | 50 × 65 = 3,250 |
| Setup | — | 10 × 100 = 1,000 |
| Storage | average 25 units × 2 × 10 years = 500 | 0 |
| **10-year total (EUR)** | **5,500** | **5,750** |

- **On paper:** AM costs EUR 250 more.
- **Downtime break-even:** 250 / 400 ≈ **0.6 days**. One vehicle waiting through the lead-time gap (6 months vs 2 weeks, about 166 days) costs about **EUR 66,000**, so AM wins easily.
- **Fleet retired after 5 years:** conventional still pays for all 50 units (5,000 + about 375 storage = **EUR 5,375**) and scraps 25. AM pays for 25 (1,500 + 1,625 + 500 = **EUR 3,625**). AM is cheaper by about **EUR 1,750**.
- **Costs the table leaves out:** capital tied up in stock, scrap of unused parts, inspection and documentation, file and IP management, material certification.

## Ex. 5 — Scenario debrief

Questions to ask after the pitches:

- Which step took the longest in your chain? (Usually qualification and approval, not printing.)
- Who owns the file, and who is liable if a printed part fails?
- What must the warehouse record hold beyond the CAD file: material, process parameters, test results, approval status, revision?
- Would you print 50 now and store them? Why does that defeat the purpose?

**What a good answer shows:** a chain with named owners and realistic durations; a qualification plan tied to the part's risk (door systems are safety-relevant, so fire, mechanical and approval steps all apply); a warehouse record that another depot could print from without calling the author.

**Twist cards, what to look for:**

| Twist | Good reaction |
| --- | --- |
| Scanned part is worn, out of tolerance | Redesign to nominal dimensions from mating parts or other units, not copy the scan |
| File shared with an external partner | IP and licence agreed with the operator (OEM gone); access control and revision lock |
| Fire-safety proof required | Choose a pre-qualified fire-rated material; test plan before printing |
| Original material unavailable | Equivalent material, justified by properties; re-approval needed |

