"""01_ir_* schemes of the introduction deck (chapter 01), course drawing style:
plain cross-sections, pale flat fills, thin dark outlines, few labels with leader lines, no title.
Colour convention of 02_technologies/README.md: feedstock pale yellow / orange, part blue / slate,
mould grey hatching, tools light grey, carrier fluid pale cyan, motion dark arrow, heat orange.

  python 01_introduction/figures/01_ir_schemes.py      ->  PNG + PDF next to this file

  01_ir_bee_comb_scheme        wax scale -> chewed wax -> circular cell -> rounded hexagon, cell sizes
  01_ir_spider_spinning_scheme gland, tapering duct (pH, ions, water, shear), spigot, fibre; orb web
  01_ir_industry_timeline      1733 -> 2026, four industrial revolutions and the AM milestones
  01_ir_subtractive_additive   block -> machine -> part + chips  /  feedstock -> printer -> part
  01_ir_am_ingredients         digital model, feedstock, energy, motion, control around a part
  01_ir_kasko_workflow         model -> print the master -> smooth -> cast silicone -> fill, freeze, unmould
  01_ir_linear_vs_on_demand    classic shoe supply chain vs print-on-demand platform (Zellerfeld)
  01_ir_timeline_strip_<key>   era band + years in one line, the slide's event in magenta (slides 11-16)
  01_ir_shoes_am_timeline      Nike and Adidas 2013-2021: prototyping vs end-use printed parts
  01_ir_midsole_dfam           moulded foam vs graded lattice midsole; glued stack vs one printed part
  01_ir_breakeven_moulding_am  cost per pair vs volume, moulding vs printing (illustrative values)
  01_ir_shoe_supply_chain      classic 18-month footwear chain vs printed / automated near the customer
  01_ir_business_chains        five chains design -> end of life (classic, Kasko, Adidas, Nike, Zellerfeld), printed steps in magenta
  01_ir_industry4_pillars      the nine technologies of Industry 4.0 (BCG 2015), icons in the Industry 4.0 colour
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Rectangle, Polygon, FancyBboxPatch, Circle, Ellipse, RegularPolygon,
                                FancyArrowPatch, Wedge)

plt.rcParams["font.family"] = "Inter"
plt.rcParams["font.size"] = 14
plt.rcParams["hatch.linewidth"] = 0.6

HERE = Path(__file__).resolve().parent
INK, GREY = "#1b2433", "#566170"
FEED, FEED_D = "#f3e3b5", "#e2c66f"        # feedstock (kitchen pale yellow)
ORANGE = "#eba56a"                          # feedstock (industry)
PART, PART_D = "#9aa7b8", "#7d8ca0"         # part (slate)
BLUE = "#bcd3ea"                            # part (kitchen blue)
TOOL = "#d9d9d9"                            # tools
WATER = "#dfeef4"                           # carrier fluid
KICK_C = "#c4561a"
HOT = "#c4561a"; GREEN = "#1f7a5c"; DBLUE = "#2f5f9e"; MAG = "#b03a8e"
LW = 1.0


def canvas(w, h, xmax=100):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, xmax); ax.set_ylim(0, xmax * h / w); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def save(fig, stem, transparent=False):
    for ext in ("png", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=200, facecolor="none" if transparent else "white",
                    transparent=transparent)
    plt.close(fig)
    print("ok", stem)


def arrow(ax, x0, y0, x1, y1, color=INK, lw=1.5, ms=14, style="-|>"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def label(ax, text, xy, xyt, ha="left", va="center", color=INK, fs=13):
    ax.annotate(text, xy=xy, xytext=xyt, ha=ha, va=va, fontsize=fs, color=color,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkA=2, shrinkB=1))


def step(ax, x, y, n, color=INK):
    ax.add_patch(Circle((x, y), 1.9, fc="white", ec=color, lw=1.2, zorder=5))
    ax.text(x, y - 0.1, str(n), ha="center", va="center", fontsize=12, fontweight="bold", color=color, zorder=6)


def box(ax, x, y, w, h, text, fc="white", ec=INK, fs=13, color=INK, lw=LW, bold=False, r=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color,
            fontweight="bold" if bold else "normal", linespacing=1.25)


# --------------------------------------------------------------------------------------- bees
def bee_comb():
    fig, ax = canvas(7.0, 4.38)
    # 1 wax scale from the abdomen (4 pairs of wax glands on the underside)
    ax.add_patch(Ellipse((13, 44), 20, 10, fc="#e9dcc0", ec=INK, lw=LW))        # abdomen, side view
    for i in range(4):
        ax.add_patch(Rectangle((6.5 + 3.7 * i, 38.6), 2.6, 1.3, fc=FEED_D, ec=INK, lw=0.6))
    ax.add_patch(Ellipse((10.5, 33.2), 5.5, 1.6, fc=FEED, ec=INK, lw=0.8))      # a scale
    label(ax, "wax glands, 4 pairs", (9, 39.4), (1.5, 55), fs=12)
    label(ax, "wax scale ≈ 1 mg", (10.5, 33.2), (2, 26), fs=12)
    step(ax, 3, 46, 1)
    # 2 chewed with saliva
    ax.add_patch(Polygon([[29, 33], [33, 39], [39, 37], [41, 33], [36, 30]], closed=True, fc=FEED_D, ec=INK, lw=LW))
    ax.text(35, 25.5, "chewed,\nmixed with saliva", ha="center", va="center", fontsize=12, color=INK)
    step(ax, 27, 46, 2)
    arrow(ax, 21, 40, 27.5, 37)
    arrow(ax, 42.5, 35, 49, 35)
    # 3 cells: laid as circles, warm wax flows into rounded hexagons
    step(ax, 51, 46, 3)
    r = 3.4
    for j, (cx, cy) in enumerate([(57, 38), (57 + 2 * r, 38), (57 + r, 38 - 1.732 * r), (57 + 3 * r, 38 - 1.732 * r)]):
        ax.add_patch(Circle((cx, cy), r, fc="white", ec=FEED_D, lw=2.4))
    ax.text(62, 25.0, "laid as circles", ha="center", fontsize=12, color=INK)
    arrow(ax, 73.5, 35, 78.5, 35, color=HOT)
    ax.text(76, 40, "warm\nwax flows", ha="center", fontsize=11, color=HOT, linespacing=1.1)
    rh = 3.6
    for (cx, cy) in [(84, 38), (84 + 1.732 * rh, 38), (84 + 0.866 * rh, 38 - 1.5 * rh), (84 + 2.598 * rh, 38 - 1.5 * rh)]:
        ax.add_patch(RegularPolygon((cx, cy), 6, radius=rh, orientation=0, fc="white", ec=FEED_D, lw=2.4))
    ax.text(89, 25.0, "rounded hexagons", ha="center", fontsize=12, color=INK)
    # bottom: the hexagonal cell with its sizes
    cx, cy, R = 22, 12.0, 6.5
    ax.add_patch(RegularPolygon((cx, cy), 6, radius=R, orientation=np.pi / 6, fc=BLUE, ec=INK, lw=1.4))
    ax.add_patch(RegularPolygon((cx, cy), 6, radius=R - 0.9, orientation=np.pi / 6, fc="white", ec=INK, lw=0.8))
    w = R * np.sqrt(3)
    ax.annotate("", xy=(cx - w / 2, cy - R - 1.4), xytext=(cx + w / 2, cy - R - 1.4),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9))
    ax.text(cx + w / 2 + 2, cy - R - 1.0, "5.2–5.4 mm, worker cell", fontsize=12, va="center", color=INK)
    label(ax, "wall ≈ 0.07 mm", (cx + w / 2 - 0.4, cy + 2), (40, 14), fs=12)
    ax.text(62, 6.5, "hexagons share every wall:\nleast wax per cell", fontsize=12, color=GREY, va="center",
            linespacing=1.3)
    save(fig, "01_ir_bee_comb_scheme")


# ------------------------------------------------------------------------------------ spiders
def spider_spinning():
    fig, ax = canvas(7.0, 4.38)
    # gland sac with liquid dope
    ax.add_patch(Ellipse((14, 42), 20, 13, fc=WATER, ec=INK, lw=LW))
    ax.text(14, 42, "dope\n30–50 % protein\npH > 6.3", ha="center", va="center", fontsize=11.5, color=INK,
            linespacing=1.2)
    label(ax, "gland sac", (6, 47), (1.5, 58), fs=12)
    # S-shaped, tapering duct
    t = np.linspace(0, 1, 200)
    x = 24 + 46 * t
    y = 42 - 6 * np.sin(2 * np.pi * t) * (1 - 0.3 * t) - 6 * t
    wdt = 3.2 * (1 - t) + 0.5
    ax.fill(np.r_[x, x[::-1]], np.r_[y + wdt / 2, (y - wdt / 2)[::-1]], fc=WATER, ec=INK, lw=LW)
    # gradient of solidification along the duct
    for k in range(0, 200, 12):
        a = k / 200
        ax.plot([x[k], x[k]], [y[k] - wdt[k] / 2 * a, y[k] + wdt[k] / 2 * a], color=PART_D, lw=1.1 * a + 0.2)
    label(ax, "pH falls to ≈ 5.7", (36, y[25] + 1.5), (30, 56), fs=12)
    label(ax, "ions exchanged, water removed", (50, y[56] - 1.5), (34, 27.5), fs=12)
    label(ax, "shear and stretch\nalign the chains", (64, y[86]), (70, 50), fs=12)
    # spigot and fibre pulled by a leg
    ax.add_patch(Polygon([[70, 35.8], [74, 37], [74, 34.6]], closed=True, fc=TOOL, ec=INK, lw=0.8))
    ax.plot([74, 98], [35.8, 35.8], color=PART_D, lw=2.0)
    arrow(ax, 88, 33.2, 97, 33.2)
    ax.text(98, 31.5, "fibre, a few µm,\ndrawn by the legs", ha="right", va="top", fontsize=12, color=INK)
    # orb web
    cx, cy = 18, 12.5
    for a in np.linspace(0, 2 * np.pi, 17)[:-1]:
        ax.plot([cx, cx + 11 * np.cos(a)], [cy, cy + 11 * np.sin(a)], color=INK, lw=0.9)
    th = np.linspace(0, 10 * np.pi, 600); rr = 2.0 + 8.5 * th / th.max()
    ax.plot(cx + rr * np.cos(th), cy + rr * np.sin(th), color=FEED_D, lw=1.0)
    ax.add_patch(Polygon([[cx - 12, cy - 11.5], [cx + 12, cy - 11.5], [cx + 12, cy + 11.5], [cx - 12, cy + 11.5]],
                         closed=True, fill=False, ec=INK, lw=1.4))
    ax.text(38, 19, "frame and radii: dragline silk (stiff, strong)", fontsize=12, color=INK, va="center")
    ax.text(38, 12.5, "capture spiral: flagelliform silk (stretchy, sticky)", fontsize=12, color="#9b7a17",
            va="center")
    ax.text(38, 6, "room temperature, water-based, no heat", fontsize=12, color=GREY, va="center")
    save(fig, "01_ir_spider_spinning_scheme")


# ------------------------------------------------------------------------------------ timeline
def industry_timeline():
    fig, ax = canvas(11.9, 4.0, xmax=170)
    H = 170 * 4.0 / 11.9

    # non-linear axis: 1700 -> 2030, compressed before 1900
    def X(yr):
        knots_y = [1700, 1800, 1900, 1950, 2000, 2030]
        knots_x = [4, 24, 52, 80, 122, 151]
        return float(np.interp(yr, knots_y, knots_x))

    y0 = 22
    eras = [("Industry 1.0", "steam, mechanical looms", 1784, 1870, "#f0a46c"),
            ("Industry 2.0", "electricity, mass production", 1870, 1969, "#f3c27a"),
            ("Industry 3.0", "electronics, automation", 1969, 2011, "#7fb3bd"),
            ("Industry 4.0", "cyber-physical systems", 2011, 2030, "#3f7f8c")]
    for name, sub, a, b, c in eras:
        ax.add_patch(Rectangle((X(a), y0 - 3), X(b) - X(a), 6, fc=c, ec="white", lw=1.5))
        ax.text((X(a) + X(b)) / 2, y0 + 0.6, name, ha="center", va="center", fontsize=12.5, fontweight="bold",
                color="white" if c == "#3f7f8c" else INK)
        ax.text((X(a) + X(b)) / 2, y0 - 6.5, sub, ha="center", va="center", fontsize=11, color=GREY)
    ax.plot([X(1700), X(1784)], [y0, y0], color=GREY, lw=1.0)
    for yr in (1700, 1800, 1900, 1950, 2000):
        ax.plot([X(yr), X(yr)], [y0 - 11, y0 - 12.2], color=GREY, lw=0.8)
        ax.text(X(yr), y0 - 14.3, str(yr), ha="center", fontsize=11, color=GREY)
    ax.plot([X(1700), X(2030)], [y0 - 11, y0 - 11], color=GREY, lw=0.8)
    ax.text(X(1700), y0 - 18, "time axis compressed before 1900", fontsize=10.5, color=GREY)

    events = [(1733, "1733 flying\nshuttle, J. Kay", 31, "up"),
              (1784, "1784 power loom,\nsteam engine", 40, "up"),
              (1913, "1913 moving assembly\nline, Ford", 36, "up"),
              (1950, "1948–75 just in time\nToyota, T. Ohno", 44, "up"),
              (1969, "1969 first PLC\n(Modicon)", 33.5, "up"),
              (1984, "1984 stereolithography\npatents: André et al.,\nHull", 41, "up"),
              (2011, "2011 ‘Industrie 4.0’\nHannover Messe", 33.5, "up"),
              (2026, "today: AM, one of\nthe nine pillars", 44, "up")]
    for yr, txt, yt, _ in events:
        x = X(yr)
        am = yr in (1984, 2026)
        col = MAG if am else INK
        ax.plot([x, x], [y0 + 3, yt - 2.2], color=col, lw=0.9)
        ax.add_patch(Circle((x, y0 + 3), 0.8, fc=col, ec="white", lw=0.6, zorder=5))
        ax.text(x, yt, txt, ha="center", va="bottom", fontsize=11.5, color=col, linespacing=1.2)
    save(fig, "01_ir_industry_timeline")


# --------------------------------------------------------------------- subtractive vs additive
def subtractive_additive():
    fig, ax = canvas(7.0, 4.75)
    # row 1, subtractive: block -> cutter -> part + chips
    yb = 47.5
    ax.add_patch(Rectangle((4, yb - 7), 16, 14, fc=ORANGE, ec=INK, lw=LW))
    ax.text(12, yb - 11.5, "block", ha="center", fontsize=12.5, color=INK)
    arrow(ax, 23, yb, 30, yb)
    ax.add_patch(Rectangle((33, yb - 7), 16, 14, fc=PART, ec=INK, lw=LW))
    ax.add_patch(Polygon([[33, yb + 7], [41, yb + 7], [33, yb - 1]], closed=True, fc="white", ec=INK, lw=0.8,
                         ls="--"))
    ax.add_patch(Rectangle((44, yb + 4), 3, 8, fc=TOOL, ec=INK, lw=0.8))        # end mill
    ax.text(49, yb + 9, "cutter", fontsize=12, color=INK)
    ax.text(41, yb - 11.5, "machining", ha="center", fontsize=12.5, color=INK)
    arrow(ax, 53, yb, 60, yb)
    ax.add_patch(Polygon([[63, yb - 7], [79, yb - 7], [79, yb + 7], [71, yb + 7], [63, yb - 1]], closed=True,
                         fc=PART, ec=INK, lw=LW))
    for k in range(9):
        ax.add_patch(Wedge((85 + (k % 3) * 3.6, yb - 5 + (k // 3) * 3), 1.6, 20, 200, fc=ORANGE, ec=INK, lw=0.5))
    ax.text(71, yb - 11.5, "part", ha="center", fontsize=12.5, color=INK)
    ax.text(88.5, yb - 11.5, "chips", ha="center", fontsize=12.5, color=INK)
    ax.text(2, yb + 15.5, "Subtractive: start big, remove material", fontsize=13, fontweight="bold", color=INK)
    # row 2, additive: feedstock -> printer -> part (+ supports)
    yb = 12
    for k in range(30):
        ax.add_patch(Circle((5 + (k % 6) * 2.6, yb - 5.5 + (k // 6) * 2.6), 1.15, fc=ORANGE, ec=INK, lw=0.5))
    ax.text(12, yb - 11.5, "powder, wire, resin", ha="center", fontsize=12.5, color=INK)
    arrow(ax, 23, yb, 30, yb)
    for i in range(6):
        w = 16 - abs(i - 2.5) * 2.2
        ax.add_patch(Rectangle((41 - w / 2, yb - 7 + i * 2.3), w, 2.3, fc=PART, ec=INK, lw=0.6))
    ax.add_patch(Polygon([[39.5, yb + 10], [42.5, yb + 10], [41, yb + 7.2]], closed=True, fc=TOOL, ec=INK, lw=0.8))
    ax.text(45, yb + 9, "layer by layer", fontsize=12, color=INK)
    ax.text(41, yb - 11.5, "printing", ha="center", fontsize=12.5, color=INK)
    arrow(ax, 53, yb, 60, yb)
    for i in range(6):
        w = 16 - abs(i - 2.5) * 2.2
        ax.add_patch(Rectangle((71 - w / 2, yb - 7 + i * 2.3), w, 2.3, fc=PART, ec=INK, lw=0.6))
    ax.add_patch(Circle((86, yb - 5.5), 1.1, fc=ORANGE, ec=INK, lw=0.5))
    ax.add_patch(Circle((88.6, yb - 5.5), 1.1, fc=ORANGE, ec=INK, lw=0.5))
    ax.text(71, yb - 11.5, "part", ha="center", fontsize=12.5, color=INK)
    ax.text(88.5, yb - 11.5, "little waste", ha="center", fontsize=12.5, color=INK)
    ax.text(2, yb + 15, "Additive: start from nothing, add material", fontsize=13, fontweight="bold", color=INK)
    save(fig, "01_ir_subtractive_additive")


# ------------------------------------------------------------------------------ AM ingredients
def am_ingredients():
    fig, ax = canvas(7.0, 4.38)
    # the part, layer by layer, on a plate
    ax.add_patch(Rectangle((36, 6), 28, 2.2, fc=TOOL, ec=INK, lw=LW))
    for i in range(7):
        w = 16 - i * 1.2
        ax.add_patch(Rectangle((50 - w / 2, 8.2 + i * 2.1), w, 2.1, fc=PART, ec=INK, lw=0.6))
    # nozzle / energy spot
    ax.add_patch(Polygon([[47, 31], [53, 31], [50, 24.3]], closed=True, fc=TOOL, ec=INK, lw=LW))
    ax.add_patch(Rectangle((47, 31), 6, 5, fc=TOOL, ec=INK, lw=LW))
    ax.plot([50, 50], [24.3, 23.0], color=ORANGE, lw=3)
    # five ingredients around
    cards = [(2, 47, "Digital model", "CAD → slices → path", "#e4f1ea", GREEN),
             (2, 27, "Feedstock", "powder, wire, filament,\nresin, paste", "#fbf1dc", "#a8480f"),
             (2, 7, "Energy source", "laser, electron beam,\narc, heater, UV light", "#fbe7dd", HOT),
             (71, 47, "Motion", "gantry, robot arm,\nscanning mirrors", "#eef1f4", INK),
             (71, 27, "Control", "computer, sensors,\nclosed loop", "#e3ecf7", DBLUE)]
    for x, y, head, sub, fc, col in cards:
        ax.add_patch(FancyBboxPatch((x, y), 27, 13.5, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec="none"))
        ax.text(x + 1.6, y + 10.2, head, fontsize=13, fontweight="bold", color=col, va="center")
        ax.text(x + 1.6, y + 4.6, sub, fontsize=11.5, color=INK, va="center", linespacing=1.2)
    arrow(ax, 29.5, 53, 46, 34, color=GREEN)
    arrow(ax, 29.5, 33, 46.5, 33, color="#a8480f")
    arrow(ax, 29.5, 13, 48.5, 22.5, color=HOT)
    arrow(ax, 70.5, 53, 54, 35.5, color=INK)
    arrow(ax, 70.5, 33, 53.8, 33, color=DBLUE)
    ax.text(84.5, 15, "material is added\nin finite steps:\nbead, track, layer, voxel", ha="center",
            va="center", fontsize=12, color=GREY, linespacing=1.25)
    save(fig, "01_ir_am_ingredients")


# ------------------------------------------------------------------------------- Kasko workflow
def kasko_workflow():
    fig, ax = canvas(11.9, 3.3, xmax=170)
    xs = [3, 37, 71, 105, 139]
    heads = ["Model", "Print the master", "Smooth", "Cast the mould", "Fill, freeze, unmould"]
    subs = ["3ds Max, Rhino,\nalgorithmic design", "desktop FFF, PLA,\nup to ≈ 30 h", "sand, prime,\nremove the layers",
            "food-grade silicone\npoured on the master", "mousse, glaze, serve;\nthe mould is reused"]
    for i, (x, h, s) in enumerate(zip(xs, heads, subs)):
        ax.text(x + 14, 9.5, h, ha="center", fontsize=13.5, fontweight="bold", color=INK)
        ax.text(x + 14, 3.8, s, ha="center", va="center", fontsize=11.5, color=GREY, linespacing=1.2)
        step(ax, x + 1.5, 44, i + 1)
        if i < 4:
            arrow(ax, x + 28.5, 28, x + 33, 28)
    # 1 wireframe of bubbles
    for (cx, cy) in [(12, 22), (20, 22), (16, 29), (24, 29), (8, 29), (16, 36)]:
        ax.add_patch(Circle((cx + 1, cy), 4.2, fill=False, ec=DBLUE, lw=0.9))
        ax.add_patch(Ellipse((cx + 1, cy), 8.4, 2.6, fill=False, ec=DBLUE, lw=0.6))
    # 2 printer with master on the bed
    x = 37
    ax.add_patch(Rectangle((x + 2, 15), 24, 26, fill=False, ec=INK, lw=LW))
    ax.add_patch(Rectangle((x + 4, 17), 20, 1.6, fc=TOOL, ec=INK, lw=0.6))
    for i in range(6):
        w = 13 - abs(i - 2.5) * 1.6
        ax.add_patch(Rectangle((x + 14 - w / 2, 18.6 + i * 1.6), w, 1.6, fc=PART, ec=INK, lw=0.4))
    ax.add_patch(Polygon([[x + 12.5, 33], [x + 15.5, 33], [x + 14, 29.4]], closed=True, fc=TOOL, ec=INK, lw=0.7))
    ax.plot([x + 2, x + 26], [36, 36], color=INK, lw=0.8)
    # 3 smoothed master
    x = 71
    ax.add_patch(Rectangle((x + 4, 17), 20, 1.6, fc=TOOL, ec=INK, lw=0.6))
    th = np.linspace(0, np.pi, 60)
    ax.fill(x + 14 + 7.5 * np.cos(th), 18.6 + 9.6 * np.sin(th), fc=PART, ec=INK, lw=0.8)
    for k in range(4):
        ax.plot([x + 7 + 4 * k, x + 9 + 4 * k], [32, 35], color=GREY, lw=1.0)
    # 4 silicone poured in a box around the master: the mould (grey hatching)
    x = 105
    ax.add_patch(Rectangle((x + 3, 15), 22, 19, fc="#efefef", ec=INK, lw=LW, hatch="////"))
    ax.fill(x + 14 + 7.5 * np.cos(th), 15 + 9.6 * np.sin(th), fc=PART, ec=INK, lw=0.8)
    ax.add_patch(Polygon([[x + 20, 42], [x + 23, 42], [x + 21.5, 35]], closed=True, fc=TOOL, ec=INK, lw=0.7))
    # 5 the cake, unmoulded
    x = 139
    ax.add_patch(Rectangle((x + 4, 15), 20, 1.6, fc=TOOL, ec=INK, lw=0.6))
    for (cx, cy) in [(x + 9, 20.5), (x + 14, 20.5), (x + 19, 20.5), (x + 11.5, 25), (x + 16.5, 25), (x + 14, 29.2)]:
        ax.add_patch(Circle((cx, cy), 3.0, fc="#f4f1ea", ec=INK, lw=0.8))
    save(fig, "01_ir_kasko_workflow")


# ---------------------------------------------------------------- linear chain vs on demand
def linear_vs_on_demand():
    fig, ax = canvas(11.9, 4.4, xmax=170)
    W = 18.2; G = 2.6; h = 9
    # classic chain
    y = 41
    ax.text(1, y + 13.5, "Classic chain: design, then make in volume, then sell", fontsize=13.5, fontweight="bold",
            color=INK)
    steps = ["Brand\ndesign", "Moulds\n(tooling)", "Factory\nfar away", "Ship\n(weeks)", "Warehouse\nstock",
             "Retailer\nsizes", "Consumer", "Landfill"]
    for i, s in enumerate(steps):
        x = 1 + i * (W + G)
        fc = "#efefef" if i in (1,) else ("#fbe7dd" if i == 7 else "white")
        box(ax, x, y, W, h, s, fc=fc, fs=11.5)
        if i < len(steps) - 1:
            arrow(ax, x + W + 0.2, y + h / 2, x + W + G - 0.2, y + h / 2, lw=1.2, ms=10)
    for i in (2, 4, 5):          # inventory piles up
        x = 1 + i * (W + G) + W / 2
        ax.add_patch(Polygon([[x - 2.2, y - 1.2], [x + 2.2, y - 1.2], [x, y - 4.8]], closed=True, fc=FEED_D, ec=INK,
                             lw=0.6))
    ax.text(1 + 4 * (W + G) + W / 2, y - 7.2, "stock at every step", ha="center", fontsize=11, color=GREY)
    # print on demand
    y = 9
    ax.text(1, y + 13.5, "Print on demand: sell first, then print near the customer", fontsize=13.5,
            fontweight="bold", color=GREEN)
    steps2 = ["Designer\nuploads", "Platform\nshop", "Foot scan\n(phone)", "Print\none pair", "Consumer",
              "Return\nworn pair", "Grind,\nnew filament"]
    xs = []
    for i, s in enumerate(steps2):
        x = 1 + i * (W + G)
        xs.append(x)
        box(ax, x, y, W, h, s, fc="#e4f1ea" if i in (3, 6) else "white", fs=11.5)
        if i < len(steps2) - 1:
            arrow(ax, x + W + 0.2, y + h / 2, x + W + G - 0.2, y + h / 2, lw=1.2, ms=10, color=GREEN)
    # loop back from regrind to print
    xa, xb = xs[6] + W / 2, xs[3] + W / 2
    ax.plot([xa, xa], [y, y - 4.5], color=GREEN, lw=1.2)
    ax.plot([xa, xb], [y - 4.5, y - 4.5], color=GREEN, lw=1.2)
    arrow(ax, xb, y - 4.5, xb, y - 0.2, color=GREEN, lw=1.2, ms=10)
    ax.text((xa + xb) / 2, y - 7.6, "one material (TPU): the shoe becomes the next feedstock", ha="center",
            fontsize=11, color=GREEN)
    save(fig, "01_ir_linear_vs_on_demand")


# ------------------------------------------------------------- timeline strip (slides 11-16)
ERAS = [("Industry 1.0", 1784, 1870, "#f0a46c", INK), ("Industry 2.0", 1870, 1969, "#f3c27a", INK),
        ("Industry 3.0", 1969, 2011, "#7fb3bd", INK), ("Industry 4.0", 2011, 2030, "#3f7f8c", "white")]
I4 = "#3f7f8c"
STRIP_EVENTS = {"kay": (1733, None, "1733 flying shuttle"), "ford": (1913, None, "1913 moving assembly line"),
                "ohno": (1948, 1975, "1948–75 Toyota, just in time"),
                "andre": (1984, None, "16 July 1984 French stereolithography patent"),
                "hull": (1984, None, "8 Aug 1984 Hull's stereolithography patent"),
                "industry4": (2011, None, "2011 Industrie 4.0")}


def timeline_strip(key):
    """Era band and years merged in one line, with this slide's event highlighted (magenta)."""
    W, Hh = 11.9, 0.8
    fig, ax = canvas(W, Hh, xmax=170)

    def X(yr):
        return float(np.interp(yr, [1700, 1800, 1900, 1950, 2000, 2030], [1, 25, 57, 84, 130, 169]))

    yb, hb = 1.6, 4.4
    ax.add_patch(Rectangle((X(1700), yb + hb / 2 - 0.15), X(1784) - X(1700), 0.3, fc=GREY, ec="none"))
    for name, a, b, c, tc in ERAS:
        ax.add_patch(Rectangle((X(a), yb), X(b) - X(a), hb, fc=c, ec="white", lw=1.2))
        ax.text(X(a) + 1.0, yb + hb / 2, f"{a}  {name}", ha="left", va="center", fontsize=10.5,
                fontweight="bold", color=tc)
    ax.text(X(1700), yb + hb / 2 + 1.0, "1700", ha="left", va="bottom", fontsize=9.5, color=GREY)
    for k, (yr, yr2, txt) in STRIP_EVENTS.items():
        if k == key:
            continue
        ax.add_patch(Circle((X(yr), yb + hb), 0.55, fc=INK, ec="white", lw=0.5, zorder=5))
    yr, yr2, txt = STRIP_EVENTS[key]
    x = X(yr)
    if yr2:
        ax.add_patch(Rectangle((x, yb + hb - 0.25), X(yr2) - x, 0.9, fc=MAG, ec="none", zorder=6))
        x = (x + X(yr2)) / 2
    else:
        ax.add_patch(Circle((x, yb + hb), 1.0, fc=MAG, ec="white", lw=0.8, zorder=6))
    ha = "left" if x < 30 else ("right" if x > 140 else "center")
    ax.text(x + (1.6 if ha == "left" else -1.6 if ha == "right" else 0), yb + hb + 1.2, txt, ha=ha, va="bottom",
            fontsize=11, fontweight="bold", color=MAG)
    save(fig, f"01_ir_timeline_strip_{key}", transparent=True)


