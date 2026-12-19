"""02_mt_defect_* - Printing-induced defects in laser PBF of metals, schematic (metal deck, Dec 2026).

Same layout as the polymer defect drawings (02_pl_defect_*): one small cross-section per defect,
course drawing style (pale flat fills, thin dark outlines, few labels, no title in the picture).

  02_mt_defect_lack_of_fusion   low energy: unbonded tracks, jagged voids, unmelted powder
  02_mt_defect_keyhole          high energy: deep vapour cavity, round pores at its root
  02_mt_defect_rough_surface    stair steps and stuck powder on a down-skin, ripples on top
  02_mt_defect_distortion       residual stress: part curls up when cut from the build plate
  02_mt_defect_trapped_powder   powder left in a closed cavity and a long internal channel
  02_mt_defect_bad_powder       good spherical powder against satellites, irregular, hollow, oxidised

Run: python 02_mt_defects.py  (matplotlib, Inter font installed)
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon, Ellipse, Circle, Rectangle, FancyArrowPatch

HERE = Path(__file__).resolve().parent
INK, GREY = "#1b2433", "#566170"
METAL, METAL2, POWDER, PLATE = "#9aa7b8", "#aab5c4", "#e8dcc0", "#d9d9d9"   # polymer defect palette (PART, BED)
RED, BLUE, WARM = "#c4561a", "#2f5f9e", "#f6e0d3"
LW = 0.9
for f in font_manager.findSystemFonts():
    if "Inter" in Path(f).name and "Display" not in Path(f).name:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "font.size": 10, "text.color": INK})
RNG = np.random.default_rng(3)


def new(xlim=(0, 8), ylim=(0, 5)):
    fig, ax = plt.subplots(figsize=(4.0, 2.5))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal"); ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def save(fig, stem):
    fig.savefig(HERE / f"{stem}.png", dpi=250, facecolor="white", pad_inches=0.02)
    plt.close(fig)


def label(ax, text, xy, xytext, ha="left", size=10, color=INK):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va="center", fontsize=size, color=color,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7, shrinkA=1, shrinkB=1))


def powder_layer(ax, x0, x1, y, r=0.13, rows=2):
    for k in range(rows):
        for x in np.arange(x0 + r + (k % 2) * r, x1 - r, 2 * r):
            ax.add_patch(Circle((x + RNG.uniform(-0.02, 0.02), y + r + k * 1.7 * r), r * RNG.uniform(0.75, 1.0),
                                fc=POWDER, ec=INK, lw=0.45, zorder=3))


def tracks(ax, x0, x1, y0, rows, w=0.9, layer=0.42, depth=0.6, skip=()):
    ax.add_patch(Rectangle((x0, y0 - 0.5), x1 - x0, 0.5, fc=PLATE, ec=INK, lw=LW, zorder=1))
    for r in range(rows):
        y = y0 + r * layer
        off = (r % 2) * w / 2
        for xc in np.arange(x0 + off, x1 + w, w * 0.85):
            if (r, int(round((xc - x0) / (w * 0.85)))) in skip:
                continue
            t = np.linspace(np.pi, 2 * np.pi, 30)
            px = np.clip(xc + w / 2 * np.cos(t), x0, x1); py = y + layer + depth * np.sin(t)
            py = np.maximum(py, y0)
            poly = np.c_[np.r_[px, min(xc + w / 2, x1), max(xc - w / 2, x0)], np.r_[py, y + layer, y + layer]]
            pg = Polygon(poly, fc=METAL if (r + int(xc * 3)) % 2 else METAL2, ec=INK, lw=0.5, zorder=2)
            ax.add_patch(pg)
            pg.set_clip_path(Rectangle((x0, y0), x1 - x0, rows * layer + 0.01, transform=ax.transData))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, rows * layer, fc="none", ec=INK, lw=LW, zorder=2))


def beam(ax, x, y_top, y_bot, color, width=0.18):
    ax.add_patch(Polygon([[x - width, y_top], [x + width, y_top], [x + width * 0.35, y_bot], [x - width * 0.35, y_bot]],
                         fc=color, ec="none", alpha=0.85, zorder=6))


def lack_of_fusion():
    fig, ax = new()
    tracks(ax, 0.3, 7.7, 1.0, 5, skip={(3, 3), (3, 4), (2, 6)})
    top = 1.0 + 5 * 0.42
    powder_layer(ax, 0.3, 7.7, top)
    # jagged voids
    for pts in ([[2.6, 2.35], [3.1, 2.15], [3.7, 2.3], [4.2, 2.2], [4.0, 2.62], [3.4, 2.72], [2.9, 2.6]],
                [[5.3, 1.95], [5.8, 1.82], [6.2, 2.0], [5.9, 2.25], [5.45, 2.2]]):
        ax.add_patch(Polygon(pts, fc="white", ec=INK, lw=LW, zorder=4))
    for c in [(3.2, 2.45), (3.6, 2.5)]:
        ax.add_patch(Circle(c, 0.12, fc=POWDER, ec=INK, lw=0.45, zorder=5))
    beam(ax, 5.0, 4.95, top + 0.3, "#9fb7d9")
    ax.text(5.3, 4.6, "low energy", fontsize=10, color=BLUE)
    label(ax, "jagged void,\nunmelted powder", (3.0, 2.3), (0.3, 4.4))
    ax.text(4.0, 0.2, "build plate", ha="center", fontsize=9, color=GREY)
    save(fig, "02_mt_defect_lack_of_fusion")


def keyhole():
    fig, ax = new()
    tracks(ax, 0.3, 7.7, 1.0, 5)
    top = 1.0 + 5 * 0.42
    powder_layer(ax, 0.3, 7.7, top)
    # vapour cavity
    t = np.linspace(0, 1, 40)
    left = np.c_[4.0 - 0.55 * (1 - t) ** 0.6 - 0.05, top - 2.0 * t]
    right = np.c_[4.0 + 0.55 * (1 - t) ** 0.6 + 0.05, top - 2.0 * t][::-1]
    ax.add_patch(Polygon(np.vstack([left, right]), fc=WARM, ec=RED, lw=0.9, zorder=5))
    ax.add_patch(Polygon([[3.92, top + 0.05], [4.08, top + 0.05], [4.03, top - 1.75], [3.97, top - 1.75]],
                         fc="white", ec="none", zorder=6))
    beam(ax, 4.0, 4.95, top + 0.3, "#e08a5a", width=0.12)
    for c, r in [((2.4, 1.35), 0.11), ((2.9, 1.25), 0.08), ((1.8, 1.45), 0.09), ((3.3, 1.2), 0.1)]:
        ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=LW, zorder=5))
    ax.text(4.3, 4.6, "high energy", fontsize=10, color=RED)
    label(ax, "vapour cavity", (4.25, 2.4), (5.6, 4.0))
    label(ax, "round pores left\nat its root", (2.4, 1.35), (0.3, 4.3))
    ax.text(4.0, 0.2, "build plate", ha="center", fontsize=9, color=GREY)
    save(fig, "02_mt_defect_keyhole")


def rough_surface():
    fig, ax = new()
    steps = []
    x, y = 1.2, 0.7
    h, d = 0.42, 0.55
    for k in range(8):
        steps += [(x, y), (x + d, y)]
        x += d; y += h
        steps += [(x, y - h), (x, y)]
    ax.add_patch(Polygon(steps + [(x + 1.6, y), (x + 1.6, 0.7)], fc=METAL, ec=INK, lw=LW, zorder=1))
    ax.add_patch(Rectangle((0.6, 0.2), 7.0, 0.5, fc=PLATE, ec=INK, lw=LW))
    for k in range(8):
        ax.add_patch(Circle((1.2 + d * k + 0.16, 0.7 + h * k + 0.1), 0.1, fc=POWDER, ec=INK, lw=0.45, zorder=2))
        ax.add_patch(Circle((1.2 + d * k + 0.42, 0.7 + h * k - 0.06), 0.09, fc=POWDER, ec=INK, lw=0.45, zorder=2))
    xs = np.linspace(x, x + 1.6, 60)
    ax.plot(xs, y + 0.06 * np.sin(xs * 18), color=INK, lw=0.8, zorder=3)
    for xb in (x + 0.4, x + 1.1):
        ax.add_patch(Circle((xb, y + 0.14), 0.14, fc=METAL2, ec=INK, lw=0.6, zorder=3))
    label(ax, "stair steps:\nlayer h, angle θ", (2.9, 1.7), (0.2, 3.6))
    label(ax, "powder stuck\nto the down-skin", (3.35, 2.15), (4.6, 1.3))
    label(ax, "ripples, balls", (x + 0.9, y + 0.12), (5.0, 4.6))
    save(fig, "02_mt_defect_rough_surface")


def distortion():
    fig, ax = new(ylim=(-0.4, 4.6))
    # on the plate: flat part on supports
    ax.add_patch(Rectangle((0.3, 0.3), 3.4, 0.45, fc=PLATE, ec=INK, lw=LW))
    for xs in np.arange(0.55, 3.6, 0.3):
        ax.plot([xs, xs], [0.75, 1.15], color=GREY, lw=0.7)
    ax.add_patch(Rectangle((0.4, 1.15), 3.2, 0.7, fc=METAL, ec=INK, lw=LW))
    ax.add_patch(FancyArrowPatch((0.6, 1.72), (1.4, 1.72), arrowstyle="-|>", mutation_scale=9, color=RED, lw=1.1))
    ax.add_patch(FancyArrowPatch((3.4, 1.72), (2.6, 1.72), arrowstyle="-|>", mutation_scale=9, color=RED, lw=1.1))
    ax.text(2.0, 2.15, "top layers shrink: tension", ha="center", fontsize=9.5, color=RED)
    ax.text(2.0, 0.0, "on the plate", ha="center", fontsize=9.5, color=GREY)
    # cut off: curled part
    t = np.linspace(-1, 1, 60)
    xc = 5.9 + 1.7 * t; yb = 1.0 + 0.55 * t ** 2
    upper = np.c_[xc, yb + 0.7]; lower = np.c_[xc, yb][::-1]
    ax.add_patch(Polygon(np.vstack([upper, lower]), fc=METAL, ec=INK, lw=LW))
    ax.plot([4.0, 7.8], [1.0, 1.0], color=GREY, lw=0.7, ls=(0, (3, 2)))
    ax.text(5.9, 0.0, "cut from the plate", ha="center", fontsize=9.5, color=GREY)
    label(ax, "ends lift", (7.5, 1.55), (6.6, 3.4))
    ax.text(4.0, 3.9, "σ ≈ E α ΔT ≥ σy", ha="center", fontsize=11, color=INK)
    save(fig, "02_mt_defect_distortion")


def trapped_powder():
    fig, ax = new()
    ax.add_patch(Rectangle((0.6, 0.3), 6.8, 0.45, fc=PLATE, ec=INK, lw=LW))
    ax.add_patch(Rectangle((0.8, 0.75), 6.4, 3.15, fc=METAL, ec=INK, lw=LW, zorder=1))
    # closed spherical cavity full of powder
    cav = Circle((2.4, 2.35), 0.95, fc="white", ec=INK, lw=LW, zorder=2)
    ax.add_patch(cav)
    for x in np.arange(1.5, 3.4, 0.24):
        for y in np.arange(1.45, 3.35, 0.21):
            if (x - 2.4) ** 2 + (y - 2.35) ** 2 < 0.8 ** 2:
                ax.add_patch(Circle((x + (0.12 if int(y / 0.21) % 2 else 0), y), 0.1, fc=POWDER, ec=INK, lw=0.4, zorder=3))
    # long thin U-channel
    path = [(4.6, 3.9), (4.6, 1.4), (6.2, 1.4), (6.2, 3.9)]
    for (xa, ya), (xb, yb) in zip(path[:-1], path[1:]):
        ax.plot([xa, xb], [ya, yb], color="white", lw=11, solid_capstyle="butt", zorder=2)
    for (xa, ya), (xb, yb) in zip(path[:-1], path[1:]):
        n = int(np.hypot(xb - xa, yb - ya) / 0.2)
        for k in range(n + 1):
            ax.add_patch(Circle((xa + (xb - xa) * k / max(n, 1), ya + (yb - ya) * k / max(n, 1)), 0.09,
                                fc=POWDER, ec=INK, lw=0.4, zorder=3))
    label(ax, "closed cavity:\nno way out", (3.1, 2.9), (0.5, 4.45))
    label(ax, "long thin channel:\npowder packs", (6.2, 2.4), (4.4, 4.45))
    save(fig, "02_mt_defect_trapped_powder")


def bad_powder():
    fig, ax = new()
    ax.add_patch(Rectangle((0.2, 0.6), 3.5, 3.6, fc="white", ec=INK, lw=LW))
    ax.add_patch(Rectangle((4.3, 0.6), 3.5, 3.6, fc="white", ec=INK, lw=LW))
    for c, r in [((0.85, 1.25), 0.45), ((1.95, 1.2), 0.5), ((3.0, 1.35), 0.42), ((1.3, 2.3), 0.5),
                 ((2.5, 2.4), 0.47), ((0.75, 3.35), 0.4), ((1.85, 3.45), 0.45), ((3.0, 3.4), 0.48)]:
        ax.add_patch(Circle(c, r, fc=POWDER, ec=INK, lw=0.7))
    # bad: satellites, irregular, hollow, oxidised
    ax.add_patch(Circle((5.1, 3.3), 0.48, fc=POWDER, ec=INK, lw=0.7))
    for a in np.linspace(0, 2 * np.pi, 7)[:-1]:
        ax.add_patch(Circle((5.1 + 0.55 * np.cos(a), 3.3 + 0.55 * np.sin(a)), 0.11, fc=POWDER, ec=INK, lw=0.5))
    ax.add_patch(Polygon([[6.3, 2.9], [7.0, 2.75], [7.5, 3.3], [7.2, 3.85], [6.5, 3.8], [6.2, 3.35]], fc=POWDER, ec=INK, lw=0.7))
    ax.add_patch(Circle((5.2, 1.5), 0.55, fc=POWDER, ec=INK, lw=0.7))
    ax.add_patch(Circle((5.25, 1.55), 0.2, fc="white", ec=INK, lw=0.6))
    ax.add_patch(Circle((6.85, 1.5), 0.55, fc="#b49a7a", ec="#6b4f2a", lw=1.8))
    ax.text(1.95, 0.25, "good: spherical", ha="center", fontsize=9.5, color=GREY)
    ax.text(6.05, 0.25, "bad", ha="center", fontsize=9.5, color=RED)
    for txt, xy in [("satellites", (5.1, 2.55)), ("irregular", (6.85, 2.55)), ("hollow", (5.2, 0.8)), ("oxidised", (6.85, 0.8))]:
        ax.text(*xy, txt, ha="center", va="center", fontsize=8.5, color=INK)
    save(fig, "02_mt_defect_bad_powder")


if __name__ == "__main__":
    lack_of_fusion(); keyhole(); rough_surface(); distortion(); trapped_powder(); bad_powder()
