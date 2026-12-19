"""06 ae — Aero exercise: scoring model and tables (instructor material; holds the answers).

Run from anywhere:  python 06_exercises/aero/tables/06_ae_model.py
Writes, next to this file:
  06_ae_case_parameters.csv        the figures given to the students (participant sheets)
  06_ae_scores_ardent_aero.csv     subject A: all 324 combinations, value per future, average, regret, gate
  06_ae_scores_atelier_orion.csv   subject B: idem
  06_ae_reference_answers.csv      three reference answers per subject (+ title and lesson for the debrief)
  06_ae_traps.csv                  the traps, with their values and the deck slide that warned about them
  06_ae_pitch_order.csv            pitch order and coaching groups
All companies and figures are fictional and illustrative (EUR M over 36 months, months to approval).
Rules simplified from EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise.
Re-run after any change to a case figure, then rebuild the decks and the instructor guide.
"""
import csv, itertools
from pathlib import Path
HERE = Path(__file__).resolve().parent
SC = {"plan": 0.4, "half": 0.3, "delay": 0.3}   # announced probabilities
H = 36  # horizon, months

def months_value(annual, T): return annual * max(0, H - T) / 12

# ---------------- Subject A: Ardent Aero (fictional) ----------------
A_PART = {  # annual margin at plan/half, base approval months, approval cost, extra months in 'delay'
 "C": dict(m={"plan":2.0,"half":1.0}, T=9, q=0.5, dly=3),
 "B": dict(m={"plan":8.0,"half":4.0}, T=20, q=3.0, dly=12),
 "W": None}
A_SUP = {  # margin factor (C,B), months, approval-cost factor, capex if own machine
 "inhouse": dict(f={"C":1.0,"B":1.0}, dT=0, fq=1.0, own=True),
 "partner": dict(f={"C":0.5,"B":0.5}, dT=-3, fq=0.4, own=False),
 "print":   dict(f={"C":0.8,"B":0.3}, dT=2, fq=0.8, own=False)}
A_MACH = {"western": dict(capex=3.0, T={"C":0,"B":0}, q={"C":0,"B":0}),
          "chinese": dict(capex=1.8, T={"C":3,"B":10}, q={"C":0.3,"B":1.5})}
def defect(cls, rec, resp):
    """cost of the defect (EUR M); None = safety gate failed"""
    if resp == "stop": return 1.5
    if resp == "trace": return 0.2 if rec == "part" else 0.9
    if resp == "continue": return None if cls in ("A","B") else 0.4
def A_value(part, sup, route, mach, rec, resp, s):
    if part == "W": return 0.0, None
    P, S = A_PART[part], A_SUP[sup]
    m = P["m"]["half" if s=="half" else "plan"] * S["f"][part]
    T = P["T"] + S["dT"]; q = P["q"]*S["fq"]; capex = 0
    if S["own"]:
        M = A_MACH[mach]; capex = M["capex"]; T += M["T"][part]; q += M["q"][part]
    extra = 0
    dly = P["dly"]
    if route == "process":
        q += 1.5; T += 3
        extra = {"plan":4.0,"half":2.0,"delay":3.0}[s] * {"inhouse":1.5,"partner":0.6,"print":0.4}[sup] * (1.0 if part=="B" else 0.3)
    if route == "ladder" and part == "B":
        T += 5; dly = 3
        extra = {"plan":1.0,"half":0.5,"delay":1.0}[s]
    if s == "delay": T += dly
    d = defect(part, rec, resp)
    if d is None: return -99.0, T
    v = months_value(m, T) + extra - q - capex - (0.4 if rec=="part" else 0) - d
    return round(v,2), T

# ---------------- Subject B: Atelier Orion (fictional independent MRO) ----------------
B_REP = {  # annual margin plan/half, months, approval cost, delay months; feasible within horizon?
 "D_func":  dict(m={"plan":1.5,"half":0.9}, T=8, q=0.4, dly=3),
 "B_tip":   dict(m={"plan":7.0,"half":3.5}, T=18, q=2.5, dly=10),
 "B_cold":  dict(m={"plan":9.0,"half":4.5}, T=40, q=3.5, dly=12)}  # structural cold spray: no public standards
