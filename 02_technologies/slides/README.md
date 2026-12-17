# Chapter 02: where the decks are

Since 17 Dec 2026 the decks live in the sections of the chapter (see `../README.md`). This folder
only keeps the tools that built the earlier versions (`build_02_technologies.py`, `claude_deck/`).

| Section | File | What it is |
|---|---|---|
| Polymer | `polymer/slides/02_pl_polymer_technologies.pptx` / `.pdf` | **Current** polymer session (66 slides): processes, prices, box, clocks, interface, six physical laws, maturity index, exercise "Polymer AM 2022 → 2026", its debrief with the answers (part 9), references. The `.pptx` is the editable export of the claude.ai deck of 17 Nov; the PDF is older (55 slides, without the debrief) until it is regenerated. Do not share the deck with students before the session. |
| Metal | `metal/slides/02_mt_metal_technologies.pptx` / `.pdf` | **Current** metal session (39 slides): LPBF, DED powder, WAAM, cold spray (animations), binder jetting, box, clocks, interface, five physical laws for metals, machines, powders and makers, references. |
| Manufacturing | `manufacturing/slides/02_mf_manufacturing.pptx` / `.pdf` | The former "slides set aside" (28): traditional technologies, other AM processes, parked slides. Still slide pictures until it is exported again from claude.ai. |
| Manufacturing | `manufacturing/slides/02_mf_technologies_old_2026-11-09.pptx` | First PowerPoint version (52 slides, 9 Nov 2026), kept for reference only. |

## Direct downloads (click: the file itself downloads)

| Deck | PDF | PowerPoint |
|---|---|---|
| Polymers | [02_pl_polymer_technologies.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/polymer/slides/02_pl_polymer_technologies.pdf) | [02_pl_polymer_technologies.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/polymer/slides/02_pl_polymer_technologies.pptx) |
| Metals | [02_mt_metal_technologies.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/metal/slides/02_mt_metal_technologies.pdf) | [02_mt_metal_technologies.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/metal/slides/02_mt_metal_technologies.pptx) |
| Manufacturing | [02_mf_manufacturing.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/manufacturing/slides/02_mf_manufacturing.pdf) | [02_mf_manufacturing.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/manufacturing/slides/02_mf_manufacturing.pptx) |

These links work once the branch is merged into `main`. Do not right-click a file name in GitHub's
file list and "Save link as": that saves GitHub's web page under the file's name, and it will not
open. Use the links above, or open the file on GitHub and press the download button (↓).

Editable decks (claude.ai) — their titles should start with the file stem (`02_pl …`, `02_mt …`,
`02_mf …`) so exports are not mixed up: polymers https://claude.ai/artifact/QUfFAekdYybxee5PVWWPAF ·
metals https://claude.ai/artifact/Jre7zVeP4jn9DWpsZQVyVf ·
manufacturing (set aside) https://claude.ai/artifact/92KDPMDHVf63xrDNPEGhwJ

The older generator route (it writes the old file names; adapt before reuse):

```bash
cd 02_technologies/slides/claude_deck
python gen_technology_decks.py build    # slides from the generators
python export_decks.py                  # -> ../02_technology_*.pdf and .pptx
```