# ------------------------------------------------------------- Industry 4.0: nine technologies
def _icon(ax, kind, cx, cy, s=3.2, c=I4):
    lw = 1.6
    n0, l0 = len(ax.patches), len(ax.lines)
    _draw_icon(ax, kind, cx, cy, s, c, lw)
    for a in list(ax.patches)[n0:] + list(ax.lines)[l0:]:
        a.set_zorder(4)


def _draw_icon(ax, kind, cx, cy, s, c, lw):
    if kind == "robot":
        ax.add_patch(Rectangle((cx - s * .55, cy - s), s * 1.1, s * .35, fc=c, ec=c))
        ax.plot([cx, cx - s * .25, cx + s * .55], [cy - s * .65, cy + s * .35, cy + s * .55], color=c, lw=lw * 1.8,
                solid_capstyle="round")
        for (px, py) in [(cx, cy - s * .65), (cx - s * .25, cy + s * .35)]:
            ax.add_patch(Circle((px, py), s * .14, fc="white", ec=c, lw=lw))
        ax.plot([cx + s * .55, cx + s * .8, cx + s * .8], [cy + s * .55, cy + s * .75, cy + s * .3], color=c, lw=lw)
    elif kind == "gear":
        t = np.linspace(0, 2 * np.pi, 97)
        r = s * (0.72 + 0.16 * (np.cos(8 * t) > 0))
        ax.fill(cx + r * np.cos(t), cy + r * np.sin(t), fc=c, ec=c)
        ax.add_patch(Circle((cx, cy), s * .3, fc="white", ec="white"))
    elif kind == "network":
        pts = [(cx - s * .7, cy - s * .5), (cx + s * .7, cy - s * .5), (cx, cy + s * .7), (cx, cy - s * .05)]
        for a in pts[:3]:
            ax.plot([a[0], pts[3][0]], [a[1], pts[3][1]], color=c, lw=lw)
        for i, (px, py) in enumerate(pts):
            ax.add_patch(Circle((px, py), s * (.28 if i == 3 else .22), fc=c if i == 3 else "white", ec=c, lw=lw))
    elif kind == "wifi":
        for r in (0.4, 0.75, 1.1):
            ax.add_patch(Wedge((cx, cy - s * .6), s * r, 45, 135, width=s * .16, fc=c, ec="none"))
        ax.add_patch(Circle((cx, cy - s * .6), s * .14, fc=c, ec=c))
    elif kind == "lock":
        ax.add_patch(FancyBboxPatch((cx - s * .6, cy - s * .8), s * 1.2, s * .95, boxstyle="round,pad=0,rounding_size=0.3",
                                    fc=c, ec=c))
        ax.add_patch(Wedge((cx, cy + s * .15), s * .45, 0, 180, width=s * .16, fc=c, ec="none"))
        ax.plot([cx + s * .45 - s * .08] * 2, [cy + s * .15, cy + s * .1], color=c, lw=lw)
        ax.plot([cx - s * .45 + s * .08] * 2, [cy + s * .15, cy + s * .1], color=c, lw=lw)
        ax.add_patch(Circle((cx, cy - s * .35), s * .13, fc="white", ec="white"))
    elif kind == "cloud":
        for (dx, dy, r) in [(-.45, -.1, .42), (0.05, .2, .58), (.5, -.1, .4)]:
            ax.add_patch(Circle((cx + dx * s, cy + dy * s), r * s, fc=c, ec=c))
        ax.add_patch(Rectangle((cx - s * .45, cy - s * .52), s * .95, s * .42, fc=c, ec=c))
    elif kind == "am":
        for i in range(4):
            w = s * (1.4 - i * .22)
            ax.add_patch(Rectangle((cx - w / 2, cy - s * .9 + i * s * .32), w, s * .3, fc=c, ec="white", lw=0.6))
        ax.add_patch(Polygon([[cx - s * .25, cy + s * .95], [cx + s * .25, cy + s * .95], [cx, cy + s * .55]],
                             closed=True, fc=c, ec=c))
    elif kind == "ar":
        for dx in (-.5, .5):
            ax.add_patch(FancyBboxPatch((cx + dx * s - s * .38, cy - s * .3), s * .76, s * .55,
                                        boxstyle="round,pad=0,rounding_size=0.25", fc=c, ec=c))
        ax.plot([cx - s * .12, cx + s * .12], [cy + s * .05] * 2, color=c, lw=lw)
        ax.plot([cx - s * .88, cx - s * 1.05], [cy + s * .2, cy + s * .35], color=c, lw=lw)
        ax.plot([cx + s * .88, cx + s * 1.05], [cy + s * .2, cy + s * .35], color=c, lw=lw)
    elif kind == "data":
        for i, h in enumerate((.6, 1.0, 1.4)):
            ax.add_patch(Rectangle((cx - s * .8 + i * s * .42, cy - s * .8), s * .3, h * s, fc=c, ec=c))
        ax.add_patch(Circle((cx + s * .45, cy + s * .15), s * .38, fc="white", ec=c, lw=lw * 1.2))
        ax.plot([cx + s * .72, cx + s * 1.0], [cy - s * .12, cy - s * .42], color=c, lw=lw * 1.8)


