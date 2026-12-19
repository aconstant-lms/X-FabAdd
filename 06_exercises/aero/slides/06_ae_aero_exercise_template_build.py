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
    prs.core_properties.title = "06_ae — Aero exercise: pitch template for the groups"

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
                "and the four names with their roles. The pitch lasts 4 minutes (slides 3 to 7). Slide 2 is a reading guide: "
                "delete it or skip it.")

    # 2 reading guide
    s = st.content(prs, "READING GUIDE · DELETE OR SKIP THIS SLIDE BEFORE YOU PITCH", "Four minutes, five slides, four voices")
    st.table(s, X0, TOP, W, [
        ["Slide", "Question it answers", "Time", "Who speaks", "Peer card criterion"],
        ["3 Decision", "What do we recommend, in one sentence and six choices?", "0:30", "Unit head", "a. Clear decision"],
        ["4 Safety and approval", "Which class? Who approves? Which gates did we check?", "1:00", "Law · Risk", "b. Safety and approval · d. Roles"],
        ["5 Money and delivery", "When is it approved? What is it worth in the three futures?", "1:00", "Economics · Technology", "c. Money and contracts · d. Roles"],
        ["6 The defect", "Who decided, what did we do, what did it cost?", "0:30", "Risk", "b. Safety and approval"],
        ["7 Change our mind", "Forecast, the risk we accept, the trigger to revisit", "0:30", "Unit head", "a. Clear decision"],
        ["", "Buffer and hand-over", "0:30", "", ""],
    ], [2.2, 4.3, 0.8, 2.0, 2.26], size=12, rowh=0.42)
    st.card(s, X0, TOP + 3.2, W, 1.6, "Rules for every slide", [
        "The title is a sentence that states your point, not a topic (\u201cA partner halves our risk\u201d, not \u201cSupplier model\u201d).",
        "Use the case figures and the rule card; say which future your number is for (plan, half volume, more tests).",
        "Replace every [bracket]. Keep the slides; do not add more. The forecast on slide 7 is the one on your decision card."], "ask", size=12)
    st.notes(s, "This guide maps each slide to the time, the speakers and the criteria on the peer coaching card (a clear decision, "
                "b safety and approval, c money and contracts, d all four roles heard). The reviewers score with 1 = missing, "
                "2 = mentioned, 3 = argued, 4 = argued with the case data.")

    # 3 decision
    s = st.content(prs, "1 · THE DECISION · 30 SECONDS · UNIT HEAD", "[Our decision in one sentence: what, with whom, how]")
    st.table(s, X0, TOP, W, [
        ["Decision", "Our choice", "In one line: why"],
        ["1. Which part or repair first?", "[cabin bracket / structural bracket / wait]  or  [functional / blade tip / structural cold spray]", "[reason]"],
        ["2. Who makes it / holds the design approval?", "[in-house / partner / bureau]  or  [own approval / licence / OEM network]", "[reason]"],
        ["3. How do we get approval?", "[part by part / process first / step by step]", "[reason]"],
        ["4. Which machine?", "[Western qualified / Chinese / not applicable]", "[reason]"],
        ["5. Records?", "[per build / per part]", "[reason]"],
        ["6. The defect", "[who decided] · [stop / trace and isolate / continue with checks]", "[reason]"],
    ], [3.3, 5.2, 3.06], size=12, rowh=0.6)
    st.notes(s, "Say the title sentence first, then point at the table; do not read every row. Choices must match the decision card "
                "handed in at 0:55. Criterion a: a clear decision and argument.")

    # 4 safety and approval
    s = st.content(prs, "2 · SAFETY AND APPROVAL · 1 MINUTE · LAW AND REGULATION, RISK AND SAFETY", "[Our point on safety and approval]")
    cw = (W - 0.3) / 2
    st.card(s, X0, TOP, cw, 3.2, "Law and regulation", [
        "[Class of our part or repair (A–D) and what it means for the approval]",
        "[Who holds the design approval; who performs; who releases]",
        "[Rule-card points we rely on: frozen recipe, design approval holder]",
        "[What we must not do, and how our choice avoids it]"])
    st.card(s, X0 + cw + 0.3, TOP, cw, 3.2, "Risk and safety", [
        "[What happens if the part fails: consequence, who is exposed]",
        "[The two gates and how we pass them]",
        "[Worst case in the three futures, and our margin]",
        "[What we tell the public, the customer, the authority]"], "warn")
    st.card(s, X0, TOP + 3.4, W, 1.4, "Gate check", [
        "Safety: [no class A or B part with an unresolved defect left in service — how]",
        "Compliance: [no change of machine or powder without new approval; a design approval holder; review board decides defects]"], "ask", size=12)
    st.notes(s, "Title example: \u201cThe partner carries the approval, so we stay inside the rules\u201d. Two speakers, 30 seconds each. "
                "Law: class, approval route, who decides. Risk: consequence of failure, gates, worst case. Criteria b and d. "
                "Rules: EASA CM-S-008 Issue 04 classes A–D; FAA AC 33.15-3 key process variables; repair approval chain "
                "(04_rp slide 28) — simplified on the rule card.")

    # 5 money and delivery
    s = st.content(prs, "3 · MONEY AND DELIVERY · 1 MINUTE · ECONOMICS AND CONTRACTS, TECHNOLOGY AND OPERATIONS", "[Our point on money and timing]")
    st.table(s, X0, TOP, 7.2, [
        ["Our choice in the three futures", "Plan (40 %)", "Half volume (30 %)", "More tests (30 %)"],
        ["Month of first approval", "[  ]", "[  ]", "[  ]"],
        ["Margin earned in 36 months (€M)", "[  ]", "[  ]", "[  ]"],
        ["− tests, machine, records (€M)", "[  ]", "[  ]", "[  ]"],
        ["+ later parts (€M)", "[  ]", "[  ]", "[  ]"],
        ["Value over 36 months (€M)", "[  ]", "[  ]", "[  ]"],
    ], [2.85, 1.45, 1.45, 1.45], size=12, rowh=0.45)
    st.para(st.text(s, X0, TOP + 2.9, 7.2, 0.6).text_frame,
            "Value = margin × share kept × (36 − months)/12 + later parts − tests − machine − records − defect", 11, color=st.GREY, italic=True, first=True)
    x2, w2 = X0 + 7.5, W - 7.5
    st.card(s, x2, TOP, w2, 2.3, "Economics and contracts", ["[Share of the margin we keep, and why it is worth it]", "[Who pays the tests; contract or royalty]"])
    st.card(s, x2, TOP + 2.5, w2, 2.3, "Technology and operations", ["[Machine and powder: why this one]", "[Records and route: why per part / step by step …]"])
    st.notes(s, "Title example: \u201cA smaller margin, but approved sooner in every future\u201d. Fill the table from the case sheet for "
                "your choice (one column per future). A group that cannot fill a cell says why. Criterion c: money and contract "
                "logic. Criterion d: both roles speak.")

    # 6 defect
    s = st.content(prs, "4 · THE DEFECT · 30 SECONDS · RISK AND SAFETY", "[Our point on the defect]")
    cw = (W - 0.6) / 4
    for i, (h, l, k) in enumerate([("Who decided", "[production / review board and design approval holder] — why", "ask"),
                                   ("What we did", "[stop / trace and isolate the lot / continue with checks]", "plain"),
                                   ("What it cost", "[€ … M], and what our records changed", "plain"),
                                   ("Who we informed", "[customer, operators, authority, public] — in what order", "plain")]):
        st.card(s, X0 + i * (cw + 0.2), TOP, cw, 3.0, h, [l], k)
    st.notes(s, "Title example: \u201cTraced in hours because every part has a record\u201d. The inject came at 0:35. Show the routing "
                "first (who decided), then the action and the cost. Criterion b.")

    # 7 change our mind
    s = st.content(prs, "5 · FORECAST AND TRIGGER · 30 SECONDS · UNIT HEAD", "[What would make us change our mind]")
    for i, (h, n, l) in enumerate([("Our forecast", "[month]", "First approval, as on the decision card"),
                                   ("Value if the plan holds", "[€ … M]", "Over 36 months, as on the decision card"),
                                   ("The risk we accept", "[one]", "[and why it is worth taking]"),
                                   ("Our trigger to revisit", "[signal]", "[e.g. approval later than month …]")]):
        b = st.rbox(s, X0 + i * (cw + 0.2), TOP, cw, 3.0)
        st.para(b.text_frame, h, 12.5, True, st.BLUE_H, first=True, space=8)
        st.para(b.text_frame, n, 30, True, st.KICK, space=8, font=st.TITLE_FONT)
        st.para(b.text_frame, l, 12.5, color=st.GREY, italic=True)
    st.card(s, X0, TOP + 3.25, W, 1.0, "Closing sentence", ["[What we ask the board to approve today]"], "dark", size=14)
    st.notes(s, "Big numbers in Space Grotesk. The forecast is scored at the reveal against the model, like the morning's bets. Criterion a.")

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
