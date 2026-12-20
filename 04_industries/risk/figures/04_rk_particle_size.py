"""Particle size and how deep particles go into the lungs -> 04_rk_particle_size.png
Same layout as 04_risk_per_hour.py; red / orange / magenta scale to signal risk (Andrei, 20 Dec 2026). Values:
- Ultrafine particles (UFP) from filament extrusion (FFF): < 100 nm; Stephens et al., Atmos. Environ. 79 (2013) 334,
  size-resolved 11.5-116 nm.
- Metal powder beads for AM (powder bed fusion, DED, cold spray, binder jetting ...): ~15 um to > 100 um; HSE RR1195 (2023) p. 12;
  the range differs from process to process.
- Health-related size fractions, EN 481 / ISO 7708 (aerodynamic diameter): 50 % penetration at 100 um (inhalable),
  10 um (thoracic), 4 um (respirable, reaches the alveoli); HSE RR1195 p. 12 quotes 100 and 4 um.
"""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
INK, INK2, GRID, BG, BAND = "#1B2433", "#566170", "#DDD6C6", "#FBFAF7", "#F1EEE6"
POLY, METAL, LUNG = "#E2572B", "#B42A6A", "#9B2C22"

plt.rcParams.update({"font.family": "Inter", "font.size": 12})
fig, ax = plt.subplots(figsize=(8.0, 4.8), dpi=200, facecolor=BG)
ax.set_facecolor(BG)
ax.set_xscale("log"); ax.set_xlim(5e-3, 400)

# lung zones as bands: deeper to the left
ax.axvspan(5e-3, 4, color="#F9DFD8", zorder=0, lw=0)
ax.axvspan(4, 10, color="#FBEAE3", zorder=0, lw=0)
ax.axvspan(10, 100, color="#F7F0EB", zorder=0, lw=0)
for x, lab, y, ha in ((4, "4 µm\nhalf reach the alveoli\n(respirable)", 3.05, "right"), (10, "10 µm\nhalf pass the larynx\n(thoracic)", 3.05, "left"),
               (100, "100 µm\nhalf are breathed in\n(inhalable)", 2.35, "right")):
    ax.axvline(x, color=LUNG, lw=1.6, ls=(0, (4, 3)), zorder=2)
    ax.text(x * (1.08 if ha == "left" else 1 / 1.08), y, lab, color=LUNG, fontsize=11.5, va="top", ha=ha, fontweight="bold" if x == 4 else None)

# particles
ax.barh(1.6, 0.1 - 0.0115, left=0.0115, height=0.42, color=POLY, zorder=3)
ax.text(0.0115, 1.95, "Ultrafine particles from filament extrusion (FFF): < 0.1 µm", color=INK, fontsize=12, va="bottom")
ax.barh(0.6, 100 - 15, left=15, height=0.42, color=METAL, zorder=3)
ax.barh(0.6, 250 - 100, left=100, height=0.42, color=METAL, alpha=0.35, zorder=3)
ax.text(260, 0.95, "Metal powder (PBF, DED, cold spray, binder jetting …):\n~15 µm to > 100 µm, range depends on the process", color=INK, fontsize=12, va="bottom", ha="right",
        bbox=dict(facecolor=BG, edgecolor="none", alpha=0.9, pad=2), zorder=4)
ax.annotate("", xy=(2.0, 0.6), xytext=(14, 0.6), arrowprops=dict(arrowstyle="->", color=METAL, lw=1.8, ls="--"), zorder=3)
ax.text(1.9, 0.6, "fines from the laser\nand from handling", color=METAL, fontsize=10.5, va="center", ha="right")

for k in (0.01, 0.1, 1, 10, 100):
    ax.axvline(k, color=GRID, lw=0.8, zorder=1)
ax.set_ylim(0.1, 3.15)
ax.set_yticks([])
for s in ("left", "right", "top"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(INK2)
ax.set_xticks([0.01, 0.1, 1, 10, 100])
ax.set_xticklabels(["0.01", "0.1", "1", "10", "100"])
ax.tick_params(axis="x", colors=INK2, labelsize=13)
ax.set_xlabel("Particle size, µm (log scale)", color=INK, fontsize=14)
fig.subplots_adjust(left=0.02, right=0.99, top=0.98, bottom=0.13)
fig.savefig(HERE / "04_rk_particle_size.png", facecolor=BG)
