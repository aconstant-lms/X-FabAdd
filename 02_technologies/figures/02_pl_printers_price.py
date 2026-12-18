"""02_pl_printers_price_voxel / 02_pl_printers_price_volume - Price of filament (MEX), powder bed fusion
(SLS, MJF) and jetting (PolyJet, binder jetting) printers against resolution and against build volume.
Same chart style as 02_i01 / 02_i03 (photopolymer printers): Ashby bubbles per technology, price ranges as
vertical bars, price-on-request machines in a strip above the chart.

Reads ../tables/02_pl_printers_mex_pbf_jet.csv.  Usage: python 02_pl_printers_price.py
"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from scipy.spatial import ConvexHull

from _printers_common import HERE, INK, GREY, GRID, use_font

use_font()
CSV = HERE.parent / "tables" / "02_pl_printers_mex_pbf_jet.csv"
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
FAM = [
    ("MEX filament",            "#eb6834", "o"),
    ("PBF laser (SLS)",         "#2a78d6", "s"),
    ("PBF jetted agent (MJF)",  "#7b52c7", "D"),
    ("MJT (PolyJet)",           "#1baf7a", "^"),
    ("BJT (binder jetting)",    "#a0522d", "v"),
]
COL = {f: c for f, c, _ in FAM}; MRK = {f: m for f, _, m in FAM}
pts = [r for r in rows if r["plotted"] == "yes"]
quotes = [r for r in rows if r["plotted"] == "quote"]
usd = matplotlib.ticker.FuncFormatter(lambda v, _: f"${v/1e6:g}M" if v >= 1e6 else (f"${v/1e3:g}k" if v >= 1e3 else f"${v:g}"))


def chart(xkey, xlabel, xlim, stem, off, qoff, nudge, extra=None, note=""):
    fig = plt.figure(figsize=(13, 8.6))
    ax = fig.add_axes([0.09, 0.09, 0.61, 0.69])
    axq = fig.add_axes([0.09, 0.80, 0.61, 0.09], sharex=ax)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(*xlim); ax.set_ylim(150, 2e6)
    ax.grid(True, which="major", color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlabel); ax.set_ylabel("Machine price  (USD, log scale)")
    ax.yaxis.set_major_formatter(usd)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
    if extra:
        extra(ax)

    def xy(r):
        x = float(r[xkey]) * nudge.get(r["printer"], 1.0)
        lo, hi = float(r["price_usd_low"]), float(r["price_usd_high"])
        return x, lo, hi, np.sqrt(lo * hi)

    for fam, c, _ in FAM:
        P = []
        for r in pts:
            if r["technology"] == fam:
                x, lo, hi, _m = xy(r)
                P += [(np.log10(x), np.log10(lo)), (np.log10(x), np.log10(hi))]
        if not P:
            continue
        P = np.array(P)
        ang = np.linspace(0, 2 * np.pi, 24, endpoint=False)
        cloud = (P[:, None, :] + np.c_[0.12 * np.cos(ang), 0.17 * np.sin(ang)][None]).reshape(-1, 2)
        hull = cloud[ConvexHull(cloud).vertices]
        ax.add_patch(Polygon(10 ** hull, closed=True, fc=c, alpha=0.13, lw=0, zorder=1))
        ax.add_patch(Polygon(10 ** hull, closed=True, fc="none", ec=c, alpha=0.7, lw=1.2, zorder=1))

    for r in pts:
        fam = r["technology"]; c = COL[fam]
        x, lo, hi, m = xy(r)
        if hi > lo * 1.01:
            ax.plot([x, x], [lo, hi], color=c, lw=2, solid_capstyle="round", zorder=3)
        ax.scatter([x], [m], s=70, marker=MRK[fam], color=c, edgecolor="white", linewidth=1.5, zorder=4)
        o = off.get(r["printer"], (10, 0))
        ax.annotate(r["printer"], (x, m), xytext=o[:2], textcoords="offset points",
                    ha=o[2] if len(o) > 2 else "left", va="center", fontsize=11, color=INK, zorder=5)

    axq.set_xscale("log"); axq.set_ylim(0, 1); axq.set_yticks([])
    for s in ("top", "right", "left"):
        axq.spines[s].set_visible(False)
    axq.tick_params(axis="x", labelbottom=False)
    axq.text(0.0, 1.2, "Price on request (not plotted below)", transform=axq.transAxes,
             color=GREY, fontsize=12, style="italic")
    for r in quotes:
        x = float(r[xkey]); fam = r["technology"]; yq, ha = qoff[r["printer"]]
        axq.scatter([x], [yq], s=60, marker=MRK[fam], facecolor="white", edgecolor=COL[fam], linewidth=1.8)
        axq.annotate(r["printer"], (x, yq), xytext=(8 if ha == "left" else -8, 0), textcoords="offset points",
                     ha=ha, va="center", fontsize=11, color=INK)

    lx = fig.add_axes([0.73, 0.09, 0.26, 0.81]); lx.axis("off")
    lx.text(0, 1.0, "Filament, powder and jetting printers", fontsize=15, color=INK, weight="bold", va="top")
    lx.text(0, 0.955, "machine price vs " + ("resolution" if xkey == "voxel_xy_um" else "build volume"),
            fontsize=14, color=GREY, va="top")
    y = 0.88
    for fam, c, mk in FAM:
        lx.scatter([0.03], [y], s=80, marker=mk, color=c, edgecolor="white", transform=lx.transAxes)
        lx.text(0.09, y, fam, va="center", fontsize=13, color=INK, transform=lx.transAxes)
        y -= 0.045
    y -= 0.015
    lx.plot([0.03, 0.03], [y - 0.02, y + 0.02], color=GREY, lw=2, transform=lx.transAxes)
    lx.text(0.09, y, "price range", va="center", fontsize=12, color=GREY, transform=lx.transAxes)
    lx.text(0, 0.0, note +
            "Prices: list, dealer or budget prices (USD)\n"
            "2023-2026 from vendors, dealers, aniwaa,\n"
            "javelin-tech and treatstock; EUR at 1.16 USD;\n"
            "industrial prices are starting prices, to verify.\n\n"
            "Data: tables/02_pl_printers_mex_pbf_jet.csv",
            va="bottom", fontsize=10.5, color=GREY, transform=lx.transAxes, linespacing=1.3)
    ax.xaxis.set_major_locator(matplotlib.ticker.LogLocator(base=10, subs=(1, 2, 5)))
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_xlim(*xlim)
    for ext in ("png", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=200, facecolor="white")
    plt.close(fig)


chart("voxel_xy_um", "Resolution: nozzle / laser spot / jetted drop pitch  (µm, log scale)", (12, 2500),
      "02_pl_printers_price_voxel",
      off={"Bambu Lab A1 mini": (10, 0), "Prusa CORE One": (10, 0), "Bambu Lab X1-Carbon": (-10, 0, "right"),
           "UltiMaker S7": (10, 0), "Stratasys F370": (10, 0), "BigRep ONE.5": (10, 0), "Stratasys F900": (10, 6),
           "Sinterit Lisa X": (-10, -12, "right"), "Formlabs Fuse 1+ 30W": (-10, 6, "right"), "Formlabs Fuse X1": (-10, 0, "right"),
           "Farsoon 403P": (-10, -8, "right"), "EOS P 396": (10, -8), "HP Jet Fusion 5200": (0, 16, "center"),
           "Stratasys J55 Prime": (10, -6), "Stratasys J850 Prime": (10, 14), "voxeljet VX500": (10, -8), "Stratasys F370": (10, 6)},
      qoff={"EOS P 770": (0.5, "left"), "voxeljet VX1000": (0.5, "left")},
      nudge={"voxeljet VX500": 1.12, "Stratasys J55 Prime": 0.9, "Bambu Lab X1-Carbon": 0.94,
             "Prusa CORE One": 1.0, "Bambu Lab A1 mini": 1.0, "UltiMaker S7": 1.07, "Sinterit Lisa X": 0.92,
             "Farsoon 403P": 0.92, "Formlabs Fuse X1": 1.08, "EOS P 396": 1.08},
      note="Resolution = smallest lateral feature the machine\n"
           "can draw: FFF nozzle or road width; SLS laser\n"
           "spot; MJF agent pixel (1200 dpi); PolyJet and\n"
           "binder jetting drop pitch (600 dpi). Spots and\n"
           "drop pitches partly to verify.\n\n")


def per_litre(ax):
    for ppl, lab in ((100, "100 $/L"), (1e3, "1 k$/L"), (1e4, "10 k$/L"), (1e5, "100 k$/L")):
        x = np.array([1, 3000])
        ax.plot(x, ppl * x, color=GREY, lw=0.8, ls="--", alpha=0.6, zorder=0)
        xt = 2.0e6 / ppl / 1.6
        if 1.5 < xt < 2500:
            ax.text(xt, ppl * xt, lab, color=GREY, fontsize=10, rotation=33, ha="right", va="bottom")


chart("build_volume_l", "Build volume  (litres, log scale)", (2, 3000), "02_pl_printers_price_volume",
      off={"Bambu Lab A1 mini": (10, 0), "Prusa CORE One": (10, -4), "Bambu Lab X1-Carbon": (10, 6),
           "UltiMaker S7": (10, 0), "Stratasys F370": (10, -2), "BigRep ONE.5": (-10, 0, "right"),
           "Stratasys F900": (0, 14, "center"), "Sinterit Lisa X": (-10, -8, "right"), "Formlabs Fuse 1+ 30W": (-10, 8, "right"),
           "Formlabs Fuse X1": (10, -2), "Farsoon 403P": (12, -12), "EOS P 396": (10, 8),
           "HP Jet Fusion 5200": (-10, 14, "right"), "Stratasys J55 Prime": (-10, 0, "right"),
           "Stratasys J850 Prime": (-10, -4, "right"), "voxeljet VX500": (-6, -22, "right")},
      qoff={"EOS P 770": (0.5, "right"), "voxeljet VX1000": (0.5, "left")},
      nudge={}, extra=per_litre,
      note="Build volume = full build envelope.\n"
           "Dashed lines: constant price per litre.\n\n")
print("ok")
