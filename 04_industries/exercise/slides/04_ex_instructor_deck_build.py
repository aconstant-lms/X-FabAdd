"""Build 04_ex_instructor_deck.pptx: the instructor's deck to run the group exercise.

Public version (no answers):   python 04_industries/exercise/slides/04_ex_instructor_deck_build.py
Private version with answers:  python 04_industries/exercise/slides/04_ex_instructor_deck_build.py --answers PRIVATE.json --out PRIVATE.pptx
  (keep the answers file and the private deck OUT of this public repository)
Then:                           python tools/xfab.py restyle DECK
Native text boxes, tables, shapes and an editable chart only (brief §3a). Speaker notes = the run script.
"""
import argparse, json, shutil
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

REPO = Path(__file__).resolve().parents[3]
TEXT, DARK, ACC, ACC2, CARD, GREY, NAVY, LIGHT = "52606D", "1F2933", "B03A2E", "2A78D6", "F3F1EC", "8A949E", "0F1B2D", "C9D2DE"
def rgb(h): return RGBColor.from_string(h)

def para(tf, text, size=14, bold=False, color=TEXT, italic=False, first=False, space=4):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic; r.font.color.rgb = rgb(color)
    p.space_after = Pt(space); p.alignment = PP_ALIGN.LEFT
    return p
def box(s, x, y, w, h, fill=None, line=None):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill: b.fill.solid(); b.fill.fore_color.rgb = rgb(fill)
    else: b.fill.background()
    if line: b.line.color.rgb = rgb(line); b.line.width = Pt(0.75)
    else: b.line.fill.background()
    b.shadow.inherit = False
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for m in ("left", "right", "top", "bottom"): setattr(tf, f"margin_{m}", Inches(0.12))
    return b
def text(s, x, y, w, h):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); t.text_frame.word_wrap = True; return t
def kicker(s, label):
    para(text(s, 0.5, 1.12, 12.3, 0.35).text_frame, label, 11, True, ACC, first=True)
def card(s, x, y, w, h, head, lines, size=13, fill=CARD, hc=DARK, lc=TEXT):
    b = box(s, x, y, w, h, fill=fill)
    para(b.text_frame, head, 15, True, hc, first=True, space=6)
    for l in lines: para(b.text_frame, l, size, color=lc)
    return b
def big(s, x, y, w, h, number, label, fill=CARD, nc=ACC):
    b = box(s, x, y, w, h, fill=fill)
    para(b.text_frame, number, 36, True, nc, first=True, space=6)
    para(b.text_frame, label, 13)
    return b
def table(s, x, y, w, rows, colw, size=12, rowh=0.4):
    sh = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rowh * len(rows)))
    tb = sh.table
    for j, cw in enumerate(colw): tb.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = tb.cell(i, j); c.text = ""
            prompt = str(val).startswith("[")
            para(c.text_frame, str(val), size, i == 0 or j == 0, "FFFFFF" if i == 0 else (GREY if prompt else DARK),
                 italic=prompt, first=True, space=0)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(DARK if i == 0 else ("FFFFFF" if i % 2 else CARD))
            c.margin_left = c.margin_right = Inches(0.08)
    return sh
def notes(s, t): s.notes_slide.notes_text_frame.text = t
def title(s, t): s.placeholders[100].text = t
def section(prs, L, t, sub, note):
    s = prs.slides.add_slide(L["SECTION"]); title(s, t); s.placeholders[101].text = sub; notes(s, note); return s

