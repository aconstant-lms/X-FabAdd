"""02_pl_fff_closeup - Material extrusion close up: filament, drive gears, heater block, nozzle, road, layers,
heated bed, fan; numbered markers 1-6 where the six extrusion laws act (polymer deck, Dec 2026).
Course style: plain cross-section, pale flat fills, thin dark outlines, few labels, no title."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, Ellipse

from _printers_common import HERE, INK, GREY, use_font

use_font("Inter", 15)
FIL = "#9aa7b8"; MELT = "#c98b6b"; ROAD = "#9aa7b8"; HEAT = "#f6e0d3"; METAL = "#cfcfcf"; BED = "#d9d9d9"
RED = "#c4561a"; BLUE = "#2f5f9e"; GREEN = "#1f7a5c"; PURPLE = "#7b52c7"


def label(ax, text, xy, xyt, ha="left", color=INK, fs=15):
    ax.annotate(text, xy=xy, xytext=xyt, ha=ha, va="center", fontsize=fs, color=color,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9, shrinkA=2, shrinkB=1))


def marker(ax, n, x, y):
    ax.add_patch(Circle((x, y), 2.1, fc=RED, ec="white", lw=1.2, zorder=10))
    ax.text(x, y - 0.1, str(n), ha="center", va="center", fontsize=14, color="white", weight="bold", zorder=11)


fig = plt.figure(figsize=(11.5, 6.8))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 169); ax.set_ylim(0, 100); ax.set_aspect("equal"); ax.axis("off")

H = 6.0                                   # layer height (drawn)
ax.add_patch(Rectangle((3, 2), 163, 7, fc=BED, ec=INK, lw=1.1))
for k in range(3):
    ax.add_patch(FancyBboxPatch((6, 9.2 + k * H), 154, H - 0.4, boxstyle="round,pad=0,rounding_size=2.6", fc=ROAD, ec=INK, lw=0.8))
y0 = 9.2 + 3 * H                          # bottom of the layer being printed
nx = 96.0
ax.add_patch(FancyBboxPatch((6, y0), 80, H - 0.4, boxstyle="round,pad=0,rounding_size=2.6", fc=ROAD, ec=INK, lw=0.8))
ax.add_patch(Polygon([[84, y0], [nx + 3, y0], [nx + 3, y0 + H - 0.4], [84, y0 + H - 0.4]], fc=MELT, ec=INK, lw=0.8))
tip = y0 + H
ax.add_patch(Polygon([[nx - 2.5, tip], [nx + 2.5, tip], [nx + 11, tip + 11], [nx - 11, tip + 11]], fc="#bdbdbd", ec=INK, lw=1.1))
ax.add_patch(Rectangle((nx - 16, tip + 11), 32, 17, fc=HEAT, ec=INK, lw=1.1))
ax.add_patch(Rectangle((nx - 3, tip + 2.5), 6, 31, fc=MELT, ec="none"))
ax.add_patch(Polygon([[nx - 1.3, tip], [nx + 1.3, tip], [nx + 3, tip + 2.6], [nx - 3, tip + 2.6]], fc=MELT, ec="none"))
ax.add_patch(Rectangle((nx - 12, tip + 14), 4, 11, fc="#e8a87c", ec=INK, lw=0.7))
ax.add_patch(Rectangle((nx + 8, tip + 16), 3, 7, fc="white", ec=INK, lw=0.7))
ax.add_patch(Rectangle((nx - 3, tip + 28), 6, 12, fc=FIL, ec=INK, lw=0.8))
for i in range(5):
    ax.add_patch(Rectangle((nx - 12, tip + 29.5 + 2.2 * i), 24, 1.1, fc=METAL, ec=INK, lw=0.6))
ax.add_patch(Rectangle((nx - 2.6, tip + 40), 5.2, 26, fc=FIL, ec=INK, lw=0.8))
gy = tip + 52
for sx in (-1, 1):
    ax.add_patch(Circle((nx + sx * 7.4, gy), 4.6, fc=METAL, ec=INK, lw=0.9))
    for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        ax.plot([nx + sx * 7.4 + 3.6 * np.cos(a), nx + sx * 7.4 + 5.0 * np.cos(a)],
                [gy + 3.6 * np.sin(a), gy + 5.0 * np.sin(a)], color=INK, lw=0.8)
# motion
ax.annotate("", xy=(60, tip + 46), xytext=(38, tip + 46), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, mutation_scale=16))
ax.text(49, tip + 49.5, "head moves at v", ha="center", fontsize=15, color=INK)
# fan
for d in (0, 3.5, 7):
    ax.annotate("", xy=(85.5, tip + 1 + d * 0.25), xytext=(66, tip + 18 + d), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.0, mutation_scale=10))
ax.text(58, tip + 31, "part-cooling fan", ha="center", fontsize=15, color=BLUE)
# steam at the exit
for (x, y, r) in [(nx + 5.0, tip + 1.6, 0.9), (nx + 7.2, tip + 4.4, 0.7)]:
    ax.add_patch(Circle((x, y), r, fc="#dfe8f4", ec=BLUE, lw=0.7))
# labels, right column
X = 122
label(ax, "filament  d = 1.75 mm", (nx + 2.6, tip + 62), (X, tip + 62))
label(ax, "drive gears push a length", (nx + 12.4, gy), (X, gy))
label(ax, "heater block  T$_{nozzle}$", (nx + 16, tip + 20), (X, tip + 22))
label(ax, "nozzle  D = 0.4 mm", (nx + 2.5, tip + 0.5), (X, tip + 13))
label(ax, "fresh road, above T$_g$", (nx + 2, y0 + 2.8), (X, y0 + 7.5))
# labels, left
label(ax, "weld between layers", (34, y0 + 0.1), (22, tip + 9), ha="center")
ax.annotate("", xy=(163, y0), xytext=(163, y0 - H), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9, mutation_scale=10))
ax.text(164.5, y0 - H / 2, "h", ha="left", va="center", fontsize=15, color=INK, style="italic")
ax.text(84, 5.5, "heated bed  T$_{bed}$", ha="center", va="center", fontsize=15, color=INK)
# law markers
marker(ax, 1, nx + 19.5, tip + 13.5)
marker(ax, 1, 66, 5.5)
marker(ax, 2, 12, tip + 3.5)
marker(ax, 3, nx - 8.5, tip + 5)
marker(ax, 4, 48, y0)
marker(ax, 5, nx + 12, tip + 2.0)
marker(ax, 6, nx - 7.5, tip + 62)
for ext in ("png", "pdf"):
    fig.savefig(HERE / f"02_pl_fff_closeup.{ext}", dpi=200, facecolor="white")
print("ok 02_pl_fff_closeup")
