"""06 ae — Aero exercise, session 1 (technical): cards, detection matrix, seeded batches, department, checker.

Run:  python 06_exercises/aero/tables/06_ae_technical.py            -> writes the CSVs below and prints the keys
      python 06_exercises/aero/tables/06_ae_technical.py A M2:all M3:all M5:build M7:lot   -> checks one plan

Writes, next to this file:
  06_ae_defects.csv      defect cards (what can go wrong), with the source slide of the course
  06_ae_methods.csv      method cards (how to check): cost per part, what each one sees (Y), partly sees (P), misses (N)
  06_ae_batches.csv      seeded batch per subject, revealed after round 2 (instructor: holds the answers)
  06_ae_roles.csv, 06_ae_equipment.csv, 06_ae_tasks.csv   department cards (round 3)
All values are simplified teaching values: illustrative, to check against NDT practice before use. The rule
"a part may only be counted on to be inspected if the defect that kills it can be seen by the method used, where it
starts" is from the risk deck (04_risk slide 26).
"""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

# ---------------- defects: id, name, where it starts, scope, cause, effect, subjects, source ----------------
# scope: "local" = only some parts; "build" = every part of one build or furnace load; "lot" = every part from a powder lot
DEFECTS = [
 ("D1", "Lack of fusion", "inside, flat voids between tracks or layers", "local", "too little energy, hatch too wide", "cuts fatigue life; starts cracks", "AB", "02_mt slide 23"),
 ("D2", "Keyhole pores", "inside, round pores at melt-pool depth", "local", "too much energy, slow scans, turn points", "smaller harm than lack of fusion", "AB", "02_mt slide 23"),
 ("D3", "Rough surface, notches", "surface, down-skins and inner channels", "build", "layer steps, stuck powder", "surface notches start fatigue cracks", "AB", "02_mt slides 20, 23"),
 ("D4", "Distortion, out of tolerance", "whole part", "build", "residual stress; cut from the plate too early", "part does not fit; cracks at supports", "AB", "02_mt slide 24"),
 ("D5", "Crack at a support", "surface-breaking crack", "local", "residual stress at supports", "crack grows in service", "AB", "02_mt slide 24"),
 ("D6", "Powder trapped in a channel", "closed cavity or long thin channel", "local", "no escape hole, poor cleaning", "blocked flow; loose particles in service", "A", "02_mt slide 24"),
 ("D7", "Oxidised or over-reused powder", "the material itself", "lot", "too many reuse cycles, moisture, oxygen pick-up", "brittle metal, oxide inclusions", "AB", "02_mt slide 24"),
 ("D8", "Wrong or missed heat treatment", "the material itself", "build", "furnace run wrong or skipped", "low strength or ductility", "AB", "02_mt slide 21"),
 ("D9", "Machine event in one layer", "a band at one height, in every part of the build", "build", "recoater streak, laser or nozzle drop-out", "a weak plane through the parts", "AB", "04_av slide 17 (melt-pool monitoring)"),
 ("D10", "Poor bond to the worn part", "interface between deposit and part", "local", "dirty or oxidised surface, wrong energy", "deposit peels or cracks off", "B", "04_rp slide 15"),
]

