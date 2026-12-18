"""02_pl_photopolymerisation_scheme - From liquid resin to a cross-linked network in four steps (radical
photopolymerisation): liquid resin, initiation, propagation, network. After Andrei's sketch (Dec 2026),
course style: pale flat fills, thin outlines, plain labels. PNG + PDF, aspect of the law-slide picture card.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrow

from _printers_common import HERE, INK, GREY, use_font

use_font("Inter", 13)
MONO = "#4f8a3a"; MONO_L = "#7fb069"; PI = "#f2b705"; RAD = "#c4561a"; UV = "#6a4fb3"; NET = "#2f5f3a"
PANEL = "#f7f6f1"
rng = np.random.default_rng(7)

W, H = 100, 47
S = 19.0                      # panel side
X0 = [2.0, 27.5, 53.0, 78.5]  # panel left edges
Y0 = 19.0                     # panel bottom


def chains(n, lmin, lmax, x, y, s, pad=1.6):
    out = []
    for _ in range(n):
        k = rng.integers(lmin, lmax + 1)
        p = np.array([rng.uniform(x + pad, x + s - pad), rng.uniform(y + pad, y + s - pad)])
        a = rng.uniform(0, 2 * np.pi); pts = [p]
        for _ in range(k - 1):
            a += rng.uniform(-0.9, 0.9)
            q = pts[-1] + 1.25 * np.array([np.cos(a), np.sin(a)])
            q = np.clip(q, [x + pad, y + pad], [x + s - pad, y + s - pad])
            pts.append(q)
        out.append(np.array(pts))
    return out


def draw_chain(ax, c, col=MONO, lw=1.0, ms=3.6):
    ax.plot(c[:, 0], c[:, 1], "-", color=col, lw=lw, zorder=3)
    ax.plot(c[:, 0], c[:, 1], "o", color=col, ms=ms, mec="white", mew=0.4, zorder=4)


def pi_mark(ax, x, y):
    ax.add_patch(Rectangle((x - 0.55, y - 0.28), 1.1, 0.56, angle=rng.uniform(0, 180), rotation_point="center",
                           facecolor=PI, edgecolor="#b68900", lw=0.4, zorder=5))


def radical(ax, x, y):
    ax.plot(x, y, "*", color=RAD, ms=8.5, mec="white", mew=0.4, zorder=6)


def panel(ax, i):
    ax.add_patch(Rectangle((X0[i], Y0), S, S, facecolor=PANEL, edgecolor="#8b8b8b", lw=0.9, zorder=1))


fig = plt.figure(figsize=(7.0, 3.29))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal"); ax.axis("off")

# --- 1 liquid resin: short monomers / oligomers + photoinitiator
x, y = X0[0], Y0; panel(ax, 0)
base = chains(15, 1, 4, x, y, S)
for c in base: draw_chain(ax, c)
pis = [(x + rng.uniform(2, S - 2), y + rng.uniform(2, S - 2)) for _ in range(8)]
for p in pis: pi_mark(ax, *p)

# --- 2 initiation: light splits the photoinitiator into radicals
x = X0[1]; panel(ax, 1)
for c in base: draw_chain(ax, c + [X0[1] - X0[0], 0])
for k, (px, py) in enumerate(pis):
    px += X0[1] - X0[0]
    if k < 6:
        radical(ax, px - 0.6, py); radical(ax, px + 0.6, py + 0.3)
    else:
        pi_mark(ax, px, py)

# --- 3 propagation: chains grow, first cross-links (gel)
x = X0[2]; panel(ax, 2)
long_ = chains(7, 6, 11, x, y, S)
for c in long_: draw_chain(ax, c)
for c in chains(5, 1, 2, x, y, S): draw_chain(ax, c, MONO_L)
for c in long_[:5]: radical(ax, *c[-1])
links = []
for a in range(len(long_)):
    for b in range(a + 1, len(long_)):
        d = np.linalg.norm(long_[a][:, None, :] - long_[b][None, :, :], axis=2)
        i, j = np.unravel_index(d.argmin(), d.shape)
        if 0.6 < d[i, j] < 3.5: links.append((long_[a][i], long_[b][j]))
for pa, pb in links[:4]:
    ax.plot([pa[0], pb[0]], [pa[1], pb[1]], "-", color=NET, lw=1.8, zorder=3)

# --- 4 network: cross-linked solid, smaller than the liquid it came from
x = X0[3]; panel(ax, 3)
sh = 0.93; xs, ys, ss = x + S * (1 - sh) / 2, y + S * (1 - sh) / 2, S * sh
ax.add_patch(Rectangle((xs, ys), ss, ss, facecolor="#e3ece0", edgecolor=NET, lw=0.9, zorder=2))
nodes = np.array([[xs + ss * (0.12 + 0.76 * i / 4) + rng.uniform(-0.7, 0.7),
                   ys + ss * (0.12 + 0.76 * j / 4) + rng.uniform(-0.7, 0.7)] for i in range(5) for j in range(5)])
for i in range(5):
    for j in range(5):
        n = i * 5 + j
        if j < 4: ax.plot(*nodes[[n, n + 1]].T, "-", color=MONO, lw=1.0, zorder=3)
        if i < 4 and (i + j) % 2 == 0: ax.plot(*nodes[[n, n + 5]].T, "-", color=NET, lw=1.6, zorder=3)
        if i < 4 and (i + j) % 2: ax.plot(*nodes[[n, n + 5]].T, "-", color=MONO, lw=1.0, zorder=3)
ax.plot(nodes[:, 0], nodes[:, 1], "o", color=MONO, ms=3.6, mec="white", mew=0.4, zorder=4)

# --- arrows between panels, UV under 2 and 3
for i in range(3):
    xa = X0[i] + S + 1.0
    ax.add_patch(FancyArrow(xa, Y0 + S / 2, X0[i + 1] - xa - 1.0, 0, width=1.3, head_width=3.0, head_length=1.6,
                            length_includes_head=True, color="#1f2a44", zorder=2))
for i in (1, 2):
    for k in range(7):
        xx = X0[i] + 1.6 + k * (S - 3.2) / 6
        ax.annotate("", xy=(xx, Y0 - 0.5), xytext=(xx, Y0 - 3.8),
                    arrowprops=dict(arrowstyle="-|>", color=UV, lw=1.2, mutation_scale=8))
ax.text(X0[1] - 1.0, Y0 - 2.2, "UV light\n385–405 nm", ha="right", va="center", fontsize=10.5, color=UV, linespacing=1.2)

# --- step titles and chemistry under each panel
heads = ["1  Liquid resin", "2  Initiation", "3  Propagation, gel", "4  Network, solid"]
chem = ["monomers, oligomers\n+ photoinitiator (PI)",
        "PI + hν → 2 R•\nradicals form",
        "R• + M → R–M•\nchains grow, cross-link",
        "R–M• + •M–R → stop\nglass, 5–10 % smaller"]
for i in range(4):
    ax.text(X0[i], Y0 + S + 2.4, heads[i], ha="left", va="bottom", fontsize=12.5, color=INK, weight="bold")
    ax.text(X0[i] + S / 2, Y0 - 6.0, chem[i], ha="center", va="top", fontsize=11, color=INK, linespacing=1.35)

# --- legend
ly = 2.6
items = [("mono", "monomers and oligomers"), ("pi", "photoinitiator"), ("rad", "radical R•"), ("x", "cross-link")]
lx = [1.0, 34.0, 56.0, 76.0]
for (kind, txt), xx in zip(items, lx):
    if kind == "mono": draw_chain(ax, np.array([[xx, ly], [xx + 1.3, ly + 0.5], [xx + 2.6, ly]]))
    if kind == "pi": pi_mark(ax, xx + 1.0, ly)
    if kind == "rad": radical(ax, xx + 1.0, ly)
    if kind == "x": ax.plot([xx, xx + 2.6], [ly, ly], "-", color=NET, lw=1.6)
    ax.text(xx + 3.6, ly, txt, ha="left", va="center", fontsize=11, color=INK)

for ext in ("png", "pdf"):
    fig.savefig(HERE / f"02_pl_photopolymerisation_scheme.{ext}", dpi=200, facecolor="white")
