"""Shared data and style for 02_mf_paths_clocks.py and 02_mf_energy_time_map.py.

Data: ../tables/02_mf_set_time_energy.csv (one row per process: class, material path,
time to set, energy to set, how each number was obtained, source, status).
Colours: material class = marker / bar colour (theme accents of templates/style.json);
material path = pale disk / band behind the markers.
"""
import csv
from pathlib import Path

import matplotlib as mpl

HERE = Path(__file__).resolve().parent
TABLE = HERE.parent / "tables" / "02_mf_set_time_energy.csv"

CLASSES = {  # order of the legend
    "metals": ("metals", "#2B3440"),
    "polymers": ("polymers", "#2A78D6"),
    "ceramics": ("ceramics and glasses", "#6B8F71"),
    "composites": ("composites", "#D9822B"),
    "biomaterials": ("biomaterials", "#B03A2E"),
}
PATHS = {  # pale fill, darker label colour
    "L-S": ("liquid → solid", "#F6E7BE", "#8A6A12"),
    "S-L-S": ("solid → liquid → solid", "#F8D5C0", "#9A4A1C"),
    "S-S": ("solid → solid", "#DCE1E5", "#4A5259"),
    "G-S": ("gas, ions → solid", "#E3DCF1", "#5B4691"),
}
INK = "#1F2933"
INKSOFT = "#52606D"
GRID = "#E3E6EA"


def load():
    rows = []
    with open(TABLE, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in ("t_min_s", "t_max_s", "t_rep_s", "e_rep_J_cm3", "e_min_J_cm3", "e_max_J_cm3"):
                r[k] = float(r[k])
            rows.append(r)
    return rows


def setup():
    mpl.rcParams.update({
        "font.family": "Inter",
        "font.size": 10,
        "axes.edgecolor": "#B8BEC4",
        "axes.labelcolor": INKSOFT,
        "xtick.color": INKSOFT,
        "ytick.color": INKSOFT,
        "axes.linewidth": 0.8,
        "savefig.dpi": 300,
    })


TIME_TICKS = [(1e-9, "1 ns"), (1e-6, "1 µs"), (1e-3, "1 ms"), (1, "1 s"),
              (60, "1 min"), (3600, "1 h"), (86400, "1 day")]