def industry4_pillars():
    fig, ax = canvas(6.0, 4.1)
    cx, cy, R = 50, 34, 23
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=I4, lw=1.0, ls=(0, (2, 3))))
    ax.text(cx, cy + 1.5, "Industry 4.0", ha="center", va="center", fontsize=15, fontweight="bold", color=I4)
    ax.text(cx, cy - 4, "nine technologies", ha="center", va="center", fontsize=11, color=GREY)
    items = [("robot", "Autonomous robots"), ("gear", "Simulation"), ("network", "System\nintegration"),
             ("wifi", "Internet\nof Things"), ("lock", "Cybersecurity"), ("cloud", "Cloud\ncomputing"),
             ("am", "Additive\nmanufacturing"), ("ar", "Augmented\nreality"), ("data", "Big data,\nanalytics")]
    for i, (kind, lab) in enumerate(items):
        a = np.pi / 2 - i * 2 * np.pi / 9
        x, y = cx + R * np.cos(a), cy + R * np.sin(a)
        am = kind == "am"
        ax.add_patch(Circle((x, y), 5.0, fc="white", ec=MAG if am else I4, lw=1.6 if am else 0.9, zorder=2))
        _icon(ax, kind, x, y, s=2.9, c=MAG if am else I4)
        ca = np.cos(a)
        ha = "center" if abs(ca) < 0.3 else ("left" if ca > 0 else "right")
        lx = x + (6.4 if ha == "left" else -6.4 if ha == "right" else 0)
        ly = y + (7.2 if np.sin(a) > 0.8 else 0) if ha == "center" else y
        if ha == "center" and np.sin(a) < 0:
            ly = y - 7.2
        ax.text(lx, ly, lab, ha=ha, va="center", fontsize=11.5, color=MAG if am else INK,
                fontweight="bold" if am else "normal", linespacing=1.1)
    save(fig, "01_ir_industry4_pillars")


