"""02_pl_fff_* - Six physical laws of material extrusion (FFF / FDM), polymer deck, Dec 2026.

Same drawing style as 02_l00_physics_laws.py (photopolymerisation laws): thin dark lines, pale fills,
few labels, no title inside the picture. Material data: tables/02_pl_fff_polymer_properties.csv
(sources in its columns); curves marked "illustrative" are models with typical parameters, orders of
magnitude to verify. Writes one PNG + PDF per law:

  02_pl_fff_temperature_window   Tg, Tm, bed and nozzle temperatures of six filaments
  02_pl_fff_shrinkage            linear shrinkage from solidification to room temperature
  02_pl_fff_shear_thinning       Cross-model viscosity of a PLA melt vs shear rate (illustrative)
  02_pl_fff_weld                 road cooling, time above Tg, weld strength (t / tau_rep)^(1/4)
  02_pl_fff_moisture             steam volume released at the nozzle vs water content
  02_pl_fff_filament_flow        flow error vs filament diameter tolerance
"""
import csv
from matplotlib.patches import Patch, Polygon
from matplotlib.lines import Line2D
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from _printers_common import HERE, INK, GREY, GRID, use_font

use_font("Inter", 14)
C = ["#2f5f9e", "#c4561a", "#1f7a5c", "#7b52c7", "#a0522d"]
PALE = ["#dfe8f4", "#f6e0d3", "#d9ece4", "#e7e0f4", "#efe2d8"]
FS = (11.5, 6.6)                     # about the aspect of the picture frame on the law slides


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GREY)
    ax.tick_params(colors=INK, labelsize=13)
    ax.grid(True, which="major", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def save(fig, stem):
    for ext in ("png", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print("ok", stem)



# ---------------------------------------------------------------- small schematics drawn inside the charts
from matplotlib.patches import Rectangle, Ellipse, Circle, FancyBboxPatch
GREYF, ROADC, HOTC = "#9aa7b8", "#9aa7b8", "#e8a87c"


def chain(ax, x0, y0, n=9, dx=0.45, amp=0.35, seed=0, color=INK, lw=1.0, wavy=True):
    rng = np.random.default_rng(seed)
    xs = x0 + dx * np.arange(n)
    ys = y0 + (amp * np.sin(np.arange(n) * 1.3 + seed) if wavy else 0) + rng.uniform(-amp, amp, n) * 0.5
    ax.plot(xs, ys, color=color, lw=lw, solid_joinstyle="round")


def bg(ins, w, h):
    ins.add_patch(FancyBboxPatch((0, 0), w, h, boxstyle="round,pad=0.1,rounding_size=0.3", fc="white", ec=GRID, lw=0.8, zorder=-5, clip_on=False))


def inset_states(ins):
    ins.set_xlim(0, 10); ins.set_ylim(0, 10); ins.axis("off")
    bands = [(0.2, 3.1, PALE[0], C[0], "glassy: chains frozen,\nbelow T$_g$"),
             (3.4, 6.4, PALE[2], C[2], "rubbery: chains move,\ncrystals still hold"),
             (6.7, 9.7, PALE[1], C[1], "melt: chains slide,\nabove T$_m$ (or T$_{flow}$)")]
    for y0, y1, fc, ec, lab in bands:
        ins.add_patch(Rectangle((1.2, y0), 8.6, y1 - y0, fc=fc, ec=ec, lw=0.8))
        ins.text(5.5, y1 - 0.25, lab, ha="center", va="top", fontsize=10.5, color=ec)
    for k in range(3):                                            # glassy: tight, still
        chain(ins, 2.2 + 2.2 * k, 0.9, n=5, dx=0.35, amp=0.25, seed=k)
    for k in range(3):                                            # rubbery: looser, plus a small crystal
        chain(ins, 2.0 + 2.5 * k, 4.1, n=6, dx=0.35, amp=0.45, seed=10 + k)
    for j in range(4):
        ins.plot([7.9, 9.2], [4.0 + 0.22 * j, 4.0 + 0.22 * j], color=INK, lw=1.0)
    for k in range(3):                                            # melt: chains slide
        chain(ins, 2.0 + 2.5 * k, 7.4, n=6, dx=0.38, amp=0.5, seed=20 + k)
        ins.annotate("", xy=(4.3 + 2.5 * k - 0.3, 7.25), xytext=(3.4 + 2.5 * k - 0.3, 7.25), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=0.8, mutation_scale=7))
    ins.annotate("", xy=(0.5, 9.7), xytext=(0.5, 0.2), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=10))
    ins.text(0.2, 5, "T", fontsize=12, color=INK, style="italic", va="center", ha="right")


