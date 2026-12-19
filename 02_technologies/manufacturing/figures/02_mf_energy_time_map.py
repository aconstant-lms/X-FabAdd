"""Energy to set a cubic centimetre against the time it takes, log-log (Ashby-style map).

Markers: one circle per process, colour = material class.
Disks: one pale ellipse per material path, fitted in log-log space around its processes.
Dotted diagonals: constant power density (energy / time) in W/cm3.
Processes that set without added energy (chemical) sit on the bottom strip.
Run:  python 02_technologies/manufacturing/figures/02_mf_energy_time_map.py
Writes 02_mf_energy_time_map.png next to this file.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, Rectangle  # noqa: E402

from importlib import import_module  # noqa: E402
S = import_module("02_mf_style_common")

FLOOR = -1.0          # log10 J/cm3 used for "no energy added"
YMIN, YMAX = -2.25, 5.6
XMIN, XMAX = -8.6, 6.3

# label offsets in points (dx, dy, ha) to avoid collisions
OFF = {
    "laser melt pool": (7, 5, "left"),
    "electron-beam melt pool": (7, -9, "left"),
    "DED / WAAM bead": (7, 4, "left"),
    "casting (energy paid in the furnace)": (-7, 7, "right"),
    "cold spray impact": (7, 5, "left"),
    "sintering (furnace)": (-7, 7, "right"),
    "electroforming, 100 µm": (-7, 6, "right"),
    "photopolymer layer": (7, -9, "left"),
    "jetted droplet": (-7, 5, "right"),
    "laser sintering PA12": (7, -8, "left"),
    "filament road (FFF)": (-7, 6, "right"),
    "injection moulding": (7, 7, "left"),
    "concrete": (7, 8, "left"),
    "ceramic slurry layer": (7, 3, "left"),
    "clay paste drying": (-7, 5, "right"),
    "alumina sintering": (7, -9, "left"),
    "laser CVD fibre": (7, 3, "left"),
    "continuous-fibre filament": (7, -8, "left"),
    "prepreg cure": (7, 6, "left"),
    "alginate + Ca²⁺": (-7, 8, "right"),
    "GelMA light curing": (7, 3, "left"),
    "collagen gelation at 37 °C": (-7, -9, "right"),
}
LABEL_POS = {  # path label position in log coordinates
    "L-S": (-0.2, -0.35),
    "S-L-S": (-3.6, 4.55),
    "S-S": (-4.3, 2.85),
    "G-S": (1.0, 4.75),
}


def xy(r):
    x = math.log10(r["t_rep_s"])
    y = math.log10(r["e_rep_J_cm3"]) if r["e_rep_J_cm3"] > 0 else FLOOR
    return x, y


def disk(ax, pts, fill):
    p = np.array(pts)
    c = p.mean(axis=0)
    if len(p) > 2:
        cov = np.cov((p - c).T)
        w, v = np.linalg.eigh(cov)
        v = v[:, ::-1]
    else:
        d = p[1] - p[0]
        v = np.array([[d[0], -d[1]], [d[1], d[0]]]) / (np.linalg.norm(d) or 1)
    q = (p - c) @ v
    mid = (q.max(axis=0) + q.min(axis=0)) / 2      # centre on the extent, not the mean
    c = c + v @ mid
    q = q - mid
    a = np.abs(q[:, 0]).max() * 1.08 + 0.4
    b = np.abs(q[:, 1]).max() * 1.08 + 0.4
    ang = math.degrees(math.atan2(v[1, 0], v[0, 0]))
    return Ellipse(c, 2 * a, 2 * b, angle=ang, fc=fill, ec="none", alpha=0.7, zorder=1), a * b


def main():
    S.setup()
    rows = S.load()
    fig, ax = plt.subplots(figsize=(11.3, 5.2))
    # power density diagonals: log e = log P + log t
    for lp, lab in [(0, "1 W/cm³"), (3, "1 kW/cm³"), (6, "1 MW/cm³"), (9, "1 GW/cm³"), (12, "1 TW/cm³")]:
        xs = np.array([XMIN, XMAX])
        ax.plot(xs, xs + lp, color="#9AA3AB", lw=0.8, ls=(0, (1, 2.5)), zorder=0.5)
        yl = YMAX - 0.28
        xl = yl - lp
        if XMIN + 0.3 < xl < XMAX - 0.3:
            ax.text(xl + 0.08, yl, lab, fontsize=7.8, color="#7A848D", ha="left", va="center")
    # floor strip for chemical setting
    ax.add_patch(Rectangle((XMIN, YMIN), XMAX - XMIN, FLOOR + 0.5 - YMIN, fc="#F1F2F4", ec="none", zorder=0.2))
    ax.text(XMIN + 0.12, YMIN + 0.12, "no energy added: chemical setting", fontsize=8, color=S.INKSOFT,
            va="bottom", ha="left")
    # path disks
    ells = []
    for p, (name, fill, dark) in S.PATHS.items():
        e, area = disk(ax, [xy(r) for r in rows if r["path"] == p], fill)
        ells.append((area, e, dark))
    for i, (area, e, dark) in enumerate(sorted(ells, key=lambda z: -z[0])):
        e.set_zorder(1 + 0.1 * i)
        e.set_edgecolor(dark); e.set_linewidth(0.9)
        ax.add_patch(e)
    for p, (name, fill, dark) in S.PATHS.items():
        lx, ly = LABEL_POS[p]
        ax.text(lx, ly, name, fontsize=9.5, color=dark, fontweight="semibold", ha="center", va="center", zorder=2)
    # markers and labels
    for r in rows:
        x, y = xy(r)
        col = S.CLASSES[r["class"]][1]
        ax.scatter([x], [y], s=46, c=col, edgecolors="white", linewidths=1.2, zorder=5)
        dx, dy, ha = OFF.get(r["label"], (7, 3, "left"))
        ax.annotate(r["label"], (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=8.2,
                    color=S.INK, ha=ha, va="center", zorder=6)
    ax.set_xlim(XMIN, XMAX)
    ax.set_ylim(YMIN, YMAX)
    ax.set_xticks([math.log10(v) for v, _ in S.TIME_TICKS])
    ax.set_xticklabels([t for _, t in S.TIME_TICKS])
    yt = [0, 1, 2, 3, 4, 5]
    ax.set_yticks(yt)
    ax.set_yticklabels(["1", "10", "100", "1 k", "10 k", "100 k"])
    ax.set_xlabel("time for the material to set (log scale)")
    ax.set_ylabel("energy to set, J/cm³ (log scale)")
    for s in ("right", "top"):
        ax.spines[s].set_visible(False)
    hs = [plt.Line2D([], [], marker="o", ls="none", ms=7.5, mfc=col, mec="white", mew=1.0, label=name)
          for name, col in S.CLASSES.values()]
    ax.legend(handles=hs, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=5, frameon=False,
              fontsize=8.8, handletextpad=0.3, columnspacing=1.6, borderaxespad=0.2)
    fig.tight_layout(pad=0.3)
    fig.savefig(Path(__file__).with_suffix(".png"))


if __name__ == "__main__":
    main()
