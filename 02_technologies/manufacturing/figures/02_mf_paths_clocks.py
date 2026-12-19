"""Clocks per material path: time for the material to set, log scale.

One lane per material path (pale band), one bar per process (colour = material class).
Run:  python 02_technologies/manufacturing/figures/02_mf_paths_clocks.py
Writes 02_mf_paths_clocks.png next to this file.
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
    x0, x1 = -9, 5.08
    y = 0.0
    gap_lane, step = 0.55, 0.42
    lanes = []
    for p in ORDER:
        grp = sorted([r for r in rows if r["path"] == p], key=lambda r: r["t_rep_s"])
        top = y
        y -= 0.18
        for r in grp:
            y -= step
            a, b = math.log10(r["t_min_s"]), math.log10(r["t_max_s"])
            col = S.CLASSES[r["class"]][1]
            ax.add_patch(FancyBboxPatch((a, y - 0.12), b - a, 0.24,
                                        boxstyle="round,pad=0,rounding_size=0.06",
                                        fc=col, ec="none", zorder=3))
            lab = r["label"].split(" (")[0]
            if b > 3.2:
                ax.text(a - 0.12, y, lab, va="center", ha="right", fontsize=8.6, color=S.INK, zorder=4)
            else:
                ax.text(b + 0.12, y, lab, va="center", ha="left", fontsize=8.6, color=S.INK, zorder=4)
        y -= 0.3
        lanes.append((p, top, y))
        y -= gap_lane - 0.3
    ybot = y + gap_lane - 0.3
    for p, top, bot in lanes:
        name, fill, dark = S.PATHS[p]
        ax.add_patch(FancyBboxPatch((x0 + 0.02, bot), x1 - x0 - 0.04, top - bot,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=fill, ec="none", zorder=1))
        ax.text(x0 + 0.15, top - 0.17, name, ha="left", va="center", fontsize=9.5,
                color=dark, fontweight="semibold", zorder=4)
    # time between two layers: light band behind the bars
    lo, hi = 0, 2
    ax.add_patch(FancyBboxPatch((lo, ybot), hi - lo, 0.35 - ybot, boxstyle="square,pad=0",
                                fc="white", ec="none", alpha=0.55, zorder=2))
    ax.text((lo + hi) / 2, 0.42, "time between two layers", ha="center", va="bottom",
            fontsize=8.6, color=S.INKSOFT)
    ax.set_xlim(x0, x1)
    ax.set_ylim(ybot - 0.05, 0.85)
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.set_xticks([math.log10(v) for v, _ in S.TIME_TICKS])
    ax.set_xticklabels([t for _, t in S.TIME_TICKS])
    ax.set_xlabel("time for the material to set (log scale)")
    for v, _ in S.TIME_TICKS:
        ax.axvline(math.log10(v), color=S.GRID, lw=0.7, zorder=0)
    # legend: material classes
    hx = x0 + 0.1
    for k, (name, col) in S.CLASSES.items():
        ax.add_patch(FancyBboxPatch((hx, 0.62), 0.32, 0.14, boxstyle="round,pad=0,rounding_size=0.04",
                                    fc=col, ec="none"))
        ax.text(hx + 0.42, 0.69, name, va="center", fontsize=8.6, color=S.INK)
        hx += 0.62 + 0.105 * len(name)
    fig.tight_layout(pad=0.3)
    fig.savefig(Path(__file__).with_suffix(".png"))


if __name__ == "__main__":
    main()