# ------------------------------------------------------------- running shoes: Nike and Adidas
def shoes_am_timeline():
    """Two lanes, 2012-2021: prototyping uses (blue) and end-use parts (magenta)."""
    fig, ax = canvas(7.0, 4.3)

    def X(yr):
        return 14 + (yr - 2012.6) * 9.6

    lanes = [("Nike", 38, KICK_C), ("Adidas", 14, DBLUE)]
    for name, y, c in lanes:
        ax.plot([X(2012.6), X(2021.4)], [y, y], color=GREY, lw=1.0)
        ax.text(1, y, name, fontsize=13, fontweight="bold", color=c, va="center")
    for yr in range(2013, 2022):
        ax.plot([X(yr), X(yr)], [2.8, 3.6], color=GREY, lw=0.8)
        ax.text(X(yr), 0.6, str(yr), ha="center", fontsize=10.5, color=GREY)
    ax.plot([X(2012.6), X(2021.4)], [3.2, 3.2], color=GREY, lw=0.8)
    ev = [(2013.15, 38, "SLS cleat plate\nVapor Laser Talon", MAG, 1),
          (2013.5, 38, "12 rounds of sole\nsamples in 6 months", DBLUE, -1),
          (2018.3, 38, "Flyprint TPU upper:\nprototyping 16× faster", MAG, 1),
          (2013.5, 14, "sample check:\n4–6 weeks → 1–2 days", DBLUE, 1),
          (2015.6, 14, "Futurecraft 3D\n(Materialise)", DBLUE, -1),
          (2017.3, 14, "Futurecraft 4D, Carbon DLS\n5 000 → 100 000 pairs", MAG, 1),
          (2016.5, 14, "", "#8a8a8a", 0)]
    ax.add_patch(Rectangle((X(2016.0), 12.6), X(2020.3) - X(2016.0), 2.8, fc="#d9d9d9", ec="none", zorder=1))
    ax.text(X(2018.9), 8.2, "Speedfactory Ansbach,\nAtlanta 2016–2020", ha="center", va="center", fontsize=10.5,
            color=GREY, linespacing=1.15)
    for yr, y, txt, c, side in ev:
        if not txt:
            continue
        ax.add_patch(Circle((X(yr), y), 1.0, fc=c, ec="white", lw=0.8, zorder=5))
        ty = y + 3.2 if side > 0 else y - 3.2
        ax.text(X(yr) + (0 if yr > 2014 else 1.6), ty, txt, ha="center" if yr > 2014 else "left",
                va="bottom" if side > 0 else "top", fontsize=10.5, color=c, linespacing=1.15)
    ax.add_patch(Circle((50, 58.6), 0.9, fc=DBLUE, ec="none")); ax.text(52, 58.6, "prototyping", fontsize=10.5,
                                                                         va="center", color=INK)
    ax.add_patch(Circle((72, 58.6), 0.9, fc=MAG, ec="none")); ax.text(74, 58.6, "end-use part", fontsize=10.5,
                                                                       va="center", color=INK)
    save(fig, "01_ir_shoes_am_timeline")


