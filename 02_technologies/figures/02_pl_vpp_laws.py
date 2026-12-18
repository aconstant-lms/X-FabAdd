"""02_pl_vpp_* and 02_pl_pbf_* - Law charts with schematics for the polymer deck (Dec 2026, Andrei's notes of 18 Dec).

Same charts as 02_l00_physics_laws.py (kept unchanged for the 66-slide deck), with a schematic of the
mechanism beside or above each chart, in the course drawing style (pale fills, thin dark lines, few labels).

  02_pl_vpp_beer_lambert   light arrows fading into a resin, light left vs depth (depth downwards), working curve
  02_pl_vpp_two_photon     lens and rays in a resin block: one photon cures the cone, two photons the focus
  02_pl_vpp_viscosity      squeeze film under a bottom-up platform, Carbon CLIP dead zone, viscosity ruler
  02_pl_vpp_yield_stress   liquid slumps, paste holds h = tau_y / rho g, soft part in a support bath; chart
  02_pl_pbf_sintering      two particles, neck x, coalescence; Frenkel neck growth vs time
  02_pl_pbf_jetting        drop-on-demand print head over a powder bed; Derby printable window
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, Polygon, FancyBboxPatch
from matplotlib.ticker import FuncFormatter
from matplotlib import colors

from _printers_common import HERE, INK, GREY, GRID, use_font

use_font("Inter", 14)
C = ["#2f5f9e", "#c4561a", "#1f7a5c", "#7b52c7", "#a0522d"]
PALE = ["#dfe8f4", "#f6e0d3", "#d9ece4", "#e7e0f4", "#efe2d8"]
RESIN = "#f3e3b5"; PART = "#9aa7b8"; UV = "#6a4fb3"; STEEL = "#c8c8c8"


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GREY)
    ax.tick_params(colors=INK, labelsize=13)
    ax.grid(True, which="major", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def blank(ax, w, h):
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.set_aspect("equal"); ax.axis("off")


def arrow(ax, x0, y0, x1, y1, color=INK, lw=1.2, ms=10):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms))


def save(fig, stem):
    for ext in ("png", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print("ok", stem)


fmt = FuncFormatter(lambda v, _: f"{v:g}")

# ================================================================ Beer-Lambert
fig = plt.figure(figsize=(14, 6.4))
gs = fig.add_gridspec(1, 3, width_ratios=[0.8, 1.0, 1.0], wspace=0.38)
s = fig.add_subplot(gs[0]); blank(s, 10, 14)
cmap = colors.LinearSegmentedColormap.from_list("uv", [UV, "#c9b8ea", RESIN])
img = np.exp(-np.linspace(0, 4, 200))[:, None] * np.ones((1, 10))
s.imshow(1 - img, cmap=cmap, extent=(1, 9, 1, 10), aspect="auto", vmin=0, vmax=1)          # light fades with depth
s.add_patch(Rectangle((1, 1), 8, 9, fc="none", ec=INK, lw=1.0))
for x in np.linspace(1.8, 8.2, 6):
    arrow(s, x, 13.0, x, 10.2, UV, 1.6, 12)
s.text(5, 13.5, "UV light, intensity I$_0$", ha="center", fontsize=12, color=UV)
s.add_patch(Rectangle((1, 8.3), 8, 1.7, fc="none", ec=C[1], lw=1.6, ls="--"))
s.text(9.3, 9.15, "cured\nlayer C$_d$", va="center", fontsize=11, color=C[1])
s.annotate("", xy=(0.5, 10), xytext=(0.5, 6.5), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.0))
s.text(0.2, 8.2, "D$_p$", ha="right", va="center", fontsize=12, color=INK)
s.text(9.3, 6.4, "I = I$_0$/e\nat z = D$_p$", va="center", fontsize=11, color=INK)
s.plot([1, 9], [6.5, 6.5], color=GREY, lw=0.8, ls=":")
s.text(5, 2.0, "resin: light dies\nwith depth", ha="center", fontsize=11, color=INK)
arrow(s, 9.6, 4.5, 9.6, 1.5, GREY, 1.0, 9); s.text(9.8, 3.0, "z", fontsize=12, color=GREY, style="italic")
# light left vs depth, depth downwards
a1 = fig.add_subplot(gs[1])
z = np.linspace(0, 30, 600)
for Dp, c, lab in [(0.15, C[1], "SLA / DLP resin, $D_p$ = 0.15 mm"), (2.0, C[0], "clear resin, $D_p$ = 2 mm"),
                   (15.0, C[3], "volumetric resin, $D_p$ = 15 mm")]:
    a1.plot(np.exp(-z / Dp), z, color=c, lw=2.2, label=lab)
a1.set_xscale("log"); a1.set_xlim(1e-4, 1.3); a1.set_ylim(30, 0)
a1.set_ylabel("depth in the resin  z  (mm)", color=INK, fontsize=14)
a1.set_xlabel("light left  I / I$_0$  (log scale)", color=INK, fontsize=14)
a1.axvline(0.1, color=GREY, lw=1, ls="--"); a1.text(0.115, 9.0, "10 %\nleft", color=GREY, fontsize=12)
a1.legend(frameon=False, fontsize=11, loc="lower left", bbox_to_anchor=(-0.02, -0.02))
a1.xaxis.set_label_position("top"); a1.xaxis.tick_top()
style(a1); a1.spines["top"].set_visible(True); a1.spines["bottom"].set_visible(False); a1.spines["top"].set_color(GREY)
a2 = fig.add_subplot(gs[2])
E = np.logspace(0.7, 3, 300); Ec, Dp = 8.0, 0.15
a2.plot(E, np.maximum(Dp * np.log(E / Ec), 0), color=C[1], lw=2.4)
a2.set_xscale("log"); a2.set_xlim(5, 1000); a2.set_ylim(0, 0.8)
a2.set_xlabel("exposure  E  (mJ/cm², log scale)", color=INK, fontsize=14)
a2.set_ylabel("cured depth  C$_d$  (mm)", color=INK, fontsize=14)
a2.axvline(Ec, color=GREY, lw=1, ls="--"); a2.text(Ec * 1.08, 0.74, "E$_c$: gel threshold", color=GREY, fontsize=12)
a2.annotate("slope = D$_p$ per factor e", xy=(120, Dp * np.log(120 / Ec)), xytext=(10, 0.55),
            color=INK, fontsize=12, arrowprops=dict(arrowstyle="-", color=GREY, lw=1))
a2.xaxis.set_major_formatter(fmt)
style(a2)
save(fig, "02_pl_vpp_beer_lambert")

# ================================================================ one vs two photons: lens and rays in 3D
fig = plt.figure(figsize=(14, 6.4))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.15], wspace=0.22)
s = fig.add_subplot(gs[0]); blank(s, 15.5, 12)
dx, dy = 1.6, 1.0                                               # oblique depth of the resin block
box = [(0.5, 0.5), (13.0, 0.5), (13.0, 6.5), (0.5, 6.5)]
s.add_patch(Polygon(box, fc=RESIN, ec=INK, lw=1.0, alpha=0.9))
s.add_patch(Polygon([(0.5, 6.5), (13.0, 6.5), (13.0 + dx, 6.5 + dy), (0.5 + dx, 6.5 + dy)], fc="#f8eed3", ec=INK, lw=1.0))
s.add_patch(Polygon([(13.0, 0.5), (13.0 + dx, 0.5 + dy), (13.0 + dx, 6.5 + dy), (13.0, 6.5)], fc="#eedcac", ec=INK, lw=1.0))
for xc, two in ((3.8, False), (10.0, True)):
    zf, lens_y, half = 3.5, 10.4, 1.7                           # focus height, lens height, lens half-width
    s.add_patch(Ellipse((xc + 0.4, lens_y), 2 * half + 0.6, 0.9, fc="#e6eef8", ec=C[0], lw=1.2))
    s.add_patch(Ellipse((xc + 0.4, lens_y), 2 * half + 0.6, 0.9, fc="none", ec=C[0], lw=1.2))
    top = 6.5 + dy / 2; xf = xc + 0.4
    # converging cone above and inside the resin, diverging below the focus
    k = half / (lens_y - zf)
    pts_in = [(xf - k * (top - zf), top), (xf + k * (top - zf), top), (xf + k * (zf - 1.0), 1.0), (xf - k * (zf - 1.0), 1.0)]
    for sgn in (-1, 1):
        s.plot([xf + sgn * half, xf - sgn * k * (zf - 1.0)], [lens_y, 1.0], color=UV, lw=1.0)
    if not two:
        s.add_patch(Polygon([(xf - k * (top - zf), top), (xf + k * (top - zf), top), (xf, zf)], fc=UV, alpha=0.45, lw=0))
        s.add_patch(Polygon([(xf, zf), (xf + k * (zf - 1.0), 1.0), (xf - k * (zf - 1.0), 1.0)], fc=UV, alpha=0.45, lw=0))
        s.text(xf, -0.6, "one photon: the whole\ncone is cured", ha="center", va="top", fontsize=12, color=UV)
    else:
        s.add_patch(Polygon(pts_in[:2] + [(xf, zf)], fc=UV, alpha=0.08, lw=0))
        s.add_patch(Ellipse((xf, zf), 0.45, 0.9, fc=UV, ec=INK, lw=0.6))
        s.annotate("voxel at\nthe focus", xy=(xf + 0.25, zf - 0.2), xytext=(xf + 1.0, 1.4), fontsize=11, color=UV,
                   arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
        s.text(xf, -0.6, "two photons: only the\nfocus is cured", ha="center", va="top", fontsize=12, color=UV)
    for x in np.linspace(xf - half + 0.3, xf + half - 0.3, 4):
        arrow(s, x, lens_y + 1.4, x, lens_y + 0.5, UV, 1.2, 9)
s.text(7.0, 11.6, "laser", ha="center", fontsize=12, color=UV)
s.text(0.6, 11.0, "lens", fontsize=12, color=C[0])
s.text(0.9, 1.0, "resin", fontsize=12, color=INK)
ax = fig.add_subplot(gs[1])
u = np.linspace(-6, 6, 800); two = 1 / (1 + u ** 2)
ax.fill_between(u, 0, two, where=two > 0.5, color=PALE[3])
ax.plot(u, np.ones_like(u), color=C[1], lw=2.4, label="one photon: rate ~ I, every plane\ngets the same energy")
ax.plot(u, two, color=C[3], lw=2.4, label="two photons: rate ~ I², energy\nconcentrates at the focus")
ax.axhline(0.5, color=GREY, lw=1, ls="--"); ax.text(5.9, 0.53, "cure threshold", ha="right", color=GREY, fontsize=12)
ax.set_xlim(-6, 6); ax.set_ylim(0, 1.45)
ax.set_xlabel("distance from the focus along the beam  z / z$_R$", color=INK, fontsize=14)
ax.set_ylabel("energy absorbed per plane (normalised)", color=INK, fontsize=13)
ax.text(0, 0.18, "voxel", ha="center", color=C[3], fontsize=13, weight="bold")
ax.legend(frameon=False, fontsize=12, loc="upper left", ncol=2, bbox_to_anchor=(-0.02, 1.02))
style(ax)
save(fig, "02_pl_vpp_two_photon")

# ================================================================ viscosity: squeeze film, CLIP, ruler
fig = plt.figure(figsize=(14, 7.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], hspace=0.28, wspace=0.10)
s = fig.add_subplot(gs[0, 0]); blank(s, 16, 10.5); s.set_ylim(-1.9, 10.5)
s.add_patch(Rectangle((0.5, 0.6), 15, 3.2, fc=RESIN, ec=INK, lw=1.0))                # vat of resin
s.add_patch(Rectangle((0.5, 0.0), 15, 0.6, fc="#e8eef6", ec=INK, lw=0.8))            # window / film
s.add_patch(Rectangle((3.5, 1.4), 9, 3.6, fc=PART, ec=INK, lw=1.0))                  # part on the platform
s.add_patch(Rectangle((3.0, 5.0), 10, 0.8, fc=STEEL, ec=INK, lw=1.0))
s.add_patch(Rectangle((7.6, 5.8), 0.8, 2.0, fc=STEEL, ec=INK, lw=1.0))
arrow(s, 8.0, 6.3, 8.0, 7.9, C[1], 1.6, 12); s.text(8.6, 7.3, "F: platform lifts", fontsize=12, color=C[1])
for x0, sg in ((1.2, 1), (14.8, -1)):
    arrow(s, x0, 1.0, x0 + sg * 2.0, 1.0, C[0], 1.4, 10)
s.text(8.0, 0.95, "gap h", ha="center", va="center", fontsize=11, color=INK)
s.annotate("", xy=(3.5, 4.4), xytext=(8.0, 4.4), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9))
s.text(5.75, 4.55, "R", ha="center", fontsize=12, color=INK)
s.text(0.6, 10.4, "Bottom-up vat: resin must flow into the gap", fontsize=13, color=INK, weight="bold", va="top")
s.text(0.6, 9.3, "F ~ η R⁴ (dh/dt) / h³", fontsize=12, color=C[0], va="top")
s.text(15.5, -0.5, "window / film", fontsize=11, color=GREY, va="center", ha="right")
c = fig.add_subplot(gs[0, 1]); blank(c, 16, 10.5); c.set_ylim(-1.9, 10.5)
c.add_patch(Rectangle((0.5, 0.6), 15, 3.2, fc=RESIN, ec=INK, lw=1.0))
c.add_patch(Rectangle((0.5, 0.0), 15, 0.6, fc="#cfe6dc", ec=C[2], lw=0.8))
c.add_patch(Rectangle((0.5, 0.6), 15, 0.55, fc="#fbf3dc", ec="none"))                # dead zone: liquid
c.plot([0.5, 15.5], [1.15, 1.15], color=C[2], lw=0.9, ls="--")
c.add_patch(Rectangle((4.0, 1.15), 8, 3.85, fc=PART, ec=INK, lw=1.0))
c.add_patch(Rectangle((3.5, 5.0), 9, 0.8, fc=STEEL, ec=INK, lw=1.0))
c.add_patch(Rectangle((7.6, 5.8), 0.8, 2.0, fc=STEEL, ec=INK, lw=1.0))
arrow(c, 8.0, 6.3, 8.0, 7.9, C[1], 1.6, 12); c.text(8.6, 7.3, "rises continuously", fontsize=12, color=C[1])
for x0, sg in ((1.2, 1), (14.8, -1)):
    arrow(c, x0, 0.88, x0 + sg * 2.4, 0.88, C[0], 1.4, 10)
c.text(15.5, -0.5, "O$_2$-permeable window; above it a dead zone of tens of µm", fontsize=11, color=C[2], va="center", ha="right")
c.text(15.5, -1.4, "stays liquid: O$_2$ stops the cure", fontsize=11, color=C[2], va="center", ha="right")
c.text(0.6, 10.4, "Carbon CLIP: no peel, but resin must still", fontsize=13, color=INK, weight="bold", va="top")
c.text(0.6, 9.3, "flow into the dead zone: η sets the speed", fontsize=13, color=INK, weight="bold", va="top")
ax = fig.add_subplot(gs[1, :])
rows = [("polymer melts: filament, powder fusion, moulding (zero shear)", 1e2, 1e4, 4),
        ("liquid silicone rubbers", 5, 5e2, 2), ("high-viscosity photopolymers (heated or film-carried)", 5, 1e3, 1),
        ("standard SLA / DLP resins", 0.1, 3, 0), ("jetting inks (at jetting temperature)", 0.005, 0.02, 3)]
for i, (lab, lo, hi, ci) in enumerate(rows):
    ax.barh(i, hi - lo, left=lo, height=0.55, color=PALE[ci], edgecolor=C[ci], lw=1.6)
    ax.text(hi * 1.5 if hi < 1e3 else lo / 1.5, i, lab, va="center", ha="left" if hi < 1e3 else "right", fontsize=12, color=INK)
for v, lab in [(1e-3, "water"), (0.08, "olive oil"), (10, "honey")]:
    ax.axvline(v, color=GREY, lw=0.9, ls=":"); ax.text(v, len(rows) - 0.35, lab, ha="center", color=GREY, fontsize=12)
ax.set_xscale("log"); ax.set_xlim(5e-4, 1e5); ax.set_ylim(-0.6, len(rows) - 0.1); ax.set_yticks([])
ax.set_xlabel("dynamic viscosity  η  (Pa·s, log scale; 1 Pa·s = 1000 cP)", color=INK, fontsize=14)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: {1e-3: "0.001", 1e-2: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100", 1e3: "1000"}.get(round(v, 6), f"$10^{{{int(round(np.log10(v)))}}}$")))
style(ax); ax.spines["left"].set_visible(False); ax.grid(axis="y", visible=False)
save(fig, "02_pl_vpp_viscosity")

# ================================================================ yield stress: three cases + chart
fig = plt.figure(figsize=(14, 6.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.0], wspace=0.22)
s = fig.add_subplot(gs[0]); blank(s, 15, 11)
for x0 in (0.3, 5.3, 10.3):
    s.add_patch(Rectangle((x0, 0.5), 4.4, 0.4, fc="#d9d9d9", ec=INK, lw=0.8))
# 1 liquid slumps
xs = np.linspace(0.5, 4.5, 60); s.fill_between(xs, 0.9, 0.9 + 1.0 * np.exp(-((xs - 2.5) / 1.4) ** 4), color=RESIN, ec=INK, lw=0.8)
s.text(2.5, 3.2, "liquid, τ$_y$ ≈ 0:\nspreads flat", ha="center", fontsize=11.5, color=INK)
# 2 paste column holds height h
s.add_patch(Rectangle((6.6, 0.9), 1.8, 5.6, fc=PALE[1], ec=C[1], lw=1.0))
s.annotate("", xy=(9.0, 6.5), xytext=(9.0, 0.9), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9)); s.text(9.2, 3.7, "h", fontsize=13, color=INK, style="italic")
s.text(7.5, 0.95, "ρgh", ha="center", va="bottom", fontsize=10, color=C[1])
s.text(7.2, 7.4, "paste: stands\nwhile ρgh < τ$_y$", ha="center", fontsize=11, color=C[1])
# 3 soft part printed inside a yield-stress bath
s.add_patch(Rectangle((10.5, 0.9), 4.0, 6.2, fc=PALE[2], ec=C[2], lw=1.0))
xs = np.linspace(11.3, 13.7, 40); s.fill_between(xs, 1.6, 1.6 + 3.2 - 1.2 * ((xs - 12.5) / 1.2) ** 2, color=RESIN, ec=INK, lw=0.8)
s.add_patch(Rectangle((13.15, 4.0), 0.25, 4.4, fc=STEEL, ec=INK, lw=0.7))
s.add_patch(Circle((13.27, 4.0), 0.55, fc="none", ec=C[2], lw=0.8, ls="--"))
s.text(12.7, 8.8, "support bath: yields\nat the needle, holds\nthe soft part", ha="center", fontsize=11, color=C[2])
s.text(7.5, 10.4, "What holds a liquid up?", ha="center", fontsize=13, color=INK, weight="bold")
ax = fig.add_subplot(gs[1])
tau = np.logspace(-1, 5, 300); h = tau / (1100 * 9.81)
ax.plot(tau, h * 1000, color=C[0], lw=2.4)
ax.axvspan(10, 200, color=PALE[2]); ax.text(45, 2.5e3, "gel support\nbaths", color=C[2], fontsize=12, ha="center")
ax.axvspan(1e3, 1e5, color=PALE[1]); ax.text(1e4, 2.5e3, "pastes, gels that\ncure as laid", color=C[1], fontsize=12, ha="center")
for hh, lab in [(1, "1 mm"), (10, "1 cm"), (100, "10 cm"), (1000, "1 m")]:
    ax.axhline(hh, color=GREY, lw=0.8, ls=":"); ax.text(0.12, hh * 1.15, lab, color=GREY, fontsize=12)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(0.1, 1e5); ax.set_ylim(1e-2, 1e4)
ax.set_xlabel("yield stress  τ$_y$  (Pa)", color=INK, fontsize=14)
ax.set_ylabel("height held up  h = τ$_y$ / ρg  (mm)", color=INK, fontsize=14)
ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt)
style(ax)
save(fig, "02_pl_vpp_yield_stress")

# ================================================================ sintering: two particles + Frenkel
fig = plt.figure(figsize=(14, 6.4))
gs = fig.add_gridspec(1, 2, width_ratios=[0.9, 1.15], wspace=0.18)
s = fig.add_subplot(gs[0]); blank(s, 14, 11)
def pair(ax, cx, y0, a, c):
    """Two particles of radius a, centres cx -/+ c: outline of their union, neck half-height x."""
    th = np.linspace(0, 2 * np.pi, 400)
    R = np.c_[cx + c + a * np.cos(th), y0 + a * np.sin(th)]; L = np.c_[cx - c + a * np.cos(th), y0 + a * np.sin(th)]
    R = R[R[:, 0] >= cx]; L = L[L[:, 0] <= cx]
    angR = np.arctan2(R[:, 1] - y0, R[:, 0] - cx); angL = np.arctan2(L[:, 1] - y0, L[:, 0] - cx)
    P = np.r_[R, L]; P = P[np.argsort(np.r_[angR, angL])]
    ax.add_patch(Polygon(P, closed=True, fc=PALE[0], ec=C[0], lw=1.1))
    return np.sqrt(max(a * a - c * c, 0))


for k, (y0, c_over_a, lab) in enumerate([(8.4, 1.0, "contact: x = 0"), (5.0, 0.95, "neck grows: x / a ≈ 0.3"), (1.6, 0.8, "x / a ≈ 0.6: dense, strong")]):
    a = 1.2; cx = 3.0
    if c_over_a >= 1.0:
        for sx in (cx - a, cx + a):
            s.add_patch(Circle((sx, y0), a, fc=PALE[0], ec=C[0], lw=1.1))
        x = 0
    else:
        x = pair(s, cx, y0, a, c_over_a * a)
    if x > 0:
        s.annotate("", xy=(cx, y0 + x), xytext=(cx, y0 - x), arrowprops=dict(arrowstyle="<->", color=C[1], lw=1.0, shrinkA=0, shrinkB=0))
        s.text(cx + 0.15, y0 + x + 0.2, "2x", fontsize=12, color=C[1], style="italic")
    else:
        s.annotate("", xy=(cx + a, y0 - a - 0.3), xytext=(cx, y0 - a - 0.3), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
        s.text(cx + a / 2, y0 - a - 0.95, "a", ha="center", fontsize=12, color=INK, style="italic")
    s.text(cx + 3.0, y0, lab, va="center", fontsize=12, color=INK)
s.text(0.2, 10.7, "Surface tension γ pulls, viscosity η resists:", fontsize=12.5, color=INK, weight="bold", va="top")
s.text(0.2, -0.5, "In SLS the laser melts the particle surfaces for milliseconds;\nnecks keep growing while the bed stays hot, for seconds.",
       fontsize=11.5, color=C[1], va="top")
ax = fig.add_subplot(gs[1])
t = np.logspace(-3, 4, 500); a_, gam = 12e-6, 0.03
for eta, cc in [(1e2, C[2]), (1e3, C[0]), (1e4, C[1]), (1e5, C[3])]:
    xa = np.sqrt(3 * gam * t / (2 * eta * a_)); m = xa <= 0.6
    ax.plot(t[m], xa[m], color=cc, lw=2.3)
    j = np.argmin(abs(xa - 0.45))
    ax.text(t[j] * 1.25, 0.43, f"η = 10$^{{{int(np.log10(eta))}}}$", color=cc, fontsize=12, ha="left")
ax.axhspan(0.3, 0.6, color="#f3f1ec", zorder=0)
ax.text(1.2e-3, 0.56, "neck large enough to carry load", color=GREY, fontsize=12)
for tl, lab in [(1, "1 s"), (10, "10 s"), (60, "1 min")]:
    ax.axvline(tl, color=GREY, lw=0.9, ls=":"); ax.text(tl * 1.08, 0.03, lab, color=GREY, fontsize=12)
ax.set_xscale("log"); ax.set_xlim(1e-3, 1e4); ax.set_ylim(0, 0.62)
ax.set_xlabel("time at temperature  t  (s, log scale)", color=INK, fontsize=14)
ax.set_ylabel("neck radius / particle radius  x / a", color=INK, fontsize=14)
ax.text(1.5e3, 0.08, "η in Pa·s", color=GREY, fontsize=12)
ax.xaxis.set_major_formatter(fmt)
style(ax)
save(fig, "02_pl_pbf_sintering")

# ================================================================ jetting: print head + Derby window
fig = plt.figure(figsize=(14, 6.4))
gs = fig.add_gridspec(1, 2, width_ratios=[0.85, 1.1], wspace=0.22)
s = fig.add_subplot(gs[0]); blank(s, 13, 12)
s.add_patch(Rectangle((2.5, 8.0), 6.0, 3.0, fc="#e7e0f4", ec=INK, lw=1.0))           # ink chamber
s.add_patch(Rectangle((2.5, 10.4), 6.0, 0.6, fc=STEEL, ec=INK, lw=0.8))               # piezo plate
s.text(9.0, 10.7, "piezo pulse", va="center", fontsize=12, color=C[3])
arrow(s, 5.5, 11.6, 5.5, 10.9, C[3], 1.4, 10)
s.add_patch(Polygon([(4.7, 8.0), (6.3, 8.0), (5.75, 7.0), (5.25, 7.0)], fc="#e7e0f4", ec=INK, lw=1.0))
s.text(6.6, 7.2, "nozzle, d ≈ 20–50 µm", va="center", fontsize=12, color=INK)
for y, r in ((6.1, 0.32), (4.9, 0.32)):
    s.add_patch(Circle((5.5, y), r, fc=C[3], ec=INK, lw=0.6))
arrow(s, 6.3, 6.0, 6.3, 4.8, C[3], 1.2, 9); s.text(6.6, 5.4, "drop, v ≈ 5–10 m/s", va="center", fontsize=12, color=C[3])
s.text(5.5, 9.2, "ink: ρ, γ, η", ha="center", fontsize=12, color=INK)
rng = np.random.default_rng(3)
for i in range(22):                                                                       # powder bed
    for j in range(4):
        x = 0.7 + i * 0.55 + (0.27 if j % 2 else 0); yy = 0.7 + j * 0.5
        bound = abs(x - 5.5) < 1.2 and j == 3
        s.add_patch(Circle((x, yy), 0.26, fc=C[3] if bound else PALE[0], ec=C[0], lw=0.5, alpha=0.9 if bound else 1))
s.text(9.0, 3.0, "binder wets and\nbinds the powder", fontsize=12, color=C[3])
s.text(0.2, -0.3, "Drop-on-demand jetting: binder jetting,\nPolyJet, Multi Jet Fusion agents", fontsize=11.5, color=GREY, va="top")
ax = fig.add_subplot(gs[1])
Re = np.logspace(0, 3, 400)
we_z1, we_z10 = Re ** 2, (Re / 10) ** 2; we_splash = (50 / Re ** 0.25) ** 2
lo = np.maximum.reduce([we_z10, np.full_like(Re, 4.0)]); hi = np.minimum(we_z1, we_splash)
ax.fill_between(Re, lo, hi, where=hi > lo, color=PALE[2], lw=0)
ax.plot(Re, we_z1, color=GREY, lw=1.4); ax.plot(Re, we_z10, color=GREY, lw=1.4)
ax.plot(Re, we_splash, color=C[1], lw=1.6); ax.axhline(4, color=C[0], lw=1.6)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(1, 1000); ax.set_ylim(1, 1000)
ax.set_xlabel("Reynolds number  Re = ρvd / η", color=INK, fontsize=14)
ax.set_ylabel("Weber number  We = ρv²d / γ", color=INK, fontsize=14)
ax.text(2.0, 200, "too viscous\nZ < 1", color=INK, fontsize=13)
ax.text(300, 9, "satellite\ndrops\nZ > 10", color=INK, fontsize=13)
ax.text(12, 1.6, "not enough energy to eject a drop", color=C[0], fontsize=12)
ax.text(150, 300, "splashing\non impact", color=C[1], fontsize=13)
ax.text(30, 20, "printable\nfluid", color=C[2], fontsize=15, weight="bold", ha="center")
ax.text(1.4, 2.4, "Z = 1", color=GREY, fontsize=12); ax.text(60, 22, "Z = 10", color=GREY, fontsize=12)
ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt)
style(ax)
save(fig, "02_pl_pbf_jetting")
