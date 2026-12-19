"""02_mt_meltpool_closeup - Laser PBF melt pool, longitudinal section, with the coupled phenomena numbered (Dec 2026).

Same role as 02_pl_fff_closeup (polymer deck): one close-up before the laws, numbers point to where each
phenomenon acts. Schematic, not to scale (pool ~0.1-0.3 mm long, life ~1 ms).

  1 absorption (multiple reflections in the powder and the depression)   2 conduction into the solid
  3 Marangoni flow on the surface                                       4 recoil pressure, depression / keyhole
  5 vapour plume, spatter, powder drawn in (denudation)                 6 solidification front (G, R)
  7 shielding gas flow

Run: python 02_mt_meltpool_closeup.py  (matplotlib, Inter font installed)
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon, Circle, Rectangle, FancyArrowPatch

HERE = Path(__file__).resolve().parent
INK, GREY = "#1b2433", "#566170"
PART, PART2, BED, POWDER = "#9aa7b8", "#aab5c4", "#d9d9d9", "#e8dcc0"
HOT, HOT2, RED, BLUE, GREEN = "#f6e0d3", "#f2c9b0", "#c4561a", "#2f5f9e", "#1f7a5c"
for f in font_manager.findSystemFonts():
    if "Inter" in Path(f).name and "Display" not in Path(f).name:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "font.size": 11, "text.color": INK})
RNG = np.random.default_rng(11)


def arrow(ax, a, b, color=INK, lw=1.1, ms=9, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, zorder=7))


def marker(ax, n, xy, color=RED):
    ax.add_patch(Circle(xy, 1.05, fc=color, ec="none", zorder=9))
    ax.text(xy[0], xy[1] - 0.05, str(n), ha="center", va="center", fontsize=10, color="white", fontweight="semibold", zorder=10)


def main():
    fig = plt.figure(figsize=(7.0, 4.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 70); ax.set_ylim(0, 42); ax.set_aspect("equal"); ax.axis("off")
    S = 24.0                                    # top of the previous layer
    ax.add_patch(Rectangle((2, 2.5), 66, 3.5, fc=BED, ec=INK, lw=0.9, zorder=1))
    ax.add_patch(Rectangle((2, 6), 66, S - 6, fc=PART, ec=INK, lw=0.9, zorder=1))
    for y in np.arange(8.5, S, 2.6):
        ax.plot([2, 68], [y, y], color=INK, lw=0.35, zorder=2)
    # new solid track behind the pool, columnar grains tilted towards the scan direction
    ax.add_patch(Rectangle((2, S), 25, 1.2, fc=PART2, ec=INK, lw=0.8, zorder=2))
    for x in np.arange(4, 24, 1.5):
        ax.plot([x, x + 1.4], [S - 5.5, S + 1.2], color=INK, lw=0.45, zorder=3)
    # powder layer ahead of the beam
    for x in np.arange(49.5, 67.6, 1.05):
        for k in range(2):
            ax.add_patch(Circle((x + 0.5 * k, S + 0.55 + 0.95 * k), 0.5 * RNG.uniform(0.75, 1), fc=POWDER, ec=INK, lw=0.4, zorder=3))
    # melt pool: long tail behind, steep front, depression under the beam
    xb = 43.0
    xs = np.linspace(24.5, 47.5, 120)
    depth = np.where(xs < 40, 8.0 * np.sin(np.pi / 2 * (xs - 24.5) / 15.5) ** 1.3, 8.0 * np.cos(np.pi / 2 * (xs - 40) / 7.5))
    bottom = np.c_[xs, S + 1.2 - depth]
    surf_x = xs[::-1]
    surf = np.c_[surf_x, S + 1.2 - 1.9 * np.exp(-((surf_x - xb) / 1.5) ** 2)]
    pool_xy = np.vstack([bottom, surf])
    pool = Polygon(pool_xy, fc=HOT, ec=RED, lw=1.1, zorder=4)
    ax.add_patch(pool)
    from matplotlib.patches import Ellipse
    core = Ellipse((xb, S - 1.0), 7.0, 5.0, fc=HOT2, ec="none", zorder=4)
    ax.add_patch(core); core.set_clip_path(pool)
    ax.text(31.5, 21.0, "melt pool", fontsize=10.5, color=RED, zorder=8)
    # laser beam
    ax.add_patch(Polygon([[xb - 1.6, 41.5], [xb + 1.6, 41.5], [xb + 0.7, S - 0.6], [xb - 0.7, S - 0.6]], fc="#e08a5a", ec="none", alpha=0.85, zorder=6))
    ax.text(xb + 2.0, 40.0, "laser", fontsize=11, color=RED)
    arrow(ax, (51, 40), (59, 40)); ax.text(51, 38.0, "scan direction, v", fontsize=10.5)
    # Marangoni: surface flow away from the hot spot, return flow below
    arrow(ax, (xb - 2.3, S + 0.9), (30.5, S + 1.1), color=BLUE, lw=1.4)
    arrow(ax, (xb + 1.6, S + 0.9), (46.3, S + 0.6), color=BLUE, lw=1.1, ms=7)
    arrow(ax, (30.0, S - 0.5), (37.5, S - 5.0), color=BLUE, lw=0.9, rad=0.35)
    # recoil pressure pushing the surface down
    for dx in (-0.8, 0.0, 0.8):
        arrow(ax, (xb + dx, S + 2.6), (xb + dx, S + 0.2), color=INK, lw=0.9, ms=6)
    # vapour plume and spatter
    for tx, ty in [(35.5, 33.0), (38.5, 35.5), (41.0, 36.5)]:
        arrow(ax, (xb - 0.5, S + 2.8), (tx, ty), color=GREY, lw=0.9, ms=7, rad=-0.15)
    for c in [(33.5, 30.5), (36.0, 34.5), (31.5, 33.5)]:
        ax.add_patch(Circle(c, 0.5, fc=RED, ec=INK, lw=0.4, zorder=8))
    # powder drawn towards the plume (denudation)
    arrow(ax, (53.0, S + 3.2), (48.5, S + 2.4), color=GREY, lw=0.9, ms=7)
    # conduction into the solid
    for a, b in [((31.5, 19.3), (29.5, 15.5)), ((38.5, 17.6), (38.5, 13.2)), ((45.6, 20.5), (48.8, 17.8))]:
        arrow(ax, a, b, color=RED, lw=1.0, ms=7)
    # solidification front: grains grow into the liquid as the pool moves on
    arrow(ax, (26.2, 21.8), (29.4, 23.6), color=GREEN, lw=1.4, ms=8)
    # shielding gas
    for y in (34.0, 35.6):
        arrow(ax, (67.5, y), (58.5, y), color=GREY, lw=0.9, ms=7)
    ax.text(67.5, 32.2, "argon flow", ha="right", fontsize=10, color=GREY)
    ax.text(3.5, S + 2.0, "new track, solid", fontsize=10, color=GREY)
    ax.text(56.0, S + 3.4, "powder layer", fontsize=10, color=GREY)
    ax.text(15.0, 9.6, "layers below: remelted and reheated", fontsize=10, color="white")
    for n, xy in [(1, (46.8, 30.0)), (2, (35.2, 12.6)), (3, (30.0, S + 3.2)), (4, (xb - 3.4, S + 3.4)),
                  (5, (28.8, 31.0)), (6, (24.8, 19.0)), (7, (56.0, 34.8))]:
        marker(ax, n, xy)
    fig.savefig(HERE / "02_mt_meltpool_closeup.png", dpi=250, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
