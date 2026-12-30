"""04_sp charts - the data charts of the space deck, in the course chart style (Inter, light grid).

Reads ../tables/04_sp_costkg.csv, 04_sp_thrust.csv, 04_sp_devtime.csv, 04_sp_engcharts.csv and writes,
next to this script, a .png (300 dpi, transparent) and a .svg for each chart:
  04_sp_costkg, 04_sp_thrust, 04_sp_devtime, 04_sp_engcharts_cost_thrust, 04_sp_engcharts_mass_thrust,
  04_sp_reliability_cluster, 04_sp_reliability_wearout (the last two computed from the stated assumptions).
Each figure is sized to its box on the slide, so 11 pt in the figure reads as 11 pt on the slide.
Usage: python 04_sp_charts.py
"""
import csv
from math import comb
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
TABLES = HERE.parent / "tables"
INK, GREY, GRID = "#1b2433", "#566170", "#e3e1db"
ORANGE, ORANGE_D = "#E8643A", "#B5651D"      # small launchers / New Space engines
SLATE, SLATE_D = "#7F93A8", "#36475A"         # larger / conventional
REF = "#A9B0B8"                               # references
NAVY = "#0F1B2D"


def use_font(name="Inter", size=11):
    for f in font_manager.findSystemFonts():
        if name in Path(f).name:
            try:
                font_manager.fontManager.addfont(f)
            except Exception:
                pass
    matplotlib.rcParams.update({
        "font.family": name, "font.size": size, "axes.edgecolor": GREY, "axes.labelcolor": INK,
        "xtick.color": GREY, "ytick.color": GREY, "text.color": INK, "svg.fonttype": "none",
        "axes.linewidth": 0.8, "xtick.major.size": 0, "ytick.major.size": 0})