B_WHO = {  # own design approval (DOA) / licence from OEM / OEM network does it
 "own":     dict(f=1.0, dT=4, fq=1.4, own=True),    # reverse engineering, extra tests
 "licence": dict(f=0.6, dT=0, fq=0.5, own=True),    # OEM designs, Orion performs (Part-145), royalty
 "oem":     dict(f=0.2, dT=-2, fq=0.0, own=False)}  # Orion only handles the work
B_MACH = {"western": dict(capex=1.5, T=0, q=0.0), "chinese": dict(capex=0.8, T=6, q=0.8)}
def B_value(rep, who, route, mach, rec, resp, s):
    R, W = B_REP[rep], B_WHO[who]
    m = R["m"]["half" if s=="half" else "plan"] * W["f"]
    T = R["T"] + W["dT"]; q = R["q"]*W["fq"]; capex = 0
    if W["own"]:
        M = B_MACH[mach]; capex = M["capex"]; T += M["T"]; q += M["q"]
    extra = 0; dly = R["dly"]
    if route == "process" and who != "oem":
        q += 1.2; T += 3; extra = {"plan":3.0,"half":1.5,"delay":2.5}[s]
    if route == "ladder" and rep.startswith("B"):
        T += 4; dly = 3; extra = {"plan":0.8,"half":0.5,"delay":0.8}[s]
    if s == "delay": T += dly
    d = defect("D" if rep=="D_func" else "B", rec, resp)
    if d is None: return -99.0, T
    v = months_value(m, T) + extra - q - capex - (0.3 if rec=="part" else 0) - d
    return round(v,2), T


# ---------------- labels used in the sheets and decks ----------------
LAB = {
 "A": {"part": {"C": "cabin bracket (C)", "B": "structural bracket (B)", "W": "wait one year"},
       "sup": {"inhouse": "in-house chain", "partner": "design-and-build partner", "print": "build-to-print bureau"}},
 "B": {"rep": {"D_func": "functional repair (D)", "B_tip": "blade-tip repair (B)", "B_cold": "structural cold spray (B)"},
       "who": {"own": "own design approval", "licence": "licence from the OEM", "oem": "OEM repair network"}},
 "route": {"pbp": "part by part", "process": "process approval first", "ladder": "step by step"},
 "mach": {"western": "Western qualified machine", "chinese": "Chinese machine"},
 "rec": {"build": "records per build", "part": "records per part"},
 "resp": {"stop": "stop everything", "trace": "trace and isolate the lot", "continue": "continue with extra checks"},
}
FUT = ["plan", "half", "delay"]
DIMS = {"A": {"part": ["C", "B", "W"], "sup": list(A_SUP), "route": ["pbp", "process", "ladder"], "mach": list(A_MACH),
              "rec": ["build", "part"], "resp": ["stop", "trace", "continue"]},
        "B": {"rep": list(B_REP), "who": list(B_WHO), "route": ["pbp", "process", "ladder"], "mach": list(B_MACH),
              "rec": ["build", "part"], "resp": ["stop", "trace", "continue"]}}
FN = {"A": A_value, "B": B_value}

def label(sub, k, v):
    return LAB[sub][k][v] if k in LAB[sub] else LAB[k][v]

def score(sub):
    rows = []
    for combo in itertools.product(*DIMS[sub].values()):
        d = dict(zip(DIMS[sub], combo))
        r = {k: label(sub, k, v) for k, v in d.items()} | {"_key": d}
        for s in FUT:
            r[s] = FN[sub](*combo, s)[0]
        r["months_plan"] = FN[sub](*combo, "plan")[1]
        r["gate"] = "FAIL" if any(r[s] == -99 for s in FUT) else ""
        rows.append(r)
    best = {s: max(r[s] for r in rows) for s in FUT}
    for r in rows:
        ok = not r["gate"]
        r["average"] = round(sum(SC[s] * r[s] for s in FUT), 2) if ok else ""
        r["regret"] = round(max(best[s] - r[s] for s in FUT), 2) if ok else ""
    return rows

def choice_text(r, sub):
    keys = list(DIMS[sub])
    own = r["_key"].get("sup", r["_key"].get("who")) in ("inhouse", "own", "licence")
    parts = [r[k] for k in keys if not (k == "mach" and not own)]
    return " · ".join(parts)

def write(name, rows, fields):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)

