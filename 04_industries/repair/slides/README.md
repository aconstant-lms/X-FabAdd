# Chapter 04 · repair slides: which file is what

| File | What it is |
|---|---|
| `04_rp_repair_projects.pptx` | **Master copy**: editable export of the claude.ai deck "04_rp — AM for Repair — Projects" (45 slides, version of 26 Nov 2026, exported 19 Dec), course fonts, footer and slide number in the master; every picture has its repo path as alt text and the file is in `../figures/` (`xfab.py sync --check` clean). Since 19 Dec the 11 example slides and the two story slides (Siemens burner tip, GE Singapore) are in the executive style of the aviation deck: big picture + three numbers + one lesson, with the previous text in the notes. |
| `04_rp_repair_projects.pdf` | Picture render of the PowerPoint (45 slides, 19 Dec 2026, executive style), made with LibreOffice and the course fonts. Read-only; regenerate after each change. |
| `04_am_repair_figures_test.pptx` | Old test deck, one slide per figure (8 Nov 2026). To be removed once Andrei confirms. |

Online deck (owner only): https://claude.ai/artifact/AVSEiQm7cm7t6i52PKRQsZ. **The PowerPoint is
the reference** (course brief); the online deck has not received the 19 Dec changes.

To refresh the PDF from the PowerPoint: `soffice --headless --convert-to pdf 04_rp_repair_projects.pptx`
(full Inter and Space Grotesk installed).

Pictures: `../figures/`, third-party photos with licence "to check" (`index.csv`). Some photos are
stand-ins (product or event shots) and several slides still show a grey placeholder: see the
project status doc `am-repair-deck-status`.