def arc_band(ax, xc, yc, r_out, thick, phi, fcs, ec=INK, lw=0.8, up=True, n=80):
    """Layers on concentric arcs around (xc, yc), ends cut along radii (perpendicular to the layers).
    up=True: centre above the band (ends lift); fcs: fill per layer from the outer one."""
    th = np.linspace(-phi, phi, n); sgn = -1 if up else 1
    r = r_out
    for fc in fcs:
        ri = r - thick
        xo, yo = xc + r * np.sin(th), yc + sgn * r * np.cos(th)
        xi, yi = xc + ri * np.sin(th), yc + sgn * ri * np.cos(th)
        ax.fill(np.r_[xo, xi[::-1]], np.r_[yo, yi[::-1]], fc=fc, ec=ec, lw=lw)
        r = ri


def states_axis(a):
    """Three states of one polymer along the same temperature axis (glassy, rubbery, melt)."""
    a.set_xlim(-30, 300); a.set_ylim(0, 10); a.axis("off")
    bands = [(-25, 85, PALE[0], C[0], "glassy: chains frozen", "below T$_g$"),
             (100, 195, PALE[2], C[2], "rubbery: chains move,", "crystals still hold"),
             (210, 298, PALE[1], C[1], "melt: chains slide", "above T$_m$ (or T$_{flow}$)")]
    for k, (x0, x1, fc, ec, l1, l2) in enumerate(bands):
        a.add_patch(Rectangle((x0, 0.3), x1 - x0, 9.4, fc=fc, ec=ec, lw=0.8))
        a.text((x0 + x1) / 2, 9.2, l1, ha="center", va="top", fontsize=11, color=ec)
        a.text((x0 + x1) / 2, 7.4, l2, ha="center", va="top", fontsize=11, color=ec)
        for j in range(3):
            xs0 = x0 + 8 + j * (x1 - x0 - 16) / 3
            xs = xs0 + np.linspace(0, (x1 - x0 - 24) / 3, 6)
            rng = np.random.default_rng(10 * k + j)
            amp = [0.35, 0.8, 1.0][k]
            a.plot(xs, 3.0 + amp * np.sin(np.arange(6) * 1.3 + j) + rng.uniform(-amp, amp, 6) * 0.4, color=INK, lw=1.0)
            if k == 2:
                a.annotate("", xy=(xs[-1] + 4, 1.2), xytext=(xs[0], 1.2), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=0.8, mutation_scale=7))
        if k == 1:
            for j in range(4):
                a.plot([x1 - 22, x1 - 8], [1.4 + 0.5 * j, 1.4 + 0.5 * j], color=INK, lw=1.0)
    a.annotate("", xy=(298, -0.6), xytext=(-25, -0.6), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.0, mutation_scale=10), annotation_clip=False)
    a.text(-27, -1.6, "one polymer, heated:", ha="left", va="top", fontsize=11, color=GREY)
    a.text(298, -1.6, "T", ha="right", va="top", fontsize=12, color=GREY, style="italic")


