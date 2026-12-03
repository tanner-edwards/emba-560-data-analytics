"""A10 briefing deck (8-10 min, decision first) with speaker notes. Numbers match report/A10_Report_Sorensen_Edwards.docx
(4,941-film rerun, 2026-12-03). Usage: python build_deck.py <out.pptx>"""
import sys

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT = sys.argv[1]
DARK, GOLD, TEAL, RED = "16161D", "D99A1E", "2A7F87", "B5473A"
INK, MUTED, CARD, WHITE = "22222A", "5F6470", "F1F2F5", "FFFFFF"
HEAD, BODY = "Cambria", "Calibri"


def rgb(h): return RGBColor.from_string(h)


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def bg(slide, color):
    f = slide.background.fill; f.solid(); f.fore_color.rgb = rgb(color)


def text(slide, x, y, w, h, paras, size=16, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None):
    """paras: list of str or list of (str, dict) runs per paragraph."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    for i, para in enumerate(paras if isinstance(paras, list) else [paras]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(6)
        for seg in (para if isinstance(para, list) else [(para, {})]):
            t, o = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run(); r.text = t
            r.font.name = o.get("font", font); r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold); r.font.italic = o.get("italic", False)
            r.font.color.rgb = rgb(o.get("color", color))
    return tb


def title(slide, t, dark=False):
    text(slide, 0.6, 0.45, 12.1, 0.9, t, size=34, font=HEAD, bold=True, color=WHITE if dark else INK, name="Title")


def box(slide, x, y, w, h, fill=CARD, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    if line: s.line.color.rgb = rgb(line); s.line.width = Pt(1.25)
    else: s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = 0.08
    if name: s.name = name
    return s


def badge(slide, x, y, label, color=GOLD, d=0.55):
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = rgb(color); c.line.fill.background(); c.shadow.inherit = False
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    r = p.add_run(); r.text = label; r.font.size = Pt(16); r.font.bold = True; r.font.name = BODY; r.font.color.rgb = rgb(WHITE)


def footer(slide, src, dark=False):
    text(slide, 0.6, 6.95, 12.1, 0.3, src, size=10, color="9A9EA8" if dark else MUTED)


def notes(slide, t): slide.notes_slide.notes_text_frame.text = t


def bar_chart(slide, x, y, w, h, cats, series, colors, ttl, maxv=60, fmt='0.0"%"'):
    cd = CategoryChartData(); cd.categories = cats
    for name, vals in series: cd.add_series(name, vals)
    gf = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    ch.has_title = True; ch.chart_title.text_frame.text = ttl
    tr = ch.chart_title.text_frame.paragraphs[0].runs[0]; tr.font.size = Pt(14); tr.font.bold = True; tr.font.name = BODY; tr.font.color.rgb = rgb(INK)
    ch.has_legend = len(series) > 1
    if ch.has_legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(12); ch.legend.font.name = BODY; ch.legend.font.color.rgb = rgb(MUTED)
    va = ch.value_axis; va.maximum_scale = maxv; va.minimum_scale = 0; va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = rgb("E3E5EA"); va.tick_labels.font.size = Pt(11); va.tick_labels.font.color.rgb = rgb(MUTED)
    va.tick_labels.number_format = '0"%"'; va.tick_labels.number_format_is_linked = False; va.format.line.fill.background()
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(12); ca.tick_labels.font.color.rgb = rgb(INK); ca.format.line.color.rgb = rgb("C9CCD3")
    plot = ch.plots[0]; plot.gap_width = 60; plot.overlap = -10; plot.has_data_labels = True
    dl = plot.data_labels; dl.number_format = fmt; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
    dl.font.size = Pt(12); dl.font.bold = True; dl.font.color.rgb = rgb(INK)
    for s, c in zip(plot.series, colors):
        s.format.fill.solid(); s.format.fill.fore_color.rgb = rgb(c)
    return gf


# 1 ---------- Title (dark) ----------
s = prs.slides.add_slide(BLANK); bg(s, DARK)
text(s, 0.8, 1.55, 11.7, 0.5, "EMBA 560 · A10 · Decision briefing", size=16, color=GOLD, bold=True)
text(s, 0.8, 2.15, 11.7, 2.0, "Approve a one-year shadow pilot of a pre-release screen that picks likely winners", size=40, font=HEAD, bold=True, color=WHITE)
text(s, 0.8, 4.35, 11.7, 1.6, ["For: Head of Acquisitions, film co-financier (stand-in role) · December 4, 2026", "Matt Sorensen, Project Lead · Tanner Edwards, Data Scientist", "Executive Sponsors: Tyler Allison, Collett Carter, Cameron Jefferies, Marcus Lucena"], size=18, color="C9CCD3")
notes(s, "[0:00-0:30] Good afternoon. We're asking for one decision today: approve a one-year shadow pilot of a screen that ranks each year's incoming US theatrical films by their chance of being a winner, before release. Shadow means it changes no decisions in the pilot year; it only shows us what it would have changed. The owner we're briefing is a stand-in role, the head of acquisitions at a film co-financier; we didn't interview a real one, and we'll say so where it matters.")

# 2 ---------- The ask: three dispositions ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "Our recommendation: three decisions, by use")
cards = [
    ("PILOT", TEAL, "Broad slate", "Studio, specialty and foreign films together", "Top 20% caught 44.4% of winners vs 32.0% for the best simple rule (+12.4 pts, 95% CI +8.1 to +16.9)"),
    ("SATISFICE", GOLD, "Studio-only slate", "Major and mini-major releases", "Model adds only +1.4 pts over a rule relearned on studio films (CI −2.3 to +6.1): use the rule"),
    ("STOP", RED, "Director track record", "The contract's focal factor", "Capture is 1.0 pt higher without it: report as a null finding, never rank directors"),
]
for i, (tag, col, head, sub, ev) in enumerate(cards):
    x = 0.6 + i * 4.1
    box(s, x, 1.6, 3.85, 4.4, name=f"Card {tag}")
    tg = box(s, x + 0.3, 1.9, 1.9, 0.5, fill=col, name=f"Tag {tag}")
    tf = tg.text_frame; tf.paragraphs[0].alignment = PP_ALIGN.CENTER; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    r = tf.paragraphs[0].add_run(); r.text = tag; r.font.size = Pt(16); r.font.bold = True; r.font.name = BODY; r.font.color.rgb = rgb(WHITE)
    text(s, x + 0.3, 2.65, 3.3, 0.5, head, size=22, font=HEAD, bold=True)
    text(s, x + 0.3, 3.2, 3.3, 0.6, sub, size=14, color=MUTED)
    text(s, x + 0.3, 3.95, 3.3, 1.9, ev, size=18)
footer(s, "Sealed test 2016–19, 856 films; top 20% each year. Sources: A10-master §5a; Sorensen-A10 §7, §8a.")
notes(s, "[0:30-1:45] Here's the recommendation, split by how the screen would be used. For a broad slate, where the team sees studio, specialty and foreign films together, we recommend a pilot. We built the model on films from 2000 to 2015. Films from 2016 to 2019 were never used to train it or choose its settings, so we used them as a test, just like new projects. Each year, its top 20 percent picks included 44.4 percent of all the films that turned out to be winners, 136 of 306, against 32.0 percent for the best simple rule, genre by budget tier. That's 12.4 points better, with a 95 percent confidence interval of 8.1 to 16.9, which clears our contract's bar of 5 points. For a studio-only slate, we recommend satisficing: among major-studio releases, a simple rule relearned on studio films does about as well, plus 1.4 points with a confidence interval that includes zero. And we recommend stopping the director claim: once the model knows distributor, budget, rating and sequel status, a director's track record adds nothing.")

# 3 ---------- The problem and the baseline ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "The problem: more projects than deep-review time")
steps = [("1", "Score", "Before release, once the studio has set budget, distributor, rating and date, every film gets a rank"),
         ("2", "Prioritize", "The top 20% each year go to the front of the review queue; every film still gets standard review"),
         ("3", "Decide", "A person makes every call; the screen never approves, rejects or prices a film")]
for i, (n, h, d) in enumerate(steps):
    y = 1.65 + i * 1.25
    badge(s, 0.7, y + 0.05, n, color=TEAL)
    text(s, 1.5, y, 5.4, 0.45, h, size=20, font=HEAD, bold=True)
    text(s, 1.5, y + 0.45, 5.4, 0.75, d, size=15, color=MUTED)
box(s, 7.4, 1.6, 5.3, 4.5, name="Definitions card")
text(s, 7.75, 1.85, 4.7, 4.5, [
    [("Winner", {"bold": True, "size": 18, "font": HEAD})],
    "US box office ≥ 1.25 × production budget (about the industry's 2.5× worldwide rule of thumb). 33% of films qualify.",
    [("The bar to beat", {"bold": True, "size": 18, "font": HEAD})],
    "A simple rule: each genre × budget tier's past winner rate. The model must beat it by ≥ 5 points of winners caught, with a confidence interval above zero.",
    [("Why it matters", {"bold": True, "size": 18, "font": HEAD})],
    "Picks are capped at 20%, so every extra winner the screen picks replaces a loser the rule would have picked."], size=15)
footer(s, "Population: 4,941 US theatrical films, 2000–2023, budget ≥ $1M. Purpose Contract frozen 2026-11-17, amendments A1–A9.")
notes(s, "[1:45-2:45] The problem is capacity. An acquisitions team can't review every project deeply. Our screen works in three steps: before release, once the studio has set the plan, every film gets a rank; the top 20 percent each year go to the front of the review queue; and a person makes every call. We define a winner as US box office of at least 1.25 times the budget, roughly the industry's 2.5 times worldwide rule. A third of films qualify. The bar to beat isn't random picking; it's a sensible rule of thumb, the historical winner rate of each genre and budget tier. Because picks are capped at 20 percent, every extra winner the screen finds replaces a loser the rule would have picked.")

# 4 ---------- Evidence chart ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "On films it never saw, the screen catches more winners")
bar_chart(s, 0.6, 1.45, 7.6, 5.3, ["2016–19 test (856 films)", "2020–23 COVID stress (371 films)"],
          [("Random 20%", (20.0, 20.0)), ("Genre × budget rule", (32.0, 27.6)), ("Our screen", (44.4, 44.9))],
          ["B8BCC6", GOLD, TEAL], "Share of all winners caught in the top 20% each year")
for i, (big, small) in enumerate([("+12.4 pts", "over the rule on the 2016–19 test\n95% CI +8.1 to +16.9"),
                                  ("79.5%", "of its picks won\n(rule 57.3%, random 36%)"),
                                  ("+17.3 pts", "over the rule in 2020–23\n95% CI +9.1 to +27.7")]):
    y = 1.6 + i * 1.75
    text(s, 8.7, y, 4.1, 0.75, big, size=40, font=HEAD, bold=True, color=TEAL)
    text(s, 8.7, y + 0.8, 4.1, 0.8, small.split("\n"), size=14, color=MUTED)
footer(s, "Frozen logistic regression (12 pre-release features) trained on 2000–15; test opened once. Source: A10-master §5a–5b.")
notes(s, "[2:45-4:00] This is the core evidence. We built the model on films from 2000 to 2015. Films from 2016 to 2019 were never used to train it or choose its settings, so we scored them once, after locking the model, just like new projects. Random picking catches 20 percent of winners. The genre-and-budget rule catches 32. Our screen catches 44.4, a gain of 12.4 points with a confidence interval of 8.1 to 16.9. Nearly 80 percent of its picks were winners. It also held through the COVID years, 2020 to 2023, gaining 17.3 points. It beat the rule in every single year. We chose logistic regression over XGBoost and random forest because they tied on accuracy and logistic is the simplest to explain and the best calibrated. We also built a regression model that predicts each film's return as a number, US box office divided by budget. It explains 38 percent of the variation in return, against 4 percent for the simple rule, but for picking the top 20 percent the yes-or-no model is better, 44 percent of winners versus 40. So the classifier sets the review queue, and the regression gives reviewers a rough return estimate to read beside the rank.")

# 5 ---------- Ranks, not forecasts ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "Trust its ranking, not its percentages")
bar_chart(s, 0.6, 1.45, 7.2, 5.3, ["2016–19 test", "2020–23 COVID years"],
          [("Model's average predicted chance", (34.9, 43.0)), ("Actual winner rate", (35.7, 26.4))],
          [TEAL, GOLD], "Predicted vs actual share of winners", maxv=50)
box(s, 8.2, 1.6, 4.5, 4.3, name="Policy card")
text(s, 8.5, 1.85, 3.9, 4.5, [
    [("Calibrated on the test", {"bold": True, "size": 18, "font": HEAD})],
    "Predicted 34.9% vs actual 35.7%; every fifth within 7.3 points.",
    [("17 points too high after COVID", {"bold": True, "size": 18, "font": HEAD})],
    "Predicted 43% vs actual 26.4%. The market shrank; the ranking still worked (+17.3 pts).",
    [("So the policy uses rank only", {"bold": True, "size": 18, "font": HEAD})],
    "Top 20% by rank, and recalibrate every year before scoring the slate."], size=15)
footer(s, "Source: Sorensen-A10 §10 (test calibration), A10-master §5b (stress years).")
notes(s, "[4:00-4:45] One caution. On the test years the model's percentages were accurate: it predicted 35 percent winners and 36 percent won. But after COVID, theaters shrank and it predicted 43 percent when only 26 percent won. The ranking still worked; the probabilities didn't. So the policy uses the rank only, the top 20 percent, never the percentage as a forecast, and recalibrates every year.")

# 6 ---------- Failure slices ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "Where the screen does not help")
items = [("Studio releases only", "+1.4 pts over a rule relearned on studio films (CI −2.3 to +6.1). A simple rule does about as well → satisfice."),
         ("Specialty, independent, foreign", "Picked 2 of 39 specialty-label winners and 0 of 7 non-US winners. A blind spot → protected review lane."),
         ("Expensive late sequels", "2023's costliest misses: Fast X (0.43×), The Marvels (0.31×), Indiana Jones 5 (0.59×)."),
         ("Cheap breakouts", "Missed Get Out, Sound of Freedom, Talk to Me, Pearl: originals from small distributors.")]
for i, (h, d) in enumerate(items):
    x, y = 0.6 + (i % 2) * 6.15, 1.6 + (i // 2) * 2.45
    box(s, x, y, 5.95, 2.1, name=f"Slice {i+1}")
    badge(s, x + 0.3, y + 0.3, str(i + 1), color=RED if i < 2 else GOLD)
    text(s, x + 1.05, y + 0.3, 4.6, 0.5, h, size=20, font=HEAD, bold=True)
    text(s, x + 1.05, y + 0.9, 4.6, 1.1, d, size=16)
footer(s, "2016–19 unless noted. Source: Sorensen-A10 §7 (studio-only), §8b (groups), A10-master §5 (misses).")
notes(s, "[4:45-5:45] We looked hard for where it fails. First, among major-studio releases alone, a simple rule relearned on studio films does about as well; that's why studio-only use is satisfice. Second, the blind spot: it picked only 2 of 39 specialty-label winners and none of the 7 non-US winners. Third, it leans on sequel plus major studio, and in 2023 that failed for 200-million-dollar films like Fast X and The Marvels. Fourth, it misses cheap breakouts like Get Out and Sound of Freedom. The policy on the next slide is built around these limits.")

# 7 ---------- Policy and controls ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "How it would run: controls first")
rows = [("Policy", "Top 20% by rank each year go first; every film still gets standard review"),
        ("Review lane", "Top 20% of specialty/independent and of foreign films also get a look: ≈ 21 extra films a year, 43% of them won"),
        ("People", "The owner monitors and can stop it; analysts see rank and drivers, make every call, log overrides"),
        ("Never", "An automatic reject, or any score or ranking of named people"),
        ("Stop rule", "Under +5 pts over the rule across two straight years, or calibration off by > 10 pts after refit"),
        ("Fallback", "The genre × budget rule in a spreadsheet, or standard review for every film")]
for i, (h, d) in enumerate(rows):
    y = 1.5 + i * 0.88
    box(s, 0.6, y, 12.1, 0.76, fill=CARD if i % 2 == 0 else WHITE, name=f"Policy row {i+1}")
    text(s, 0.9, y + 0.1, 2.3, 0.56, h, size=17, font=HEAD, bold=True, color=TEAL, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 3.3, y + 0.1, 9.2, 0.56, d, size=15, anchor=MSO_ANCHOR.MIDDLE)
footer(s, "Launch Contract (textbook Table 13.2) and impact assessment (Table 15.2): report Appendix E; Sorensen-A10 §8d–8e.")
notes(s, "[5:45-7:00] Here's how it would run. The top 20 percent by rank go first, and every film still gets its normal review. Because of the blind spot, the top 20 percent of specialty and of foreign films get their own look too; on past data that's about 21 extra films a year, and 43 percent of them were winners. People stay in charge: analysts see each film's rank and why, make every call, and log when they disagree. It never rejects a film and never scores named people. We stop or redirect if it fails to beat the rule by 5 points over two years, or if its calibration drifts more than 10 points after a refit. And the fallback is simple: the rule in a spreadsheet.")

# 8 ---------- Value ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "Value: what one changed pick must be worth")
text(s, 0.6, 1.55, 4.6, 1.2, "4.4", size=88, font=HEAD, bold=True, color=TEAL)
text(s, 0.6, 3.0, 4.4, 1.6, ["more winners in the top 20% per 100 films scored, replacing losers", "95% CI 2.9 to 6.0 (2016–19); 4.6 in 2020–23"], size=16, color=INK)
cd = CategoryChartData(); cd.categories = ["Every pick acted on", "Half", "One in four", "One in ten"]
cd.add_series("Base (d = 4.4)", (0.23, 0.45, 0.90, 2.25)); cd.add_series("Downside (d = 2.9)", (0.34, 0.68, 1.37, 3.42))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(5.4), Inches(1.45), Inches(7.3), Inches(5.2), cd)
ch = gf.chart; ch.has_title = True; ch.chart_title.text_frame.text = "Break-even: one changed pick must be worth this × yearly running cost per 100 films"
tr = ch.chart_title.text_frame.paragraphs[0].runs[0]; tr.font.size = Pt(13); tr.font.bold = True; tr.font.name = BODY; tr.font.color.rgb = rgb(INK)
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12); ch.legend.font.color.rgb = rgb(MUTED)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 4; va.major_gridlines.format.line.color.rgb = rgb("E3E5EA")
va.tick_labels.font.size = Pt(11); va.tick_labels.font.color.rgb = rgb(MUTED); va.tick_labels.number_format = '0.0"×"'; va.tick_labels.number_format_is_linked = False; va.format.line.fill.background()
ch.category_axis.tick_labels.font.size = Pt(12); ch.category_axis.format.line.color.rgb = rgb("C9CCD3")
pl = ch.plots[0]; pl.gap_width = 60; pl.has_data_labels = True
pl.data_labels.number_format = '0.00"×"'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.data_labels.font.size = Pt(12); pl.data_labels.font.bold = True
for se, c in zip(pl.series, [TEAL, GOLD]): se.format.fill.solid(); se.format.fill.fore_color.rgb = rgb(c)
footer(s, "No invented dollars: the owner enters films scored, act-on rate, swap value and cost in the notebook's fill-in cell. Source: Sorensen-A10 §9.")
notes(s, "[7:00-8:00] Value. For every 100 films scored, the screen puts about 4.4 more winners into the top group than the rule does, each replacing a loser. We don't invent dollar figures. The chart shows break-even: if every changed pick changes a deal, one changed pick only has to be worth about a quarter of the yearly running cost per 100 films. Even if only one in ten is acted on, it needs to be worth about 2.25 times. With a median film budget of about 20 million dollars, swapping one loser for one winner is plausibly worth far more than an analyst's time. But two numbers, how often a tag changes a deal and what one swap is worth, can only come from a pilot. That's why we ask for a pilot, not a launch.")

# 9 ---------- Why you can trust the numbers ----------
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
title(s, "Why you can trust the numbers")
facts = [("4,941", "US theatrical films, 2000–23, from six joined sources; nothing deleted, every exclusion recorded"),
         ("0 of 50", "hand-checked title matches were wrong in the key data join"),
         ("5 of 5", "decision numbers rebuilt with independent code; this found an 18-film pipeline error, now fixed and rerun"),
         ("1", "material AI error caught: a vote-count filter that quietly removed flops, fixed before modeling")]
for i, (big, d) in enumerate(facts):
    x, y = 0.6 + (i % 2) * 6.15, 1.6 + (i // 2) * 2.55
    box(s, x, y, 5.95, 2.3, name=f"Trust {i+1}")
    text(s, x + 0.35, y + 0.25, 5.3, 0.9, big, size=40, font=HEAD, bold=True, color=TEAL)
    text(s, x + 0.35, y + 1.2, 5.3, 1.0, d, size=15)
footer(s, "Report Appendices B–D and F; Sorensen-A10 §4d, §11, §12. Limits: public data only; insiders know scripts, cast and marketing plans.")
notes(s, "[8:00-8:45] Why trust these numbers? The data covers 4,941 films from six joined sources, and nothing was silently dropped. Matt hand-checked 50 title matches in the key join and found none wrong. We rebuilt the five numbers that drive this decision with separate code; that check found an 18-film pipeline error, which Tanner fixed, and every number you've seen is from the rerun. And we caught a material AI error early: a filter on vote counts would have quietly removed the flops the screen exists to find. The honest limit: this is public data, and insiders know scripts, cast and marketing plans we can't see.")

# 10 ---------- Ask and next steps (dark) ----------
s = prs.slides.add_slide(BLANK); bg(s, DARK)
title(s, "Decision requested today", dark=True)
asks = [("Approve", "a one-year shadow pilot on the broad slate: score every film, change no decisions, record what the tag would have changed"),
        ("Use", "the genre × budget rule for studio-only slates"),
        ("Drop", "the director-premium claim")]
for i, (h, d) in enumerate(asks):
    y = 1.65 + i * 1.05
    badge(s, 0.7, y, str(i + 1), color=GOLD)
    text(s, 1.5, y + 0.02, 11.0, 0.9, [[(h + " ", {"bold": True, "color": GOLD, "size": 20}), (d, {"size": 18, "color": WHITE})]], size=18, color=WHITE)
text(s, 0.7, 5.0, 11.9, 1.6, [[("Would reopen the decision: ", {"bold": True, "color": GOLD})],
                               "the pilot's act-on rate and swap value · marketing, script or cast data · profit instead of gross box office · two years under the bar · streaming-first releases becoming the norm"],
     size=16, color="C9CCD3")
footer(s, "Full evidence: report (A10_Report_Sorensen_Edwards.docx) and notebooks A10-master, Sorensen-A10, Edwards-A10.", dark=True)
notes(s, "[8:45-9:30] So, three decisions today. Approve a one-year shadow pilot on the broad slate: we score every film, change no decisions, and record what the tag would have changed and what happened. Use the simple rule for studio-only slates. And drop the director-premium claim. What would make us revisit: the pilot's numbers on how often tags change deals and what a swap is worth, new studio-controlled data like marketing spend or script coverage, profit rather than gross, two years below the bar, or streaming-first releases becoming the norm. Thank you; we're happy to take questions.")

prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