def _midsole_outline(x0, y0, L=40, H=9):
    t = np.linspace(0, 1, 120)
    top = y0 + H * (0.55 + 0.45 * (1 - t) ** 0.7)
    bot = y0 + 0.8 * np.sin(np.pi * np.clip((t - 0.75) / 0.25, 0, 1)) ** 2
    xs = x0 + L * (1 - t)            # toe at the left, heel at the right
    return xs, top, bot


def midsole_dfam():
    fig, ax = canvas(7.0, 4.95)
    T = 8.0                                    # vertical offset of the top panels
    # top-left: uniform foam
    xs, top, bot = _midsole_outline(3, 39 + T)
    ax.fill(np.r_[xs, xs[::-1]], np.r_[top, bot[::-1]], fc=FEED, ec=INK, lw=LW)
    ax.text(23, 55 + T, "Moulded foam (EVA)", ha="center", fontsize=12.5, fontweight="bold", color=INK)
    ax.text(23, 35 + T, "same foam everywhere", ha="center", fontsize=11, color=GREY)
    # top-right: graded lattice
    x0, y0, L = 54, 39 + T, 40
    xs, top, bot = _midsole_outline(x0, y0, L)
    ax.fill(np.r_[xs, xs[::-1]], np.r_[top, bot[::-1]], fc="white", ec=INK, lw=LW)
    xc = x0 + 0.6
    while xc < x0 + L - 0.5:
        frac = (xc - x0) / L                   # 0 toe, 1 heel
        cell = 1.5 + 2.4 * frac                # small stiff cells at the toe, large soft cells at the heel
        ht = y0 + 9 * (0.55 + 0.45 * frac ** 0.7)
        yc = y0 + 0.4
        while yc + cell < ht - 0.1 + cell * 0.5:
            ax.add_patch(Rectangle((xc, yc), cell * 0.9, min(cell * 0.9, ht - yc - 0.2), fill=False, ec=PART_D,
                                   lw=0.9 if frac < 0.5 else 0.6))
            yc += cell
        xc += cell
    ax.text(74, 55 + T, "Printed lattice (DLS)", ha="center", fontsize=12.5, fontweight="bold", color=MAG)
    label(ax, "forefoot: small, stiff cells\nreturn energy", (59, 44 + T), (50, 30.5 + T), fs=10.5)
    label(ax, "heel: large, soft cells\nabsorb the impact", (88, 45 + T), (79, 30.5 + T), fs=10.5)
    # bottom-left: glued stack of four materials
    yb = 9.0
    ax.text(23, yb + 21, "Glued stack: 4–5 parts + glue", ha="center", fontsize=12, fontweight="bold", color=INK)
    names = [("insole", "#efefef"), ("midsole foam", FEED), ("plate", PART), ("outsole rubber", "#5c5c5c")]
    for i, (n, c) in enumerate(names):
        y = yb + 15 - i * 4.2
        ax.add_patch(FancyBboxPatch((6, y), 34, 2.4, boxstyle="round,pad=0,rounding_size=1.1", fc=c, ec=INK, lw=0.7))
        ax.text(42, y + 1.2, n, va="center", fontsize=10.5, color=INK)
        if i < 3:
            ax.plot([8, 38], [y - 0.9, y - 0.9], color=HOT, lw=1.0, ls=(0, (2, 2)))
    ax.text(23, yb - 0.6, "glue lines (orange)", ha="center", fontsize=10, color=HOT)
    # bottom-right: one printed lattice, graded through the thickness like the stack
    ax.text(77, yb + 21, "Printed: 1 lattice part", ha="center", fontsize=12, fontweight="bold", color=MAG)
    X0, X1, Y0, Y1 = 58.0, 88.5, yb + 2.0, yb + 17.4
    bands = [(Y1 - 2.6, Y1, 1.3), (Y1 - 8.6, Y1 - 2.6, 3.0), (Y1 - 11.2, Y1 - 8.6, 1.3), (Y0, Y1 - 11.2, 0.85)]
    for (ya, yt, c) in bands:          # insole: fine; foam: large soft cells; plate: fine stiff; outsole: densest
        n = max(1, int(round((X1 - X0) / c)))
        dx = (X1 - X0) / n
        m = max(1, int(round((yt - ya) / c)))
        dy = (yt - ya) / m
        for i in range(n):
            ax.plot([X0 + i * dx] * 2, [ya, yt], color=MAG, lw=0.7 if c > 1 else 0.5)
        for j in range(m):
            ax.plot([X0, X1], [ya + j * dy] * 2, color=MAG, lw=0.7 if c > 1 else 0.5)
    ax.add_patch(FancyBboxPatch((X0, Y0), X1 - X0, Y1 - Y0, boxstyle="round,pad=0,rounding_size=1.0", fill=False,
                                ec=MAG, lw=2.6))
    ax.text(X1 + 1.2, (Y1 - 8.6 + Y1 - 2.6) / 2, "large\ncells", fontsize=9.5, color=GREY, va="center",
            linespacing=1.0)
    ax.text(X1 + 1.2, (Y0 + Y1 - 11.2) / 2, "dense", fontsize=9.5, color=GREY, va="center")
    ax.text(77, yb - 0.6, "+ printed upper (Flyprint): no glue, no stitches", ha="center", fontsize=10, color=INK)
    # last row: recycling
    ax.text(23, 2.6, "multi-material: difficult recycling", ha="center", va="center", fontsize=13,
            fontweight="bold", color=HOT)
    ax.text(77, 2.6, "mono-material: easy recycling", ha="center", va="center", fontsize=13, fontweight="bold",
            color=GREEN)
    save(fig, "01_ir_midsole_dfam")