def road_temperature_scheme(a):
    """Side view: heated bed, earlier layers, the new road under the nozzle; colour = temperature."""
    from matplotlib import cm, colors
    cmap = colors.LinearSegmentedColormap.from_list("t", ["#2f5f9e", "#9fb6d6", "#f1e4c8", "#e8a87c", "#c4561a"])
    norm = colors.Normalize(60, 240)
    a.set_xlim(0, 100); a.set_ylim(-1, 25); a.axis("off"); a.set_aspect("auto")
    a.add_patch(Rectangle((2, 0), 62, 2.6, fc=cmap(norm(60)), ec=INK, lw=0.8))
    a.text(33, 1.3, "heated bed  60 °C", ha="center", va="center", fontsize=11, color="white")
    temps = [70, 80, 95, 125]                                   # earlier layers, warmer towards the top
    for k, T in enumerate(temps):
        for i in range(6):
            a.add_patch(Ellipse((7 + i * 10, 4.3 + k * 3.4), 10.2, 3.5, fc=cmap(norm(T)), ec=INK, lw=0.6))
    y_new = 4.3 + 4 * 3.4
    for i, T in enumerate([150, 175, 205, 230]):                 # new road: hottest just out of the nozzle
        a.add_patch(Ellipse((7 + i * 10, y_new), 10.2, 3.5, fc=cmap(norm(T)), ec=INK, lw=0.6))
    nx = 7 + 3 * 10 + 6
    a.add_patch(Polygon([[nx - 4, 25], [nx + 4, 25], [nx + 4, 22.6], [nx + 1.2, 19.8], [nx - 1.2, 19.8], [nx - 4, 22.6]], fc="#c8c8c8", ec=INK, lw=0.8))
    a.annotate("", xy=(nx + 13, 23.0), xytext=(nx + 5, 23.0), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.0, mutation_scale=9))
    a.text(nx + 14, 23.0, "nozzle moves", va="center", fontsize=11, color=GREY)
    a.plot([2, 64], [y_new - 1.75, y_new - 1.75], color=C[1], lw=1.2, ls=(0, (3, 2)))
    a.text(66, y_new - 1.9, "interface: weld only while above T$_g$", va="center", fontsize=11, color=C[1])
    a.text(66, 8.5, "earlier layers cool\ntowards the bed", va="center", fontsize=11, color=C[0])
    cb = a.inset_axes([0.70, 0.02, 0.28, 0.08])
    cb.imshow(np.linspace(60, 240, 200)[None, :], cmap=cmap, norm=norm, aspect="auto", extent=(60, 240, 0, 1))
    cb.set_yticks([]); cb.set_xticks([60, 105, 240]); cb.set_xticklabels(["60", "T$_g$ ABS", "240 °C"], fontsize=10, color=INK)
    for sp in cb.spines.values():
        sp.set_color(GREY)


def inset_strain(ins):
    ins.set_xlim(0, 10); ins.set_ylim(0, 6); ins.axis("off"); bg(ins, 10, 5.6)
    ins.add_patch(Rectangle((0.2, 0.6), 4.0, 1.0, fc=GREYF, ec=INK, lw=0.8))           # cold layer
    ins.add_patch(Rectangle((0.2, 1.6), 4.0, 1.0, fc=HOTC, ec=INK, lw=0.8))            # hot road just laid
    ins.text(2.2, 3.0, "hot road on a cold layer", ha="center", fontsize=10.5, color=INK)
    ins.annotate("", xy=(5.6, 1.6), xytext=(4.6, 1.6), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.0, mutation_scale=10))
    arc_band(ins, 7.7, 7.3, 6.5, 0.95, 0.31, [GREYF, HOTC], up=True)                # pair curls, radial ends
    ins.annotate("", xy=(6.9, 3.25), xytext=(5.9, 3.25), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=1.2, mutation_scale=10))
    ins.annotate("", xy=(8.5, 3.25), xytext=(9.5, 3.25), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=1.2, mutation_scale=10))
    ins.text(7.7, 3.9, "the road cools and shrinks:\nthe pair curls, ends lift", ha="center", fontsize=10.5, color=C[1])


def inset_weld(ins):
    ins.set_xlim(0, 15); ins.set_ylim(-0.6, 7); ins.axis("off"); ins.add_patch(FancyBboxPatch((0, -0.6), 15, 7.4, boxstyle="round,pad=0.1,rounding_size=0.3", fc="white", ec=GRID, lw=0.8, zorder=-5, clip_on=False))
    for k, (lab, reach) in enumerate([("t = 0", 0.0), ("t < τ$_{rep}$", 0.8), ("t ≈ τ$_{rep}$", 1.8)]):
        x0 = 0.3 + 5 * k
        ins.add_patch(Rectangle((x0, 3.0), 4.2, 2.4, fc=GREYF, ec=INK, lw=0.7, alpha=0.6))   # upper road
        ins.add_patch(Rectangle((x0, 0.6), 4.2, 2.4, fc="#c9d1dc", ec=INK, lw=0.7, alpha=0.6))  # lower road
        ins.plot([x0, x0 + 4.2], [3.0, 3.0], color=C[1], lw=1.2, ls=(0, (3, 2)))
        rng = np.random.default_rng(k)
        for j in range(3):                                         # chains from the upper road reach down
            xs = x0 + 0.6 + 1.3 * j + 0.25 * np.sin(np.linspace(0, 6, 12))
            ys = np.linspace(4.9, 3.15 - reach, 12)
            ins.plot(xs, ys, color=INK, lw=0.9)
            xs2 = x0 + 1.2 + 1.3 * j + 0.25 * np.sin(np.linspace(1, 7, 12))
            ys2 = np.linspace(1.1, 2.85 + reach, 12)
            ins.plot(xs2, ys2, color=C[0], lw=0.9)
        ins.text(x0 + 2.1, 5.8, lab, ha="center", fontsize=10.5, color=INK)
    ins.text(7.5, -0.1, "chains cross the interface and entangle", ha="center", fontsize=10.5, color=C[1])


