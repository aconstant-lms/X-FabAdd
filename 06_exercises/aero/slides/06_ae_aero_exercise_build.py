"""Build the class deck of the aero exercise (06 ae), and its instructor version with the answers.

Run from the repo root:
  python 06_exercises/aero/tables/06_ae_model.py                       # tables first (answers, traps)
  python 06_exercises/aero/slides/06_ae_aero_exercise_build.py          # -> slides/06_ae_aero_exercise.pptx
  python 06_exercises/aero/slides/06_ae_aero_exercise_build.py --instructor
                                                                        # -> slides/06_ae_aero_exercise_instructor.pptx
then: python tools/xfab.py restyle DECK (twice) and python tools/xfab.py sync DECK --check.

The class deck leaves the answer slides (18-20) to fill; the instructor version fills them from
tables/06_ae_reference_answers.csv and tables/06_ae_traps.csv (do not hand it to students before the session).
Native text boxes, tables, shapes and an editable chart only (brief §3a). Pictures are linked from the chapter
where they live (alt text = repo path, brief §1b). Speaker notes = the run script.
"""
import argparse, csv, shutil
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
TABLES = HERE.parent / "tables"

# ---- course look (as in the claude.ai design system "EXED Additive Manufacturing" exports) ----
BG, NAVY, INK, TEXT = "F3F1EC", "0F1B2D", "1B2433", "52606D"
KICK, KICK_DARK, ON_DARK, PAPER, MUTED = "C4561A", "F0A46C", "C9D2DE", "F6F3EC", "9FB0C4"
CARD, LINE, ASK, ASK_H, BLUE_H, RED_H, GREY = "FBFAF7", "DDD6C6", "E4F1EA", "1F7A5C", "2F5F9E", "A8480F", "566170"
X0, W = 0.89, 11.56          # content box: left edge and width (inches)
TOP, BOTTOM = 1.70, 6.70     # content from TOP to BOTTOM; source line at 6.86 (footer 7.21)
TITLE_FONT = "Space Grotesk"


def rgb(h): return RGBColor.from_string(h)


def para(tf, text, size=13, bold=False, color=INK, italic=False, first=False, space=4, font=None, align=PP_ALIGN.LEFT):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    r = p.add_run(); r.text = text
    f = r.font; f.size = Pt(size); f.bold = bold; f.italic = italic; f.color.rgb = rgb(color)
    if font: f.name = font
    p.space_after = Pt(space); p.alignment = align
    return p


def text(s, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("left", "right", "top", "bottom"): setattr(tf, f"margin_{m}", Inches(0.02))
    return t


def rbox(s, x, y, w, h, fill=CARD, line=LINE, adj=0.05):
    b = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    b.adjustments[0] = adj
    b.fill.solid(); b.fill.fore_color.rgb = rgb(fill)
    if line: b.line.color.rgb = rgb(line); b.line.width = Pt(0.5)
    else: b.line.fill.background()
    b.shadow.inherit = False
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for m in ("left", "right"): setattr(tf, f"margin_{m}", Inches(0.16))
    for m in ("top", "bottom"): setattr(tf, f"margin_{m}", Inches(0.12))
    return b


def card(s, x, y, w, h, head, lines, kind="plain", size=12.5):
    fill, hc, line = {"plain": (CARD, BLUE_H, LINE), "ask": (ASK, ASK_H, None), "warn": (CARD, RED_H, LINE),
                      "dark": (NAVY, KICK_DARK, None)}[kind]
    b = rbox(s, x, y, w, h, fill, line)
    para(b.text_frame, head, 12.5, True, hc, first=True, space=6)
    for l in lines:
        prompt = l.startswith("[")
        para(b.text_frame, l, size, color=(PAPER if kind == "dark" else (GREY if prompt else INK)), italic=prompt)
    return b


def big(s, x, y, w, h, number, label):
    b = rbox(s, x, y, w, h)
    para(b.text_frame, number, 30, True, KICK, first=True, space=4, font=TITLE_FONT)
    para(b.text_frame, label, 12.5)
    return b


def table(s, x, y, w, rows, colw, size=12, rowh=0.38):
    sh = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rowh * len(rows)))
    tb = sh.table
    for j, cw in enumerate(colw): tb.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        tb.rows[i].height = Inches(rowh)
        for j, val in enumerate(row):
            c = tb.cell(i, j); c.text = ""
            val = str(val); prompt = val.startswith("[")
            para(c.text_frame, val, size, i == 0 or j == 0, "FFFFFF" if i == 0 else (GREY if prompt else INK),
                 italic=prompt, first=True, space=0)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(INK if i == 0 else ("FFFFFF" if i % 2 else PAPER))
            c.margin_left = c.margin_right = Inches(0.08); c.margin_top = c.margin_bottom = Inches(0.04)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
    return sh


def picture(s, repo_path, x, y, w, h):
    """Linked figure: the file stays in its chapter; alt text = its repo path. Cropped to fill the box."""
    f = REPO / repo_path
    iw, ih = Image.open(f).size
    pic = s.shapes.add_picture(str(f), Inches(x), Inches(y), Inches(w), Inches(h))
    box, img = w / h, iw / ih
    if img > box:   # too wide: crop left and right
        c = (1 - box / img) / 2; pic.crop_left = pic.crop_right = c
    else:           # too tall: crop top and bottom
        c = (1 - img / box) / 2; pic.crop_top = pic.crop_bottom = c
    pic._element.nvPicPr.cNvPr.set("descr", repo_path)
    return pic


def source(s, t):
    para(text(s, X0, 6.86, W, 0.28).text_frame, t, 10, color=GREY, first=True)


def notes(s, t): s.notes_slide.notes_text_frame.text = t


def new_slide(prs, dark=False):
    lay = next(l for l in prs.slide_layouts if l.name == "Title and body")
    s = prs.slides.add_slide(lay)
    for ph in list(s.placeholders):
        if ph.placeholder_format.idx != 0:
            ph._element.getparent().remove(ph._element)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(NAVY if dark else BG)
    return s


def set_title(s, t, x, y, w, h, size, color):
    ph = s.placeholders[0]
    ph.left, ph.top, ph.width, ph.height = Inches(x), Inches(y), Inches(w), Inches(h)
    tf = ph.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for m in ("left", "right", "top", "bottom"): setattr(tf, f"margin_{m}", Inches(0.02))
    tf.text = ""
    para(tf, t, size, True, color, first=True, space=0)


def content(prs, kicker, title):
    s = new_slide(prs)
    para(text(s, X0, 0.33, W, 0.26).text_frame, kicker, 12, True, KICK, first=True)
    set_title(s, title, X0, 0.72, W, 0.85, 28, INK)
    return s