# ---------------- methods: id, name, cost per part when used on every part (EUR), coverage options, sees ----------------
# coverage: "all" (every part), "sample" (one part in ten, cost / 10), "build" or "lot" (one test per build or lot)
METHODS = [
 ("M1", "Visual, weighing and 3D scan", 40, "all/sample", {"D3": "Y", "D4": "Y", "D5": "P", "D6": "P"}),
 ("M2", "X-ray CT", 300, "all/sample", {"D1": "Y", "D2": "Y", "D4": "Y", "D6": "Y", "D9": "Y", "D3": "P", "D5": "P", "D10": "P"}),
 ("M3", "Fluorescent penetrant", 60, "all/sample", {"D5": "Y", "D3": "P"}),
 ("M4", "Ultrasound", 80, "all/sample", {"D10": "Y", "D1": "P", "D2": "P"}),
 ("M5", "Test bars built with each build (tensile, chemistry)", 75, "build", {"D7": "Y", "D8": "Y", "D9": "P"}),
 ("M6", "Melt-pool or layer monitoring on the machine", 20, "all", {"D9": "Y", "D1": "P", "D2": "P"}),
 ("M7", "Powder test per lot (flow, oxygen, size)", 10, "lot", {"D7": "Y"}),
 ("M8", "Proof load test", 100, "all/sample", {"D5": "P", "D1": "P"}),
 ("M9", "Cut up one part in ten (metallography)", 150, "sample", {"D8": "Y", "D1": "P", "D2": "P"}),
]
NOTES = {
 "M1": "Weight above the CAD mass hints at trapped powder (02_mt slide 24).",
 "M2": "Sees internal defects above its resolution, which falls as the part grows; rough surfaces blur near-surface pores.",
 "M3": "Surface-breaking defects only; a rough as-built surface gives false indications.",
 "M4": "Hard on rough, complex AM shapes; good on a flat bond line of a repair.",
 "M5": "Shows the build and the material, not the part (bars are printed next to the parts).",
 "M6": "Flags process anomalies layer by layer; alone it does not prove a part is sound. Cost = machine option spread over parts.",
 "M7": "Catches a bad lot before it is used; says nothing about the build.",
 "M8": "Catches gross defects only; a small fatigue defect survives a proof load.",
 "M9": "Destroys one part in ten; sees the material and the porosity of that part only.",
}
BUDGET = {"B": 600, "C": 160, "D": 160}      # inspection budget per part (EUR) by class of the part

# ---------------- seeded batches (revealed after round 2) ----------------
BATCH = {
 "A": [("D1", "part 3", "lack of fusion under a down-skin, 0.4 mm"),
       ("D5", "part 6", "crack at a support, 2 mm long"),
       ("D6", "part 8", "powder left in the drain channel"),
       ("D9", "build 2 (parts 6–10)", "recoater streak at layer 812"),
       ("D8", "furnace run 1 (parts 1–5)", "heat treatment 40 °C too low")],
 "B": [("D10", "blade 4", "deposit not bonded over 5 mm of the tip"),
       ("D1", "blade 7", "lack of fusion between two beads"),
       ("D7", "powder lot 2 (blades 6–10)", "oxygen above the specification after reuse"),
       ("D5", "blade 2", "surface crack after machining"),
       ("D9", "build 1 (blades 1–5)", "nozzle clog for 20 s")],
}

# ---------------- department (round 3) ----------------
ROLES = [  # id, role, cost per year (EUR k), typical tasks
 ("R1", "AM process engineer", 95, "process and machine qualification; build preparation"),
 ("R2", "Design-for-AM engineer", 90, "design for AM and for inspection"),
 ("R3", "Machine operator and build technician", 60, "machine operation; build preparation"),
 ("R4", "Materials and powder technician", 65, "powder control; heat treatment"),
 ("R5", "Post-processing technician", 60, "heat treatment; machining and finishing"),
 ("R6", "Inspection specialist (NDT, CT)", 75, "inspection and NDT"),
 ("R7", "Quality and airworthiness lead", 115, "release; review board; authority and customer"),
 ("R8", "Data and traceability engineer", 85, "records and traceability"),
]
EQUIP = [  # id, equipment, capex (EUR k), if not bought
 ("E1", "CT scanner in-house", 900, "outsource CT at 1.3 × the method cost; 5 days per batch"),
 ("E2", "Heat-treatment furnace", 300, "outsource at EUR 40 per part; 1 week per run"),
 ("E3", "Powder lab (flow, oxygen analyser, sieves)", 150, "outsource powder tests at 2 × the method cost"),
 ("E4", "Melt-pool or infrared monitoring on the machine", 120, "no M6; no own-idea monitoring"),
 ("E5", "3D scanner and balance", 60, "outsource M1 at 2 × the method cost"),
 ("E6", "Machining centre for finishing", 400, "outsource machining at EUR 120 per part"),
]
TASKS = [
 ("T1", "Process and machine qualification"), ("T2", "Powder receipt, reuse and oxygen control"),
 ("T3", "Build preparation and parameters"), ("T4", "Machine operation"), ("T5", "Heat treatment"),
 ("T6", "Machining and finishing"), ("T7", "Inspection and NDT"), ("T8", "Release of parts (independent of production)"),
 ("T9", "Review board when a defect is found (with the design approval holder)"), ("T10", "Records and traceability"),
 ("T11", "Design for AM and for inspection"), ("T12", "Contact with the authority and the customer"),
]
DEPT_RULES = {
 "people budget, EUR k per year": 600, "equipment budget, EUR k": 1500,
 "CT capacity per inspection specialist (parts per year, CT on every part)": 1500,
 "volumes per year (parts or repairs)": {"A cabin bracket (C)": 2000, "A structural bracket (B)": 400,
                                          "B functional repair (D)": 300, "B blade-tip repair (B)": 1500,
                                          "B structural cold spray (B)": 100},
}