def inset_steam(ins):
    ins.set_xlim(0, 10); ins.set_ylim(0, 10); ins.axis("off")
    ins.add_patch(Polygon([[1.0, 9.8], [9.0, 9.8], [5.9, 4.4], [5.9, 3.0], [4.1, 3.0], [4.1, 4.4]], closed=True, fc=PALE[1], ec=INK, lw=1.0))
    rng = np.random.default_rng(5)
    for _ in range(18):
        y = rng.uniform(4.0, 9.3); half = 0.9 + (y - 4.4) * 0.6 if y > 4.4 else 0.8
        ins.add_patch(Circle((5 + rng.uniform(-half, half) * 0.8, y), 0.13, fc=C[0], ec="none"))
    ins.text(9.6, 7.6, "water dissolved\nin the melt,\nunder pressure", ha="left", va="center", fontsize=10.5, color=C[0])
    ins.add_patch(FancyBboxPatch((4.2, 0.2), 1.6, 2.6, boxstyle="round,pad=0,rounding_size=0.6", fc=PALE[1], ec=INK, lw=0.8))
    for (x, y, r) in [(4.8, 2.3, 0.25), (5.3, 1.6, 0.4), (4.7, 0.9, 0.55), (6.6, 1.4, 0.75)]:
        ins.add_patch(Circle((x, y), r, fc="white", ec=C[0], lw=0.9))
    ins.text(7.6, 1.3, "steam at 1 atm:\nbubbles, popping", ha="left", va="center", fontsize=10.5, color=C[0])


def inset_filament(ins):
    ins.set_xlim(0, 12); ins.set_ylim(-0.4, 6.6); ins.axis("off"); ins.add_patch(FancyBboxPatch((0, -0.4), 12, 7.0, boxstyle="round,pad=0.1,rounding_size=0.3", fc="white", ec=GRID, lw=0.8, zorder=-5, clip_on=False))
    for (y, h, lab, c) in [(4.3, 0.9, "d", C[0]), (2.3, 1.3, "d + δd", C[1])]:
        ins.add_patch(Rectangle((1.0, y - h / 2), 7.0, h, fc=PALE[1] if c == C[1] else PALE[0], ec=c, lw=1.0))
        ins.add_patch(Ellipse((8.0, y), 0.5, h, fc=PALE[1] if c == C[1] else PALE[0], ec=c, lw=1.0))
        ins.text(8.6, y, lab, va="center", fontsize=11, color=c)
    ins.annotate("", xy=(8.0, 5.6), xytext=(1.0, 5.6), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9, mutation_scale=9))
    ins.text(4.5, 5.75, "same length pushed", ha="center", va="bottom", fontsize=10.5, color=INK)
    ins.text(4.5, -0.15, "volume grows as d²", ha="center", va="bottom", fontsize=10.5, color=C[1])


ROWS = list(csv.DictReader(open(HERE.parent / "tables" / "02_pl_fff_polymer_properties.csv", encoding="utf-8")))
P = {r["polymer"]: r for r in ROWS}
NAMES = [r["polymer"] for r in ROWS]
f = lambda r, k: float(r[k]) if r[k] not in ("", "-") else None

# ---------------------------------------------------------------- 1 temperature window
fig, (ax, axs) = plt.subplots(2, 1, figsize=(11.5, 7.6), gridspec_kw={"height_ratios": [3.2, 1.25], "hspace": 0.42})
for i, n in enumerate(NAMES[::-1]):
    r = P[n]
    y = i
    ax.barh(y, f(r, "bed_max_C") - f(r, "bed_min_C"), left=f(r, "bed_min_C"), height=0.5, color=PALE[0], edgecolor=C[0], lw=1)
    ax.barh(y, f(r, "nozzle_max_C") - f(r, "nozzle_min_C"), left=f(r, "nozzle_min_C"), height=0.5, color=PALE[1], edgecolor=C[1], lw=1)
    ax.plot(f(r, "Tg_C"), y, "o", color=INK, ms=9, zorder=5)
    if f(r, "Tm_C") is not None:
        ax.plot(f(r, "Tm_C"), y, "D", color=C[1], ms=9, zorder=5, mec=INK)
    else:
        ax.plot(f(r, "Tg_C") + 100, y, "D", color="white", ms=9, zorder=5, mec=C[1], mew=1.6)   # flow temperature, no Tm
