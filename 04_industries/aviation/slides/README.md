# Chapter 04 · aviation slides: which file is what

| File | What it is |
|---|---|
| `04_av_aviation_applications.pptx` | **Master copy**: editable export of the claude.ai deck "AM in Aviation — Applications" (56 slides, version of 27 Nov 2026, exported 2 Dec; 59 slides since 19 Dec, executive style), course fonts, footer and slide number in the master; every picture has its repo path as alt text and the file is in `../figures/` (`xfab.py sync --check` clean). |
| `04_av_aviation_applications.pdf` | Picture render of the PowerPoint (59 slides, 19 Dec 2026, executive style: examples and chapter 02 summaries as big picture + three numbers + one lesson; before the step 3 fact corrections), made with LibreOffice and the course fonts. Read-only; regenerate after each change. Replaces `04_am_aviation_web.pdf` (53 slides, 26 Nov). |
| `04_av_aviation_applications_deck/` | Source of the claude.ai deck: `deck.json`, `slides/<id>.html`, `assets.json`, `export_deck.py`. |

Online deck (owner only): https://claude.ai/artifact/7anGcjnyWJtXAgcpMGCcPK — its title should
start with the stem ("04_av — …"). The PowerPoint is the reference (course brief).

Renamed on 19 Dec 2026 to the naming convention (was `04_am_aviation.pptx`, `04_am_aviation_web.pdf`,
`04_am_aviation_deck/`); branch `04-av-corrections`.

To refresh the PDF from the PowerPoint: `soffice --headless --convert-to pdf 04_av_aviation_applications.pptx` (full Inter and Space Grotesk installed).

To render the online deck instead: copy the deck's `project/slides/*.html` and `deck.json`
into `04_av_aviation_applications_deck/`, then

```bash
python 04_av_aviation_applications_deck/export_deck.py
```

Pictures: all in `../figures/` since 2 Dec 2026, third-party photos with licence "to check"
(`index.csv`); `../figures/04_av_online_deck_pictures.csv` lists the pictures of the online deck.