def check(subject, plan):
    """plan: {"M2": "all", "M5": "build", ...}. Returns list of (defect, where, caught?, why)."""
    out = []
    sees = {m[0]: m[4] for m in METHODS}
    scope = {d[0]: d[3] for d in DEFECTS}
    for did, where, what in BATCH[subject]:
        ys = [m for m, cov in plan.items() if sees.get(m, {}).get(did) == "Y" and (scope[did] != "local" or cov == "all")]
        ps = [m for m, cov in plan.items() if sees.get(m, {}).get(did) == "P" and (scope[did] != "local" or cov == "all")]
        caught = bool(ys) or len(ps) >= 2
        why = (f"seen by {', '.join(ys)}" if ys else (f"two partial methods: {', '.join(ps)}" if len(ps) >= 2 else
               ("missed: needs a method that sees it" + (" on every part" if scope[did] == "local" else ""))))
        out.append((did, where, what, caught, why))
    return out


def cost(plan):
    c = 0
    for m, cov in plan.items():
        base = next(x[2] for x in METHODS if x[0] == m)
        c += base / 10 if cov == "sample" else base
    return c


def write(name, rows, fields):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(fields); w.writerows(rows)


def main():
    write("06_ae_defects.csv", DEFECTS, ["id", "defect", "where_it_starts", "scope", "cause", "effect", "subjects", "source"])
    ids = [d[0] for d in DEFECTS]
    write("06_ae_methods.csv", [[m[0], m[1], m[2], m[3]] + [m[4].get(i, "N") for i in ids] + [NOTES[m[0]]] for m in METHODS],
          ["id", "method", "cost_per_part_eur", "coverage"] + ids + ["note"])
    write("06_ae_batches.csv", [[s, d, w, t] for s, b in BATCH.items() for d, w, t in b], ["subject", "defect", "where", "what"])
    write("06_ae_roles.csv", ROLES, ["id", "role", "cost_k_eur_per_year", "typical_tasks"])
    write("06_ae_equipment.csv", EQUIP, ["id", "equipment", "capex_k_eur", "if_not_bought"])
    write("06_ae_tasks.csv", TASKS, ["id", "task"])
    # reference plans for the key
    refs = {
     "A structural bracket (class B, budget 600)": ("A", {"M2": "all", "M3": "all", "M5": "build", "M7": "lot", "M1": "all", "M6": "all"}),
     "A cabin bracket (class C, budget 160)": ("A", {"M1": "all", "M2": "sample", "M5": "build", "M7": "lot"}),
     "B blade tip (class B, budget 600)": ("B", {"M2": "all", "M4": "all", "M3": "all", "M5": "build", "M7": "lot", "M6": "all"}),
     "Trap: CT on every part only (A)": ("A", {"M2": "all"}),
     "Trap: test bars and powder tests only (A)": ("A", {"M5": "build", "M7": "lot"}),
     "Trap: CT by sampling + monitoring (B)": ("B", {"M2": "sample", "M6": "all", "M7": "lot"}),
    }
    for name, (sub, plan) in refs.items():
        res = check(sub, plan)
        print(f"{name}: cost {cost(plan):.0f} EUR/part, caught {sum(r[3] for r in res)}/5")
        for r in res: print(f"   {r[0]:4s} {r[1]:28s} {'CAUGHT ' if r[3] else 'ESCAPED'}  {r[4]}")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sub = sys.argv[1]; plan = dict(a.split(":") for a in sys.argv[2:])
        res = check(sub, plan)
        print(f"cost {cost(plan):.0f} EUR/part")
        for r in res: print(f"{r[0]:4s} {r[1]:28s} {'CAUGHT ' if r[3] else 'ESCAPED'}  {r[4]}")
    else:
        main()