TITLES = {"A": ("A · Ardent Aero: share the approval",
                "The big in-house bet wins only if everything goes to plan. A partner who knows the process gives away "
                "half the margin but gets approval sooner and carries most of the tests."),
          "B": ("B · Atelier Orion: own approval costs",
                "An independent shop pays dearly for reverse engineering and extra tests. Climbing step by step protects "
                "against the authority asking for more tests.")}
NAMES = {"A": "ardent_aero", "B": "atelier_orion"}

def main():
    refs, all_rows = [], {}
    for sub in "AB":
        rows = score(sub); all_rows[sub] = rows
        keys = list(DIMS[sub])
        for r in rows: r["more_tests"] = r["delay"]
        write(f"06_ae_scores_{NAMES[sub]}.csv", rows, keys + ["plan", "half", "more_tests", "months_plan", "average", "regret", "gate"])
        ok = [r for r in rows if not r["gate"]]
        picks = [("Best if the plan holds", max(rows, key=lambda r: r["plan"])),
                 ("Best on average", max(ok, key=lambda r: r["average"])),
                 ("Most robust", min(ok, key=lambda r: r["regret"]))]
        for ref, r in picks:
            refs.append({"subject": sub, "reference": ref, "choices": choice_text(r, sub),
                         "plan": r["plan"], "half": r["half"], "more_tests": r["delay"],
                         "average": r["average"], "regret": r["regret"],
                         "title": TITLES[sub][0], "lesson": TITLES[sub][1]})
    write("06_ae_reference_answers.csv", refs,
          ["subject", "reference", "choices", "plan", "half", "more_tests", "average", "regret", "title", "lesson"])

    v = lambda vals: " / ".join(f"{x:.2f}".replace("-", "−") for x in vals)
    A = lambda *k: [A_value(*k, s)[0] for s in FUT]
    B = lambda *k: [B_value(*k, s)[0] for s in FUT]
    traps = [
     ("Chinese machine for the class B bracket, in-house, part by part (A)", v(A("B", "inhouse", "pbp", "chinese", "part", "trace")),
      "Machine qualification eats the saving: frozen recipe (AC 33.15-3, CM-S-008)", "04_av slide 49 (supplier models)"),
     ("Build-to-print for the structural bracket (A)", v(A("B", "print", "pbp", "western", "part", "trace")),
      "No consolidation, so no value", "04_av slides 46–49 (supplier models)"),
     ("Structural cold-spray repair, own approval (B)", v(B("B_cold", "own", "pbp", "western", "part", "trace")),
      "40 months: no approval within 36; no public standard", "04_rp slides 20, 23, 30"),
     ("Own design approval for the blade tip (B)", v(B("B_tip", "own", "pbp", "western", "part", "trace")),
      "Reverse engineering and extra tests", "04_rp slides 28–29 (approval chain, business models)"),
     ("Records per build", "defect costs 0.9 instead of 0.2",
      "Whole builds quarantined instead of one lot; per-part records cost only 0.3–0.4", "04_rp slide 15 (digital chain)"),
     ("“Continue” with a class B part · production decides alone", "gate: fail",
      "Safety and compliance gates", "04_risk slide 7 (classes); 04_rp slide 28 (approval chain)"),
     ("Wait one year (A)", v([0, 0, 0]), "Safe, but last in the room if the plan holds; no learning", "—"),
    ]
    write("06_ae_traps.csv", [dict(zip(["choice", "values_plan_half_more_tests", "why", "deck"], t)) for t in traps],
          ["choice", "values_plan_half_more_tests", "why", "deck"])

    order = [1, 6, 2, 7, 3, 8, 4, 9, 5, 10]
    rev = {g: [(g - 1 + k) % 10 + 1 for k in (1, 5, 6)] for g in range(1, 11)}
    write("06_ae_pitch_order.csv", [{"order": i + 1, "group": g, "subject": "A" if g <= 5 else "B",
                                     "coached_by": " ".join(map(str, rev[g]))} for i, g in enumerate(order)],
          ["order", "group", "subject", "coached_by"])

    P = []
    def add(sub, dec, opt, par, val, unit, note=""):
        P.append(dict(subject=sub, decision=dec, option=opt, parameter=par, value=val, unit=unit, note=note))
    for k, lab in (("C", "cabin bracket (C)"), ("B", "structural bracket (B)")):
        x = A_PART[k]
        add("A", "1 part", lab, "margin per year, plan", x["m"]["plan"], "EUR M/yr")
        add("A", "1 part", lab, "margin per year, half volume", x["m"]["half"], "EUR M/yr")
        add("A", "1 part", lab, "months to approval (part by part)", x["T"], "months")
        add("A", "1 part", lab, "approval tests", x["q"], "EUR M")
        add("A", "1 part", lab, "extra months if more tests", x["dly"], "months")
    for k, x in A_SUP.items():
        lab = LAB["A"]["sup"][k]
        add("A", "2 who makes it", lab, "share of margin kept (C / B)", f'{x["f"]["C"]} / {x["f"]["B"]}', "fraction")
        add("A", "2 who makes it", lab, "months to approval, change", x["dT"], "months")
        add("A", "2 who makes it", lab, "share of test cost paid", x["fq"], "fraction")
    for k, x in A_MACH.items():
        add("A", "4 machine", LAB["mach"][k], "price", x["capex"], "EUR M")
        add("A", "4 machine", LAB["mach"][k], "machine qualification (B / C), months", f'{x["T"]["B"]} / {x["T"]["C"]}', "months")
        add("A", "4 machine", LAB["mach"][k], "machine qualification (B / C), cost", f'{x["q"]["B"]} / {x["q"]["C"]}', "EUR M")
    add("A", "3 approval", "process approval first", "extra cost / extra months", "1.5 / 3", "EUR M / months")
    add("A", "3 approval", "process approval first", "later parts (B), plan/half/more tests: in-house · partner · bureau",
        "6.0/3.0/4.5 · 2.4/1.2/1.8 · 1.6/0.8/1.2", "EUR M", "cabin bracket: 30 % of these")
    add("A", "3 approval", "step by step", "extra months on B / delay if more tests / value of C parts", "5 / 3 / 1.0, 0.5, 1.0", "months, EUR M")
    add("A", "5 records", "records per part", "cost", 0.4, "EUR M")
    for k, x in B_REP.items():
        lab = LAB["B"]["rep"][k]
        add("B", "1 repair", lab, "margin per year, plan", x["m"]["plan"], "EUR M/yr")
        add("B", "1 repair", lab, "margin per year, half volume", x["m"]["half"], "EUR M/yr")
        add("B", "1 repair", lab, "months to approval (part by part)", x["T"], "months")
        add("B", "1 repair", lab, "approval tests", x["q"], "EUR M")
        add("B", "1 repair", lab, "extra months if more tests", x["dly"], "months")
    for k, x in B_WHO.items():
        lab = LAB["B"]["who"][k]
        add("B", "2 design approval", lab, "share of margin kept", x["f"], "fraction")
        add("B", "2 design approval", lab, "months to approval, change", x["dT"], "months")
        add("B", "2 design approval", lab, "share of test cost paid", x["fq"], "fraction")
    for k, x in B_MACH.items():
        add("B", "4 machine", LAB["mach"][k], "price / qualification months / qualification cost", f'{x["capex"]} / {x["T"]} / {x["q"]}', "EUR M, months, EUR M")
    add("B", "3 approval", "process approval first", "extra cost / months / later repairs plan, half, more tests", "1.2 / 3 / 3.0, 1.5, 2.5", "EUR M, months, EUR M", "not in the OEM network")
    add("B", "3 approval", "step by step", "extra months on B / delay if more tests / value", "4 / 3 / 0.8, 0.5, 0.8", "months, EUR M")
    add("B", "5 records", "records per part", "cost", 0.3, "EUR M")
    for sub in "AB":
        add(sub, "futures", "plan / half volume / more tests", "probability", "0.4 / 0.3 / 0.3", "")
        add(sub, "6 defect", "stop everything", "cost", 1.5, "EUR M")
        add(sub, "6 defect", "trace and isolate the lot", "cost, per part / per build records", "0.2 / 0.9", "EUR M")
        add(sub, "6 defect", "continue with extra checks", "cost (class C or D only)", 0.4, "EUR M", "class A or B: safety gate fails")
    write("06_ae_case_parameters.csv", P, ["subject", "decision", "option", "parameter", "value", "unit", "note"])
    for r in refs: print(r["subject"], r["reference"], r["choices"], r["plan"], r["half"], r["more_tests"], r["average"], r["regret"])

if __name__ == "__main__":
    main()