def divider(prs, label, title, desc, agenda=None):
    s = new_slide(prs, dark=True)
    para(text(s, X0, 2.36, 7.0, 0.42).text_frame, label, 20, True, KICK_DARK, first=True)
    set_title(s, title, X0, 2.99, 7.0, 0.9, 43, PAPER)
    para(text(s, X0, 4.05, 7.0, 1.6).text_frame, desc, 17, color=ON_DARK, first=True)
    if agenda:
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(8.26), Inches(2.6), Inches(8.26), Inches(2.6 + 0.42 * len(agenda)))
        ln.line.color.rgb = rgb(KICK_DARK); ln.line.width = Pt(2)
        t = text(s, 8.56, 2.55, 3.9, 0.42 * len(agenda) + 0.3)
        for i, a in enumerate(agenda): para(t.text_frame, a, 15, color=PAPER, first=(i == 0), space=8)
    return s


def tech():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ae_tech", TABLES / "06_ae_technical.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def read_csv(name):
    with open(TABLES / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build(out, instructor=False):
    shutil.copy(REPO / "templates/exed_am_template.pptx", out)
    prs = Presentation(out)
    prs.core_properties.title = "06_ae — Aero exercise: one AM centre under the authority's rules" + (" (instructor)" if instructor else "")
    refs = read_csv("06_ae_reference_answers.csv") if instructor else None
    traps = read_csv("06_ae_traps.csv") if instructor else None

    # 1 cover
    s = new_slide(prs, dark=True)
    para(text(s, X0, 1.81, 7.2, 0.26).text_frame, "ADDITIVE MANUFACTURING · 06 EXERCISES · AERO", 12, True, KICK_DARK, first=True)
    set_title(s, "One AM centre under the authority's rules", X0, 2.31, 7.2, 1.6, 47, PAPER)
    para(text(s, X0, 4.2, 7.2, 1.0).text_frame, "Group exercise in two sessions · 10 groups of 4 · two subjects · 3–5 slides in class · report one week later",
         17, color=ON_DARK, first=True)
    para(text(s, X0, 5.3, 7.2, 1.2).text_frame,
         ("INSTRUCTOR VERSION · holds the answers · do not hand out before the session · " if instructor else "") +
         "All companies, parts and figures are fictional and illustrative. Rules simplified from EASA CM-S-008 Issue 04 "
         "and FAA AC 33.15-3 for the exercise; they are not the regulations.", 12, color=MUTED, first=True)
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(8.6), Inches(2.4), Inches(8.6), Inches(4.9))
    ln.line.color.rgb = rgb(KICK_DARK); ln.line.width = Pt(2)
    t = text(s, 8.9, 2.35, 3.6, 2.7)
    for i, a in enumerate(["Session 1 · what can go wrong, how to check, who carries it", "Session 2 · decide, present, coach", "In class · 3–5 slides, 4 minutes", "One week later · the report"]):
        para(t.text_frame, a, 15, color=PAPER, first=(i == 0), space=8)
    notes(s, "INSTRUCTOR DECK. Speaker notes are the run script: clock time, what to say, what to do. "
             "Before the session: send the two case texts (06_ae_case_ardent_aero_student.docx to groups 1–5, 06_ae_case_atelier_orion_student.docx to groups 6–10) a few days before; print the student handout (06_ae_aero_exercise_student.docx: participant sheet A for groups 1–5, "
             "B for groups 6–10, rule card, decision card, coaching cards, report instructions) and, from the instructor guide, "
             "the inject card (10 copies). Seat groups by subject; put a role card on each chair. Assistant: timer, card collection, "
             "lookup tables 06_ae_scores_*.csv. Session 1 also needs: defect cards, method cards, open-idea cards, department sheets "
             "(student handout) and the two batch cards (instructor guide, 5 copies each). The presentation template is "
             "slides/06_ae_aero_exercise_template.pptx (3 mandatory + 2 optional slides).")

    # 2 afternoon
    s = content(prs, "SESSION 1 · 0:00 · TWO SESSIONS IN ONE SLIDE", "Two sessions, two deliverables")
    table(s, X0, TOP, W, [
        ["When", "Block", "What you produce"],
        ["Session 1 · 2 h", "Subjects, roles, rule card · round 1 what can go wrong · round 2 how to check (reveal) · round 3 who carries it", "Technical file: top five defects, inspection plan, department"],
        ["Session 2 · 0:00–0:10", "Approval, traceability, decision card, scoring", "—"],
        ["Session 2 · 0:10–0:55", "Group work · the defect arrives at 0:35", "Decision card, handed in at 0:55"],
        ["Session 2 · 0:55–1:45", "Ten presentations of 4 minutes · three groups coach each one", "3–5 slides (template) · 3 coaching cards per group"],
        ["Session 2 · 1:45–2:15", "Pause, then results, reference answers, coaching themes", "—"],
        ["+ 1 week", "Report: 3 pages + annex", "Report with your response to the coaching"],
    ], [2.4, 5.4, 3.76], size=12, rowh=0.56)
    notes(s, "Session 1, 0:00 (1 min). Say: in two sessions you are a company task force. You decide, you pitch, you coach other groups, and you "
             "write a short report that answers the coaching you receive. Session 1 is technical: what can go wrong, how "
             "to check it, who carries it. Session 2 is the business decision on the same part. Deliverables: a 3–5 slide "
             "presentation judged in class with the coaching cards, then a report one week later.")

    # 3 two companies (linked pictures)
    s = content(prs, "SESSION 1 · 0:01 · THE TWO SUBJECTS", "Two companies, one question: what first, with whom, how")
    cw = (W - 0.3) / 2
    for i, (fig, head, lines) in enumerate([
        ("04_industries/aviation/figures/04_av_topology_optimised_aircraft_brackets.jpg", "A · Ardent Aero — groups 1 to 5", [
            "Designs and makes equipment for an aircraft maker; holds the design approval for its parts.",
            "First printed metal part in service within 36 months: a cabin bracket (class C) or a structural bracket that turns 8 parts into 1 (class B).",
            "Key choice: in-house, design-and-build partner, or a bureau printing the existing drawing."]),
        ("04_industries/repair/figures/04_pw_gtf_case_repair.jpg", "B · Atelier Orion — groups 6 to 10", [
            "Independent engine repair shop, approved to perform repairs; does not hold the engine certificates.",
            "First additive repair within 36 months: functional (class D), blade tip (class B) or structural cold spray (class B).",
            "Key choice: its own design approval, a licence from the engine maker, or the engine maker's network."])]):
        x = X0 + i * (cw + 0.3)
        rbox(s, x, TOP, cw, 1.95, fill="FFFFFF")
        picture(s, fig, x + 0.06, TOP + 0.06, cw - 0.12, 1.83)
        card(s, x, TOP + 2.1, cw, 2.75, head, lines, size=12)
    source(s, "Pictures linked from chapter 04 (licences to check): aircraft brackets, Shenzhen JR Precision Technology · additive repair of a GTF engine case, Pratt & Whitney (RTX).")
    notes(s, "Session 1, 0:01 (2 min). Link to the decks already seen: aviation 04_av slides 46–49, supplier models (GE in-house, "
             "Divergent for GA-ASI design-and-build, build-to-print); repair 04_rp slides 28–29, approval chain and business "
             "models (OEM, independent MRO, military depot). Do not give any hint about the best choice. The pictures are "
             "only illustrations: Ardent Aero and Atelier Orion are fictional.")

    # 4 roles
    s = content(prs, "SESSION 1 · 0:03 · ROLES", "Four roles, four voices in every pitch")
    cw = (W - 0.6) / 4
    for i, (h, l, kind) in enumerate([
            ("Technology and operations", ["Which part or repair, which machine and records; what is realistic in time.", "Reads the case tables to the group."], "plain"),
            ("Law and regulation", ["Class of the part, who holds the design approval, the rule card.", "Checks the compliance gate."], "plain"),
            ("Economics and contracts", ["Margin kept, who pays the tests, contract or royalty.", "Computes the value in the three futures."], "plain"),
            ("Risk, safety and public affairs", ["Consequence of failure, the safety gate, the defect.", "Who is informed, and in what order."], "plain")]):
        card(s, X0 + i * (cw + 0.2), TOP, cw, 3.4, h, l, kind)
    card(s, X0, 5.3, W, 1.0, "Unit head", ["One of you also opens and closes the pitch. A group of three merges law and risk."], "ask")
    notes(s, "Session 1, 0:03 (1 min). Roles were on the chairs. Suggest lawyers to law, economists to economics, doctors and politicians to "
             "risk (doctors know medical-device risk classes), engineers to technology; mixed groups were made in advance.")

    # 5 rules
    s = content(prs, "SESSION 1 · 0:04 · RULE CARD (SIMPLIFIED FOR THE EXERCISE)", "Higher class, longer road to approval")
    table(s, X0, TOP, 6.9, [
        ["Class", "If the part fails", "Approval"],
        ["A · high", "Catastrophic or hazardous", "Not possible within 36 months"],
        ["B · medium", "Major", "Long, many tests"],
        ["C · low", "Minor", "Shorter"],
        ["D · negligible", "No safety effect", "Shortest"],
    ], [1.6, 2.6, 2.7], size=13, rowh=0.45)
    para(text(s, X0, TOP + 2.32, 6.9, 0.3).text_frame, "From EASA CM-S-008 Issue 04, Table 1, after ASTM F3572-22", 10, color=GREY, first=True)
    card(s, X0, TOP + 2.75, 6.9, 2.05, "Two letter systems: do not mix them", [
        "This card uses the EASA classes A–D (A = worst). The repair deck also shows Airbus repair classes "
        "(A cosmetic, B functional, C.1–C.3 structural; 04_rp slides 20, 23).",
        "An Airbus “B functional” repair has a negligible consequence: on this card it is class D, not B."], "warn", size=12)
    x2, w2 = X0 + 7.2, W - 7.2
    card(s, x2, TOP, w2, 1.05, "Ask of any printed part", ["Who holds its design approval, and what happens if it fails?"], "ask")
    card(s, x2, TOP + 1.2, w2, 3.6, "Four rules", [
        "1 · Frozen recipe: machine, powder and parameters are approved with the part; any change means a new approval.",
        "2 · Someone must hold the design approval of a part or repair.",
        "3 · Defects beyond the limits go to the review board and the design approval holder, not production alone.",
        "4 · Two gates: safety (no class A/B part with an unresolved defect in service) and compliance."], size=12)
    notes(s, "Session 1, 0:04 (2 min). Sources, from the decks: risk deck 04_risk slide 7 (four classes of parts, EASA CM-S-008, CS 25.1309); "
             "aviation 04_av slide 49 (AC 33.15-3 key process variables; CM-S-008 machine and process qualification); repair "
             "04_rp slide 28 (approval chain: design approval holder, review board — the review-board line is in the notes of "
             "that slide). Say clearly: simplified for the exercise, not the regulation. You are the authority desk: one written "
             "question per group. Two letter systems: Airbus Defence and Space classifies its cold-spray repairs A cosmetic, "
             "B functional, C.1–C.3 structural (Schimbäck, Joint EASA-FAA AM Workshop 2025, p. 8, shown on 04_rp slide 23, "
             "labelled 'class B' on slides 20 and 23); the consequence of failure of a functional repair is negligible, i.e. "
             "class D on this card. Subject B's 'functional repair (D)' is that kind of repair.")


    T = tech()
    # ===================== PART 1 · SESSION 1 · TECHNICAL =====================
    s = divider(prs, "PART 1 · SESSION 1 · 2 HOURS", "What can go wrong",
                "How to check it and who carries it: three rounds on your own part or repair, before any business decision.",
                ["Round 1 · ten ways to fail", "Round 2 · what each check sees", "Reveal · your batch", "Round 3 · your AM department", "Debrief"])
    notes(s, "Session 1 (2 h): 0:00–0:08 opening (slides 1–5) · 0:08–0:28 round 1 · 0:28–0:55 round 2 · 0:55–1:05 reveal · "
             "1:05–1:15 break · 1:15–1:45 round 3 · 1:45–2:00 debrief. Same groups and roles as session 2. The technical file the "
             "groups build here becomes slides 2 and 3 of their in-class presentation and a section of their report.")

    # round 1: defects
    s = content(prs, "SESSION 1 · 0:08 · ROUND 1 · WHAT CAN GO WRONG", "Ten ways a printed part can fail")
    rows = [["", "Defect", "Where it starts", "Scope", "What it does", "Course slide"]]
    for d in T.DEFECTS:
        rows.append([d[0], d[1] + ("  (B only)" if d[6] == "B" else ("  (A only)" if d[6] == "A" else "")), d[2],
                     {"local": "some parts", "build": "a whole build", "lot": "a powder lot"}[d[3]], d[5], d[7]])
    table(s, X0, TOP, W, rows, [0.55, 2.5, 3.1, 1.25, 2.6, 1.56], size=10, rowh=0.42)
    notes(s, "Round 1 (20 min). Each group gets the ten defect cards (student handout) and ranks its top five for its own part or "
             "repair by likelihood × consequence, using the classes of the rule card. Scope matters for round 2: a defect in some "
             "parts only must be looked for in every part; a defect that hits a whole build or powder lot can be found by "
             "sampling. Sources: 02_mt slides 20 (the largest defect sets fatigue life), 21 (post-processing), 23 (lack of fusion, "
             "keyholes, rough surfaces), 24 (distortion, trapped powder, bad powder); 04_av slide 17 (melt-pool monitoring); "
             "04_rp slide 15 (repair digital chain). FR : défauts, porosité, manque de fusion. DE: Fehler, Bindefehler, Porosität.")

    s = divider(prs, "ROUND 1", "20:00", "Rank your top five defects for your part or repair: how likely, and what happens if one reaches the customer?",
                ["Likelihood: low · medium · high", "Consequence: the class of your part", "Top five on the technical-file sheet"])
    notes(s, "0:08–0:28. Walk round. Push the engineers to explain causes, the doctors and lawyers to ask 'what happens to the "
             "passenger if it fails?'. Expected: fatigue defects (lack of fusion, cracks, rough surfaces) high for class B parts; "
             "trapped powder for channels; bond for repairs; powder and heat treatment as the silent, build-wide ones.")

    # round 2: methods matrix
    s = content(prs, "SESSION 1 · 0:28 · ROUND 2 · HOW TO CHECK", "What each check can see — and what it cannot")
    ids = [d[0] for d in T.DEFECTS]
    rows = [["Method", "€ / part", "Use"] + ids]
    for m in T.METHODS:
        rows.append([f"{m[0]} · {m[1]}", f"{m[2]}", {"all/sample": "all or 1 in 10", "build": "per build", "all": "all", "lot": "per lot", "sample": "1 in 10"}[m[3]]]
                    + [{"Y": "Y", "P": "p"}.get(m[4].get(i, "N"), "·") for i in ids])
    table(s, X0, TOP, W, rows, [3.6, 0.8, 1.26] + [0.59] * 10, size=10, rowh=0.38)
    source(s, "Y sees it · p partly · · does not see it. Teaching values, illustrative: real detection depends on part size, resolution and procedure.")
    notes(s, "Round 2 starts (2 min on this slide). " + " ".join(f"{m[0]}: {T.NOTES[m[0]]}" for m in T.METHODS) +
             " The rule behind the matrix is from the risk deck (04_risk slide 26): a part may only be counted on to be inspected "
             "if the defect that kills it can be seen by the method used, where it starts. FR : contrôle non destructif, "
             "tomographie. DE: zerstörungsfreie Prüfung, Computertomographie.")

    s = content(prs, "SESSION 1 · 0:31 · ROUND 2 · RULES AND YOUR OWN IDEA", "Check every part for local defects")
    cw = (W - 0.3) / 2
    card(s, X0, TOP, cw, 3.0, "How a defect is caught", [
        "Some parts only (lack of fusion, cracks, trapped powder, bond): a method that sees it (Y), on every part — or two different partial methods (p) on every part.",
        "A whole build or lot (rough surfaces, distortion, powder, heat treatment, machine event): one method that sees it is enough, even on one part in ten, a test bar or a powder test.",
        "Budget per part: class B €600, class C or D €160."], size=12)
    card(s, X0, TOP + 3.15, cw, 1.65, "On a class B part", [
        "Any defect of your batch that escapes your plan = a defective class B part reaches the customer: safety gate failed."], "warn", size=12)
    card(s, X0 + cw + 0.3, TOP, cw, 2.45, "Your own idea (open card)", [
        "Propose one method or change that is not in the matrix: what it sees, what it costs, how you would prove it works.",
        "Example used in industry: an infrared camera on the machine that records the heat of every layer."], "ask", size=12)
    card(s, X0 + cw + 0.3, TOP + 2.6, cw, 2.2, "The authority desk rules", [
        "Not credited · Credited as screening (p on the defects it can show) · Credited as acceptance (Y) only with a correlation campaign against CT.",
        "Write the idea on the open card; one ruling per group."], size=12)
    notes(s, "Rules of the reveal, printed on the method cards. Open card: groups may propose anything with an argument; you rule as "
             "the authority desk with the guide in the instructor guide. Real examples: MTU Aero Engines uses EOS optical "
             "tomography (an sCMOS camera recording the heat emitted by the melting, layer by layer) on A320neo geared-turbofan "
             "borescope bosses; validated against radiography, CT and cross-sections, with a higher probability of detection, "
             "especially for incomplete fusion, it let MTU remove X-ray and CT inspection from the series production of those "
             "parts (EOS case study 'Optical Tomography Enables Considerable Savings in Quality Assurance', 02/2019). NASA "
             "Langley uses a high-speed near-infrared camera coaxial with the laser to detect lack-of-fusion and near-surface "
             "keyhole porosity in Ti-6Al-4V layer by layer, compared with X-ray CT (Zalameda et al., SPIE Thermosense, April 2025, NTRS "
"20250003510). Other open ideas seen: design for inspection (no closed channels), a shared CT with a neighbour, "
             "certified powder only, a digital twin of the build.")

    s = divider(prs, "ROUND 2", "25:00", "Build your inspection plan within the budget per part; add your own idea if you have one.",
                ["Method · every part or 1 in 10", "Cost per part", "Which top-five defect it covers", "Open card to the authority desk"])
    notes(s, "0:31–0:55. At the authority desk, rule on open cards with the guide (instructor guide): evidence, what it sees, cost, "
             "correlation with CT. Same ruling for the same idea in every group.")

    # reveal
    s = content(prs, "SESSION 1 · 0:55 · REVEAL", "Turn over your batch card: what did your plan let through?")
    if instructor:
        cw = (W - 0.3) / 2
        for i, (sub, name) in enumerate((("A", "A · Ardent Aero · batch of 10 parts"), ("B", "B · Atelier Orion · batch of 10 blades"))):
            rows = [["Defect", "Where", "What"]] + [[f"{d} · {next(x[1] for x in T.DEFECTS if x[0] == d)}", w, t] for d, w, t in T.BATCH[sub]]
            para(text(s, X0 + i * (cw + 0.3), TOP, cw, 0.3).text_frame, name, 12.5, True, BLUE_H, first=True)
            table(s, X0 + i * (cw + 0.3), TOP + 0.35, cw, rows, [2.0, 1.5, cw - 3.5], size=10, rowh=0.42)
        card(s, X0, TOP + 3.1, W, 1.7, "Reference plans (key)", [
            "A structural bracket: CT, penetrant, 3D scan, monitoring on every part + test bars + powder test = €505/part, 5/5 caught.",
            "B blade tip: CT, ultrasound, penetrant, monitoring on every part + test bars + powder test = €545/part, 5/5 caught.",
            "Traps: CT alone (3/5: crack and heat treatment escape) · test bars only (1/5) · CT by sampling (local defects escape)."], "dark", size=11.5)
    else:
        card(s, X0, TOP, W, 1.25, "How to check yourselves", [
            "For each defect on your batch card: is there a method in your plan that sees it (Y) on every part — or, for a build- or lot-wide defect, anywhere? Two partial methods count as one."], "ask", size=12)
        table(s, X0, TOP + 1.45, W, [["Defect on the batch card", "Where", "Caught by", "Escaped?"]] + [["[ ]", "[ ]", "[ ]", "[ ]"] for _ in range(5)],
              [3.6, 2.6, 3.4, 1.96], size=11, rowh=0.5)
    notes(s, "0:55–1:05. Hand out the batch card of each subject (instructor guide, print 10). Groups check their own plan with the "
             "rule on the slide; the key (tables/06_ae_batches.csv, checker 06_ae_technical.py) gives the reference. On a class B "
             "part every escape is a safety-gate failure; on a class C part escapes are accepted if the group said so in round 1. "
             "Ask: which escape surprised you? Usually the support crack (CT blurs near the surface) and the heat treatment "
             "(no NDT sees the microstructure).")

    # round 3: department
    s = content(prs, "SESSION 1 · 1:15 · ROUND 3 · WHO CARRIES IT", "Build a small AM department: people and equipment")
    rows = [["Role", "€k / year"]] + [[f"{r[0]} · {r[1]}", str(r[2])] for r in T.ROLES]
    table(s, X0, TOP, 5.0, rows, [4.0, 1.0], size=11, rowh=0.4)
    rows = [["Equipment", "€k", "If you do not buy it"]] + [[f"{e[0]} · {e[1]}", str(e[2]), e[3]] for e in T.EQUIP]
    table(s, X0 + 5.3, TOP, W - 5.3, rows, [2.4, 0.6, W - 5.3 - 3.0], size=10.5, rowh=0.52)
    source(s, "Budgets: people €600k per year, equipment €1.5 M. Teaching values, illustrative.")
    notes(s, "Round 3 (30 min). Groups staff the unit that would run their part or repair from session 2. People costs are loaded "
             "yearly costs, equipment are purchase prices; both illustrative. Outsourcing is allowed for every task but release "
             "and records. FR : organisation, compétences. DE: Organisation, Kompetenzen.")

    s = content(prs, "SESSION 1 · 1:17 · ROUND 3 · RULES", "Every task has an owner; nobody releases their own parts")
    cw = (W - 0.3) / 2
    tasks = [f"{t[0]} · {t[1]}" for t in T.TASKS]
    card(s, X0, TOP, cw, 4.8, "Twelve tasks to cover", tasks, size=11)
    vols = T.DEPT_RULES["volumes per year (parts or repairs)"]
    card(s, X0 + cw + 0.3, TOP, cw, 2.9, "Four checks", [
        "1 · Coverage: every task has a person or a named subcontractor.",
        "2 · Independence: whoever builds a part may not release it (compliance gate).",
        "3 · Capacity: one inspection specialist runs CT on about 1 500 parts a year.",
        "4 · Budget: people €600k per year, equipment €1.5 M."], "ask", size=12)
    card(s, X0 + cw + 0.3, TOP + 3.05, cw, 1.75, "Volumes per year", [
        " · ".join(f"{k}: {v:,}".replace(",", " ") for k, v in vols.items())], size=11)
    notes(s, "1:17–1:45. The checks are printed on the department sheet. Expected patterns: a quality and airworthiness lead separate "
             "from production (independence); one inspection specialist per ~1 500 CT'd parts (the blade-tip repair at 1 500 a year "
             "needs one, the cabin bracket at 2 000 cannot have CT on every part — which is fine for class C); buy CT in-house only "
             "if volumes justify it, otherwise outsource and accept the days; monitoring retrofit (E4) needed for M6 and for an "
             "infrared open idea.")

    # debrief part 1
    s = content(prs, "SESSION 1 · 1:45 · DEBRIEF", "What escaped, and who would have caught it")
    cw = (W - 0.4) / 3
    if instructor:
        lessons = [("Inspection", ["CT on every part is not enough: a crack starting at a rough surface needs penetrant; the heat treatment and the powder need test bars and powder tests.",
                                   "Sampling finds build- and lot-wide defects, never the one bad part."], "plain"),
                   ("Class sets the effort", ["Class B: every part checked, €500–550 per part. Class C: check the build, accept that one bad part may pass — and say so."], "ask"),
                   ("Department", ["Release independent of production; one CT specialist per ~1 500 parts; CT outsourced costs days, not only euros; monitoring needs the machine option."], "plain")]
    else:
        lessons = [("Inspection", ["[what escaped, and why]"], "plain"), ("Class sets the effort", ["[what the class changed]"], "ask"), ("Department", ["[patterns in the ten departments]"], "plain")]
    for i, (h, l, k) in enumerate(lessons):
        card(s, X0 + i * (cw + 0.2), TOP, cw, 3.0, h, l, k, size=12)
    card(s, X0, TOP + 3.2, W, 1.4, "Own ideas ruled today", ["[list the open cards and the ruling: not credited · screening · acceptance with a CT campaign]"], size=12)
    notes(s, "1:45–2:00. Three lessons, then the open ideas and their rulings. Close: 'Next session you take the business decision on "
             "the same part; your technical file is slides 2 and 3 of your presentation.'")

    # ===================== PART 2 · SESSION 2 · DECISION =====================
    s = divider(prs, "PART 2 · SESSION 2 · 2 H 15", "Decide, pitch, coach",
                "The business decision on the same part or repair, with your technical file from session 1.",
                ["Approval and traceability", "Six decisions and the scoring", "Group work and the defect", "Ten presentations, 3–5 slides", "Results and debrief"])
    notes(s, "Session 2 (2 h 15): 0:00–0:10 briefing (slides of Part 2) · 0:10–0:55 group work, defect at 0:35 · 0:55–1:45 ten "
             "presentations of 4 minutes (3–5 pre-formatted slides) · 1:45–2:00 pause · 2:00–2:15 discussion.")

    # 6 how an AM part gets approved
    s = content(prs, "SESSION 2 · 0:01 · HOW AN AM PART GETS APPROVED", "Four things are approved together, not one")
    cw = (W - 0.6) / 4
    for i, (h, l) in enumerate([
            ("1 · Material", ["Powder or wire specification: alloy, particle size, oxygen, how many reuse cycles."]),
            ("2 · Process", ["Process specification with its key variables and their allowed ranges (laser power, speed, layer, heat treatment)."]),
            ("3 · Machine", ["Each machine is qualified to that process; a new machine or a new powder supplier means new tests."]),
            ("4 · Part", ["First article, tests and inspection plan for this part, at its class (A–D)."])]):
        card(s, X0 + i * (cw + 0.2), TOP, cw, 2.35, h, l, size=12)
    cw2 = (W - 0.3) / 2
    card(s, X0, TOP + 2.55, cw2, 2.25, "Part by part, or process first", [
        "Part by part: every new part repeats steps 1–4 (FRCE: each part its own qualification, 04_av slide 27).",
        "Process first: approve steps 1–3 once; later parts only need step 4 (Norsk Titanium for the 787, 04_av slide 17)."], "ask", size=12)
    card(s, X0 + cw2 + 0.3, TOP + 2.55, cw2, 2.25, "Who pays and how long", [
        "The design approval holder carries the qualification, with the authority's agreement (04_rp slide 28).",
        "The class sets the effort; a new engine took about ten years to certify (Catalyst, 04_av slide 43)."], size=12)
    notes(s, "Session 2, 0:01 (1 min). Simplified reading of EASA CM-S-008 Issue 04 (Sept 2025: process specifications with key variables, "
             "machine qualification, process qualification) and FAA AC 33.15-3 (June 2023: key process variables with allowable "
             "ranges), as summarised on 04_av slide 49: 'in AM the material and process specifications are part of the approved "
             "design'. The four boxes are a teaching simplification, not the regulatory text. Examples: Norsk Titanium (first "
             "FAA-approved printed structural titanium parts, 2017; until the process is approved every new part is certified one "
             "by one); FRCE (three aluminium parts certified in under six months, each with its own qualification); GE Catalyst "
             "(FAA Part 33 in Feb 2025, about ten years after launch, 20+ new Part 33 requirements). FR : qualification matière, "
             "procédé, machine, pièce. DE: Werkstoff-, Prozess-, Maschinen-, Bauteilqualifizierung.")

    # 7 traceability and containment
    s = content(prs, "SESSION 2 · 0:02 · TRACEABILITY AND CONTAINMENT", "Records decide how much you must stop")
    card(s, X0, TOP, 5.0, 3.1, "What a record per part holds", [
        "Machine, build number and position on the plate",
        "Powder lot and how many times it was reused; oxygen measured",
        "Process parameters and melt-pool monitoring data",
        "Heat treatment, CT and other inspection results",
        "Where the part went: customer, aircraft or engine"], size=12)
    st_x, st_w = X0 + 5.3, W - 5.3
    steps = [("Stop", "the machine and the suspect lot"), ("Isolate", "parts not yet shipped"), ("Trace", "which delivered parts share build, machine or powder lot"),
             ("Decide", "review board and design approval holder: within limits or a defect"), ("Inform", "customer, operators and authority")]
    for i, (h, l) in enumerate(steps):
        b = rbox(s, st_x, TOP + i * 0.64, st_w, 0.56, fill=(ASK if i == 3 else CARD), line=(None if i == 3 else LINE))
        b.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = para(b.text_frame, f"{i + 1} · {h}  ", 12.5, True, (ASK_H if i == 3 else BLUE_H), first=True, space=0)
        r = p.add_run(); r.text = l; r.font.size = Pt(12); r.font.color.rgb = rgb(INK)
    card(s, X0, TOP + 3.3, W, 1.5, "Per build or per part", [
        "Records per build: you know the build, not the part. A suspect build means quarantining every part from it.",
        "Records per part: you can isolate exactly the parts that share the suspect machine, build or powder lot."], "dark", size=12.5)
    notes(s, "Session 2, 0:02 (1 min). Background for decision 5 (records) and the 0:35 defect. From the decks: lack of fusion and CT "
             "(02_mt slide 23), bad or reused powder and oxygen pick-up (02_mt slide 24), the largest defect inspection can miss "
             "(02_mt slide 20, 04_risk slide 26), Norsk's 600+ melt-pool measurements per second per machine (04_av slide 17), "
             "'record for traceability' in the repair digital chain (04_rp slide 15), anomalies within the type-design limits vs "
             "defects for the material review board, and the certificate holder's instructions for continued airworthiness "
             "(04_rp slide 28 and notes). The five steps are a simplified containment sequence for the exercise. "
             "FR : traçabilité, confinement. DE: Rückverfolgbarkeit, Eindämmung.")

    # 8 decisions
    s = content(prs, "SESSION 2 · 0:03 · THE DECISION CARD", "Six decisions on one card, handed in at 0:55")
    table(s, X0, TOP, W, [
        ["Decision", "Subject A · Ardent Aero", "Subject B · Atelier Orion"],
        ["1. First part or repair", "cabin bracket (C) · structural bracket (B) · wait", "functional (D) · blade tip (B) · structural cold spray (B)"],
        ["2. Who makes it / holds the approval", "in-house · partner · build-to-print bureau", "own approval · licence from OEM · OEM network"],
        ["3. Approval route", "part by part · process first · step by step", "part by part · process first · step by step"],
        ["4. Machine (if we print)", "Western qualified · Chinese", "Western qualified · Chinese"],
        ["5. Records", "per build · per part", "per build · per part"],
        ["6. The defect (at 0:35)", "who decides + what we do", "who decides + what we do"],
        ["Forecast", "month of first approval · value if the plan holds", "month of first approval · value if the plan holds"],
    ], [3.2, 4.18, 4.18], size=12, rowh=0.44)
    notes(s, "Session 2, 0:03 (1 min). The figures for every option are on the participant sheet and in the case texts "
             "(06_ae_case_ardent_aero_student.docx, 06_ae_case_atelier_orion_student.docx; tables/06_ae_case_parameters.csv). "
             "The forecast is scored like the morning's bets.")

    # 9 how computed
    s = content(prs, "SESSION 2 · 0:04 · HOW RESULTS ARE COMPUTED", "We judge your decision, not your luck")
    b = rbox(s, X0, TOP, W, 0.75, fill=NAVY, line=None, adj=0.08)
    b.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(b.text_frame, "Value over 36 months  =  margin × share kept × (36 − months to approval) / 12  +  later parts  −  tests  −  machine  −  records  −  defect",
         14, True, PAPER, first=True)
    cw = (W - 0.4) / 3
    for i, (n, l) in enumerate([("40 %", "The plan holds"), ("30 %", "Volume halves"), ("30 %", "The authority asks for more tests")]):
        big(s, X0 + i * (cw + 0.2), TOP + 0.95, cw, 1.6, n, l)
    card(s, X0, TOP + 2.75, W, 1.5, "How you are ranked", [
        "One future will be drawn for the story. Your mark uses all three: the average value, and the regret — how far you "
        "fall behind the best choice in your worst future. Failing a gate fails the company."], "ask")
    notes(s, "Session 2, 0:04 (1 min). The three futures and their probabilities are announced, so a careful group can compute. Warn: figures "
             "are fictional; arguing that a number is unrealistic earns nothing, arguing with the numbers earns a lot.")

    # 10 worked example
    s = content(prs, "SESSION 2 · 0:05 · AVERAGE AND REGRET, A WORKED EXAMPLE", "Three options, three futures: the best bet is not the safest")
    table(s, X0, TOP, 7.4, [
        ["Option (€M)", "Plan · 40 %", "Half · 30 %", "Tests · 30 %", "Average", "Regret"],
        ["Bold", "8", "−2", "−4", "1.4", "5"],
        ["Steady", "4", "2", "1", "2.5", "4"],
        ["Middle", "6", "0", "0", "2.4", "2"],
        ["Best in that future", "8", "2", "1", "", ""],
    ], [1.6, 1.25, 1.2, 1.25, 1.05, 1.05], size=12, rowh=0.5)
    para(text(s, X0, TOP + 2.65, 7.4, 1.8).text_frame,
         "Average of Steady = 0.4 × 4 + 0.3 × 2 + 0.3 × 1 = 2.5. Regret of Bold: it falls 0, 4 and 5 behind the best in each "
         "future; its worst gap is 5. Middle never falls more than 2 behind.", 12, color=INK, first=True)
    x2, w2 = X0 + 7.7, W - 7.7
    card(s, x2, TOP, w2, 1.45, "Bold", ["Best if the plan holds, worst otherwise."], "warn", size=12)
    card(s, x2, TOP + 1.6, w2, 1.45, "Steady", ["Best on average."], "plain", size=12)
    card(s, x2, TOP + 3.2, w2, 1.6, "Middle", ["Most robust: the smallest regret. Your exercise has the same three kinds of answer."], "ask", size=12)
    notes(s, "Session 2, 0:05 (2 min). A toy example, not the exercise figures. Average = sum of value × probability. Regret = for each "
             "future, the gap between the option and the best option in that future; the regret of an option is its largest gap. "
             "Bold: 0.4×8 + 0.3×(−2) + 0.3×(−4) = 3.2 − 0.6 − 1.2 = 1.4; gaps 0, 4, 5 → regret 5. Steady: 1.6 + 0.6 + 0.3 = 2.5; "
             "gaps 4, 0, 0 → 4. Middle: 2.4 + 0 + 0 = 2.4; gaps 2, 2, 1 → 2. Ask the room which one a board would pick, and why "
             "it depends on how much it can afford to lose. FR : espérance, regret (minimax). DE: Erwartungswert, Bedauern.")

    # 11 marks
    s = content(prs, "SESSION 2 · 0:07 · DELIVERABLES, MARKS AND COACHING", "Your mark: their coaching, your answer")
    cw = (W - 0.4) / 3
    for i, (n, l) in enumerate([("30 %", "Pitch: median of the three coaching cards you receive"),
                                ("60 %", "Report: instructor mark, including your response to the coaching"),
                                ("10 %", "The coaching you give: specific, actionable, kind")]):
        big(s, X0 + i * (cw + 0.2), TOP, cw, 1.7, n, l)
    card(s, X0, TOP + 1.95, W, 1.2, "In class: 3–5 pre-formatted slides, 4 minutes", [
        "Mandatory: 1 our decision · 2 what can go wrong and how we check · 3 our AM department.   Optional: 4 the defect · 5 our own idea."], "ask", size=12)
    card(s, X0, TOP + 3.3, W, 1.5, "The coaching card: four scores and three lines", [
        "Scores 1–4: a. clear decision · b. technical: what can go wrong, how we check · c. organisation: department, approval, independence · d. money and contracts   (1 missing · 2 mentioned · 3 argued · 4 argued with the case data)",
        "Keep — one thing that convinced us   ·   Try — \u201cIf we were you, we would…\u201d   ·   Ask — one question the board would ask you"])
    notes(s, "Session 2, 0:07 (3 min). The template is slides/06_ae_aero_exercise_template.pptx; all four roles should speak. Weights to confirm before the session. Stress that the report must answer each Try and Ask: adopted or "
             "not, and why. That is what turns the peer review into coaching. Hand out the coaching cards now (3 per group).")

    # 12 work
    s = divider(prs, "SESSION 2 · GROUP WORK", "45:00", "Decision card at 0:55 · one written question to the authority desk · pitch template ready",
                ["Decisions 1 to 5", "Forecast", "The defect at 0:35", "Pitch file"])
    notes(s, "Session 2, 0:10–0:55. Start the timer. Walk round: check every group has four roles and is using the case figures. At the authority "
             "desk, answer only from the rule card; give the same answer to every group asking the same question; no hints on "
             "choices. Two-hour version of session 2: 35:00 (briefing 5 min).")

    # 13 inject
    s = divider(prs, "SESSION 2 · 0:35 · QUALITY ALERT", "Month 14: a defect",
                "CT scan: lack-of-fusion porosity beyond the approved limits in parts from machine M1. Some parts are already "
                "delivered. Who decides? What do you do?", ["Who decides?", "Stop everything?", "Trace and isolate the lot?", "Continue with extra checks?"])
    notes(s, "Session 2, 0:35. Hand the inject card to every group at the same moment and show this slide. The card gives the three actions and "
             "their cost: stop everything 1.5; trace and isolate 0.2 with per-part records, 0.9 per build; continue with extra "
             "checks 0.4, forbidden for class A/B. Do not comment. Note which groups ask who decides — that is the point.")

    # 14 pitch order
    s = content(prs, "SESSION 2 · 0:55 · PRESENTATIONS · ORDER AND COACHES", "Ten presentations, each coached by three groups")
    order = read_csv("06_ae_pitch_order.csv")
    rows = lambda part: [["#", "Pitch by", "Coached by"]] + [[o["order"], f'Group {o["group"]} ({o["subject"]})', o["coached_by"].replace(" ", ", ")] for o in part]
    cw = (W - 0.3) / 2
    table(s, X0, TOP, cw, rows(order[:5]), [0.6, 2.4, cw - 3.0], size=13, rowh=0.42)
    table(s, X0 + cw + 0.3, TOP, cw, rows(order[5:]), [0.6, 2.4, cw - 3.0], size=13, rowh=0.42)
    coach = {r: [o["group"] for o in order if str(r) in o["coached_by"].split()] for r in range(1, 11)}
    card(s, X0, TOP + 2.85, W, 1.55, "Each group coaches", [
        " · ".join(f"{r}: {', '.join(sorted(coach[r], key=int))}" for r in range(1, 11)),
        "Every coaching card is handed to the assistant right after the pitch."], "ask")
    notes(s, "Session 2, 0:55. Collect the ten decision cards first; the assistant looks them up in tables/06_ae_scores_ardent_aero.csv and "
             "06_ae_scores_atelier_orion.csv during the pitches and checks the compliance gate by hand. Leave this slide on while "
             "groups get ready.")

    # 15 pitch
    s = divider(prs, "PRESENTATIONS", "4:00 + 1:00", "Four minutes, three to five pre-formatted slides; one minute for the three coaching groups to finish their card",
                ["1 · Our decision", "2 · What can go wrong, how we check", "3 · Our AM department", "4 · The defect (optional)", "5 · Our own idea (optional)"])
    notes(s, "Session 2, 0:55–1:45, ten times. Strict timer: stop at 4:00. During the minute after: the three coaching groups finish their card; "
             "the next group plugs in. Your own note per group: one strength, one point for the report mark. No questions from the "
             "floor (time); questions go on the Ask line of the cards.")

    # 16 pause
    s = divider(prs, "SESSION 2 · PAUSE", "15:00", "We read your 30 coaching cards and compute the ten results",
                ["Coaching themes", "Peer medians", "Ten results", "The future for the story"])
    notes(s, "Session 2, 1:45–2:00. Instructor: read the 30 cards, pick three coaching themes (one praise, two improvements), spot outlier "
             "scores. Assistant: median of the three card totals per group; fill the results table (results slide) from the lookup "
             "tables; draw the future for the story. Cards stay with the instructor until the end, then go back to the groups.")

    # 17 results
    s = content(prs, "SESSION 2 · 2:00 · RESULTS (FILL DURING THE PAUSE)", "Ten groups: [headline of the results]")
    rows = [["Group", "Subject", "Average (€M)", "Regret (€M)", "Gates", "Forecast vs model", "Peer median (/16)"]]
    rows += [[str(g), "A" if g <= 5 else "B", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"] for g in range(1, 11)]
    table(s, X0, TOP, 7.1, rows, [0.75, 0.85, 1.15, 1.05, 0.8, 1.3, 1.2], size=11, rowh=0.38)
    cd = XyChartData()          # groups first: some viewers drop a shorter series placed before a longer one
    grp = cd.add_series("Groups (edit data)")
    for _ in range(10): grp.add_data_point(0, 0)
    if instructor:
        ref = cd.add_series("Reference answers")
        for r in refs: ref.add_data_point(float(r["average"]), float(r["regret"]))
    ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER, Inches(X0 + 7.3), Inches(TOP), Inches(W - 7.3), Inches(4.3), cd).chart
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(10)
    ch.value_axis.has_title = True; ch.value_axis.axis_title.text_frame.text = "Regret (€M) · lower = more robust"
    ch.category_axis.has_title = True; ch.category_axis.axis_title.text_frame.text = "Average value (€M)"
    for ax in (ch.value_axis, ch.category_axis):
        ax.tick_labels.font.size = Pt(10); ax.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
    ch.category_axis.minimum_scale, ch.category_axis.maximum_scale = -1, 4
    ch.value_axis.minimum_scale, ch.value_axis.maximum_scale = 0, 7
    for ser, col, st in zip(ch.plots[0].series, [KICK, BLUE_H], [XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.DIAMOND]):
        ser.marker.style = st; ser.marker.size = 9
        ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = rgb(col)
        ser.format.line.fill.background()
    notes(s, "Session 2, 2:00 (5 min). Compare within each subject only: values in A and B are not on the same scale. Show the future drawn for "
             "the story, then say: the ranking uses all three futures. Name the gates failed without naming the group if you "
             "prefer. Chart: right-click › Edit Data, put each group's average value (x) and regret (y). Ask: who was closest to "
             "'best if the plan holds' — and what happened to them in the two other futures?")

    # 18-19 reference answers
    head = ["Reference", "Choices", "Plan", "Half", "More tests", "Average", "Regret"]
    colw = [2.0, 5.06, 0.8, 0.8, 1.0, 0.95, 0.95]
    for sub, name in (("A", "Ardent Aero"), ("B", "Atelier Orion")):
        if instructor:
            rs = [r for r in refs if r["subject"] == sub]
            s = content(prs, f"SESSION 2 · 2:05 · REFERENCE ANSWERS · SUBJECT {sub}", rs[0]["title"])
            fmt = lambda v: f"{float(v):.2f}".replace("-", "−")
            table(s, X0, TOP, W, [head] + [[r["reference"], r["choices"], fmt(r["plan"]), fmt(r["half"]), fmt(r["more_tests"]),
                                            fmt(r["average"]), fmt(r["regret"])] for r in rs], colw, size=11, rowh=0.62)
            card(s, X0, TOP + 2.7, W, 1.15, "The lesson", [rs[0]["lesson"]], "dark", size=13)
            card(s, X0, TOP + 4.0, W, 0.95, "Always right in both subjects", [
                "Records per part, and \u201ctrace and isolate the lot\u201d decided by the review board and the design approval holder."], "ask")
        else:
            s = content(prs, f"SESSION 2 · 2:05 · REFERENCE ANSWERS · SUBJECT {sub}", f"{sub} · {name}: [the lesson in one sentence]")
            table(s, X0, TOP, W, [head] + [[r, "[from the instructor guide]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"]
                                           for r in ("Best if the plan holds", "Best on average", "Most robust")], colw, size=11, rowh=0.62)
            card(s, X0, TOP + 2.7, W, 1.15, "The lesson", ["[from the instructor guide]"], "plain", size=13)
        notes(s, "Session 2, 2:05 (2–3 min per subject). Values in €M over 36 months, illustrative. Three different 'best' answers: the one that "
                 "wins if all goes to plan, the best on average, and the most robust. Ask the groups that chose each one to say why. "
                 "Answers: tables/06_ae_reference_answers.csv, instructor guide and the instructor version of this deck. Re-run "
                 "tables/06_ae_model.py if any case figure changed.")

    # 20 traps
    s = content(prs, "SESSION 2 · 2:08 · TRAPS", "The traps, and the slides that warned you")
    hdr = ["Choice", "Value: plan / half / more tests (€M)", "Why", "Deck"]
    tw = [3.3, 2.3, 3.6, 2.36]
    if instructor:
        table(s, X0, TOP, W, [hdr] + [[t["choice"], t["values_plan_half_more_tests"], t["why"], t["deck"]] for t in traps], tw, size=10.5, rowh=0.58)
    else:
        table(s, X0, TOP, W, [hdr] + [["[from the instructor guide]", "[ ]", "[ ]", "[ ]"] for _ in range(7)], tw, size=10.5, rowh=0.58)
    notes(s, "Session 2, 2:08 (2 min). Each trap points back to a slide of the aviation, repair or risk deck: frozen recipe (04_av slide 49, "
             "supplier models), consolidation lost with build-to-print (04_av slides 46–49), structural cold spray with no public "
             "standard (04_rp slides 20, 23, 30), approval chain (04_rp slide 28), classes (04_risk slide 7). Ask: which slide "
             "would have saved you?")

    # 21 coaching themes
    s = content(prs, "SESSION 2 · 2:10 · THREE THEMES FROM THE 30 CARDS", "What your coaching said: [one sentence]")
    cw = (W - 0.4) / 3
    for i, (h, l, k) in enumerate([("Keep", "[praise seen on many cards]", "ask"), ("Try", "[improvement 1]", "plain"), ("Try", "[improvement 2]", "plain")]):
        card(s, X0 + i * (cw + 0.2), TOP, cw, 2.5, h, [l], k)
    card(s, X0, TOP + 2.75, W, 1.5, "Best coaching line of the day", ["[quote one Try or Ask, anonymous]"])
    notes(s, "Session 2, 2:10 (3 min). Patterns only: individual comments are on the cards, handed back now. Read one excellent Try line to show "
             "what useful coaching looks like (it counts for 10 % of the mark).")

    # 22 report
    s = content(prs, "SESSION 2 · 2:13 · REPORT DUE [DATE]", "Your report: three pages that answer your coaching")
    cw = (W - 1.0) / 6
    for i, (h, l) in enumerate([("1 · Decision", "The six choices and the forecast, as presented. ½ page."),
                                ("2 · Technical file", "Top five defects, inspection plan, what escaped and what you changed; your own idea and its ruling. ¾ page."),
                                ("3 · Department", "People, equipment, who releases, capacity, budget. ½ page."),
                                ("4 · Argument", "One paragraph per role, with the case figures and the rule card. ½ page."),
                                ("5 · Response to coaching", "Each Try and Ask: adopted or not, and why. Cards in annex. ½ page."),
                                ("6 · What we learned", "One lesson; hindsight kept apart. ¼ page.")]):
        card(s, X0 + i * (cw + 0.2), TOP, cw, 3.1, h, [l], "ask" if i == 4 else "plain", size=11.5)
    card(s, X0, TOP + 3.3, W, 1.2, "Annex and marks", [
        "Decision card, presentation file with its calculation slide, technical-file sheet, the three coaching cards.  Marks: 30 % presentation · 60 % report · 10 % coaching given."])
    notes(s, "Session 2, 2:13 (2 min). Hand back the coaching cards and the report instructions. Report rubric (instructor guide): decision "
             "quality against the model, technical file (defects, checks, escapes, own idea), department, argument, response to coaching, "
             "lessons, clarity. End on time.")

    prs.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--instructor", action="store_true", help="fill the answer slides (instructor version)")
    a = ap.parse_args()
    out = HERE / ("06_ae_aero_exercise_instructor.pptx" if a.instructor else "06_ae_aero_exercise.pptx")
    print(build(out, a.instructor))