def build(out, ans=None):
    shutil.copy(REPO / "templates/exed_am_template.pptx", out)
    prs = Presentation(out); L = {l.name: l for l in prs.slide_layouts}
    T = lambda: prs.slides.add_slide(L["TITLE_ONLY"])

    # 1 cover
    s = section(prs, L, "One AM centre under the authority's rules",
                "Group exercise · 10 groups of 4 · two subjects · 4-minute pitches · peer coaching",
                "INSTRUCTOR DECK. Speaker notes are the run script: timing cue, what to say, what to do. "
                "Before the session: print the participant sheets (A for groups 1–5, B for groups 6–10), the rule card (40), "
                "decision cards (10 + spares), inject cards (10), coaching cards (30 + spares), the report instructions (10). "
                "Seat groups by subject; put a role card on each chair. Assistant: timer, card collection, lookup tables.")
    t = text(s, 0.7, 3.4, 11.9, 1.2)
    para(t.text_frame, "All companies, parts and figures are fictional and illustrative. The authority's rules are simplified from "
         "EASA CM-S-008 Issue 04 and FAA AC 33.15-3 for the exercise; they are not the regulations.", 13, color=LIGHT, italic=True, first=True)

    # 2 afternoon
    s = T(); title(s, "2 h 15, three outputs: decision, pitch, report")
    kicker(s, "0:00 · BRIEFING · THE SESSION IN ONE SLIDE")
    table(s, 0.5, 1.6, 12.3, [
        ["Time", "Block", "What you produce"],
        ["0:00–0:10", "Briefing", "—"],
        ["0:10–0:55", "Group work · the defect arrives at 0:35", "Decision card, handed in at 0:55"],
        ["0:55–1:45", "Ten pitches of 4 minutes · three groups coach each pitch", "Pitch (template) · 3 coaching cards per group"],
        ["1:45–2:00", "Pause: we read your cards and compute the results", "—"],
        ["2:00–2:15", "Results, reference answers, coaching themes", "—"],
        ["+ 1 week", "Report: 2 pages + annex", "Report with your response to the coaching"],
    ], [2.0, 6.0, 4.3], size=13)
    notes(s, "0:00 (1 min). Say: this afternoon you are a company task force. You decide, you pitch, you coach other groups, and you write a "
             "short report that answers the coaching you receive. Two-hour version: sheets sent the day before, briefing 5 min, work 35 min.")

    # 3 two companies
    s = T(); title(s, "Two companies, one question")
    kicker(s, "0:01 · BRIEFING · THE TWO SUBJECTS")
    card(s, 0.5, 1.6, 6.0, 3.6, "A · Ardent Aero  —  groups 1 to 5", [
        "Designs and makes equipment for an aircraft maker; holds the design approval for its parts.",
        "Wants its first printed metal part in service within 36 months.",
        "Candidates: a cabin bracket family (class C) or a structural bracket that turns 8 machined parts into 1 (class B).",
        "Key choice: in-house, design-and-build partner, or a bureau printing the existing drawing."])
    card(s, 6.8, 1.6, 6.0, 3.6, "B · Atelier Orion  —  groups 6 to 10", [
        "Independent engine repair shop, approved to perform repairs; does not hold the engine certificates.",
        "Wants its first additive repair in service within 36 months.",
        "Candidates: functional repair (class D), blade-tip repair (class B), structural cold-spray repair (class B).",
        "Key choice: its own design approval, a licence from the engine maker, or the engine maker's network."])
    t = text(s, 0.5, 5.45, 12.3, 0.8)
    para(t.text_frame, "Both: approval route · machine · records · and a surprise at 0:35.", 15, True, DARK, first=True)
    notes(s, "0:01 (2 min). Link to the decks already seen: aviation supplier models (GE in-house, Divergent design-and-build, build-to-print); "
             "repair approval chain and repair models (OEM, independent MRO, depot). Do not give any hint about the best choice.")

    # 4 roles
    s = T(); title(s, "Four roles, four voices in every pitch")
    kicker(s, "0:03 · BRIEFING · ROLES")
    for i, (h, l) in enumerate([("Technology and operations", ["Which part or repair, which machine and records; what is realistic in time.", "Reads the case tables to the group."]),
                                ("Law and regulation", ["Class of the part, who holds the design approval, the rule card.", "Checks the compliance gate."]),
                                ("Economics and contracts", ["Margin kept, who pays the tests, contract or royalty.", "Computes the value in the three futures."]),
                                ("Risk, safety and public affairs", ["Consequence of failure, the safety gate, the defect.", "Who is informed, and in what order."])]):
        card(s, 0.5 + i * 3.1, 1.6, 2.9, 3.6, h, l)
    t = text(s, 0.5, 5.45, 12.3, 0.8)
    para(t.text_frame, "One of you is also the unit head: opens and closes the pitch. A group of three merges law and risk.", 14, first=True)
    notes(s, "0:03 (1 min). Roles were on the chairs. Suggest lawyers to law, economists to economics, doctors and politicians to risk "
             "(doctors know medical-device risk classes), engineers to technology; mixed groups were made in advance.")

    # 5 rules
    s = T(); title(s, "Higher class, longer road to approval")
    kicker(s, "0:04 · BRIEFING · RULE CARD (SIMPLIFIED FOR THE EXERCISE)")
    table(s, 0.5, 1.6, 7.2, [
        ["Class", "If the part fails", "Approval"],
        ["A · high", "Catastrophic or hazardous", "Not possible within 36 months"],
        ["B · medium", "Major", "Long, many tests"],
        ["C · low", "Minor", "Shorter"],
        ["D · negligible", "No safety effect", "Shortest"],
    ], [1.6, 2.8, 2.8], size=13)
    t = text(s, 0.5, 3.8, 7.2, 0.5)
    para(t.text_frame, "From EASA CM-S-008 Issue 04, Table 1, after ASTM F3572-22", 11, color=GREY, italic=True, first=True)
    card(s, 8.0, 1.6, 4.8, 4.6, "Four rules", [
        "1 · Frozen recipe: machine, powder and parameters are approved with the part; any change = new approval.",
        "2 · Someone must hold the design approval of a part or repair.",
        "3 · Defects beyond the limits go to the review board and the design approval holder, not production alone.",
        "4 · Two gates: safety (no class A/B part with an unresolved defect in service) and compliance."], size=13)
    notes(s, "0:04 (2 min). Sources, from the decks: risk deck 'cls-aviation' (classes), aviation 'supplier-models' (AC 33.15-3 key process variables; "
             "CM-S-008 machine and process qualification), repair 'approval-chain' (design approval holder, review board). "
             "Say clearly: simplified for the exercise, not the regulation. You are the authority desk: one written question per group.")

    # 6 decisions
    s = T(); title(s, "Six decisions on one card, handed in at 0:55")
    kicker(s, "0:06 · BRIEFING · THE DECISION CARD")
    table(s, 0.5, 1.6, 12.3, [
        ["Decision", "Subject A · Ardent Aero", "Subject B · Atelier Orion"],
        ["1. First part or repair", "cabin bracket (C) · structural bracket (B) · wait", "functional (D) · blade tip (B) · structural cold spray (B)"],
        ["2. Who makes it / holds the approval", "in-house · partner · build-to-print bureau", "own approval · licence from OEM · OEM network"],
        ["3. Approval route", "part by part · process first · step by step", "part by part · process first · step by step"],
        ["4. Machine (if we print)", "Western qualified · Chinese", "Western qualified · Chinese"],
        ["5. Records", "per build · per part", "per build · per part"],
        ["6. The defect (at 0:35)", "who decides + what we do", "who decides + what we do"],
        ["Forecast", "month of first approval · value if the plan holds", "month of first approval · value if the plan holds"],
    ], [3.3, 4.5, 4.5], size=12)
    notes(s, "0:06 (1 min). The figures for every option are on the participant sheet. The forecast is scored like the morning's bets.")

    # 7 how computed
    s = T(); title(s, "We judge your decision, not your luck")
    kicker(s, "0:07 · BRIEFING · HOW RESULTS ARE COMPUTED")
    b = box(s, 0.5, 1.6, 12.3, 0.9, fill=CARD)
    para(b.text_frame, "Value over 36 months  =  margin × share kept × (36 − months to approval) / 12  +  later parts  −  tests  −  machine  −  records  −  defect",
         15, True, DARK, first=True)
    big(s, 0.5, 2.8, 3.9, 2.0, "40 %", "The plan holds")
    big(s, 4.7, 2.8, 3.9, 2.0, "30 %", "Volume halves")
    big(s, 8.9, 2.8, 3.9, 2.0, "30 %", "The authority asks for more tests")
    t = text(s, 0.5, 5.1, 12.3, 1.3)
    para(t.text_frame, "One future will be drawn for the story. Your mark uses all three: the average value, and the regret — how far you fall "
         "behind the best choice in your worst future. Failing a gate fails the company.", 14, first=True)
    notes(s, "0:07 (1 min). The three futures and their probabilities are announced, so a careful group can compute. "
             "Warn: figures are fictional; arguing that a number is unrealistic earns nothing, arguing with the numbers earns a lot.")

    # 8 marks
    s = T(); title(s, "Your mark: their coaching, your answer")
    kicker(s, "0:08 · BRIEFING · MARKS AND COACHING")
    big(s, 0.5, 1.6, 3.9, 1.9, "30 %", "Pitch: median of the three coaching cards you receive")
    big(s, 4.7, 1.6, 3.9, 1.9, "60 %", "Report: instructor mark, including your response to the coaching")
    big(s, 8.9, 1.6, 3.9, 1.9, "10 %", "The coaching you give: specific, actionable, kind")
    card(s, 0.5, 3.8, 12.3, 2.5, "The coaching card: four scores and three lines", [
        "Scores 1–4: a. clear decision · b. safety and approval · c. money and contracts · d. all four roles heard   (1 missing · 2 mentioned · 3 argued · 4 argued with the case data)",
        "Keep — one thing that convinced us     ·     Try — \"If we were you, we would…\"     ·     Ask — one question the board would ask you"], size=13)
    notes(s, "0:08 (2 min). Weights to confirm before the session. Stress that the report must answer each Try and Ask: adopted or not, and why. "
             "That is what turns the peer review into coaching. Hand out the coaching cards now (3 per group).")

    # 9 work
    s = section(prs, L, "45:00 · Group work", "Decision card at 0:55 · one written question to the authority desk · pitch template ready",
                "0:10–0:55. Start the timer. Walk round: check every group has four roles and is using the case figures. "
                "At the authority desk, answer only from the rule card; give the same answer to every group asking the same question; "
                "no hints on choices. Two-hour version: 35:00.")

    # 10 inject
    s = section(prs, L, "Quality alert, month 14",
                "CT scan: lack-of-fusion porosity beyond the approved limits in parts from machine M1. Some parts are already delivered. "
                "Who decides? What do you do?",
                "0:35. Hand the inject card to every group at the same moment and show this slide. The card gives the three actions and their cost: "
                "stop everything 1.5; trace and isolate 0.2 with per-part records, 0.9 per build; continue with extra checks 0.4, forbidden for class A/B. "
                "Do not comment. Note which groups ask who decides — that is the point.")

    # 11 pitch order
    s = T(); title(s, "Ten pitches, each coached by three groups")
    kicker(s, "0:55 · PITCHES · ORDER AND REVIEWERS")
    order = [(1, "A", "2, 6, 7"), (6, "B", "7, 1, 2"), (2, "A", "3, 7, 8"), (7, "B", "8, 2, 3"), (3, "A", "4, 8, 9"),
             (8, "B", "9, 3, 4"), (4, "A", "5, 9, 10"), (9, "B", "10, 4, 5"), (5, "A", "6, 10, 1"), (10, "B", "1, 5, 6")]
    rows = [["#", "Pitch by", "Coached by"]] + [[str(i + 1), f"Group {g} ({sub})", r] for i, (g, sub, r) in enumerate(order[:5])]
    rows2 = [["#", "Pitch by", "Coached by"]] + [[str(i + 6), f"Group {g} ({sub})", r] for i, (g, sub, r) in enumerate(order[5:])]
    table(s, 0.5, 1.6, 6.0, rows, [0.6, 2.6, 2.8], size=13)
    table(s, 6.8, 1.6, 6.0, rows2, [0.6, 2.6, 2.8], size=13)
    t = text(s, 0.5, 4.3, 12.3, 1.8)
    para(t.text_frame, "Each group coaches — 1: 5, 6, 10 · 2: 1, 6, 7 · 3: 2, 7, 8 · 4: 3, 8, 9 · 5: 4, 9, 10 · 6: 1, 5, 10 · 7: 1, 2, 6 · 8: 2, 3, 7 · 9: 3, 4, 8 · 10: 4, 5, 9",
         13, first=True)
    para(t.text_frame, "Every coaching card is handed to the assistant right after the pitch.", 13, True, DARK)
    notes(s, "0:55. Collect the ten decision cards first; the assistant looks them up in the tables during the pitches "
             "(private lookup tables A_all.csv / B_all.csv) and checks the compliance gate by hand. Leave this slide on while groups get ready.")

    # 12 pitch
    s = section(prs, L, "4:00 pitch · 1:00 coaching",
                "Decision · safety and approval · money and delivery · the defect · what would change our mind",
                "0:55–1:45, ten times. Strict timer: stop at 4:00. During the minute after: the three coaching groups finish their card; "
                "the next group plugs in. Your own note per group: one strength, one point for the report mark. No questions from the floor "
                "(time); questions go on the Ask line of the cards.")

    # 13 pause
    s = section(prs, L, "15:00 · Pause", "We read your 30 coaching cards and compute the ten results",
                "1:45–2:00. Instructor: read the 30 cards, pick three coaching themes (one praise, two improvements), spot outlier scores. "
                "Assistant: median of the three card totals per group; fill the results table (slide 14) from the lookup tables; "
                "draw the future for the story. Cards stay with the instructor until the end, then go back to the groups.")

    # 14 results
    s = T(); title(s, "Ten groups: [headline of the results]")
    kicker(s, "2:00 · DISCUSSION · RESULTS (FILL DURING THE PAUSE)")
    rows = [["Group", "Subject", "Average value (€M)", "Regret (€M)", "Gates", "Forecast vs model", "Peer median (/16)"]]
    rows += [[str(g), "A" if g <= 5 else "B", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"] for g in range(1, 11)]
    table(s, 0.5, 1.55, 7.6, rows, [0.8, 0.9, 1.4, 1.1, 0.9, 1.3, 1.2], size=11, rowh=0.38)
    cd = XyChartData()   # groups first: some viewers drop a shorter series placed before a longer one
    grp = cd.add_series("Groups (edit data)")
    for g in range(1, 11): grp.add_data_point(0, 0)
    if ans:
        ref = cd.add_series("Reference answers")
        for x, y, _ in ans["A"]["points"] + ans["B"]["points"]: ref.add_data_point(x, y)
    ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER, Inches(8.3), Inches(1.55), Inches(4.5), Inches(4.4), cd).chart
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.value_axis.has_title = True; ch.value_axis.axis_title.text_frame.text = "Regret (€M) · lower is more robust"
    ch.category_axis.has_title = True; ch.category_axis.axis_title.text_frame.text = "Average value (€M)"
    for ax in (ch.value_axis, ch.category_axis):
        ax.tick_labels.font.size = Pt(10); ax.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
    ch.legend.font.size = Pt(10)
    from pptx.enum.chart import XL_MARKER_STYLE
    ch.category_axis.minimum_scale, ch.category_axis.maximum_scale = -1, 4
    ch.value_axis.minimum_scale, ch.value_axis.maximum_scale = 0, 7
    for ser, col, st in zip(ch.plots[0].series, ([ACC, ACC2] if ans else [ACC]),
                            ([XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.DIAMOND] if ans else [XL_MARKER_STYLE.CIRCLE])):
        ser.marker.style = st; ser.marker.size = 9
        ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = rgb(col)
        ser.format.line.fill.background()
    notes(s, "2:00 (5 min). Compare within each subject only: values in A and B are not on the same scale. Show the future drawn for the story, "
             "then say: the ranking uses all three futures. Name the gates failed without naming the group if you prefer. "
             "Chart: right-click › Edit Data, put each group's average value (x) and regret (y). Ask: who was closest to 'best if the plan holds' — "
             "and what happened to them in the two other futures?")

    # 15-16 references
    for sub, name in (("A", "Ardent Aero"), ("B", "Atelier Orion")):
        s = T()
        kicker(s, f"2:05 · DISCUSSION · REFERENCE ANSWERS · SUBJECT {sub}")
        head = ["Reference", "Choices", "Plan", "Half", "More tests", "Average", "Regret"]
        if ans:
            a = ans[sub]; title(s, a["title"])
            table(s, 0.5, 1.6, 12.3, [head] + a["rows"], [2.1, 5.6, 0.85, 0.85, 1.05, 0.95, 0.9], size=12)
            card(s, 0.5, 3.6, 12.3, 1.4, "The lesson", [a["lesson"]], size=14)
            para(text(s, 0.5, 5.25, 12.3, 0.8).text_frame, ans["always"], 14, True, DARK, first=True)
        else:
            title(s, f"Subject {sub} · {name}: [the lesson in one sentence]")
            table(s, 0.5, 1.6, 12.3, [head] + [[r, "[from the instructor sheet]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"]
                  for r in ("Best if the plan holds", "Best on average", "Most robust")], [2.1, 5.6, 0.85, 0.85, 1.05, 0.95, 0.9], size=12)
            card(s, 0.5, 3.6, 12.3, 1.4, "The lesson", ["[from the instructor sheet]"], size=14)
        notes(s, "2:05 (2–3 min per subject). Values in €M over 36 months, illustrative. Three different 'best' answers: the one that wins if all "
                 "goes to plan, the best on average, and the most robust. Ask the groups that chose each one to say why. "
                 "Public deck: fill from the private instructor sheet. Re-run the model if any case figure changed.")

    # 17 traps
    s = T(); title(s, "The traps, and the slides that warned you")
    kicker(s, "2:08 · DISCUSSION · TRAPS")
    if ans:
        table(s, 0.5, 1.6, 12.3, [["Choice", "Value: plan / half / more tests (€M)", "Why", "Deck"]] + ans["traps"],
              [3.3, 2.6, 4.2, 2.2], size=11)
    else:
        table(s, 0.5, 1.6, 12.3, [["Choice", "Value: plan / half / more tests (€M)", "Why", "Deck"]] +
              [["[from the instructor sheet]", "[ ]", "[ ]", "[ ]"] for _ in range(6)], [3.3, 2.6, 4.2, 2.2], size=11)
    notes(s, "2:08 (2 min). Each trap points back to a slide of the aviation, repair or risk deck: frozen recipe (aviation supplier models), "
             "consolidation lost with build-to-print, no public standard for structural cold spray (repair 2026 and Airbus classes), "
             "approval chain (repair), classes (risk). Ask: which slide would have saved you?")

    # 18 coaching themes
    s = T(); title(s, "What your coaching said: [one sentence]")
    kicker(s, "2:10 · DISCUSSION · THREE THEMES FROM THE 30 CARDS")
    for i, (h, l) in enumerate([("Keep", "[praise seen on many cards]"), ("Try", "[improvement 1]"), ("Try", "[improvement 2]")]):
        card(s, 0.5 + i * 4.15, 1.6, 3.95, 2.6, h, [l], lc=GREY)
    card(s, 0.5, 4.45, 12.3, 1.6, "Best coaching line of the day", ["[quote one Try or Ask, anonymous]"], lc=GREY)
    notes(s, "2:10 (3 min). Patterns only: individual comments are on the cards, handed back now. Read one excellent Try line to show what "
             "useful coaching looks like (it counts for 10 % of the mark).")

    # 19 report
    s = T(); title(s, "Your report: two pages that answer your coaching")
    kicker(s, "2:13 · CLOSE · REPORT DUE [DATE]")
    for i, (h, l) in enumerate([("1 · Decision", "The six choices and the forecast, as pitched. ½ page."),
                                ("2 · Argument", "One paragraph per role, with the case figures and the rule card. ½ page."),
                                ("3 · Response to coaching", "Each Try and Ask: adopted (what changed) or not (why). Cards in annex. ½ page."),
                                ("4 · What we learned", "One lesson, and what you would decide now. Hindsight kept apart. ½ page.")]):
        card(s, 0.5 + i * 3.1, 1.6, 2.9, 3.2, h, [l])
    t = text(s, 0.5, 5.05, 12.3, 1.2)
    para(t.text_frame, "Annex: decision card, pitch file with its calculation slide, the three coaching cards.  Marks: 30 % pitch · 60 % report · 10 % coaching given.",
         14, True, DARK, first=True)
    notes(s, "2:13 (2 min). Hand back the coaching cards and the report instructions. Report rubric (instructor sheet §5): decision quality "
             "against the model, argument, regulation and risk, response to coaching, lessons, clarity. End on time.")

    prs.save(out)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers"); ap.add_argument("--out")
    a = ap.parse_args()
    out = Path(a.out) if a.out else Path(__file__).with_name("04_ex_instructor_deck.pptx")
    ans = json.load(open(a.answers)) if a.answers else None
    print(build(out, ans))
