"""02_mt_microstructures_* - Metallic microstructures, schematic cross-sections (metal deck, Dec 2026).

Course drawing style (Ashby): plain cross-sections, pale flat fills, thin dark outlines,
few labels with leader lines, no title inside the picture. Schematic, not to scale.

  02_mt_microstructures_polycrystal   grains, boundaries, grain size d; Hall-Petch sketch
  02_mt_microstructures_grains        equiaxed (cast, wrought), columnar (laser PBF), recrystallised
  02_mt_microstructures_pores_cracks  lack-of-fusion, keyhole and gas pores, solidification crack
  02_mt_microstructures_intermetallics_surface
                                      interdendritic intermetallics, joint layer; surface roughness

Run: python 02_mt_microstructures.py  (needs matplotlib, scipy, the Inter font installed)
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon, Ellipse, Circle, Rectangle, FancyArrowPatch
from scipy.spatial import Voronoi

HERE = Path(__file__).resolve().parent
INK, GREY = "#1b2433", "#566170"
PALE = ["#dfe8f4", "#e9eef5", "#d5e1f0", "#eef2f8", "#e3eaf3", "#d9e4f1"]
WARM = "#f6e0d3"
RED, BLUE, GREEN = "#c4561a", "#2f5f9e", "#1f7a5c"
LW = 0.9

for f in font_manager.findSystemFonts():
    if "Inter" in Path(f).name and "Display" not in Path(f).name:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Inter", "font.size": 13, "text.color": INK})
RNG = np.random.default_rng(7)


def save(fig, stem):
    fig.savefig(HERE / f"{stem}.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def label(ax, text, xy, xytext, ha="left", color=INK, size=13):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va="center", fontsize=size, color=color,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8, shrinkA=2, shrinkB=1))


def caption(ax, x, y, text, size=13, weight="semibold", color=INK):
    ax.text(x, y, text, ha="center", va="top", fontsize=size, fontweight=weight, color=color)


def blank(ax, xlim, ylim):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal"); ax.axis("off")


def clip_poly(poly, x0, x1, y0, y1):
    """Sutherland-Hodgman clip of a polygon to a rectangle."""
    def clip(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a):
                    out.append(inter(a, b))
                out.append(b)
            elif inside(a):
                out.append(inter(a, b))
        return out
    def ix(a, b, x):
        t = (x - a[0]) / (b[0] - a[0]); return (x, a[1] + t * (b[1] - a[1]))
    def iy(a, b, y):
        t = (y - a[1]) / (b[1] - a[1]); return (a[0] + t * (b[0] - a[0]), y)
    p = list(map(tuple, poly))
    for inside, inter in [(lambda q: q[0] >= x0, lambda a, b: ix(a, b, x0)),
                          (lambda q: q[0] <= x1, lambda a, b: ix(a, b, x1)),
                          (lambda q: q[1] >= y0, lambda a, b: iy(a, b, y0)),
                          (lambda q: q[1] <= y1, lambda a, b: iy(a, b, y1))]:
        if not p:
            break
        p = clip(p, inside, inter)
    return np.array(p)


def grains(ax, pts, box, fills=PALE, lattice=False, lw=LW):
    x0, x1, y0, y1 = box
    far = np.array([[x0 - 50, y0 - 50], [x0 - 50, y1 + 50], [x1 + 50, y0 - 50], [x1 + 50, y1 + 50]])
    vor = Voronoi(np.vstack([pts, far]))
    for i in range(len(pts)):
        reg = vor.regions[vor.point_region[i]]
        if -1 in reg or not reg:
            continue
        poly = clip_poly(vor.vertices[reg], x0, x1, y0, y1)
        if len(poly) < 3:
            continue
        ax.add_patch(Polygon(poly, closed=True, fc=fills[i % len(fills)], ec=INK, lw=lw, zorder=1))
        if lattice:
            ang = RNG.uniform(0, np.pi)
            c = poly.mean(axis=0)
            d = np.array([np.cos(ang), np.sin(ang)]); n = np.array([-d[1], d[0]])
            patch = Polygon(poly, closed=True, fc="none", ec="none")
            ax.add_patch(patch)
            for k in np.arange(-6, 7) * 0.09:
                a, b = c + n * k - d * 2, c + n * k + d * 2
                ln, = ax.plot([a[0], b[0]], [a[1], b[1]], color="#9fb0c4", lw=0.5, zorder=2)
                ln.set_clip_path(patch)
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="none", ec=INK, lw=LW, zorder=3))


def jgrid(nx, ny, W, H, j=0.35):
    gx, gy = np.meshgrid((np.arange(nx) + 0.5) * W / nx, (np.arange(ny) + 0.5) * H / ny)
    p = np.c_[gx.ravel(), gy.ravel()]
    return p + RNG.uniform(-j, j, p.shape) * np.array([W / nx, H / ny])



def marker(ax, n, xy, color=RED):
    ax.add_patch(Circle(xy, 0.15, fc="white", ec=color, lw=1.1, zorder=8))
    ax.text(xy[0], xy[1], str(n), ha="center", va="center", fontsize=11, fontweight="semibold", color=color, zorder=9)


def legend(ax, items, x, y, dy=0.42, size=11.5, color=RED):
    for i, (n, txt) in enumerate(items):
        marker(ax, n, (x, y - i * dy), color)
        ax.text(x + 0.28, y - i * dy, txt, va="center", fontsize=size, color=INK)


def fig_polycrystal():
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 4.9), gridspec_kw=dict(width_ratios=[1.05, 1]))
    blank(a, (-0.2, 4.2), (-1.85, 4.15))
    grains(a, jgrid(5, 5, 4, 4, 0.4), (0, 4, 0, 4), lattice=True)
    marker(a, 1, (1.55, 2.45)); marker(a, 2, (2.83, 1.2))
    a.annotate("", xy=(0.25, 0.25), xytext=(1.05, 0.25), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.3), zorder=9)
    a.text(0.65, 0.38, "d", ha="center", va="bottom", color=RED, fontsize=13, fontweight="semibold", zorder=9,
           bbox=dict(fc="white", ec="none", pad=0.5))
    legend(a, [(1, "grain: one crystal, one lattice orientation"), (2, "grain boundary: lattices meet at an angle")], 0.15, -0.45)
    a.text(0.0, -1.55, "d: grain size, about 1–100 µm in metals", fontsize=11.5, color=GREY, va="center")
    b.set_xlim(0, 1); b.set_ylim(0, 1)
    for sp in ("top", "right"):
        b.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        b.spines[sp].set_color(GREY)
    b.set_xticks([]); b.set_yticks([])
    x = np.linspace(0.05, 0.95, 50)
    b.plot(x, 0.18 + 0.7 * x, color=BLUE, lw=2)
    b.set_xlabel("d$^{-1/2}$  (finer grains →)", fontsize=12)
    b.set_ylabel("yield strength σ$_y$", fontsize=12)
    b.text(0.05, 0.93, "σ$_y$ = σ$_0$ + k$_y$ d$^{-1/2}$", fontsize=14, color=BLUE)
    b.text(0.30, 0.08, "coarse: cast,\nslow cooling", fontsize=11.5, color=GREY)
    b.text(0.97, 0.47, "fine: laser PBF,\nfast cooling", fontsize=11.5, color=GREY, ha="right", va="top")
    b.set_box_aspect(1.0)
    fig.subplots_adjust(wspace=0.22)
    save(fig, "02_mt_microstructures_polycrystal")


def fig_grains():
    fig, axs = plt.subplots(1, 3, figsize=(8.6, 4.9))
    W, H = 3.0, 3.6
    # equiaxed
    a = axs[0]; blank(a, (-0.3, 3.45), (-1.75, 3.75))
    grains(a, jgrid(5, 6, W, H), (0, W, 0, H))
    caption(a, W / 2, -0.25, "equiaxed")
    a.text(W / 2, -0.75, "cast or wrought,\nslow cooling,\nisotropic", ha="center", va="top", fontsize=11.5, color=GREY)
    # columnar with melt pools
    a = axs[1]; blank(a, (-0.3, 3.45), (-1.75, 3.75))
    xb = np.r_[0, np.cumsum(RNG.uniform(0.2, 0.34, size=20))]; xb = np.r_[xb[xb < W - 0.15], W]
    wob = lambda y, ph: 0.025 * np.sin(6 * y + ph)
    ys = np.linspace(0, H, 40)
    for j in range(len(xb) - 1):
        ph0, ph1 = RNG.uniform(0, 6, 2)
        cuts = np.sort(RNG.uniform(0.6, H - 0.4, size=RNG.integers(0, 3)))
        edges = np.r_[0, cuts, H]
        for k in range(len(edges) - 1):
            yy = ys[(ys >= edges[k]) & (ys <= edges[k + 1])]
            yy = np.r_[edges[k], yy, edges[k + 1]]
            left = np.c_[xb[j] + (0 * yy if j == 0 else wob(yy, ph0)), yy]
            right = np.c_[xb[j + 1] + (0 * yy if j + 1 == len(xb) - 1 else wob(yy, ph1)), yy][::-1]
            if k > 0:                      # slanted bottom edge
                left[0, 1] -= 0.1; right[-1, 1] += 0.1
            if k < len(edges) - 2:         # matching slanted top edge
                left[-1, 1] -= 0.1; right[0, 1] += 0.1
            poly = np.vstack([left, right])
            a.add_patch(Polygon(poly, fc=PALE[(j * 3 + k) % 6], ec=INK, lw=LW, zorder=1))
    for k, yk in enumerate(np.arange(0.45, H + 0.01, 0.45)):
        for xc in np.arange(0.25 + 0.2 * (k % 2), W, 0.5):
            e = Ellipse((xc, yk), 0.5, 0.36, fc="none", ec=RED, lw=0.7, ls=(0, (3, 2)), zorder=2)
            a.add_patch(e)
            e.set_clip_path(Rectangle((0, 0), W, H, transform=a.transData))
    a.add_patch(Rectangle((0, 0), W, H, fc="none", ec=INK, lw=LW, zorder=3))
    a.add_patch(FancyArrowPatch((3.15, 0.3), (3.15, 3.3), arrowstyle="-|>", mutation_scale=14, color=INK, lw=1.2))
    a.text(3.3, 1.8, "build direction", rotation=90, va="center", fontsize=12)
    caption(a, W / 2, -0.25, "columnar")
    a.text(W / 2, -0.75, "laser PBF as built:\ngrains grow through\nthe melt pools (dashed)", ha="center", va="top", fontsize=11.5, color=GREY)
    # recrystallised
    a = axs[2]; blank(a, (-0.3, 3.45), (-1.75, 3.75))
    grains(a, jgrid(8, 10, W, H), (0, W, 0, H))
    caption(a, W / 2, -0.25, "recrystallised")
    a.text(W / 2, -0.75, "after heat treatment\nor HIP, for some\nalloys only", ha="center", va="top", fontsize=11.5, color=GREY)
    fig.subplots_adjust(wspace=0.04)
    save(fig, "02_mt_microstructures_grains")


def track_section(ax, W, rows, pool_w=0.6, pool_h=0.45, layer=0.3, skip=()):
    """Overlapping melt tracks in cross-section (half ellipses), bottom row first."""
    ax.add_patch(Rectangle((0, -0.6), W, 0.6, fc="#e6e3dc", ec=INK, lw=LW))
    ax.text(W / 2, -0.32, "base plate", ha="center", va="center", fontsize=11, color=GREY)
    for r in range(rows):
        y = r * layer
        off = (r % 2) * pool_w / 2
        for xc in np.arange(off, W + pool_w, pool_w * 0.8):
            if (r, round(xc, 2)) in skip:
                continue
            t = np.linspace(np.pi, 2 * np.pi, 40)
            px = xc + pool_w / 2 * np.cos(t); py = y + layer + pool_h * np.sin(t)
            poly = np.c_[np.r_[px, xc + pool_w / 2, xc - pool_w / 2], np.r_[py, y + layer, y + layer]]
            poly = clip_poly(poly, 0, W, -0.6, rows * layer + 1)
            if len(poly) >= 3:
                ax.add_patch(Polygon(poly, fc=PALE[(r + int(xc * 5)) % 6], ec=INK, lw=0.6, zorder=1))


def fig_pores_cracks():
    fig, ax = plt.subplots(figsize=(8.0, 5.0))
    W, rows = 7.0, 9
    blank(ax, (-0.1, 7.1), (-2.75, 3.2))
    track_section(ax, W, rows)
    lof = np.array([[1.2, 1.18], [1.55, 1.05], [1.95, 1.15], [2.15, 1.32], [1.8, 1.42], [1.4, 1.38]])
    ax.add_patch(Polygon(lof, fc="white", ec=INK, lw=LW, zorder=4))
    for c in [(1.55, 1.22), (1.85, 1.27)]:
        ax.add_patch(Circle(c, 0.07, fc="#c9c3b6", ec=INK, lw=0.6, zorder=5))
    ax.add_patch(Ellipse((3.6, 2.15), 0.34, 1.2, fc=WARM, ec=RED, lw=0.8, ls=(0, (3, 2)), zorder=4))
    ax.add_patch(Circle((3.6, 1.65), 0.1, fc="white", ec=INK, lw=LW, zorder=5))
    for c, rr in [((4.9, 0.8), 0.06), ((5.3, 1.9), 0.05), ((2.6, 2.3), 0.045)]:
        ax.add_patch(Circle(c, rr, fc="white", ec=INK, lw=LW, zorder=5))
    cy = np.linspace(0.45, 1.95, 30); cx = 6.2 + 0.04 * np.sin(cy * 13)
    ax.plot(cx, cy, color=RED, lw=1.6, zorder=6)
    for xp in (0.6, 2.4, 5.1):
        ax.add_patch(Circle((xp, rows * 0.3 + 0.1), 0.08, fc="#c9c3b6", ec=INK, lw=0.6, zorder=5))
    marker(ax, 1, (1.7, 0.75)); marker(ax, 2, (3.95, 1.55)); marker(ax, 3, (4.9, 1.15)); marker(ax, 4, (6.55, 1.3))
    legend(ax, [(1, "lack-of-fusion pore: irregular, unmelted powder inside; too little energy"),
                (2, "keyhole pore: round, at the root of a too deep melt pool; too much energy"),
                (3, "gas pores: small, round; gas in the powder or the melt"),
                (4, "solidification crack: along grain boundaries, in crack-prone alloys")], 0.15, -1.05, dy=0.44)
    save(fig, "02_mt_microstructures_pores_cracks")


def fig_intermetallics_surface():
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 5.0), gridspec_kw=dict(width_ratios=[1, 1.12]))
    blank(a, (-0.15, 4.15), (-2.9, 3.3))
    a.add_patch(Rectangle((0, 0.6), 4, 2.6, fc="#eef2f8", ec=INK, lw=LW))
    for xd in np.arange(0.35, 4, 0.55):
        a.plot([xd, xd], [0.65, 3.15], color=BLUE, lw=2.2, solid_capstyle="round", zorder=2)
        for yb in np.arange(0.85, 3.1, 0.28):
            a.plot([xd, xd + 0.14], [yb, yb + 0.08], color=BLUE, lw=1.0, zorder=2)
            a.plot([xd, xd - 0.14], [yb, yb + 0.08], color=BLUE, lw=1.0, zorder=2)
    for _ in range(30):
        xd = RNG.choice(np.arange(0.35, 3.6, 0.55)) + 0.275 + RNG.uniform(-0.04, 0.04)
        a.add_patch(Ellipse((xd, RNG.uniform(0.8, 3.0)), 0.07, 0.13, fc=INK, ec="none", zorder=3))
    a.add_patch(Rectangle((0, 0.32), 4, 0.28, fc="#f0d9a8", ec=INK, lw=LW))
    a.add_patch(Rectangle((0, -0.5), 4, 0.82, fc=WARM, ec=INK, lw=LW))
    a.text(2.0, -0.1, "second metal", ha="center", va="center", fontsize=11, color=GREY)
    marker(a, 1, (0.35, 2.95), BLUE); marker(a, 2, (1.18, 1.9), BLUE); marker(a, 3, (3.6, 0.46), BLUE)
    legend(a, [(1, "dendrites"), (2, "intermetallics between\ndendrites (Laves, IN718)"), (3, "brittle layer at a joint")],
           0.15, -0.95, dy=0.62, color=BLUE)
    blank(b, (-0.2, 5.0), (-2.9, 3.3))
    steps = []
    x, y = 0.0, 0.0
    for k in range(8):
        steps += [(x, y), (x + 0.42, y)]
        x += 0.42; y += 0.33
        steps += [(x, y - 0.33), (x, y)]
    b.add_patch(Polygon(steps + [(x + 1.0, y), (x + 1.0, 0)], fc="#dfe8f4", ec=INK, lw=LW, zorder=1))
    for k in range(8):
        b.add_patch(Circle((0.42 * k + 0.12, 0.33 * k + 0.05), 0.07, fc="#c9c3b6", ec=INK, lw=0.6, zorder=2))
        b.add_patch(Circle((0.42 * k + 0.32, 0.33 * k - 0.07), 0.06, fc="#c9c3b6", ec=INK, lw=0.6, zorder=2))
    xs = np.linspace(x, x + 1.0, 60)
    b.plot(xs, y + 0.04 * np.sin(xs * 25), color=INK, lw=0.8, zorder=3)
    b.annotate("", xy=(4.75, 0.2), xytext=(4.75, 2.4), arrowprops=dict(arrowstyle="<|-", color=INK, lw=1.1))
    b.text(4.88, 1.3, "build direction", rotation=90, va="center", fontsize=11)
    marker(b, 4, (1.25, 1.3), RED); marker(b, 5, (1.95, 0.75), RED); marker(b, 6, (x + 0.5, y + 0.35), RED)
    legend(b, [(4, "stair steps: layer h, angle θ"), (5, "half-melted powder on down-skin"), (6, "melt-track ripples on up-skin")],
           0.1, -0.95, dy=0.44)
    b.text(0.1, -2.45, "as built R$_a$ ≈ 5–20 µm; machined < 1 µm", fontsize=11, color=GREY, va="center")
    fig.subplots_adjust(wspace=0.06)
    save(fig, "02_mt_microstructures_intermetallics_surface")


if __name__ == "__main__":
    fig_polycrystal()
    fig_grains()
    fig_pores_cracks()
    fig_intermetallics_surface()