ax.set_yticks(range(len(NAMES)))
ax.set_yticklabels([f"{n}  ({P[n]['structure']})" for n in NAMES[::-1]], fontsize=13, color=INK)
ax.set_xlim(-30, 300)
ax.set_xlabel("temperature  (°C)", color=INK, fontsize=14)
hand = [Line2D([], [], marker="o", ls="", color=INK, ms=9, label="T$_g$  glass transition"),
        Line2D([], [], marker="D", ls="", color=C[1], mec=INK, ms=9, label="T$_m$  melting"),
        Line2D([], [], marker="D", ls="", color="white", mec=C[1], mew=1.6, ms=9, label="T$_{flow}$ ≈ T$_g$ + 100 K (amorphous, no T$_m$)"),
        Patch(facecolor=PALE[0], edgecolor=C[0], label="bed"),
        Patch(facecolor=PALE[1], edgecolor=C[1], label="nozzle")]
ax.legend(handles=hand, frameon=False, fontsize=12, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3)
style(ax)
states_axis(axs)
save(fig, "02_pl_fff_temperature_window")

# ---------------------------------------------------------------- 2 shrinkage
fig, ax = plt.subplots(figsize=FS)
x = np.arange(len(NAMES))
th = np.array([f(P[n], "cte_1e-6_per_K") * 1e-6 * (f(P[n], "T_solid_C") - 23) * 100 for n in NAMES])
cr = np.array([f(P[n], "cryst_shrink_pct") or 0.0 for n in NAMES])
ax.bar(x, th, width=0.55, color=C[0], label="thermal  α (T$_s$ − 23 °C)")
m = cr > 0
ax.bar(x[m], cr[m], width=0.55, bottom=th[m], color=PALE[1], edgecolor=C[1], hatch="///", lw=1, label="crystallisation (illustrative)")
xr = len(NAMES) - 0.1                       # moulding shrinkage ranges, as brackets right of the bars
for lo, hi, c, lab in [(0.4, 0.7, C[0], "injection moulding,\namorphous 0.4–0.7 %"), (1.0, 3.0, C[1], "injection moulding,\nsemi-crystalline 1–3 %")]:
    ax.plot([xr, xr], [lo, hi], color=c, lw=4, solid_capstyle="butt")
    ax.plot([xr - 0.08, xr + 0.08], [lo, lo], color=c, lw=1.5); ax.plot([xr - 0.08, xr + 0.08], [hi, hi], color=c, lw=1.5)
    ax.text(xr + 0.18, (lo + hi) / 2, lab, va="center", ha="left", fontsize=12, color=c)
