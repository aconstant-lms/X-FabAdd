# Chapter 04 · aviation slides: which file is what

| File | What it is |
|---|---|
| `04_av_aviation_applications.pptx` | **Master copy**: editable export of the claude.ai deck "AM in Aviation — Applications" (56 slides, version of 27 Nov 2026, exported 2 Dec), course fonts, footer and slide number in the master; every picture has its repo path as alt text and the file is in `../figures/` (`xfab.py sync --check` clean). |
| `04_av_aviation_applications_web.pdf` | Older picture render of the claude.ai deck (53 slides, 26 Nov 2026). Read-only; to regenerate from the PowerPoint. |
| `04_av_aviation_applications_deck/` | Source of the claude.ai deck: `deck.json`, `slides/<id>.html`, `assets.json`, `export_deck.py`. |

Online deck (owner only): https://claude.ai/artifact/7anGcjnyWJtXAgcpMGCcPK — its title should
start with the stem ("04_av — …"). The PowerPoint is the reference (course brief).

Renamed on 19 Dec 2026 to the naming convention (was `04_am_aviation.pptx`, `04_am_aviation_web.pdf`,
`04_am_aviation_deck/`); branch `04-av-corrections`.

To refresh the PDF after editing online: copy the deck's `project/slides/*.html` and `deck.json`
into `04_av_aviation_applications_deck/`, then

```bash
python 04_av_aviation_applications_deck/export_deck.py
```

Pictures: all in `../figures/` since 2 Dec 2026, third-party photos with licence "to check"
(`index.csv`); `../figures/04_av_online_deck_pictures.csv` lists the pictures of the online deck.