def breakeven_chart():
    fig = plt.figure(figsize=(7.0, 4.4))
    ax = fig.add_axes([0.11, 0.14, 0.86, 0.74])
    N = np.logspace(1, 6, 300)
    C_tool, c_im, c_am = 300_000.0, 8.0, 45.0
    im = C_tool / N + c_im
    am = np.full_like(N, c_am)
    ax.loglog(N, im, color=INK, lw=2.0)
    ax.loglog(N, am, color=MAG, lw=2.0)
    Nst = C_tool / (c_am - c_im)
    ax.axvline(Nst, color=GREY, lw=0.8, ls=(0, (3, 3)))
    ax.plot([Nst], [c_am], "o", color=GREY, ms=6)
    ax.text(Nst * 1.15, 300, "break-even\nN* = C_tool / (c_AM − c_IM)\n≈ 8 000 pairs",
            fontsize=10.5, color=INK, va="center")
    ax.text(15, 500, "injection moulding:\nC_tool / N + c_IM", color=INK, fontsize=11)
    ax.text(25, c_am * 1.35, "printing: c_AM, no tooling", color=MAG, fontsize=11)
    ax.fill_between(N, 1, 1e5, where=N < Nst, color=MAG, alpha=0.05, lw=0)
    ax.text(14, 2.2, "AM cheaper", color=MAG, fontsize=10.5)
    ax.text(2e5, 2.2, "moulding cheaper", color=INK, fontsize=10.5, ha="center")
    ax.set_xlim(10, 1e6); ax.set_ylim(1.5, 5e4)
    ax.set_xlabel("pairs made of one model (all sizes)", fontsize=11)
    ax.set_ylabel("cost per pair of midsoles (€)", fontsize=11)
    ax.tick_params(labelsize=10)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.text(0.11, 0.975, "Illustrative values: C_tool = €300 000 (moulds for every size), c_IM = €8, c_AM = €45 per pair",
             ha="left", va="top", fontsize=9.5, color=GREY)
    save(fig, "01_ir_breakeven_moulding_am")


