# Chapter 02: where the decks are

Since 17 Dec 2026 the decks live in the sections of the chapter (see `../README.md`). This folder
only keeps the tools that built the earlier versions (`build_02_technologies.py`, `claude_deck/`).

| Section | File | What it is |
|---|---|---|
| Polymer | `polymer/slides/02_pl_am_tech_polymers.pptx` | **Current** polymer deck (36 slides, Andrei's reorganised version of 17 Dec 2026): processes (MJT, MEX, SHL, PBF, injection moulding), photopolymerisation (SLA/DLP/MPP, Carbon CLIP, volumetric), printer prices and makers, six physical laws, maturity (AMPOWER landscape, thermoplastics, Ashby, prices, makers, market, 2022 → 2026), five patterns, references. This PowerPoint is the reference; the claude.ai deck below is the older 66-slide version. No PDF yet. |
| Polymer | `polymer/slides/02_pl_polymer_technologies_old_2026-11-17.pptx` | The 66-slide version of 17 Nov (box, clocks, interface, exercise and debrief included), kept while its slides are redistributed. |
| Metal | `metal/slides/02_mt_metal_technologies.pptx` / `.pdf` | **Current** metal session (44 slides, 19 Dec 2026; PDF of the same version): four technologies (LPBF, DED powder, WAAM, cold spray; animations), alloys and parts (eight alloy families, Urwahn and Hi-Light bikes, LEAP 71 copper stator and rocket engine, six questions for each part), metallic microstructures (polycrystals, grain shapes, pores and cracks, intermetallics and roughness; application: DED repair of 316L, Balit et al. 2020), melt-pool dynamics close-up, five physical laws for metals, printing-induced defects (lack of fusion, keyholes, rough faces, distortion, trapped and bad powder), site-specific microstructure control (Seita & Hutchinson, Nature 2026, Figs 2–5), machines, powders and makers, references. Process, box, clocks and interface slides parked in `set_aside/`. |
| Manufacturing | `manufacturing/slides/02_mf_manufacturing.pptx` / `.pdf` | **Current** manufacturing deck, first step (9 slides, editable, Andrei's export of 19 Dec 2026 + three new slides): cover · every age has its materials (Ashby, Industry 1.0–4.0 strip) · five ingredients of AM · AM is a shape and a process · ways of making × material paths · clocks per material path · energy per material path (same rows) · energy against time to set (power density) · AMPOWER maturity index. Data of slides 6–8: `manufacturing/tables/02_mf_set_time_energy.csv` (basis and source of each value). New slides taken from the 01 ir introduction and 02 pl polymer decks. The PDF is a LibreOffice render of this version. |
| Set aside | `set_aside/slides/02_sa_set_aside.pptx` / `.pdf` | Parked slides, kept but not taught (46 slides, editable, export of 19 Dec 2026): traditional technologies (DIN 8580, kitchen cases and industrial twins, heat treatment, HIP), metal AM and machine prices, other AM processes (paste, BJT, DED, cold spray, LCVD, ECAM), Ashby tree, powder metallurgy, DIN 8580 subgroups, VPP, MJT, MEX, SHL, PBF, injection moulding, box, interface, build rate, six laws, Gebhardt potentials. The materials slide, now in the manufacturing deck, was left out; the old clocks slide is kept here (replaced in mf by the per-path clocks). The PDF is a LibreOffice render of this version. |
| Manufacturing | `manufacturing/slides/02_mf_technologies_old_2026-11-09.pptx` | First PowerPoint version (52 slides, 9 Nov 2026), kept for reference only. |

## Direct downloads (click: the file itself downloads)

| Deck | PDF | PowerPoint |
|---|---|---|
| Polymers | — | [02_pl_am_tech_polymers.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/polymer/slides/02_pl_am_tech_polymers.pptx) |
| Metals | [02_mt_metal_technologies.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/metal/slides/02_mt_metal_technologies.pdf) | [02_mt_metal_technologies.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/metal/slides/02_mt_metal_technologies.pptx) |
| Set aside | [02_sa_set_aside.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/set_aside/slides/02_sa_set_aside.pdf) | [02_sa_set_aside.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/set_aside/slides/02_sa_set_aside.pptx) |
| Manufacturing | [02_mf_manufacturing.pdf](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/manufacturing/slides/02_mf_manufacturing.pdf) | [02_mf_manufacturing.pptx](https://github.com/aconstant-lms/X-FabAdd/raw/main/02_technologies/manufacturing/slides/02_mf_manufacturing.pptx) |

These links work once the branch is merged into `main`. Do not right-click a file name in GitHub's
file list and "Save link as": that saves GitHub's web page under the file's name, and it will not
open. Use the links above, or open the file on GitHub and press the download button (↓).

Editable decks (claude.ai) — their titles should start with the file stem (`02_pl …`, `02_mt …`,
`02_mf …`) so exports are not mixed up: polymers https://claude.ai/artifact/QUfFAekdYybxee5PVWWPAF ·
metals https://claude.ai/artifact/Jre7zVeP4jn9DWpsZQVyVf ·
old "slides set aside" deck (28 slides, 17 Nov) https://claude.ai/artifact/92KDPMDHVf63xrDNPEGhwJ; the claude.ai sources of the 19 Dec manufacturing and set-aside exports are not recorded yet

The older generator route (it writes the old file names; adapt before reuse):

```bash
cd 02_technologies/slides/claude_deck
python gen_technology_decks.py build    # slides from the generators
python export_decks.py                  # -> ../02_technology_*.pdf and .pptx
```
