"""02_mt_law1..5_inset - Small process / material sketches under the charts of the five metal laws (Dec 2026).

Same idea as the insets of the polymer law slides (hot road on a cold layer, flow in the nozzle, chain states):
a strip that shows what happens in the material, next to the chart that gives the numbers.

  02_mt_law1_inset  melt pool, gradient G and front speed R; dendrites to cells as cooling gets faster
  02_mt_law2_inset  heat (top expands, yields) -> cool (top shrinks, tension) -> cut (the part curls)
  02_mt_law3_inset  cyclic load, internal pore and surface notch, crack from the largest defect, sqrt(area)
  02_mt_law4_inset  post-processing chain from print to inspection
  02_mt_law5_inset  laser PBF hatch (v, h, t) against a wire-arc bead stack machined to shape

Run: python 02_mt_law_insets.py  (matplotlib, Inter font installed)
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon, Ellipse, Circle, Rectangle, FancyArrowPatch, FancyBboxPatch, Wedge

HERE = Path(__file__).resolve().parent
INK, GREY = "#1b2433", "#566170"
PART, PART2, BED, POWDER = "#9aa7b8", "#c3cbd6", "#d9d9d9", "#e8dcc0"
HOT, RED, BLUE, GREEN, PALE = "#f6e0d3", "#c4561a", "#2f5f9e", "#1f7a5c", "#dfe8f4"
for f in font_manager.findSystemFonts():
    if "Inter" in Path(f).name and "Display" not in Path(f).name:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "font.size": 9.5, "text.color": INK})
RNG = np.random.default_rng(5)


def strip(w=6.6, h=1.2):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w * 10); ax.set_ylim(0, h * 10); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def save(fig, stem):
    fig.savefig(HERE / f"{stem}.png", dpi=250, facecolor="white")
    plt.close(fig)


def arrow(ax, a, b, color=INK, lw=1.0, ms=8, style="-|>"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, shrinkA=0, shrinkB=0))


def txt(ax, x, y, s, ha="center", va="center", color=INK, size=9.5, **k):
    ax.text(x, y, s, ha=ha, va=va, color=color, fontsize=size, **k)


def law1():
    fig, ax = strip()
    # part with columnar grains growing towards the moving melt pool
    ax.add_patch(Rectangle((1, 1.2), 28, 5.2, fc=PART2, ec=INK, lw=0.8))
    for x in np.arange(2, 20, 1.3):
        ax.plot([x, x + 1.6], [1.2, 6.4], color=INK, lw=0.5)
    pool = Wedge((22.5, 6.4), 4.2, 180, 360, fc=HOT, ec=RED, lw=0.9)
    ax.add_patch(pool)
    ax.add_patch(Polygon([[22.0, 10.6], [23.0, 10.6], [22.7, 6.5], [22.3, 6.5]], fc="#e08a5a", ec="none"))
    arrow(ax, (24.5, 9.3), (28.5, 9.3)); txt(ax, 26.5, 10.2, "scan v")
    arrow(ax, (18.9, 4.6), (16.2, 3.0), color=RED); txt(ax, 15.3, 2.2, "G", color=RED, weight="semibold")
    arrow(ax, (19.6, 5.2), (21.6, 3.6), color=BLUE); txt(ax, 22.4, 2.9, "R", color=BLUE, weight="semibold")
    txt(ax, 27.0, 7.4, "melt pool", size=9, ha="left")
    txt(ax, 1, 7.4, "grains grow towards the pool", size=9, color=GREY, ha="left")
    # three microstructures
    labels = [("casting", "λ ~ 100 µm", 3.2), ("DED, WAAM", "λ ~ 2–10 µm", 1.6), ("laser PBF", "cells < 1 µm", 0.7)]
    for k, (name, lam, sp) in enumerate(labels):
        x0 = 34 + k * 11
        ax.add_patch(Rectangle((x0, 2.9), 8.5, 7.0, fc="white", ec=INK, lw=0.8))
        if k < 2:
            for xd in np.arange(x0 + sp / 2, x0 + 8.5, sp):
                ax.plot([xd, xd], [3.1, 9.7], color=BLUE, lw=1.4 if k == 0 else 1.0)
                for yb in np.arange(3.4, 9.5, sp * 0.55):
                    ax.plot([xd, xd + sp * 0.3], [yb, yb + sp * 0.15], color=BLUE, lw=0.6)
                    ax.plot([xd, xd - sp * 0.3], [yb, yb + sp * 0.15], color=BLUE, lw=0.6)
        else:
            for xx in np.arange(x0 + 0.35, x0 + 8.3, sp):
                for yy in np.arange(3.25, 9.7, sp):
                    ax.add_patch(Circle((xx + RNG.uniform(-0.08, 0.08), yy), sp * 0.42, fc=PALE, ec=BLUE, lw=0.4))
        txt(ax, x0 + 4.25, 1.4, f"{name}\n{lam}", size=8.5)
    arrow(ax, (34, 11.0), (64.5, 11.0), color=GREY, lw=0.8)
    txt(ax, 49, 11.0, "  faster cooling: finer structure  ", size=8.5, color=GREY, bbox=dict(fc="white", ec="none", pad=0.3))
    save(fig, "02_mt_law1_inset")


def law2():
    fig, ax = strip()
    def block(x0, top_col, top_lbl, arrows_top, arrows_bot):
        ax.add_patch(Rectangle((x0, 1.8), 15, 1.0, fc=BED, ec=INK, lw=0.8))
        ax.add_patch(Rectangle((x0 + 0.5, 2.8), 14, 3.6, fc=PART, ec=INK, lw=0.8))
        ax.add_patch(Rectangle((x0 + 0.5, 6.4), 14, 1.4, fc=top_col, ec=INK, lw=0.8))
        for (a, b), c in arrows_top:
            arrow(ax, (x0 + a, 7.1), (x0 + b, 7.1), color=c, ms=7)
        for (a, b), c in arrows_bot:
            arrow(ax, (x0 + a, 4.5), (x0 + b, 4.5), color=c, ms=7)
    block(1, HOT, "", [((7.5, 3.0), RED), ((7.5, 12.0), RED)], [])
    txt(ax, 8.5, 9.4, "heat: the top expands")
    txt(ax, 8.5, 0.8, "held: compression, yield", size=8.5, color=GREY)
    block(23, PALE, "", [((3.0, 7.0), RED), ((12.0, 8.0), RED)], [((7.5, 3.5), BLUE), ((7.5, 11.5), BLUE)])
    txt(ax, 30.5, 9.4, "cool: the top shrinks")
    txt(ax, 30.5, 0.8, "tension on top", size=8.5, color=GREY)
    t = np.linspace(-1, 1, 50)
    xc = 54 + 7.5 * t; yb = 3.0 + 2.2 * t ** 2
    ax.add_patch(Polygon(np.vstack([np.c_[xc, yb + 1.8], np.c_[xc, yb][::-1]]), fc=PART, ec=INK, lw=0.8))
    ax.plot([45, 63], [3.0, 3.0], color=GREY, lw=0.6, ls=(0, (3, 2)))
    txt(ax, 54, 9.4, "cut off: the part curls")
    txt(ax, 54, 0.8, "ends lift", size=8.5, color=GREY)
    for x in (19.5, 41.5):
        arrow(ax, (x - 1.5, 5), (x + 1.5, 5), color=GREY, lw=0.8)
    save(fig, "02_mt_law2_inset")


def law3():
    fig, ax = strip()
    # cyclic load
    tt = np.linspace(0, 14, 200)
    ax.plot(1 + tt, 5.5 + 2.6 * np.sin(tt * 2.2), color=BLUE, lw=1.0)
    ax.plot([1, 15], [5.5, 5.5], color=GREY, lw=0.5)
    txt(ax, 1, 10.0, "cyclic stress, N cycles", size=9, ha="left")
    # bar section with defects
    ax.add_patch(Rectangle((19, 1.5), 22, 7.2, fc=PART2, ec=INK, lw=0.8))
    arrow(ax, (18.5, 5.1), (16.2, 5.1), color=INK, ms=7); arrow(ax, (41.5, 5.1), (43.8, 5.1), color=INK, ms=7)
    txt(ax, 45.5, 5.1, "σ", size=11)
    for c, r in [((25, 3.5), 0.35), ((34, 6.6), 0.3), ((29.5, 5.0), 0.25)]:
        ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=0.6))
    ax.add_patch(Ellipse((31, 4.2), 2.4, 1.0, angle=20, fc="white", ec=INK, lw=0.8))   # lack-of-fusion pore
    notch = [[22.0, 8.7], [23.2, 7.3], [24.4, 8.7]]
    ax.add_patch(Polygon(notch, fc="white", ec=INK, lw=0.8))
    ax.plot([23.2, 23.4, 23.1, 23.5, 23.3], [7.3, 6.5, 5.8, 5.0, 4.4], color=RED, lw=1.4)
    txt(ax, 25.0, 9.6, "surface notch: crack starts", size=8.5, color=RED, ha="left")
    txt(ax, 33.5, 2.5, "lack-of-fusion pore", size=8.5)
    # sqrt(area) definition
    ax.add_patch(Ellipse((52, 5.2), 4.4, 2.2, fc=HOT, ec=RED, lw=0.9))
    txt(ax, 52, 9.3, "√area: defect area", size=9)
    txt(ax, 52, 8.1, "seen along σ", size=9)
    txt(ax, 60.5, 5.2, "largest one\nsets the life", size=8.5, color=GREY, ha="center")
    save(fig, "02_mt_law3_inset")


def law4():
    fig, ax = strip(11.4, 0.95)
    steps = [("print", PART2), ("stress relief\non the plate", HOT), ("cut off,\nsupports off", BED), ("HIP:\npores close", HOT),
             ("heat treatment:\nmicrostructure", HOT), ("machining:\nsurface off", PALE), ("inspection:\nCT, dimensions", "#d9ece4")]
    w, gap = 13.0, 3.1
    for k, (s, c) in enumerate(steps):
        x = 1 + k * (w + gap)
        ax.add_patch(FancyBboxPatch((x, 1.2), w, 7.0, boxstyle="round,pad=0,rounding_size=0.8", fc=c, ec=INK, lw=0.8))
        txt(ax, x + w / 2, 4.7, s, size=9.5)
        if k < len(steps) - 1:
            arrow(ax, (x + w + 0.3, 4.7), (x + w + gap - 0.3, 4.7), color=GREY, lw=0.9, ms=8)
    save(fig, "02_mt_law4_inset")


def law5():
    fig, ax = strip()
    # laser PBF: top view of hatch, plus layer thickness
    ax.add_patch(Rectangle((1, 1.6), 22, 7.6, fc=POWDER, ec=INK, lw=0.8))
    for k, y in enumerate(np.arange(2.6, 8.8, 0.9)):
        ax.add_patch(Rectangle((2.5, y - 0.3), 17 if k < 6 else 10, 0.6, fc=PART, ec=INK, lw=0.4))
    arrow(ax, (12.5, 9.8), (19.5, 9.8)); txt(ax, 10.8, 9.8, "v", weight="semibold")
    arrow(ax, (21.0, 7.1), (21.0, 8.0), color=RED, ms=5, style="<|-|>"); txt(ax, 22.4, 7.55, "h", color=RED)
    txt(ax, 1, 0.7, "laser PBF: tracks ~0.1 mm, layer t ~0.03 mm", size=8.5, color=GREY, ha="left")
    txt(ax, 29.5, 5.4, "Q = v · h · t", size=12, color=BLUE)
    # WAAM: big beads, machined contour
    for k in range(4):
        for j in range(2):
            ax.add_patch(Ellipse((42 + j * 5.2, 2.2 + k * 1.9), 5.6, 2.3, fc=PART, ec=INK, lw=0.6))
    ax.add_patch(Rectangle((36.5, 0.2), 16.5, 1.0, fc=BED, ec=INK, lw=0.7))
    ax.add_patch(Rectangle((40.0, 1.2), 9.4, 7.0, fc="none", ec=RED, lw=1.0, ls=(0, (3, 2))))
    txt(ax, 53.5, 6.0, "wire arc:\nbeads 3–10 mm", size=8.5, ha="left")
    txt(ax, 53.5, 2.7, "machined\nto the red line", size=8.5, ha="left", color=RED)
    save(fig, "02_mt_law5_inset")


if __name__ == "__main__":
    law1(); law2(); law3(); law4(); law5()
