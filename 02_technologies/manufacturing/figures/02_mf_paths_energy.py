"""Energy per material path: energy the material must receive to set 1 cm3, log scale.

Same lanes and same row order as 02_mf_paths_clocks.py (rows sorted by time to set), so a
process keeps its line when the two slides are flipped. Bars span the range of the table
(e_min..e_max); processes that set by chemistry (no energy added) sit in the left strip.
Run:  python 02_technologies/manufacturing/figures/02_mf_paths_energy.py
Writes 02_mf_paths_energy.png next to this file.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

from importlib import import_module  # noqa: E402
S = import_module("02_mf_style_common")

ORDER = ["L-S", "S-L-S", "S-S", "G-S"]


def main():
    S.setup()
    rows = S.load()
    fig, ax = plt.subplots(figsize=(11.3, 5.2))
    x0, x1 = -1.6, 5.9
    FL = -0.95  # position of "no energy added"
    y = 0.0
    gap_lane, step = 0.55, 0.42
    lanes = []
    for p in ORDER:
        grp = sorted([r for r in rows if r["path"] == p], key=lambda r: r["t_rep_s"])
        top = y
        y -= 0.18
        for r in grp:
            y -= step
            if r["e_max_J_cm3"] <= 0:
                a, b = FL - 0.22, FL + 0.22
            else:
                a, b = math.log10(r["e_min_J_cm3"]), math.log10(r["e_max_J_cm3"])
                if b - a < 0.12:
                    a, b = a - 0.06, b + 0.06
            col = S.CLASSES[r["class"]][1]
            ax.add_patch(FancyBboxPatch((a, y - 0.12), b - a, 0.24,
                                        boxstyle="round,pad=0,rounding_size=0.03",
                                        fc=col, ec="none", zorder=3))
            lab = r["label"].split(" (")[0]
            if b > 4.6:
                ax.text(a - 0.06, y, lab, va="center", ha="right", fontsize=8.6, color=S.INK, zorder=4)
            else:
                ax.text(b + 0.06, y, lab, va="center", ha="left", fontsize=8.6, color=S.INK, zorder=4)
        y -= 0.3
        lanes.append((p, top, y))
        y -= gap_lane - 0.3
    ybot = y + gap_lane - 0.3
    for p, top, bot in lanes:
        name, fill, dark = S.PATHS[p]
        ax.add_patch(FancyBboxPatch((x0 + 0.02, bot), x1 - x0 - 0.04, top - bot,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=fill, ec="none", zorder=1))
        ax.text(x0 + 0.08, top - 0.17, name, ha="left", va="center", fontsize=9.5,
                color=dark, fontweight="semibold", zorder=4)
    # strip for chemical setting
    ax.add_patch(FancyBboxPatch((x0 + 0.02, ybot), -0.45 - x0 - 0.02, 0.35 - ybot, boxstyle="square,pad=0",
                                fc="white", ec="none", alpha=0.55, zorder=2))
    ax.set_xlim(x0, x1)
    ax.set_ylim(ybot - 0.05, 0.85)
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ticks = [0, 1, 2, 3, 4, 5]
    ax.set_xticks([FL] + ticks)
    ax.set_xticklabels(["none\n(chemical)"] + ["1", "10", "100", "1 k", "10 k", "100 k"])
    ax.set_xlabel("energy the material must receive to set, J/cm³ (log scale)")
    for v in ticks:
        ax.axvline(v, color=S.GRID, lw=0.7, zorder=0)
    # legend: material classes
    hx = x0 + 0.1
    for k, (name, col) in S.CLASSES.items():
        ax.add_patch(FancyBboxPatch((hx, 0.62), 0.16, 0.14, boxstyle="round,pad=0,rounding_size=0.04",
                                    fc=col, ec="none"))
        ax.text(hx + 0.21, 0.69, name, va="center", fontsize=8.6, color=S.INK)
        hx += 0.31 + 0.052 * len(name)
    fig.tight_layout(pad=0.3)
    fig.savefig(Path(__file__).with_suffix(".png"))


if __name__ == "__main__":
    main()