def shoe_supply_chain():
    fig, ax = canvas(11.9, 4.4, xmax=170)
    W = 19.6; G = 2.2; h = 9
    y = 41
    ax.text(1, y + 13.5, "Classic footwear chain: up to 18 months from sketch to shelf", fontsize=13.5,
            fontweight="bold", color=INK)
    steps = ["Design\nsketch", "Samples\n≈ 12 months", "Moulds\nper size", "Factory\nin Asia", "Ship\n(weeks)",
             "Warehouse\nstock", "Retailer orders\n6 months ahead"]
    for i, st in enumerate(steps):
        x = 1 + i * (W + G)
        box(ax, x, y, W, h, st, fc="#efefef" if i == 2 else "white", fs=11)
        if i < len(steps) - 1:
            arrow(ax, x + W + 0.2, y + h / 2, x + W + G - 0.2, y + h / 2, lw=1.2, ms=10)
    for i in (3, 5, 6):
        x = 1 + i * (W + G) + W / 2
        ax.add_patch(Polygon([[x - 2.2, y - 1.2], [x + 2.2, y - 1.2], [x, y - 4.8]], closed=True, fc=FEED_D, ec=INK,
                             lw=0.6))
    ax.text(1 + 5 * (W + G) + W / 2, y - 7.4, "stock to forecast and to mark down", ha="center", fontsize=10.5,
            color=GREY)
    y = 9
    ax.text(1, y + 13.5, "Printed and automated near the customer: days or weeks", fontsize=13.5, fontweight="bold",
            color=GREEN)
    steps2 = ["3D model\n+ runner data", "Print midsole\n(no moulds)", "Robots assemble\nnear the market",
              "Store or\nonline", "Consumer"]
    W2 = 28; G2 = 3.6
    for i, st in enumerate(steps2):
        x = 1 + i * (W2 + G2)
        box(ax, x, y, W2, h, st, fc="#e4f1ea" if i in (1, 2) else "white", fs=11)
        if i < len(steps2) - 1:
            arrow(ax, x + W2 + 0.2, y + h / 2, x + W2 + G2 - 0.2, y + h / 2, lw=1.2, ms=10, color=GREEN)
    ax.text(85, y - 4.2, "Speedfactory (Ansbach 2016, Atlanta 2017): closed by April 2020, technology moved to "
            "suppliers in Asia", ha="center", fontsize=10.5, color=GREY)
    save(fig, "01_ir_shoe_supply_chain")



