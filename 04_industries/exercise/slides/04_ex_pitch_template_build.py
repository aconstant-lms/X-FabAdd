"""Build 04_ex_pitch_template.pptx: the model presentation for the groups' 4-minute pitch.

Run from the repo root:  python 04_industries/exercise/slides/04_ex_pitch_template_build.py
then:                    python tools/xfab.py restyle 04_industries/exercise/slides/04_ex_pitch_template.pptx
Native text boxes, tables and shapes only (brief §3a). Prompts in [brackets] are replaced by the groups.
"""
import shutil
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

REPO = Path(__file__).resolve().parents[3]
OUT = Path(__file__).with_name("04_ex_pitch_template.pptx")
TEXT, DARK, ACC, ACC2, CARD, GREY = "52606D", "1F2933", "B03A2E", "2A78D6", "F3F1EC", "8A949E"

def rgb(h): return RGBColor.from_string(h)

def para(tf, text, size=14, bold=False, color=TEXT, italic=False, first=False, align=None, space=4):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic; r.font.color.rgb = rgb(color)
    p.space_after = Pt(space)
    if align: p.alignment = align
    return p

def box(slide, x, y, w, h, fill=None, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else: s.fill.background()
    if line: s.line.color.rgb = rgb(line); s.line.width = Pt(0.75)
    else: s.line.fill.background()
    s.shadow.inherit = False
    tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for m in ("left", "right", "top", "bottom"): setattr(tf, f"margin_{m}", Inches(0.12))
    return s

def text(slide, x, y, w, h):
    t = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    t.text_frame.word_wrap = True
    return t

def kicker(slide, label):
    t = text(slide, 0.5, 1.12, 12.3, 0.35)
    para(t.text_frame, label, 11, True, ACC, first=True)

def card(slide, x, y, w, h, head, lines, size=13):
    s = box(slide, x, y, w, h, fill=CARD)
    para(s.text_frame, head, 14, True, DARK, first=True, space=6)
    for l in lines: para(s.text_frame, l, size, False, GREY, italic=True)
    return s

def table(slide, x, y, w, rows, colw, size=13, head_fill=DARK):
    sh = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(0.4 * len(rows)))
    tb = sh.table
    for j, cw in enumerate(colw): tb.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = tb.cell(i, j); c.text = ""
            tf = c.text_frame
            prompt = val.startswith("[")
            para(tf, val, size, i == 0 or (j == 0), "FFFFFF" if i == 0 else (GREY if prompt else DARK),
                 italic=prompt, first=True, space=0)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(head_fill if i == 0 else ("FFFFFF" if i % 2 else CARD))
            c.margin_left = c.margin_right = Inches(0.08)
    return sh

def notes(slide, t): slide.notes_slide.notes_text_frame.text = t