def rows(name):
    with open(TABLES / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tidy(ax, grid="both"):
    ax.tick_params(axis="x", pad=7)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.grid(True, axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(HERE / f"{name}.png", dpi=300, transparent=True)
    fig.savefig(HERE / f"{name}.svg", transparent=True)
    plt.close(fig)
    print("wrote", name)


def usd(v, _=None):
    return f"${v/1e6:g}M" if v >= 1e6 else (f"${v/1e3:g}k" if v >= 1e3 else f"${v:g}")


def kn(v, _=None):
    return f"{v/1e3:g} MN" if v >= 1e3 else f"{v:g} kN"


# ---------------------------------------------------------------- cost per kg
def costkg():
    R = rows("04_sp_costkg.csv")
    fig = plt.figure(figsize=(11.9, 5.0))
    ax = fig.add_axes([0.075, 0.1, 0.9, 0.8])
    ax.set_yscale("log"); ax.set_ylim(100, 1e5); ax.set_xlim(1955, 2037)
    ax.yaxis.set_major_formatter(FuncFormatter(usd)); ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xticks([1960, 1980, 2000, 2020]); tidy(ax)
    ax.plot([2019, 2037], [7000, 7000], color=NAVY, lw=1.4, ls=(0, (5, 4)))
    ax.text(2018.4, 7000, "F9 rideshare ≈ $7k/kg", ha="right", va="center", fontsize=10, color=NAVY)
    off = {"Long March 2D": (-8, 10, "right"), "PSLV": (-8, -14, "right"), "Ariane 5": (8, 10, "left"),
           "Atlas V": (-6, -16, "right"), "Soyuz-2": (6, -16, "left"), "Falcon 9 (2010)": (-10, -4, "right"),
           "Vega": (-10, 2, "right"), "Electron": (8, 8, "left"), "Firefly Alpha": (8, 6, "left"),
           "Falcon Heavy": (-10, -4, "right"), "Ariane 62": (0, 13, "center"), "Vulcan": (-10, -6, "right"),
           "Falcon 9 (2026)": (9, -12, "left"), "Neutron target": (10, 4, "left"),
           "Starship goal": (10, 0, "left"), "Saturn V": (10, 0, "left"), "Space Shuttle": (10, 0, "left")}
    for r in R:
        x, y = float(r["first_flight"]), float(r["usd_per_kg"])
        if r["class"] == "target":
            ax.scatter(x, y, s=70, facecolor="white", edgecolor=GREY, lw=1.8, zorder=3)
        else:
            c = ORANGE if r["class"] == "small" else SLATE
            ax.scatter(x, y, s=80, color=c, edgecolor="white", lw=1.2, zorder=3)
        dx, dy, ha = off.get(r["vehicle"], (8, 0, "left"))
        ax.annotate(r["vehicle"], (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                    fontsize=10.5, color=ORANGE_D if r["class"] == "small" else INK)
    for lab, c, kw in (("Small (<2 t)", ORANGE, {}), ("Medium / heavy", SLATE, {}),
                       ("Target", "white", {"edgecolor": GREY, "lw": 1.8})):
        ax.scatter([], [], s=70, color=c, label=lab, **kw)
    ax.legend(loc="upper right", ncol=3, frameon=False, fontsize=10.5, handletextpad=0.3, columnspacing=1.4,
              bbox_to_anchor=(1.0, 1.1))
    ax.set_ylabel("US$ per kg to LEO (log)")
    save(fig, "04_sp_costkg")


# ---------------------------------------------------------------- thrust per engine
def thrust():
    R = rows("04_sp_thrust.csv")
    col = {"small": ORANGE, "other": REF, "large": SLATE, "staged": SLATE_D}
    fig = plt.figure(figsize=(11.9, 4.0))
    ax = fig.add_axes([0.16, 0.04, 0.52, 0.84])
    ax.set_xscale("log"); ax.set_xlim(1, 1e4 * 1.6); ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticks([1, 10, 100, 1e3, 1e4]); ax.xaxis.set_major_formatter(FuncFormatter(kn))
    ax.xaxis.tick_top(); tidy(ax, "x")
    n = len(R); ax.set_ylim(n - 0.4, -0.6)
    ax.set_yticks(range(n)); ax.set_yticklabels([r["cycle"] for r in R], color=INK)
    for i, r in enumerate(R):
        lo, hi = float(r["thrust_low_kn"]), float(r["thrust_high_kn"])
        ax.barh(i, hi - lo, left=lo, height=0.5, color=col[r["group"]], lw=0)
        for v in filter(None, r["example_thrust_kn"].split(";")):
            ax.scatter(float(v), i, s=46, facecolor="white", edgecolor=INK if r["group"] != "small" else ORANGE_D,
                       lw=1.3, zorder=3)
        ax.annotate(r["examples"], (1, i), xycoords=("axes fraction", "data"), xytext=(18, 0),
                    textcoords="offset points", va="center", fontsize=10.5)
        ax.annotate(r["isp_vac_s"], (1, i), xycoords=("axes fraction", "data"), xytext=(205, 0),
                    textcoords="offset points", va="center", fontsize=10.5)
    for v in (160, 530):
        ax.axvline(v, color=ORANGE_D, lw=1.1, ls=(0, (5, 3)))
    ax.annotate("Examples (MN)", (1, -0.6), xycoords=("axes fraction", "data"), xytext=(18, 9),
                textcoords="offset points", va="bottom", color=GREY)
    ax.annotate("Isp vac (s)", (1, -0.6), xycoords=("axes fraction", "data"), xytext=(205, 9),
                textcoords="offset points", va="bottom", color=GREY)
    save(fig, "04_sp_thrust")


# ---------------------------------------------------------------- development time
def devtime():
    R = rows("04_sp_devtime.csv")
    fig = plt.figure(figsize=(11.9, 3.55))
    ax = fig.add_axes([0.23, 0.03, 0.63, 0.85])
    ax.set_xlim(2000, 2028); ax.set_xticks(range(2000, 2030, 5)); ax.xaxis.tick_top(); tidy(ax, "x")
    n = len(R); ax.set_ylim(n - 0.4, -0.6)
    ax.set_yticks(range(n)); ax.set_yticklabels([f"{r['engine']} · {r['company']}" for r in R], color=INK)
    now = 2026.8
    for i, r in enumerate(R):
        c = ORANGE if r["group"] == "small" else SLATE
        s = float(r["start"])
        end = float(r["second_milestone"] or r["first_flight"] or now)
        ax.barh(i, end - s, left=s, height=0.5, color=c, lw=0)
        if r["flown"] == "no":
            ax.barh(i, 0.9, left=now, height=0.5, color="none", edgecolor=c, lw=1.2, ls=(0, (3, 2)))
        for m in filter(None, (r["first_flight"], r["second_milestone"])):
            ax.scatter(float(m), i, s=60, color=NAVY, zorder=3)
        ax.annotate(r["years_label"], (1, i), xycoords=("axes fraction", "data"), xytext=(14, 0),
                    textcoords="offset points", va="center")
    ax.axvline(now, color=ORANGE_D, lw=1.1, ls=(0, (4, 3)))
    ax.annotate("Years", (1, -0.6), xycoords=("axes fraction", "data"), xytext=(14, 9),
                textcoords="offset points", va="bottom", color=GREY)
    save(fig, "04_sp_devtime")


# ---------------------------------------------------------------- engine charts
def engcharts():
    R = rows("04_sp_engcharts.csv")
    # cost vs thrust
    fig = plt.figure(figsize=(5.9, 3.75))
    ax = fig.add_axes([0.15, 0.12, 0.8, 0.84])
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(10, 1e4); ax.set_ylim(1e5, 1e8)
    for a in (ax.xaxis, ax.yaxis):
        a.set_minor_locator(NullLocator())
    ax.xaxis.set_major_formatter(FuncFormatter(kn)); ax.yaxis.set_major_formatter(FuncFormatter(usd)); tidy(ax)
    x = np.array([10, 1e4])
    for per, lab, at in ((100, "$100/kN", 7000), (1e3, "$1k/kN", 4500), (1e4, "$10k/kN", 3500), (1e5, "$100k/kN", 450)):
        ax.plot(x, per * x, color=ORANGE_D, lw=0.9, ls=(0, (4, 3)), alpha=0.8)
        below = per == 100
        ax.text(at, per * at * (0.8 if below else 1.12), lab, fontsize=9, color=ORANGE_D, ha="center",
                va="top" if below else "bottom")
    off = {"Hadley": (8, -2, "left"), "Prometheus": (-9, -9, "right"), "Vulcain 2": (-9, 4, "right"),
           "Raptor 1": (8, 4, "left"), "Raptor 2": (-9, -3, "right")}
    for r in R:
        if not r["unit_cost_usd"]:
            continue
        t, c = float(r["thrust_kn"]), float(r["unit_cost_usd"])
        style = dict(s=70, color=ORANGE, edgecolor="white", lw=1.1) if r["group"] == "new_space" else \
            dict(s=64, facecolor="white", edgecolor=ORANGE, lw=1.8) if r["group"] == "target" else \
            dict(s=70, color=REF, edgecolor="white", lw=1.1)
        ax.scatter(t, c, zorder=3, **style)
        lab = {"Prometheus": "Prometheus target (FR)", "Vulcain 2": "Vulcain 2 (implied)", "Hadley": "Hadley (US)"}.get(r["engine"], r["engine"])
        dx, dy, ha = off[r["engine"]]
        ax.annotate(lab, (t, c), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center", fontsize=10)
    save(fig, "04_sp_engcharts_cost_thrust")

    # mass vs thrust
    fig = plt.figure(figsize=(5.9, 3.75))
    ax = fig.add_axes([0.15, 0.12, 0.8, 0.84])
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(10, 1e4); ax.set_ylim(10, 1e4)
    for a in (ax.xaxis, ax.yaxis):
        a.set_minor_locator(NullLocator())
    ax.xaxis.set_major_formatter(FuncFormatter(kn))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e3:g} t" if v >= 1e3 else f"{v:g} kg")); tidy(ax)
    for tw, at in ((30, 11), (100, 11), (300, 35)):
        ax.plot(x, x * 1e3 / (9.81 * tw), color=SLATE_D, lw=0.9, ls=(0, (4, 3)), alpha=0.7)
        ax.text(at, at * 1e3 / (9.81 * tw) * 1.15, f"T/W {tw}", fontsize=9, color=SLATE_D, rotation=0, va="bottom")
    off = {"Rutherford": (8, 0, "left"), "Merlin 1D": (-9, 4, "right"), "Vulcain 2": (-9, 2, "right"),
           "LE-9": (-9, 6, "right"), "RS-25": (-8, 7, "right"), "Raptor 1": (3500, 950), "Raptor 2": (3500, 680), "Raptor 3": (3500, 490), "RD-180": (-6, 9, "right"), "F-1": (-8, 7, "right")}
    for r in R:
        if not r["mass_kg"]:
            continue
        t, m = float(r["thrust_kn"]), float(r["mass_kg"])
        c = ORANGE if r["group"] == "new_space" else REF
        ax.scatter(t, m, s=60, color=c, edgecolor="white", lw=1.0, zorder=3)
        lab = "LE-9 (JP)" if r["engine"] == "LE-9" else r["engine"]
        if r["engine"].startswith("Raptor"):
            ax.annotate(lab, (t, m), xytext=off[r["engine"]], ha="left", va="center", fontsize=10,
                        arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6, shrinkA=1, shrinkB=4))
            continue
        dx, dy, ha = off[r["engine"]]
        ax.annotate(lab, (t, m), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center", fontsize=10)
    save(fig, "04_sp_engcharts_mass_thrust")


# ---------------------------------------------------------------- reliability (illustrative model)
P_FAIL, P_UNCONT, BETA, ETA, N_ENG = 1e-3, 0.2, 3.0, 150.0, 33


def mission_loss(n):
    """per-launch loss: any uncontained failure, or more contained failures than tolerated (1; 0 for n = 1)"""
    pu, pc = P_FAIL * P_UNCONT, P_FAIL * (1 - P_UNCONT)
    unc = 1 - (1 - pu) ** n
    tol = 0 if n == 1 else 1
    no_unc = (1 - pu) ** n
    # contained failures among engines given none uncontained: q = pc / (1 - pu)
    q = pc / (1 - pu)
    over = 1 - sum(comb(n, k) * q ** k * (1 - q) ** (n - k) for k in range(tol + 1))
    return unc, no_unc * over


def reliability():
    fig = plt.figure(figsize=(5.9, 3.6))
    ax = fig.add_axes([0.13, 0.12, 0.84, 0.8])
    tidy(ax, "y"); ax.set_ylim(0, 0.8); ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
    labels = ["1 engine", "9 engines", "33 engines"]
    for i, n in enumerate((1, 9, 33)):
        unc, over = (100 * v for v in mission_loss(n))
        if n == 1:   # a single engine cannot lose one: every failure loses the mission
            ax.bar(i, unc + over, width=0.55, color=REF)
        else:
            ax.bar(i, unc, width=0.55, color=ORANGE)
            ax.bar(i, over, bottom=unc, width=0.55, color=SLATE_D)
        ax.text(i, unc + over + 0.02, f"{unc + over:.2f}%", ha="center", va="bottom", fontweight="bold")
    ax.set_xticks(range(3)); ax.set_xticklabels(labels, color=INK)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=REF, label="engine failure"), Patch(color=ORANGE, label="uncontained"),
                       Patch(color=SLATE_D, label="2+ engines out")],
              loc="upper left", frameon=False, fontsize=10, handlelength=1, handleheight=1)
    save(fig, "04_sp_reliability_cluster")

    fig = plt.figure(figsize=(5.9, 3.6))
    ax = fig.add_axes([0.13, 0.15, 0.84, 0.8])
    tidy(ax); ax.set_xlim(0, 100); ax.set_ylim(0, 25)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
    n = np.arange(1, 101)

    def hazard(age):
        r = lambda a: np.exp(-(a / ETA) ** BETA)
        return 100 * (1 - (r(age) / r(age - 1)) ** N_ENG)
    ax.plot(n, hazard(n), color=ORANGE, lw=2)
    ax.plot(n, hazard((n - 1) % 20 + 1), color=SLATE_D, lw=1.6)
    ax.text(52, 11, "No maintenance", color=ORANGE_D, ha="right")
    ax.text(70, 3.2, "Replace liners every 20 flights", color=SLATE_D, ha="center")
    ax.set_xlabel("Flight number", color=GREY)
    save(fig, "04_sp_reliability_wearout")


if __name__ == "__main__":
    use_font()
    costkg(); thrust(); devtime(); engcharts(); reliability()