# ------------------------------------------------------------- five business models, one chain
def business_chains():
    """Five chains from design to end of life; the AM icon (Industry 4.0 colour) where printing intervenes."""
    fig, ax = canvas(11.9, 5.0, xmax=170)
    cols = ["Design", "Prototype", "Tooling", "Production", "Distribution", "Client", "End of life"]
    x0, W, G = 24.0, 18.4, 2.3
    rows = [("Classic\nproduction", INK, [
                ("2D sketch,\nCAD", 0), ("hand-made\nsamples, weeks", 0), ("steel moulds\nper size", 0),
                ("mass production\nfar away", 0), ("ship, stock,\nretailer", 0), ("standard\nsizes", 0),
                ("landfill", 0)]),
            ("Kasko\nmoulds, cakes", "#a8480f", [
                ("algorithmic\n3D model", 0), ("printed\nmaster", 1), ("silicone mould\ncast on master", 0),
                ("moulds made\nby hand / factory", 0), ("sold online\nworldwide", 0), ("chef bakes\nthe cake", 0),
                ("cake eaten,\nmould reused", 0)]),
            ("Adidas", DBLUE, [
                ("runner data,\n3D model", 0), ("printed samples\nin days", 1), ("lattice needs\nno mould", 1),
                ("DLS midsole +\nassembly in Asia", 1), ("ship, stock,\nretailer", 0), ("standard\nsizes", 0),
                ("landfill", 0)]),
            ("Nike", KICK_C, [
                ("athlete data,\n3D model", 0), ("SLS, Flyprint:\n16× faster", 1), ("steel moulds\nper size", 0),
                ("factory in Asia;\nprinted for elites", 1), ("ship, stock,\nretailer", 0), ("standard\nsizes", 0),
                ("landfill", 0)]),
            ("Zellerfeld", GREEN, [
                ("designer\nuploads", 0), ("printed\nsample", 1), ("no moulds", 0),
                ("printed to order\n(TPU)", 1), ("sent direct", 0), ("foot scan,\nmade to fit", 0),
                ("returned, ground,\nreprinted", 1)])]
    ytop = 68.0
    for j, c in enumerate(cols):
        ax.text(x0 + j * (W + G) + W / 2, ytop, c, ha="center", va="center", fontsize=12, fontweight="bold",
                color=GREY)
    h, gap = 9.2, 2.2
    for i, (name, col, cells) in enumerate(rows):
        y = ytop - 4.5 - (i + 1) * h - i * gap
        ax.text(1, y + h / 2, name, va="center", fontsize=12, fontweight="bold", color=col, linespacing=1.1)
        for j, (txt, am) in enumerate(cells):
            x = x0 + j * (W + G)
            skip = txt.startswith("no ")
            fc = "#f6e4ef" if am else ("#f4f4f4" if skip else "white")
            ec = MAG if am else ("#b9b9b9" if skip else INK)
            ax.add_patch(FancyBboxPatch((x, y), W, h, boxstyle="round,pad=0,rounding_size=1.0", fc=fc, ec=ec,
                                        lw=1.2 if am else 0.7))
            ax.text(x + W / 2, y + h / 2, txt, ha="center", va="center", fontsize=10,
                    color=GREY if skip else INK, linespacing=1.1)
            if am:
                ax.add_patch(Circle((x + W - 1.2, y + h), 2.0, fc="white", ec=MAG, lw=0.9, zorder=3))
                _icon(ax, "am", x + W - 1.2, y + h, s=1.2, c=MAG)
            if j < len(cells) - 1:
                arrow(ax, x + W + 0.15, y + h / 2, x + W + G - 0.15, y + h / 2, lw=1.0, ms=8, color=col)
        if name == "Zellerfeld":       # recycling loop back to production
            xa = x0 + 6 * (W + G) + W / 2
            xb = x0 + 3 * (W + G) + W / 2
            ax.plot([xa, xa], [y, y - 2.0], color=GREEN, lw=1.0)
            ax.plot([xa, xb], [y - 2.0, y - 2.0], color=GREEN, lw=1.0)
            arrow(ax, xb, y - 2.0, xb, y - 0.15, color=GREEN, lw=1.0, ms=8)
    ax.add_patch(Circle((3.2, ytop), 2.0, fc="white", ec=MAG, lw=0.9, zorder=3))
    _icon(ax, "am", 3.2, ytop, s=1.2, c=MAG)
    ax.text(6.3, ytop, "additive\nmanufacturing", va="center", fontsize=10, color=MAG, linespacing=1.05)
    save(fig, "01_ir_business_chains")


if __name__ == "__main__":
    bee_comb(); spider_spinning(); industry_timeline(); subtractive_additive()
    am_ingredients(); kasko_workflow(); linear_vs_on_demand()
    for k in STRIP_EVENTS:
        timeline_strip(k)
    industry4_pillars()
    shoes_am_timeline(); midsole_dfam(); breakeven_chart(); shoe_supply_chain()
    business_chains()
