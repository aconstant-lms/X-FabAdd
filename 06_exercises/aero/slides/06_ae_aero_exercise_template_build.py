"""Build the groups' pitch template of the aero exercise (06 ae): slides/06_ae_aero_exercise_template.pptx.

Run from the repo root:  python 06_exercises/aero/slides/06_ae_aero_exercise_template_build.py
then:                    python tools/xfab.py restyle 06_exercises/aero/slides/06_ae_aero_exercise_template.pptx (twice)
Same look as the class deck (helpers from 06_ae_aero_exercise_build.py). Native text boxes and tables only (brief §3a).
Prompts in [brackets] are replaced by the groups; the notes say what each slide must do.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("ae_style", HERE / "06_ae_aero_exercise_build.py")
st = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(st)
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_CONNECTOR

OUT = HERE / "06_ae_aero_exercise_template.pptx"
X0, W, TOP = st.X0, st.W, st.TOP


def main():
    import shutil
    shutil.copy(st.REPO / "templates/exed_am_template.pptx", OUT)
    prs = Presentation(OUT)
    prs.core_properties.title = "06_ae — Aero exercise: presentation template for the groups (3–5 slides)"

    # 1 cover
    s = st.new_slide(prs, dark=True)
    st.para(st.text(s, X0, 1.81, 7.2, 0.26).text_frame, "06_AE · AERO EXERCISE · GROUP [NO.] · SUBJECT [A / B]", 12, True, st.KICK_DARK, first=True)
    st.set_title(s, "Our recommendation to the board", X0, 2.31, 7.2, 1.6, 47, st.PAPER)
    t = st.text(s, X0, 4.4, 7.2, 1.5)
    for i, r in enumerate(["[Name] — Technology and operations", "[Name] — Law and regulation",
                           "[Name] — Economics and contracts", "[Name] — Risk, safety and public affairs"]):
        st.para(t.text_frame, r, 16, color=st.ON_DARK, first=(i == 0), space=4)
    st.para(st.text(s, X0, 6.0, 7.2, 0.4).text_frame, "Figures fictional and illustrative · rules simplified for the exercise",
            12, color=st.MUTED, first=True)
    st.notes(s, "Cover: 10 seconds, do not present it. Write the group number, the subject (A Ardent Aero or B Atelier Orion) "
                "and the four names with their roles. The presentation lasts 4 minutes: slides 3–5 mandatory, 6–7 optional. Slide 2 is a "
                "reading guide: delete it or skip it. Slide 8 is an annex for the report.")

    # 2 reading guide
    s = st.content(prs, "READING GUIDE · DELETE OR SKIP THIS SLIDE BEFORE YOU PRESENT", "Four minutes, three to five slides, four voices")
    st.table(s, X0, TOP, W, [
        ["Slide", "Question it answers", "Time", "Who speaks", "Coaching-card criterion"],
        ["1 Our decision (mandatory)", "What do we recommend, with which forecast?", "1:00", "Unit head · Economics", "a. Clear decision · d. Money"],
        ["2 What can go wrong, how we check (mandatory)", "Top five defects, our inspection plan, what escaped and what we changed", "1:15", "Technology · Risk", "b. Technical"],
        ["3 Our AM department (mandatory)", "Who does what, who releases, what we buy or outsource, does it fit the budget?", "1:00", "Law · Economics", "c. Organisation"],
        ["4 The defect (optional)", "Who decided, what we did, what it cost", "0:30", "Risk", "b. Technical · c. Organisation"],
        ["5 Our own idea (optional)", "What it sees, what it costs, how we prove it, how the authority ruled", "0:30", "Technology", "b. Technical"],
    ], [3.0, 4.1, 0.8, 1.8, 1.86], size=11.5, rowh=0.55)
    st.card(s, X0, TOP + 3.55, W, 1.25, "Rules", [
        "Titles state your point, not a topic. Use the case figures, the rule card and your session-1 technical file. "
        "Replace every [bracket]; delete the optional slides you do not use; do not add others. The forecast is the one on your decision card."], "ask", size=12)
    st.notes(s, "This guide maps each slide to time, speakers and the four criteria of the coaching card: a clear decision, "
                "b technical (what can go wrong, how we check), c organisation (department, approval, independence), d money and "
                "contracts. Scale 1 missing · 2 mentioned · 3 argued · 4 argued with the case data.")

    # 3 decision
    s = st.content(prs, "1 · OUR DECISION · MANDATORY · 1 MINUTE", "[Our decision in one sentence: what, with whom, how]")
    st.table(s, X0, TOP, 8.0, [
        ["Decision", "Our choice", "Why, in one line"],
        ["1. First part or repair", "[ ]", "[ ]"],
        ["2. Who makes it / holds the approval", "[ ]", "[ ]"],
        ["3. Approval route", "[part by part / process first / step by step]", "[ ]"],
        ["4. Machine", "[Western qualified / Chinese / not applicable]", "[ ]"],
        ["5. Records", "[per build / per part]", "[ ]"],
        ["6. The defect", "[who decided] · [action]", "[ ]"],
    ], [2.8, 3.1, 2.1], size=11.5, rowh=0.56)
    x2, w2 = X0 + 8.3, W - 8.3
    for i, (h, n, l) in enumerate([("Forecast", "[month]", "first approval"), ("Value if the plan holds", "[€ … M]", "over 36 months")]):
        b = st.rbox(s, x2, TOP + i * 1.55, w2, 1.4)
        st.para(b.text_frame, h, 12.5, True, st.BLUE_H, first=True, space=4)
        st.para(b.text_frame, n, 30, True, st.KICK, space=2, font=st.TITLE_FONT)
        st.para(b.text_frame, l, 12, color=st.GREY, italic=True)
    st.card(s, x2, TOP + 3.1, w2, 1.7, "What would change our mind", ["[the risk we accept, and the signal that makes us revisit]"], "dark", size=12)
    st.notes(s, "Say the title sentence first, then point at the table. Choices and forecast must match the decision card handed in "
                "at 0:55. Value per future in the annex slide. Criteria a and d.")

    # 4 technical file
    s = st.content(prs, "2 · WHAT CAN GO WRONG AND HOW WE CHECK · MANDATORY · 1 MIN 15", "[Our point on defects and checks]")
    st.table(s, X0, TOP, W, [
        ["Top five defects (session 1)", "Likelihood", "If it reaches the customer", "Our check", "Every part / 1 in 10 / per build", "€ per part"],
        ["1 · [ ]", "[low / med / high]", "[class, consequence]", "[method]", "[ ]", "[ ]"],
        ["2 · [ ]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["3 · [ ]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["4 · [ ]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["5 · [ ]", "[ ]", "[ ]", "[ ]", "[ ]", "[ ]"],
    ], [3.0, 1.4, 2.2, 2.1, 1.86, 1.0], size=11, rowh=0.5)
    cw = (W - 0.4) / 3
    st.card(s, X0, TOP + 3.25, cw, 1.55, "Cost and budget", ["[total € per part] against [budget €600 class B / €160 class C, D]"], size=12)
    st.card(s, X0 + cw + 0.2, TOP + 3.25, cw, 1.55, "What escaped at the reveal", ["[defect, and why our plan missed it]"], "warn", size=12)
    st.card(s, X0 + 2 * (cw + 0.2), TOP + 3.25, cw, 1.55, "What we changed", ["[the method or coverage we added, and its cost]"], "ask", size=12)
    st.notes(s, "From the session-1 technical file. Name the defect, where it starts, and the method that sees it there (risk deck "
                "slide 26: a part may only be counted on to be inspected if the defect that kills it can be seen by the method used, "
                "where it starts). Local defects need every part; build- or lot-wide ones can be sampled. Criterion b.")

    # 5 department
    s = st.content(prs, "3 · OUR AM DEPARTMENT · MANDATORY · 1 MINUTE", "[Our point on the department: who carries the quality]")
    cw = (W - 0.6) / 4
    for i, (h, l) in enumerate([("Production", ["[roles: process engineer, operator …]"]), ("Material and finishing", ["[roles or subcontractors]"]),
                                ("Inspection", ["[roles; CT in-house or outsourced]"]), ("Quality and release", ["[who releases; independent of production]"])]):
        st.card(s, X0 + i * (cw + 0.2), TOP, cw, 2.2, h, l, "ask" if i == 3 else "plain", size=12)
    st.table(s, X0, TOP + 2.45, W, [
        ["People (€k / year)", "Equipment bought (€k)", "Outsourced", "Capacity check", "Budget check"],
        ["[ ] of 600", "[ ] of 1 500", "[tasks and subcontractors]", "[CT parts per year per specialist]", "[fits / does not fit]"],
    ], [2.2, 2.3, 2.6, 2.5, 1.96], size=11, rowh=0.6)
    st.card(s, X0, TOP + 3.85, W, 0.95, "Every task has an owner", ["[the task that was hardest to cover, and how you covered it]"], size=12)
    st.notes(s, "From the session-1 department sheet: twelve tasks, each with a person or a named subcontractor; whoever builds a part "
                "may not release it (compliance gate); one inspection specialist runs CT on about 1 500 parts a year; people €600k a "
                "year, equipment €1.5 M. Criterion c.")

    # 6 defect (optional)
    s = st.content(prs, "4 · THE DEFECT · OPTIONAL · 30 SECONDS", "[Our point on the defect]")
    cw = (W - 0.6) / 4
    for i, (h, l, k) in enumerate([("Who decided", "[production / review board and design approval holder] — why", "ask"),
                                   ("What we did", "[stop / trace and isolate the lot / continue with checks]", "plain"),
                                   ("What it cost", "[€ … M], and what our records changed", "plain"),
                                   ("Who we informed", "[customer, operators, authority, public] — in what order", "plain")]):
        st.card(s, X0 + i * (cw + 0.2), TOP, cw, 3.0, h, [l], k)
    st.notes(s, "Optional: delete if the decision slide says enough. Show the routing first (who decided), then the action and the "
                "cost. Criteria b and c.")

    # 7 own idea (optional)
    s = st.content(prs, "5 · OUR OWN IDEA · OPTIONAL · 30 SECONDS", "[Our idea in one sentence]")
    cw = (W - 0.3) / 2
    st.card(s, X0, TOP, cw, 2.3, "The idea", ["[e.g. an infrared camera on the machine recording the heat of every layer]", "[what it replaces or adds in our plan]"], "ask")
    st.card(s, X0 + cw + 0.3, TOP, cw, 2.3, "What it sees, what it misses", ["[defects it can show]", "[defects it cannot show]"])
    st.card(s, X0, TOP + 2.5, cw, 2.3, "Cost and proof", ["[€ capex, € per part]", "[how we prove it works: correlation campaign against CT, on how many parts]"])
    st.card(s, X0 + cw + 0.3, TOP + 2.5, cw, 2.3, "Ruling of the authority desk", ["[not credited · credited as screening · credited as acceptance with a CT campaign]"], "dark")
    st.notes(s, "Optional. Out-of-the-box ideas are welcome and judged on their argument. Industry example: MTU Aero Engines "
                "removed X-ray and CT from the series production of A320neo GTF borescope bosses after validating EOS optical "
                "tomography (layer-by-layer heat images) against them (EOS case study, 02/2019). Criterion b.")

    # 8 annex
    s = st.content(prs, "ANNEX · FOR THE REPORT AND THE INSTRUCTOR · NOT PRESENTED", "Annex: our calculation")
    st.table(s, X0, TOP, W, [
        ["Item", "From the case sheet", "Plan", "Half volume", "More tests"],
        ["Margin per year × share kept", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Months to approval (base + supplier + machine + route + extra tests)", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Tests × share we pay", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Machine · records", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Later parts (process first or step by step)", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Defect cost", "[ ]", "[ ]", "[ ]", "[ ]"],
        ["Value over 36 months", "", "[ ]", "[ ]", "[ ]"],
    ], [4.6, 2.36, 1.5, 1.6, 1.5], size=12, rowh=0.5)
    st.notes(s, "Keep this slide in the file you send with the report; do not show it in the pitch.")

    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