ax.set_xlim(-0.6, len(NAMES) + 1.6)
ax.set_xticks(x); ax.set_xticklabels(NAMES, fontsize=13, color=INK)
ax.set_ylabel("linear shrinkage after deposition  (%)", color=INK, fontsize=14)
ax.set_ylim(0, 3.2)
ax.legend(frameon=False, fontsize=12, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
style(ax); ax.grid(False, axis="x")
inset_strain(ax.inset_axes([0.02, 0.52, 0.44, 0.44]))
save(fig, "02_pl_fff_shrinkage")

# ---------------------------------------------------------------- 3 shear thinning (illustrative Cross model, PLA-like melt)
fig, ax = plt.subplots(figsize=FS)
g = np.logspace(-2, 5, 400)
lam, n_ = 0.02, 0.3
for T, eta0, c in [(190, 2200, C[0]), (210, 900, C[1]), (230, 400, C[3])]:
    ax.plot(g, eta0 / (1 + (lam * g) ** (1 - n_)), color=c, lw=2.4)
    ax.text(1.3e-2, eta0 * 1.18, f"{T} °C   η$_0$ ≈ {eta0} Pa·s", color=c, fontsize=12, va="bottom")
ax.axvspan(1e2, 1e4, color=PALE[1], zorder=0)
ax.text(1e3, 7.5, "in the nozzle:\nfast shear, low η,\nthe melt flows", ha="center", va="bottom", color=C[1], fontsize=12)
ax.axvspan(1e-2, 1e0, color=PALE[2], zorder=0)
ax.text(1e-1, 7.5, "road at rest on the bed:\nno shear, high η,\nit keeps its shape", ha="center", va="bottom", color=C[2], fontsize=12)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(1e-2, 1e5); ax.set_ylim(5, 1e4)
ax.set_xlabel("shear rate  γ̇  (s⁻¹, log scale)", color=INK, fontsize=14)
ax.set_ylabel("melt viscosity  η  (Pa·s, log scale)", color=INK, fontsize=14)
fmt = FuncFormatter(lambda v, _: {0.01: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100", 1000: "1000", 10000: "10⁴", 100000: "10⁵"}.get(round(v, 2), f"{v:g}"))
ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt)
style(ax)
# inset: flow in the nozzle, shear concentrated near the wall
ins = fig.add_axes([0.695, 0.56, 0.27, 0.36]); ins.set_xlim(0, 10); ins.set_ylim(0, 10); ins.axis("off")
ins.add_patch(Polygon([[1, 9.6], [3.2, 9.6], [4.6, 3], [4.6, 0.6], [4.0, 0.6], [4.0, 3], [1.8, 9.6]], closed=True, fc="none", ec="none"))
ins.plot([1, 4.1, 4.1], [9.6, 3.2, 0.4], color=INK, lw=1.4); ins.plot([9, 5.9, 5.9], [9.6, 3.2, 0.4], color=INK, lw=1.4)
ins.fill_between([4.1, 5.9], [0.4, 0.4], [3.2, 3.2], color=PALE[1])
ins.fill([1, 9, 5.9, 4.1], [9.6, 9.6, 3.2, 3.2], color=PALE[1])
for yy, half in [(7.5, 2.9), (5.2, 1.7), (1.8, 0.9)]:            # velocity profiles: flat in the core, steep at the wall
    xs = np.linspace(-half, half, 40); u = 1.2 * (1 - np.abs(xs / half) ** 3.5)
    ins.plot(5 + xs, yy - u, color=C[1], lw=1.2)
    for xa in (-0.6 * half, 0, 0.6 * half):
        ins.annotate("", xy=(5 + xa, yy - 1.2 * (1 - abs(xa / half) ** 3.5)), xytext=(5 + xa, yy), arrowprops=dict(arrowstyle="-|>", color=C[1], lw=0.8, mutation_scale=7))
ins.text(6.6, 1.2, "flat core,\nsteep shear\nat the wall", fontsize=10.5, color=INK, va="center")
ins.text(5, 9.9, "flow in the nozzle", ha="center", fontsize=11, color=INK, va="bottom")
save(fig, "02_pl_fff_shear_thinning")

# ---------------------------------------------------------------- 4 weld between roads (illustrative)
fig = plt.figure(figsize=(13, 7.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.75], hspace=0.42, wspace=0.30)
road_temperature_scheme(fig.add_subplot(gs[0, :]))
a1, a2 = fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])
t = np.linspace(0, 6, 600)
Tg_abs = f(P["ABS"], "Tg_C")
for Tenv, tau, c, lab in [(25, 1.0, C[0], "open printer, 25 °C"), (90, 1.6, C[1], "heated chamber, 90 °C")]:
    T = Tenv + (240 - Tenv) * np.exp(-t / tau)
    a1.plot(t, T, color=c, lw=2.4, label=lab)
    above = t[T > Tg_abs]
    a1.fill_between(t, Tg_abs, T, where=T > Tg_abs, color=c, alpha=0.12)
