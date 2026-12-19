# Chapter 04 · repair slides: which file is what

| File | What it is |
|---|---|
| `04_rp_repair_projects.pptx` | **Master copy**: editable export of the claude.ai deck "04_rp — AM for Repair — Projects" (45 slides, version of 26 Nov 2026, exported 19 Dec), course fonts, footer and slide number in the master; every picture has its repo path as alt text and the file is in `../figures/` (`xfab.py sync --check` clean). Restructured on 19 Dec 2026 around the three repair technologies (37 slides): Part 1 introduction · Part 2 DED + Optomec, cold spray + Titomic, powder bed + Siemens / GE, strengths, alloys, digital chain · Part 3 timeline, map, projects matrix, numbers, maturity · Part 4 examples in depth (Airbus DS ×2, Lufthansa Technik & Hereon, AAS, DISCMAM; France and Spain on the map) · Part 5 approvals, business models, 2026 · Part 6 references. The single example slides were replaced by the three summary graphics; their text is in the notes of the matrix slide. |
| `04_rp_repair_projects.pdf` | Picture render of the PowerPoint (37 slides, 19 Dec 2026, restructured + DISCMAM, France–Spain on the map), made with LibreOffice and the course fonts. Read-only; regenerate after each change. |
| `04_am_repair_figures_test.pptx` | Old test deck, one slide per figure (8 Nov 2026). To be removed once Andrei confirms. |

Online deck (owner only): https://claude.ai/artifact/AVSEiQm7cm7t6i52PKRQsZ. **The PowerPoint is
the reference** (course brief); the online deck has not received the 19 Dec changes.

To refresh the PDF from the PowerPoint: `soffice --headless --convert-to pdf 04_rp_repair_projects.pptx`
(full Inter and Space Grotesk installed).

Pictures: `../figures/`, third-party photos with licence "to check" (`index.csv`). Some photos are
stand-ins (product or event shots) and several slides still show a grey placeholder: see the
project status doc `am-repair-deck-status`.
