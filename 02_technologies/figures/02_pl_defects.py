"""02_pl_defect_* - Six polymer AM defects, drawn as plain cross-sections (course style: pale flat fills,
thin dark outlines, few labels with leader lines, no title). One PNG + PDF each, 700 x 438 aspect, for the
picture cards of the defect slides (polymer deck, Dec 2026).

  material extrusion   02_pl_defect_warping, 02_pl_defect_weak_layers, 02_pl_defect_wet_filament
  photopolymerisation  02_pl_defect_trapped_resin, 02_pl_defect_overcure, 02_pl_defect_curl_peel
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Polygon, FancyBboxPatch, Circle

from _printers_common import HERE, INK, GREY, use_font

use_font("Inter", 17)
BED = "#d9d9d9"; PART = "#9aa7b8"; PART_D = "#7d8ca0"; RESIN = "#f3e3b5"; RES_D = "#e2c66f"
HOT = "#f6e0d3"; RED = "#c4561a"; BLUE = "#2f5f9e"; GREEN = "#1f7a5c"; WATER = "#dfe8f4"
LW = 1.1


def canvas():
    fig = plt.figure(figsize=(7.0, 4.38))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100); ax.set_ylim(0, 62.6); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def label(ax, text, xy, xyt, ha="left", color=INK):
    ax.annotate(text, xy=xy, xytext=xyt, ha=ha, va="center", fontsize=17, color=color,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9, shrinkA=2, shrinkB=1))


def arrow(ax, x0, y0, x1, y1, color=RED, lw=1.6):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=14))


def save(fig, stem):
    for ext in ("png", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=200, facecolor="white")
    plt.close(fig)
    print("ok", stem)


def road(ax, x, y, w=5.0, h=2.6, fc=PART, ec=INK):
    ax.add_patch(FancyBboxPatch((x + 0.3, y + 0.15), w - 0.6, h - 0.3, boxstyle="round,pad=0,rounding_size=1.1",
                                fc=fc, ec=ec, lw=0.8))


# ------------------------------------------------------------- FFF 1: warping, corner lift
fig, ax = canvas()
ax.add_patch(Rectangle((5, 6), 90, 5, fc=BED, ec=INK, lw=LW))
ax.text(66, 2.2, "heated bed", ha="center", fontsize=17, color=INK)
t = 2.6                                          # layer thickness (drawn)


def arc_layers(ax, xc, yc, r_out, thick, phi, n_layers, fc, centre_above=True, gap=0.35):
    """Continuous layers on concentric arcs, ends cut along radii (perpendicular to the layers)."""
    th = np.linspace(-phi, phi, 120); sg = -1 if centre_above else 1
    r = r_out
    for _ in range(n_layers):
        ri = r - thick + gap
        xo, yo = xc + r * np.sin(th), yc + sg * r * np.cos(th)
        xi, yi = xc + ri * np.sin(th), yc + sg * ri * np.cos(th)
        ax.fill(np.r_[xo, xi[::-1]], np.r_[yo, yi[::-1]], fc=fc, ec=INK, lw=0.7)
        r -= thick


R = 120.0
arc_layers(ax, 50, 11.2 + R, R, t, 0.31, 6, PART)              # bottom layer touches the bed at the centre
top = 11.2 + 6 * t + 9.0
ax.plot([7, 93], [top + 13, top + 13], color=GREY, lw=1.0, ls="--")
for xe in (7, 93):
    ax.plot([xe, xe], [top + 11.8, top + 14.2], color=GREY, lw=1.0)              # length as laid
ax.text(50, top + 14.2, "length as laid, hot", ha="center", fontsize=15, color=GREY)
arrow(ax, 7, top + 8.5, 17, top + 8.5); arrow(ax, 93, top + 8.5, 83, top + 8.5)
ax.text(50, top + 7.5, "each layer shrinks as it cools", ha="center", fontsize=17, color=RED)
label(ax, "corners\nlift", (14.6, 26), (1, 34))
label(ax, "gap", (19, 13.0), (24, 3.0))
save(fig, "02_pl_defect_warping")

# ------------------------------------------------------------- FFF 2: weak layers, delamination
fig, ax = canvas()
ax.add_patch(Rectangle((8, 4), 84, 4, fc=BED, ec=INK, lw=LW))
h = 5.2
for k in range(8):
    off = 2.5 if k % 2 else 0.0
    dy = 3.0 if k >= 4 else 0.0          # the stack splits between layers 3 and 4
    for i in range(8):
        x = 12 + off + i * 9.2
        ax.add_patch(Ellipse((x + 4.6, 8 + h / 2 + k * (h - 0.8) + dy), 9.6, h, fc=PART, ec=INK, lw=0.8))
ax.plot([12, 88], [8 + 4 * (h - 0.8) + 1.2, 8 + 4 * (h - 0.8) + 1.2], color=RED, lw=1.4, ls=(0, (4, 2)))
arrow(ax, 50, 49, 50, 58); arrow(ax, 96, 30, 96, 30)
ax.text(52, 55.5, "load across the layers", ha="left", fontsize=17, color=RED)
label(ax, "crack along a layer", (80, 26.8), (64, 2.0 + 0.1))
label(ax, "small neck: weld\ncooled below T$_g$ too soon", (25.5, 15.6), (2, 52))
save(fig, "02_pl_defect_weak_layers")

# ------------------------------------------------------------- FFF 3: wet filament, bubbles and strings
fig, ax = canvas()
ax.add_patch(Rectangle((4, 4), 92, 4, fc=BED, ec=INK, lw=LW))
ax.add_patch(Polygon([[16, 50], [30, 50], [30, 38], [25, 32], [21, 32], [16, 38]], fc="#c8c8c8", ec=INK, lw=LW))
ax.add_patch(Rectangle((21.2, 50), 3.6, 12, fc=PART, ec=INK, lw=0.8))
ax.text(28, 58, "wet filament", fontsize=17, color=INK)
ax.add_patch(FancyBboxPatch((10, 8.2), 50, 5.0, boxstyle="round,pad=0,rounding_size=2.4", fc=PART, ec=INK, lw=0.8))
ax.add_patch(Polygon([[21.2, 32], [24.8, 32], [26, 13], [20, 13]], fc=PART, ec=INK, lw=0.8))
rng = np.random.default_rng(3)
for _ in range(14):
    x, y = rng.uniform(12, 58), rng.uniform(9.3, 12.2)
    ax.add_patch(Circle((x, y), rng.uniform(0.5, 1.1), fc="white", ec=INK, lw=0.6))
for x, y, r in [(23, 22, 1.0), (22.6, 27, 0.7), (32, 30, 1.4), (35, 35, 1.0), (30, 39, 0.8)]:
    ax.add_patch(Circle((x, y), r, fc=WATER, ec=BLUE, lw=0.8))
label(ax, "steam bursts at the exit", (33, 31), (40, 44), color=BLUE)
ax.add_patch(Rectangle((68, 8.2), 9, 18, fc=PART, ec=INK, lw=0.8))
ax.add_patch(Rectangle((86, 8.2), 9, 18, fc=PART, ec=INK, lw=0.8))
for yy in (24, 21, 17.5):
    xs = np.linspace(77, 86, 40)
    ax.plot(xs, yy - 2.2 * np.sin(np.pi * (xs - 77) / 9), color=INK, lw=0.6)
label(ax, "strings", (81.5, 19.5), (74, 36))
label(ax, "porous, rough road", (40, 11), (40, 20))
save(fig, "02_pl_defect_wet_filament")

# ------------------------------------------------------------- VPP 1: trapped resin, cupping
fig, ax = canvas()
ax.add_patch(Rectangle((6, 2), 88, 16, fc=RESIN, ec=INK, lw=LW))           # vat with resin
ax.add_patch(Rectangle((6, 2), 88, 1.6, fc="#e8eef6", ec=INK, lw=0.8))   # window / film
ax.add_patch(Rectangle((24, 50), 52, 5, fc="#c8c8c8", ec=INK, lw=LW))    # build platform
ax.add_patch(Rectangle((47, 55), 6, 7.6, fc="#c8c8c8", ec=INK, lw=LW))
# hollow part hanging from the platform: an upside-down cup, open towards the window
ax.add_patch(Polygon([[30, 50], [70, 50], [70, 6], [64, 6], [64, 44], [36, 44], [36, 6], [30, 6]], fc=PART, ec=INK, lw=LW))
ax.add_patch(Rectangle((36, 6), 28, 38, fc=RESIN, ec="none"))
ax.plot([36, 64], [6, 6], color=PART_D, lw=4)                              # the closing layer being cured
arrow(ax, 50, 26, 50, 36, color=BLUE)
ax.text(50, 20, "suction at\nevery peel", ha="center", fontsize=17, color=BLUE)
label(ax, "trapped\nliquid resin", (44, 14), (73, 30))
label(ax, "vent and drain holes", (67, 47), (97, 59), ha="right", color=GREEN)
ax.add_patch(Rectangle((64, 46.5), 6, 1.8, fc="white", ec=GREEN, lw=1.0, ls="--"))
save(fig, "02_pl_defect_trapped_resin")

# ------------------------------------------------------------- VPP 2: over-cure, lost detail
fig, ax = canvas()
L = 5.0
for k in range(7):
    y = 10 + k * L
    ax.add_patch(Rectangle((10, y), 80, L, fc=PART, ec=INK, lw=0.6))
ax.add_patch(Rectangle((40, 10 + 2 * L), 20, 2 * L, fc="white", ec=INK, lw=0.8))   # intended channel
ax.add_patch(Rectangle((40, 10 + 3 * L), 20, 1.0 * L, fc=PART_D, ec=RED, lw=1.0, hatch="///"))   # cured from above
top = 10 + 7 * L
for x in np.linspace(14, 86, 10):
    ax.annotate("", xy=(x, top + 0.3), xytext=(x, top + 8),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.0, mutation_scale=10))
ax.text(50, top + 10.5, "UV light cures each new layer from above", ha="center", fontsize=17, color=BLUE)
label(ax, "C$_d$ > layer: the channel closes", (52, 10 + 3.5 * L), (45, 4.2))
label(ax, "intended channel", (44, 10 + 2.4 * L), (1, 4.2), ha="left")
save(fig, "02_pl_defect_overcure")

# ------------------------------------------------------------- VPP 3: curl and peel failure
fig, ax = canvas()
ax.add_patch(Rectangle((6, 2), 88, 12, fc=RESIN, ec=INK, lw=LW))
ax.add_patch(Rectangle((6, 2), 88, 1.6, fc="#e8eef6", ec=INK, lw=0.8))
ax.add_patch(Rectangle((14, 50), 72, 5, fc="#c8c8c8", ec=INK, lw=LW))
arc_layers(ax, 50, 50 - 140, 140, 3.2, 0.24, 3, PART, centre_above=False, gap=0.0)   # ends bend down, away from the platform
ax.add_patch(Rectangle((40, 4.5), 20, 2.4, fc=PART_D, ec=RED, lw=1.0))   # torn layer stuck on the film
label(ax, "layer torn off, left on the film", (55, 5.7), (22, 19))
arrow(ax, 11, 49, 11, 40); arrow(ax, 89, 49, 89, 40)
label(ax, "gap: the corners pull\noff the platform", (17.5, 48), (1, 32))
label(ax, "newest layer\nshrinks: the\npart curls", (62, 40.5), (74, 27), ha="left")
save(fig, "02_pl_defect_curl_peel")