a1.axhline(Tg_abs, color=GREY, lw=1, ls="--"); a1.text(5.9, Tg_abs + 5, "T$_g$ of ABS", ha="right", color=GREY, fontsize=12)
a1.set_xlim(0, 6); a1.set_ylim(0, 260)
a1.set_xlabel("time after the road is laid  (s)", color=INK, fontsize=14)
a1.set_ylabel("interface temperature  (°C)", color=INK, fontsize=14)
a1.legend(frameon=False, fontsize=12, loc="upper right")
style(a1)
r = np.logspace(-3, 1, 300)
a2.plot(r, np.minimum(r, 1) ** 0.25, color=C[2], lw=2.4)
a2.set_xscale("log"); a2.set_xlim(1e-3, 10); a2.set_ylim(0, 1.1)
a2.set_xlabel("weld time / reptation time  t / τ$_{rep}$", color=INK, fontsize=14)
a2.set_ylabel("weld strength / bulk strength", color=INK, fontsize=14)
a2.annotate("slope 1/4", xy=(0.006, 0.006 ** 0.25), xytext=(0.0015, 0.75), color=INK, fontsize=12,
            arrowprops=dict(arrowstyle="-", color=GREY, lw=1))
a2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
style(a2)
inset_weld(a2.inset_axes([0.43, 0.05, 0.55, 0.34]))
save(fig, "02_pl_fff_weld")

# ---------------------------------------------------------------- 5 moisture: steam at the nozzle exit, in % volume expansion
fig, ax = plt.subplots(figsize=FS)
w = np.linspace(0, 3.2, 300)                   # water content, % by weight
R, p, Mw = 8.314, 101325.0, 18.0
T, rho = 250, 1.13                             # PA6 melt at the nozzle exit, 1 atm
V = (w / 100 * rho / Mw) * R * (T + 273.15) / p * 1e8    # steam volume / melt volume, % (m³ per cm³ -> cm³, x100)
for n, wv, fc, c in [("PA12", P["PA12"]["water_50RH_pct"], PALE[3], C[3]), ("PA6", P["PA6"]["water_50RH_pct"], PALE[1], C[1])]:
    lo, hi = [float(v) for v in wv.split("-")]
    ax.axvspan(lo, hi, color=fc, zorder=0)
    ax.text((lo + hi) / 2, 300, f"{n} filament left\nin room air\n(23 °C, 50 %\nrelative humidity)", ha="center", color=c, fontsize=11.5)
ax.plot(w, V, color=INK, lw=2.4)
ax.text(1.27, 8800, "steam released by the water in a PA6 melt,\n250 °C at the nozzle exit, 1 atm", color=INK, fontsize=12, va="top")
v1 = (0.01 * rho / Mw) * R * (T + 273.15) / p * 1e8
ax.plot(1, v1, "o", color=INK, ms=8); ax.annotate(f"1 % water → {v1:,.0f} %".replace(",", " "), xy=(1, v1), xytext=(1.3, v1 - 1100), fontsize=12, color=INK,
                                                 arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9))
ax.set_xlim(0, 3.2); ax.set_ylim(0, 9000)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", " ")))
ax.set_xlabel("water content of the filament  (% by weight)", color=INK, fontsize=14)
ax.set_ylabel("volume expansion, steam / melt  (%)", color=INK, fontsize=14)
style(ax)
inset_steam(ax.inset_axes([0.0, 0.44, 0.24, 0.54]))
save(fig, "02_pl_fff_moisture")

# ---------------------------------------------------------------- 6 filament diameter -> flow error
fig, ax = plt.subplots(figsize=FS)
dd = np.linspace(0, 0.10, 200)
for d, c in [(1.75, C[1]), (2.85, C[0])]:
    ax.plot(dd, 200 * dd / d, color=c, lw=2.4)
    ax.text(0.099, 200 * 0.099 / d + 0.35, f"{d} mm filament", ha="right", va="bottom", color=c, fontsize=12)
for tol, lab in [(0.02, "±0.02 mm\nPrusament"), (0.05, "±0.05 mm\ncommon")]:
    ax.axvline(tol, color=GREY, lw=1, ls="--")
    ax.text(tol + 0.002, 11.2, lab, color=GREY, fontsize=12, va="top")
    ax.plot(tol, 200 * tol / 1.75, "o", color=C[1], ms=8); ax.text(tol + 0.002, 200 * tol / 1.75 - 1.0, f"{200 * tol / 1.75:.1f} %", color=C[1], fontsize=12)
ax.set_xlim(0, 0.10); ax.set_ylim(0, 12)
ax.set_xlabel("diameter tolerance  ±δd  (mm)", color=INK, fontsize=14)
ax.set_ylabel("flow error  ±δQ / Q  (%)", color=INK, fontsize=14)
style(ax)
inset_filament(ax.inset_axes([0.60, 0.035, 0.38, 0.26]))
save(fig, "02_pl_fff_filament_flow")