def main():
    shutil.copy(REPO / "templates/exed_am_template.pptx", OUT)
    prs = Presentation(OUT)
    L = {l.name: l for l in prs.slide_layouts}

    # 1 cover
    s = prs.slides.add_slide(L["SECTION"])
    s.placeholders[100].text = "Our recommendation to the board"
    s.placeholders[101].text = "Group [no.] · Subject [A Ardent Aero / B Atelier Orion]"
    t = text(s, 0.7, 3.3, 11.9, 2.2)
    para(t.text_frame, "[Name] — Technology and operations", 16, color="C9D2DE", first=True)
    for r in ("[Name] — Law and regulation", "[Name] — Economics and contracts", "[Name] — Risk, safety and public affairs"):
        para(t.text_frame, r, 16, color="C9D2DE")
    para(t.text_frame, "Figures fictional and illustrative · rules simplified for the exercise", 11, color="9FB0C4", italic=True)
    notes(s, "Cover: 10 seconds, do not present it. Write the group number, the subject and the four names with their roles. "
             "The pitch lasts 4 minutes (slides 3 to 7). Slide 2 is a reading guide: delete it or skip it.")

    # 2 reading guide
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "Four minutes, five slides, four voices"
    kicker(s, "READING GUIDE · DELETE OR SKIP THIS SLIDE BEFORE YOU PITCH")
    table(s, 0.5, 1.6, 12.3, [
        ["Slide", "Question it answers", "Time", "Who speaks", "Peer card criterion"],
        ["3 Decision", "What do we recommend, in one sentence and six choices?", "0:30", "Unit head (any of you)", "a. Clear decision"],
        ["4 Safety and approval", "Which class? Who approves? Which gates did we check?", "1:00", "Law and regulation · Risk and safety", "b. Safety and approval · d. Roles"],
        ["5 Money and delivery", "When is it approved? What is it worth in the three futures? Who pays?", "1:00", "Economics · Technology", "c. Money and contracts · d. Roles"],
        ["6 The defect", "Who decided, what did we do, what did it cost?", "0:30", "Risk and safety", "b. Safety and approval"],
        ["7 Change our mind", "Forecast, the risk we accept, the trigger to revisit", "0:30", "Unit head", "a. Clear decision"],
        ["", "Buffer and hand-over", "0:30", "", ""],
    ], [2.2, 4.6, 0.9, 2.4, 2.2], size=12)
    t = text(s, 0.5, 5.2, 12.3, 1.6)
    para(t.text_frame, "Rules for every slide", 14, True, DARK, first=True)
    para(t.text_frame, "The title is a sentence that states your point, not a topic (\"A partner halves our risk\", not \"Supplier model\").", 13)
    para(t.text_frame, "Use the case figures and the rule card; say which future your number is for (plan, half volume, more tests).", 13)
    para(t.text_frame, "Replace every [bracket]. Keep the slides; do not add more. Write the forecast on slide 7 exactly as on your decision card.", 13)
    notes(s, "This guide maps each slide to the time, the speakers and the criteria on the peer coaching card "
             "(a clear decision, b safety and approval, c money and contracts, d all four roles heard). "
             "The reviewers score with 1 = missing, 2 = mentioned, 3 = argued, 4 = argued with the case data.")

    # 3 decision
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "[Our decision in one sentence: what, with whom, how]"
    kicker(s, "1 · THE DECISION · 30 SECONDS · UNIT HEAD")
    table(s, 0.5, 1.6, 12.3, [
        ["Decision", "Our choice", "In one line: why"],
        ["1. Which part or repair first?", "[cabin bracket / structural bracket / wait]  or  [functional / blade tip / structural cold spray]", "[reason]"],
        ["2. Who makes it / who holds the design approval?", "[in-house / partner / bureau]  or  [own approval / licence / OEM network]", "[reason]"],
        ["3. How do we get approval?", "[part by part / process first / step by step]", "[reason]"],
        ["4. Which machine?", "[Western qualified / Chinese / not applicable]", "[reason]"],
        ["5. Records?", "[per build / per part]", "[reason]"],
        ["6. The defect", "[who decided] · [stop / trace and isolate / continue with checks]", "[reason]"],
    ], [3.4, 5.5, 3.4], size=12)
    notes(s, "Say the title sentence first, then point at the table; do not read every row. "
             "Choices must match the decision card handed in at 0:55. Criterion a: a clear decision and argument.")

    # 4 safety and approval
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "[Our point on safety and approval]"
    kicker(s, "2 · SAFETY AND APPROVAL · 1 MINUTE · LAW AND REGULATION, RISK AND SAFETY")
    card(s, 0.5, 1.6, 6.0, 3.3, "Law and regulation", [
        "[Class of our part or repair (A–D) and what it means for the approval]",
        "[Who holds the design approval; who performs; who releases]",
        "[Rule-card points we rely on: frozen recipe, design approval holder]",
        "[What we must not do, and how our choice avoids it]"])
    card(s, 6.8, 1.6, 6.0, 3.3, "Risk and safety", [
        "[What happens if the part fails: consequence, who is exposed]",
        "[The two gates and how we pass them]",
        "[Worst case in the three futures, and our margin]",
        "[What we tell the public, the customer, the authority]"])
    b = box(s, 0.5, 5.15, 12.3, 1.1, fill="FFFFFF", line=ACC)
    para(b.text_frame, "Gate check", 14, True, ACC, first=True)
    para(b.text_frame, "Safety: [no class A or B part with an unresolved defect left in service — how]   ·   "
                       "Compliance: [no change of machine or powder without new approval; a design approval holder; review board decides defects]", 12, color=GREY, italic=True)
    notes(s, "Title example: \"The partner carries the approval, so we stay inside the rules\". Two speakers, 30 seconds each. Law: class, approval route, who decides. Risk: consequence of failure, gates, worst case. "
             "Criteria b (safety and approval) and d (all four roles heard). Sources for the rules: EASA CM-S-008 Issue 04 classes A–D; "
             "FAA AC 33.15-3 key process variables; approval chain in the repair deck — simplified on the rule card.")

    # 5 money and delivery
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "[Our point on money and timing]"
    kicker(s, "3 · MONEY AND DELIVERY · 1 MINUTE · ECONOMICS AND CONTRACTS, TECHNOLOGY AND OPERATIONS")
    table(s, 0.5, 1.6, 7.4, [
        ["Our choice in the three futures", "Plan (40 %)", "Half volume (30 %)", "More tests (30 %)"],
        ["Month of first approval", "[  ]", "[  ]", "[  ]"],
        ["Margin earned in 36 months (€M)", "[  ]", "[  ]", "[  ]"],
        ["− tests, machine, records (€M)", "[  ]", "[  ]", "[  ]"],
        ["+ later parts (€M)", "[  ]", "[  ]", "[  ]"],
        ["Value over 36 months (€M)", "[  ]", "[  ]", "[  ]"],
    ], [2.9, 1.5, 1.5, 1.5], size=12)
    t = text(s, 0.5, 4.2, 7.4, 0.8)
    para(t.text_frame, "Value = margin × share kept × (36 − months)/12 + later parts − tests − machine − records − defect", 11, color=GREY, italic=True, first=True)
    card(s, 8.2, 1.6, 4.6, 2.2, "Economics and contracts", [
        "[Share of the margin we keep, and why it is worth it]",
        "[Who pays the tests; contract or royalty]"])
    card(s, 8.2, 4.0, 4.6, 2.2, "Technology and operations", [
        "[Machine and powder: why this one, what it fixes]",
        "[Records and route: why per part / step by step …]"])
    notes(s, "Title example: \"A smaller margin, but approved sooner in every future\". Fill the table from the case sheet for your choice (one column per future). A group that cannot fill a cell says why. "
             "Criterion c: money and contract logic. Criterion d: both roles speak.")

    # 6 defect
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "[Our point on the defect]"
    kicker(s, "4 · THE DEFECT · 30 SECONDS · RISK AND SAFETY")
    for i, (h, l) in enumerate([("Who decided", "[production / review board and design approval holder] — why"),
                                ("What we did", "[stop / trace and isolate the lot / continue with checks]"),
                                ("What it cost", "[€ … M], and what our records changed"),
                                ("Who we informed", "[customer, operators, authority, public] — in what order")]):
        card(s, 0.5 + i * 3.1, 1.6, 2.9, 3.0, h, [l])
    notes(s, "Title example: \"Traced in hours because every part has a record\". The inject came at 0:35. Show the routing first (who decided), then the action and the cost. Criterion b.")

    # 7 change our mind
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "[What would make us change our mind]"
    kicker(s, "5 · FORECAST AND TRIGGER · 30 SECONDS · UNIT HEAD")
    for i, (h, big, l) in enumerate([("Our forecast", "[month]", "First approval, as on the decision card"),
                                     ("Value if the plan holds", "[€ … M]", "Over 36 months, as on the decision card"),
                                     ("The risk we accept", "[one]", "[and why it is worth taking]"),
                                     ("Our trigger to revisit", "[signal]", "[e.g. approval later than month …]")]):
        c = box(s, 0.5 + i * 3.1, 1.6, 2.9, 3.0, fill=CARD)
        para(c.text_frame, h, 14, True, DARK, first=True, space=10)
        para(c.text_frame, big, 36, True, ACC, space=10)
        para(c.text_frame, l, 13, color=GREY, italic=True)
    t = text(s, 0.5, 5.0, 12.3, 0.8)
    para(t.text_frame, "One sentence to close: [what we ask the board to approve today]", 15, True, DARK, first=True)
    notes(s, "Big numbers in 36 pt. The forecast is scored at the reveal against the model, like the morning's bets. Criterion a.")

    # 8 annex
    s = prs.slides.add_slide(L["TITLE_ONLY"])
    s.placeholders[100].text = "Annex: our calculation (not presented)"
    kicker(s, "ANNEX · FOR THE REPORT AND THE INSTRUCTOR")
    table(s, 0.5, 1.6, 12.3, [
        ["Item", "From the case sheet", "Plan", "Half volume", "More tests"],
        ["Margin per year × share kept", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Months to approval (base + supplier + machine + route + extra tests)", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Tests × share we pay", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Machine · records", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Later parts (process first or step by step)", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Defect cost", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Value over 36 months", "", "[ ]", "[ ]", "[ ]"],
    ], [4.7, 2.6, 1.65, 1.7, 1.65], size=12)
    notes(s, "Keep this slide in the file you send with the report; do not show it in the pitch.")

    for sl in prs.slides:          # card text left-aligned (shapes centre by default)
        for sh in sl.shapes:
            if sh.shape_type == 1 and sh.has_text_frame:
                for p in sh.text_frame.paragraphs: p.alignment = PP_ALIGN.LEFT
    prs.save(OUT)
    print(OUT)

if __name__ == "__main__":
    main()
