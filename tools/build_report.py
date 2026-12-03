"""Build the A10 final report (.docx). Content is drawn from A10-master.ipynb §1-5 and Sorensen-A10.ipynb §5-14
(4,941-film population, rerun 2026-12-03). Usage: python build_report.py <out.docx> <prep_log.csv>"""
import csv
import re
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT, PREP = sys.argv[1], sys.argv[2]
doc = Document()

# ---------- page and styles ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Inches(1))

st = doc.styles
st["Normal"].font.name = "Calibri"
st["Normal"].font.size = Pt(11)
st["Normal"].paragraph_format.space_after = Pt(4)
st["Normal"].paragraph_format.line_spacing = 1.05
for name, size, before, after in (("Title", 20, 0, 4), ("Heading 1", 14, 12, 4), ("Heading 2", 12, 8, 3)):
    s = st[name]
    s.font.name, s.font.size, s.font.bold = "Calibri", Pt(size), True
    s.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    s.paragraph_format.space_before, s.paragraph_format.space_after = Pt(before), Pt(after)
    s.paragraph_format.keep_with_next = True
    rpr = s.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts"); rpr.append(fonts)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        fonts.set(qn(a), "Calibri")

TOKEN = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)")


def runs(par, text, size=None):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*"):
            r = par.add_run(part[1:-1]); r.italic = True
        elif part.startswith("`"):
            r = par.add_run(part[1:-1]); r.font.name = "Consolas"
        else:
            r = par.add_run(part)
        if size:
            r.font.size = Pt(size)
    return par


def H1(t): doc.add_heading(t, level=1)
def H2(t): doc.add_heading(t, level=2)
def P(t, size=None): return runs(doc.add_paragraph(), t, size)


def B(t, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(2)
    return runs(p, t)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def T(rows, widths, size=9, header=True, caption=None):
    if caption:
        cp = runs(doc.add_paragraph(), caption, 9.5)
        cp.paragraph_format.keep_with_next = True
        cp.paragraph_format.space_after = Pt(2)
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Inches(widths[j])
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            c.paragraphs[0].paragraph_format.line_spacing = 1.0
            txt = str(val)
            runs(c.paragraphs[0], f"**{txt}**" if (header and i == 0 and not txt.startswith("**")) else txt, size)
            if header and i == 0:
                shade(c, "DCE6F0")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def FIG(path, caption, width=5.0):
    doc.add_picture(path, width=Inches(width))
    doc.paragraphs[-1].alignment = 1
    cp = runs(doc.add_paragraph(), caption, 9.5)
    cp.paragraph_format.space_after = Pt(6)


def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# ================= TITLE =================
doc.add_heading("Picking Likely Winners Before Release: A Screen for US Theatrical Films", level=0)
P("**EMBA 560, Assignment A10 (team project).** Submitted December 4, 2026.")
P("**Team:** Matt Sorensen, Project Lead · Tanner Edwards, Data Scientist · Executive Sponsors: Tyler Allison, Collett Carter, Cameron Jefferies, Marcus Lucena.", 10)
P("**Decision owner (stand-in role):** Head of Acquisitions at a film co-financier. No real stakeholder was interviewed; the report says so wherever it matters.", 10)
P("**Evidence:** `A10-master.ipynb` (§1–5), `Sorensen-A10.ipynb` (§5–16), `Edwards-A10.ipynb`; every number below is traced to a notebook cell in Appendix K. All results use the final 4,941-film population (rerun December 3, 2026).", 10)

# ================= 1 =================
H1("1. Executive disposition and decision request")
P("**We ask the Head of Acquisitions to approve a one-year shadow pilot** of a pre-release screen that ranks each year's incoming US theatrical films by their chance of being a **winner** (US box office at least 1.25 times the production budget) and puts the **top 20%** at the front of the review queue. In the pilot the screen changes no decisions: the team scores every film, records which reviews the tag would have changed, and measures what those changes are worth.")
P("**Three dispositions, by use:**")
B("**Broad slate (studio, specialty and foreign films together): PILOT.** On the sealed 2016–19 test, the screen's top 20% caught **44.4% of all winners**, against **32.0%** for the best simple rule (genre × budget tier): **+12.4 points, 95% CI +8.1 to +16.9**, which clears the contract's bar of +5 points with a CI above zero. **79.5%** of its picks won (rule: 57.3%; random: 36%). It held through the COVID years (2020–23: +17.3 points).")
B("**Studio-only slate (Major and Mini-major releases): SATISFICE** with the simple genre × budget rule relearned on studio films. There the model adds only +1.4 points (CI −2.3 to +6.1), so the rule gives about the same picks for less cost.")
B("**Director track record (the contract's focal factor): STOP the claim.** Removing it does not lower the screen's capture (stop condition S2 triggered). We report it as a null finding.")
T([
    ["CRISP-DM phase", "Where in this report", "Textbook tools used"],
    ["1. Business Understanding", "§2; Appendix A", "Problem scan; Project Purpose Contract with red-team, stop conditions and dated amendments (Ch 2, 5)"],
    ["2. Data Understanding", "§3.1–3.2; Appendices B, G, H", "Data Receipt, univariate profile, join hand-check, readiness gate (Ch 6, §17.10)"],
    ["3. Data Preparation", "§3.3; Appendices C, I", "Data Preparation Log with reconciliation and reversal paths; features with a time-order check (Ch 7, 9)"],
    ["4. Modeling", "§4.1, §4.3", "Baselines first; classification (winner yes/no: five model types, logistic regression with odds ratios) and regression (log US multiple) (Ch 11, 12)"],
    ["5. Evaluation", "§4.2–4.5, §6; Appendices D, J", "Sealed test, stress test, sensitivity, failure slices, independent rebuild, break-even, stop logic (Ch 12, 14, 16)"],
    ["6. Deployment", "§5; Appendix E", "Launch Contract, impact assessment, monitoring, fallback (Ch 13, 15)"],
], [1.6, 1.6, 3.3], caption="**How the report covers the six CRISP-DM phases.**")
P("**What the owner must accept:** the screen ranks, it does not forecast (its chances ran 17 points high in 2020–23); it rarely surfaces winners from specialty, independent and foreign films, so the policy adds a protected review lane for them; and its value depends on two numbers only a pilot can measure: how often a tag changes a deal, and what one changed pick is worth. The screen never approves, rejects or prices a film on its own.")

# ================= 2 =================
H1("2. Business problem, objectives and value logic (CRISP-DM 1: Business Understanding)")
P("**The decision.** A co-financier's acquisitions team sees more projects than it can review deeply. Before release, once the studio has set the plan (budget, distributor, rating, release date), the team decides where scarce review time goes. The screen supports that choice only; it never replaces the reviewer. The full Purpose Contract and its dated amendments are in Appendix A.")
T([
    ["Field", "Contract (frozen 2026-11-17, as amended A1–A9)"],
    ["Owner / action", "Head of Acquisitions (stand-in). Each year the 20% of films most likely to be winners get priority review; every film still gets standard review (A9)."],
    ["Unit, timing, inputs", "One feature film before release. Inputs: only what the studio controls before release (A6): budget, distributor, MPAA rating, release date, runtime, genre, origin, sequel status, earlier-film track records."],
    ["Population", "Films released in US theaters 2000–2023, budget ≥ $1M, with US box office, after cleaning rules (A7): 4,941 films. Train 2000–15 (3,714), test 2016–19 (856), stress 2020–23 (371, reported separately, A5)."],
    ["Label", "Winner = US box office ≥ 1.25 × budget (A7, A9), about the industry rule of thumb of 2.5× worldwide. A convention, rerun at 1× and 1.5×."],
    ["Baseline and bar", "(a) random 20%; (b) genre × budget-tier rule learned on training years. Beat (b) by ≥ 5 points of winners caught in the top 20%, bootstrap 95% CI above 0."],
    ["Claim", "Predictive, with an explanatory layer (odds ratios). No causal claim."],
    ["Stop conditions", "S1 bar missed → satisfice with the rule; S2 director record adds < 2 pts → drop the director claim; S3 > 10% wrong joins → drop the join; S4 missing outcomes skew → restrict the claim."],
], [1.4, 5.1], caption="**Table 1. Purpose Contract in brief** (full text: Appendix A).")
P("**Objectives and success criteria.** *Business objective:* put more of each year's eventual winners at the front of the review queue without adding review capacity. *Analytics objective:* rank films by their chance of being a winner using only information the studio controls before release. *Success criteria, fixed before the test was opened:* (1) beat the genre × budget rule by at least 5 points of winners caught in the top 20%, with a 95% CI above zero (S1); (2) calibration acceptable on the test films; (3) on the 2020–23 stress years, capture not below the rule. Meeting all three moves the screen to a pilot (contract); a pilot then has to show the screen pays back its running cost (§6).")
P("**Baseline and value logic.** The number of picks is fixed (20% of each year's films), so every extra winner the screen picks replaces a loser the rule would have picked: one **corrected pick**. Value per year = films scored (N) × corrected picks per film (d, measured) × share of corrected picks that change a deal (r) × net value of one changed pick (U), minus running cost. Only *d* can be measured from public data; *N*, *r*, *U* and cost are blanks the owner fills in, and we report break-even values instead of invented dollars (§6).")
P("**How the question changed, on the record.** Frozen on November 17 as a money-loser screen at the financing stage, the contract was amended with dates and reasons: decision time *before release* (A6), label on US box office because 618 \"worldwide\" figures were US-only (A7), and a winner framing chosen on training data only (A9). Draft A8 was not adopted; the rival director-premium framing is answered by S2 (Appendix A).")

# ================= 3 =================
H1("3. Data fitness and preparation (CRISP-DM 2–3: Data Understanding, Data Preparation)")
H2("3.1 Data Receipt")
T([
    ["Source", "Size", "What it adds", "Rights"],
    ["TMDB (Kaggle, accessed 2026-11-17)", "1,538,765 titles", "Base table: budget, revenue, genres, runtime, companies, countries, language", "ODC-By 1.0"],
    ["The Numbers (Kaggle scrape)", "≈ 6.6k films", "Budget, US and worldwide box office, MPAA, source material, franchise", "Not recorded"],
    ["Box Office Mojo (GitHub scrape)", "≈ 7.2k titles", "Daily US box office, distributor", "Not recorded"],
    ["Rotten Tomatoes (two Kaggle sets)", "143,258 films; 1.44M reviews", "Director, writer, distributor, rating; critic reviews (description only)", "CC0 (andrezaza); not recorded (second set)"],
    ["Wikidata snapshots (committed)", "2,570 and 6,486 films", "Budgets; director, writer, runtime, \"based on\"", "CC0"],
], [1.75, 1.1, 2.65, 1.0], caption="**Table 2. Sources** (details, links and fingerprints: Appendix B).")
P("**Collection:** TMDB values are entered by volunteer editors, not audited financials; The Numbers and Box Office Mojo figures come from web scrapes of those sites; Wikidata is crowd-edited, so its query results were saved as dated snapshots; no data was collected from people. **Grain:** one row per film (`film_uid`), assembled by `00_build_dataset.ipynb`. **Sensitive fields:** none about private individuals; director and writer names are personal names, so results are reported only at the feature level, never as rankings of people. **Limitation:** licenses for three scraped sources were not recorded; the data is used for coursework only.")
P("**Fitness disposition: GO, narrowed** (readiness gate, Appendix G). The title + year + runtime join between TMDB and Rotten Tomatoes was hand-checked: **0 of 50 random pairs wrong** (95% CI 0–7%), so stop condition S3 did not trigger. The narrowing comes from S4: the 925 usable films with no US box office are mostly foreign and small releases (54% non-English; median worldwide return **0.49×** vs **1.67×** for the population). They skew toward losers, so the claim is restricted to films released in US theaters, which is what A7 does.")
H2("3.2 What the data showed (training years only)")
B("**The label:** 33.0% of population films are winners at 1.25× (40.1% at 1×, 27.4% at 1.5×). Return is very skewed; the median training film earns back 0.71× its budget in US theaters.")
B("**Strongest single signals:** distributor group (majors ≈ 1.2× median return vs specialty labels 0.02–0.3×), MPAA rating (G 1.31× → R 0.56× → NR 0.05×), origin (US-only 1.02× vs non-US 0.11×), sequel status, and company track record. **Budget is curved:** films under $10M usually lose in US theaters; above $10M the median is flat near 0.8–1.0×.")
B("**Blanks are not random:** coverage depends on budget (MPAA rating is blank for 46% of $1–5M films vs 7% of $60M+). A blank marks a film nobody documented, usually because it flopped, so blanks would leak the outcome (§4.4).")
T([
    ["Evidence (type)", "What it showed (training years unless noted)", "Consequence for the next phase"],
    ["Label (univariate)", "33.0% winners at 1.25× (40.1% at 1×, 27.4% at 1.5×); US multiple very skewed, median 0.71×", "Predict the yes/no label; model the return on a log scale (§4.3); rerun at 1× and 1.5×"],
    ["Budget (univariate, bivariate)", "Median about $15M, tail past $400M; under $10M median return ≈ 0.25×, flat 0.8–1.0× above", "Log budget with a curve; budget tiers in the baseline"],
    ["Distributor, rating, origin vs return (bivariate)", "Majors ≈ 1.2× vs specialty 0.02–0.3×; G 1.31× → R 0.56× → NR 0.05×; US-only 1.02× vs non-US 0.11×", "Kept as inputs; later checked as groups (blind spot, §4.5)"],
    ["Sequel (bivariate, after period and budget)", "3.25× the odds of winning", "Sequel feature with a time-order rule (earlier installment already released)"],
    ["People and companies (counts)", "Most directors, writers and companies appear in one film", "Track records from earlier films, not names; no rankings of people"],
    ["Missing coverage (by budget tier)", "MPAA blank for 46% of $1–5M films vs 7% of $60M+; creative type 63% vs 9%", "Blanks treated as a leak risk: flagged, kept out of the model (§4.4)"],
    ["Quality checks", "930 TMDB-only junk entries; 618 \"worldwide\" grosses that were US-only; 119 budget typos", "Exclusion rules; label on US box office (A7); budget repair"],
    ["Trend (all years, description)", "Median return 0.84× (2000–05) → ≈ 0.65× (2006–15) → 0.76× (2016–19) → 0.59× (COVID)", "Time-based splits; COVID years as a separate stress test (A5)"],
], [1.5, 2.6, 2.4], size=8.5, caption="**Table 3. What exploration found and what it changed** (A10-master §2c–2g; Sorensen §3, §16). All 12 predictors are profiled in Appendix H.")
H2("3.3 Preparation and its consequences")
P("All cleaning runs in the shared pipeline (`00_build` → `01_clean`); raw files are read-only and **no row is deleted**: excluded films keep an `exclude_reason`. The full Data Preparation Log (15 rules in the textbook's format, with subgroup effects and reversal paths) is Appendix C.")
T([
    ["Step", "Films", "What happens"],
    ["Usable films", "6,852", "2000–23, budget ≥ $1M (after budget repair), revenue > 0"],
    ["Exclusion rules", "− 986", "Junk TMDB-only entries (930), TV series and shorts, re-release editions, budget typos, copied values"],
    ["No US box office (A7)", "− 925", "Can't be labeled; the claim excludes them (S4)"],
    ["**Population**", "**4,941**", "**3,714 train / 856 test / 371 stress; 33.0% winners**"],
], [1.7, 0.8, 4.0], caption="**Table 4. Row reconciliation** (master §3d; Sorensen §13a).")
B("**Information loss and variable roles:** 1,911 of 6,852 usable films (28%) are outside the model population: 986 by exclusion rules (mostly TMDB-only junk) and 925 with no US box office (mostly foreign and small releases, so the claim excludes them). Every column carries a recorded role in `films_clean_columns.csv` (key, population, label, model input, provenance, description only, source detail); only `input` columns and budget may enter a model.")
B("**Budget repair:** where TMDB's budget differs from The Numbers or Wikidata by more than 2× (119 usable films; *Awake* $86M vs $8.6M), the outside value is used. Our own Appendix D check found that the repair ran *after* the $1M floor, leaving 18 films on the wrong side; the pipeline was fixed (population 4,933 → 4,941) and every number rerun. No conclusion changed.")
B("**Fills:** director, writer and runtime from Wikidata (96–97% agreement where both exist); blank MPAA rating → NR; blank country → country of the language; blank franchise → none. Each fill keeps a `_missing` flag and a `_src` column, so it can be reversed.")
B("**Feature engineering (12 inputs, all known before release):** budget on a log scale with a curve; primary genre; MPAA rating; distributor group (Major / Mini-major / Specialty / Other) and whether a major or a label it owned is among the producers; origin (US only / US co-production / non-US); sequel (an earlier franchise film already released, or an installment number in the title); runtime; release weekday; the production company's and the director's track records (number of earlier films and the share that were winners, **earlier films only**); and rating-overlap competition (films in the same or a neighboring rating opening within six weeks, from release dates and ratings, never their box office). Full record, with evidence and the features dropped: Appendix I.")
B("**Leakage controls:** box office, reviews, scores, votes and popularity are never inputs (A6); track records use earlier films only; blank categories are merged so the model cannot use \"undocumented\" as a signal.")

# ================= 4 =================
H1("4. Models, evaluation and failure slices (CRISP-DM 4–5: Modeling, Evaluation)")
H2("4.1 Path fit and model choice")
P("The path is **predictive**: the owner needs a ranking of films, not an estimate of what any input causes. Following the textbook's \"simplest adequate method\", the team compared five model types on the same pre-release features with 5-fold cross-validation **inside the training years only**; the 2016–19 test was opened once, after the model was locked.")
T([
    ["Model (5-fold CV, 3,714 training films)", "AUC (95% range)", "Winners caught @20%", "Picks that won"],
    ["Random 20%", "0.50", "20%", "33%"],
    ["Baseline (b): genre × budget tier", "0.609 (0.589–0.629)", "29.2%", "48.2%"],
    ["Five model types, candidate features", "0.708–0.775", "32.3–39.1%", "53.3–64.5%"],
    ["**Final logistic regression, 12 features**", "**0.774 (0.759–0.789)**", "**39.3%**", "**64.9%**"],
    ["XGBoost challenger, same features", "0.763 (0.748–0.779)", "37.5%", "61.9%"],
], [2.6, 1.5, 1.3, 1.1], caption="**Table 5. Model comparison in the training years** (master §4c, §4f).")
P("Logistic regression, XGBoost, gradient boosting and random forest are statistically tied; **logistic regression was chosen** because it is as accurate, its probabilities are best calibrated (lowest log loss) and every effect can be stated as odds. Features were chosen by likelihood-ratio tests and AIC on training data: release month, writer track record, original language and source group were dropped; **12 features remain**, all with p ≤ 0.002 (McFadden pseudo-R² 0.197). The fit rests on **3,714 training films and 1,226 winners**: about 310 films per feature and **33 winners per estimated term** (37 terms after categories are expanded), above the usual guideline of 20 per predictor.")
P("**Explanatory layer (association, not cause):** holding the rest fixed, the odds of a winner are higher for horror (2.7×), G rating (2.2×), sequels (1.34× per standard deviation), a strong production-company record (1.29×) and a major or major-owned producer (1.36×), and lower for R rating (0.58×), non-US origin (0.45×), specialty (0.35×) and other distributors (0.30×), and unrated films (0.06×). Once distributor and rating are known, a **bigger budget lowers the odds** (0.43× per SD): big budgets look good alone only because they come with majors and sequels.")
H2("4.2 The sealed test and the COVID stress test")
T([
    ["Top 20% each year", "Films", "Winner rate", "Winners caught: rule → model", "Picks that won: rule → model", "AUC: rule → model"],
    ["**2016–19 test (main)**", "856", "36%", "32.0% → **44.4%**", "57.3% → **79.5%**", "0.618 → **0.829**"],
    ["2016–19, XGBoost challenger", "856", "36%", "32.0% → 44.4%", "57.3% → 79.5%", "0.618 → 0.824"],
    ["2020–21 (closures)", "167", "17%", "31.0% → **55.2%**", "27.3% → **48.5%**", "0.584 → **0.782**"],
    ["2022–23 (recovery)", "204", "34%", "26.1% → **40.6%**", "43.9% → **68.3%**", "0.567 → **0.770**"],
    ["2020–23 (all stress)", "371", "26%", "27.6% → **44.9%**", "36.5% → **59.5%**", "0.588 → **0.770**"],
], [1.45, 0.5, 0.7, 1.3, 1.3, 1.05], caption="**Table 6. Results on unseen years, frozen model** (master §5a–5b; Sorensen §5).")
FIG("report/figures/fig1_winners_caught.png", "**Figure 1. Share of all winners caught in the top 20% each year**, 2016–19 test (856 films) and 2020–23 stress years (371 films); frozen model trained on 2000–15. Source: A10-master §5a–5b.")
B("**Both models clear the bar:** the XGBoost challenger, built on the same features, ties the logistic regression on the test (44.4% of winners, AUC 0.824 vs 0.829; gain +12.4, CI +7.8 to +16.4). Logistic regression stays the main model because it is simpler and explainable at no cost in accuracy.")
B("**Evidence standard met:** +12.4 points of winners caught (95% CI +8.1 to +16.9; bootstrap, 2,000 resamples), and the model beat the rule in every test year (recall 38–51% vs 29–35%). The best possible recall at 20% capacity is 56%.")
B("**Calibration on the test is good** (mean predicted chance 34.9% vs actual 35.7%; each fifth within 7.3 points). **In 2020–23 it is not:** the model predicted 43% against an actual 26%. The ranking survived (+17.3 points, CI +9.1 to +27.7) but the probabilities did not, so the policy uses rank only and recalibrates yearly.")
H2("4.3 Regression model: predicting the return itself (Sorensen §15)")
P("The winner label is a cut of a number, the **US multiple** (US box office ÷ budget). A second model predicts that number directly: a linear regression (light ridge regularization) for the **log of the US multiple**, with the same 12 pre-release features and preparation as the classifier, trained on 2000–15 and scored once on 2016–19. Its specification was written and committed before it was run; because the test years had already been opened for the classifier, it is reported as a second model for the same problem, not a replacement.")
T([
    ["Out of sample, log US multiple", "Average error (MAE, log)", "R²", "Typical miss (× actual)"],
    ["**Regression model, 2016–19 test**", "**1.21**", "**0.38**", "**2.5×**"],
    ["Genre × budget-tier average (r-b)", "1.48", "0.04", "3.2×"],
    ["Overall average (r-a)", "1.57", "−0.01", "3.6×"],
    ["Regression model, 5-fold CV 2000–15", "1.18", "0.38", "2.3×"],
    ["Regression model, 2020–23 stress (r-b: 1.33, 0.03)", "1.30", "0.24", "3.0×"],
], [2.9, 1.4, 0.8, 1.4], caption="**Table 7. Regression for the return** (Sorensen §15a).")
B("**It beats both baselines:** it explains 38% of the variation in (log) return against 4% for the genre × budget rule, and cuts the average error by 0.28 log units (95% CI +0.20 to +0.35); cross-validation agrees. Its top fifth was predicted at a median 2.24× budget and earned 2.11×.")
B("**Single-film predictions stay rough:** a typical film lands about 2.5 times above or below its prediction, because reviews, word of mouth and opening-weekend competition are not known before release. In 2020–23 its predictions, like the classifier's chances, ran high.")
B("**For the review-queue decision, the classifier is better:** taking the top 20% each year by predicted multiple catches **40.5%** of 2016–19 winners (72.5% of picks won), against **44.4%** for the classifier and 32.0% for the rule; the two agree on 139 of 171 picks. The classifier sets the queue; the regression adds a plain-units estimate (\"about 2× budget, give or take a factor of 2.5\") for reviewers to read beside the rank.")
H2("4.4 Sensitivity checks (Sorensen §6)")
B("**Label line:** the gain holds at 1× (+9.0, CI +5.4 to +13.2) and 1.5× (+11.9, CI +8.1 to +18.7) on the test. It is weakest at 1× in 2020–23 (+5.6, CI −1.7 to +14.4): disclosed.")
B("**Blank-data leak:** adding the `_missing` flags would raise cross-validated AUC by +0.037 and recall by 3.6 points, for the wrong reason (undocumented films are flops). The final model excludes them.")
B("**What carries the model** (drop-one ablation, training years): budget, distributor group, MPAA rating, sequel and company track record. Director track record adds 0.001 AUC.")
H2("4.5 Failure slices: where the screen does not help")
T([
    ["Slice (2016–19 unless noted)", "Result", "Reading"],
    ["Studio releases only (442 films), model vs rule relearned on studio films (b-sub)", "34.3% vs 32.9% of winners; **+1.4 pts (CI −2.3 to +6.1)**", "Among wide studio releases a simple rule does about as well → satisfice for that use"],
    ["Specialty-label winners", "**2 of 39** picked (rule: 18%)", "Blind spot; group review lane added (§5)"],
    ["Non-US winners / US co-production winners", "**0 of 7** / 17% picked (rule: 29% / 27%)", "Same blind spot"],
    ["Within budget tiers", "+7.7 to +15.5 pts in every tier", "Not just sorting by size"],
    ["2023 tentpoles", "*Fast X* 0.43×, *Indiana Jones 5* 0.59×, *The Marvels* 0.31×", "\"Sequel + major\" failed for $200M+ films"],
    ["Missed breakouts", "*Get Out*, *Sound of Freedom*, *Talk to Me*, *Pearl*", "Cheap originals and small distributors"],
], [2.4, 2.1, 2.0], caption="**Table 8. Failure slices** (Sorensen §7, §8b; master §5).")
H2("4.6 Verification, limitations and claim boundary")
P("**Independent rebuild (Appendix D):** five decision-driving numbers were recalculated with new code written from the definitions: the population and label (D1, 0 differences after the pipeline fix it found), the rule's 32.0% (D2), the model's 44.4% and +12.4 points (D3), the CI (D4: +7.8 to +17.3 with a new seed), and a refit in a different library (D5: AUC 0.827, 157 of 171 picks shared). **D6 checked 10 random test films against outside sources:** no label flips, two value errors that don't change a label (Matt confirmed three values by hand).")
P("**Alternative explanations checked:** *easy calls* (small and foreign films rarely win): the edge shrinks among studio releases, disclosed as satisfice (§4.5); *sorting by budget*: the model wins inside every budget tier; *the choice of 1.25×*: the gain holds at 1× and 1.5×; *a data leak*: blank-data flags and post-release fields kept out, leak sized at +0.037 AUC; *a lucky test or one library*: cross-validation, the stress years, a new-seed bootstrap and a refit in a second library all agree (Appendix D).")
P("**Limitations the owner should weigh:**")
B("**Selection bias:** the data holds only films that were finished, released in US theaters and had their box office recorded; abandoned projects and streaming-only releases are absent, so results apply only to films that will reach theaters.")
B("**Box office is not profit:** the label uses US theatrical gross; it ignores the theater's share, marketing costs and worldwide, home-video and streaming revenue. 1.25× is a convention, and §4.4 shows the edge holds from 1× to 1.5×.")
B("**Recorded, not planned, inputs:** budgets and runtimes are final figures, which can drift during production; track records count only films in our data (2000 onward).")
B("**Public data only, stand-in owner:** insiders know scripts, cast, test screenings and marketing plans we cannot see, and no real acquisitions head was interviewed. Three data sources' licenses were not recorded.")
B("**Small samples where it matters most:** the stress years and the group slices rest on few picks (74 picks in 2020–23; 39 specialty winners), so their intervals are wide.")
P("**Claim boundary:** the screen ranks US theatrical films with budgets of at least $1M by their chance of reaching 1.25× budget in US box office, using only studio-controlled pre-release information. It says nothing about profit, streaming, films under $1M, or what *causes* success, and nothing about named people.")

# ================= 5 =================
H1("5. Policy, workflow, controls and fallback (CRISP-DM 6: Deployment and responsible use)")
P("The full Launch Contract (textbook Table 13.2) and impact assessment (Table 15.2) are in Appendix E.")
B("**Policy:** each year, rank the slate; the **top 20%** are tagged \"likely winner\" and reviewed first. Ties are broken in a fixed, documented order. Use the **rank, not the predicted chance**.")
B("**Group review lane:** the top 20% of specialty/independent films and, separately, of foreign and co-produced films also get a priority look. On 2016–19 this adds **about 21 films a year** to about 43 picks; 36 of the 84 extra films won (43%), and the share of these groups' winners given a priority look rises from 24 of 137 to 60 of 137. Matt chose to keep the lane at 20% despite the added work, because the screen still leaves a lot of uncertainty.")
B("**Workflow and owner:** the Head of Acquisitions owns use, monitoring and stopping. Analysts see each film's rank and its main drivers, make every final call, and log overrides without penalty.")
B("**Monitoring (yearly, once US box office is final):** share of picks that won; recall vs the rule and vs the studio-only rule; calibration gap; input drift (majors, sequels, median budget); the group check; the override log.")
B("**Stop rule:** stop or redirect if, over two straight years combined, the screen catches fewer than 5 points more winners than the rule, or if the calibration gap stays above 10 points after recalibration. Any single year below the rule triggers an owner review. Results arrive about a year after scoring.")
B("**Fallback:** the genre × budget rule (a spreadsheet) or plain standard review for every film.")
B("**Responsible use:** never an automatic reject; no scores or rankings of named people; contestable (any project can be re-reviewed). The most serious harm, overlooking independent and foreign projects, is likely, moderate, detectable and reversible, and gets the strongest control (the lane).")

# ================= 6 =================
H1("6. Value, sensitivity and stopping justification")
T([
    ["Measured effect at the same 20% capacity", "Films", "Extra winners in picks", "Corrected picks per 100 films (95% CI)"],
    ["2016–19 test, model vs rule (b)", "856", "38", "**4.4** (2.9 to 6.0)"],
    ["2020–23 stress, model vs rule (b)", "371", "17", "4.6 (2.2 to 7.0)"],
    ["2016–19 studio releases, model vs studio rule (b-sub)", "442", "3", "0.7 (−1.1 to +2.9)"],
], [2.9, 0.6, 1.2, 1.8], caption="**Table 9. Corrected-decision rate d** (Sorensen §9).")
T([
    ["Break-even: one corrected pick must be worth at least this multiple of the yearly running cost per 100 films scored", "r = 100%", "r = 50%", "r = 25%", "r = 10%"],
    ["Base (d = 4.4)", "0.23×", "0.45×", "0.90×", "2.25×"],
    ["Downside (d = 2.9, CI low end)", "0.34×", "0.68×", "1.37×", "3.42×"],
], [3.3, 0.8, 0.8, 0.8, 0.8], caption="**Table 10. Break-even, no invented dollars.** r = share of corrected picks that actually change a deal.")
P("**Reading:** the median population film cost about $20M, so swapping one loser for one winner is plausibly worth a large share of a budget, while running the screen costs an analyst's time and a yearly refit. **On a studio-only slate the screen corrects almost nothing**, which is why that use is *satisfice*.")
P("**Aspiration level:** beat the genre × budget rule by ≥ 5 points at the same 20% capacity (met); pay back its running cost at the owner's own swap value and act-on rate (to be measured); no automatic rejection and a protected lane for overlooked groups; ready for the next annual slate. The contract's pilot-entry rule is met: S1 passes, test calibration is within the 10-point limit, and 2020–23 capture (44.9%) is above the rule (27.6%).")
P("**The strongest case against acting:** real financiers may mostly see studio films, where the screen adds little; the value rests on *r* and *U*, which public data cannot measure; insiders know scripts, cast, test screenings and marketing plans that we cannot see; and some of the edge comes from obvious calls (small foreign releases rarely win), while the costliest misses are expensive late sequels. These are why the recommendation is a *shadow* pilot that changes no decisions, not a launch.")
P("**Marginal value and cost of the next step.** Another round of public-data features would cost days of team time and reopen a locked model for a small expected gain: once the other inputs are in, even the strongest single feature (budget) is worth 0.026 AUC, and the remaining ideas touch few films. The shadow pilot costs one slate of scoring and record-keeping beside normal review, with no decision risk, and it measures *r* and *U*, the two numbers that decide whether the screen pays at all, so it has the highest marginal value. **Binding constraints, recorded apart from value:** the 20% review capacity; responsible-use rules (the protected review lane, no automatic rejection, no scoring of named people); data rights (three licenses unrecorded, coursework use only); and the calendar (a year's results arrive about a year after scoring).")
P("**What stops now:** further feature search on public data (the next ideas touch few films; the pilot is the cheapest evidence that can change the decision) and the director-premium claim. **What would reopen the decision:** pilot measurements of r and U; marketing spend, script coverage or cast data (new studio-controlled inputs under A6); profit rather than gross; two straight years under the 5-point bar or calibration drift beyond 10 points; or evidence that streaming-first releases have become the norm.")

# ================= 7 =================
H1("7. Team, AI use and the required correction")
P("**Team and roles:** Matt Sorensen, Project Lead (business problem, evaluation, report and deck); Tanner Edwards, Data Scientist (data, pipeline, features); Executive Sponsors Tyler Allison, Collett Carter, Cameron Jefferies and Marcus Lucena. **All team AI conversations are in the project folder:** Matt and Tanner worked with Claude Code (Matt also with Claude.ai) under the course AIEM modes, and every conversation is in `ai_logs/`, unedited except for email redaction and listed in the README; the Executive Sponsors did not use AI for A10. **The material AI correction** (Appendix F): a vote-count filter Claude proposed on November 17 selected films on their outcome; it was caught by the scheduled red-team step before the contract froze and removed. Individual AI Disclosures are submitted separately.")

# ================= APPENDICES =================
doc.add_heading("Appendices", level=0).paragraph_format.page_break_before = True

H1("Appendix A. Project Purpose Contract (frozen 2026-11-17) and amendments")
P("Full text: `A10_purpose_contract_FROZEN_2026-11-17.md`; proposals and evidence: `A10_contract_amendments_PROPOSED.md`.", 10)
T([
    ["Field", "Frozen answer", "As amended (in force)"],
    ["Pathway", "Predictive; explanatory layer on director track record (association only)", "Unchanged"],
    ["Decision / timing", "At financing, before production: flag for deep review / proceed / pass", "Before release (A6); pick the 20% most likely winners for priority review (A9)"],
    ["Population", "2000–23, budget ≥ $1M, worldwide revenue > 0", "Released in the US (US box office), budget ≥ $1M, 2000–23, after cleaning (A1, A2, A7)"],
    ["Outcome", "Money-loser: worldwide revenue < 2.5× budget", "Winner: US box office ≥ 1.25× budget; sensitivity 1×, 1.5× (A3, A7, A9)"],
    ["Inputs", "8 fixed inputs known at financing", "Anything the studio controls before release (A4, A6); reviews, votes, scores, box office prohibited"],
    ["Baseline / evidence", "Beat genre × budget rule (b) by ≥ 5 pts of capture, CI above 0", "Same bar on winners caught (A9)"],
    ["Splits", "Train 2000–15, test 2016–19, stress 2020–23", "Unchanged (A5)"],
    ["Value", "Fill-in blanks; break-even, no invented dollars", "Unchanged"],
    ["Owner", "Head of Acquisitions, co-financier (stand-in)", "Unchanged (A8, which would have changed it, was not adopted)"],
    ["Prohibited uses", "Hiring/blacklisting people; automatic reject; causal claims; outside the population", "Unchanged"],
], [1.2, 2.5, 2.8], size=8.5)
P("**Amendments:** A1 keep 2000–23 · A2 keep $1M floor, size a $100K check · A3 2.5× is a convention (superseded by A7) · A4 inputs re-opened · A5 keep the separate COVID stress test · A6 inputs = controlled before release · A7 label on US box office at 1.25×, population = US releases · A9 pick winners (agreed 2026-11-27, chosen on training data only) · A8 not adopted. A1–A7 agreed by both members 2026-11-24.", 10)

H1("Appendix B. Data Receipt details and join check")
T([
    ["File", "Publisher / link", "Rows", "Access / license"],
    ["TMDB_movie_dataset_v11.csv", "Kaggle asaniczka/tmdb-movies-dataset-2023-930k-movies", "1,538,765", "2026-11-17; ODC-By 1.0"],
    ["rotten_tomatoes_movies.csv; rotten_tomatoes_movie_reviews.csv", "Kaggle andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews", "143,258; 1,444,963", "2026-11-17; CC0 1.0"],
    ["stefanoleone992/ (2 files)", "Kaggle stefanoleone992/rotten-tomatoes-movies-and-critic-reviews-dataset", "—", "License not recorded"],
    ["the_numbers/Top Movies (Cleaned Data).csv", "Kaggle michaelmatta0/movies-ultimate-metrics-features-and-metadata", "≈ 6.6k", "License not recorded"],
    ["boxofficemojo/revenues_per_day.csv.gz", "GitHub tjwaterman99/boxofficemojo-scraper", "≈ 7.2k titles", "License not recorded"],
    ["wikidata/ snapshots (3 files)", "Wikidata SPARQL, 2026-11-21 to 11-27, committed with SHA-256", "2,570; 6,486", "CC0"],
], [1.9, 2.4, 0.9, 1.3], size=8.5)
P("**Physical checks** (Sorensen §2): fingerprints of every raw file; grain (one row per TMDB id after merging 137 duplicate rows); placeholder zeros treated as missing; date coverage. **Join check (S3, Sorensen §4d):** 50 random TMDB–Rotten Tomatoes pairs checked by hand by Matt: 0 wrong (95% CI 0–7%); 11 pairs from the looser rule 2b: 0 wrong. Match rate rises with budget (58% for $1–5M vs 91% for $60M+), so missing values are flagged, not guessed.", 10)

H1("Appendix C. Data Preparation Log (textbook Ch 7)")
P("Generated by `Sorensen-A10.ipynb` §13 from `films_clean.csv` (file: `report/appendix_preparation_log.csv`); rules built by Tanner in `00_build` / `01_clean`. Columns shortened for print; the CSV has the full text.", 10)
with open(PREP, encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
T([["ID", "Field", "Rule", "Rows or values affected", "Subgroup effect", "Reversal path"]] +
  [[r["id"], r["field"], r["rule"], r["rows or values affected (population unless noted)"], r["subgroup effect"], r["reversal path"]] for r in rows],
  [0.35, 0.95, 1.6, 1.35, 1.15, 1.1], size=7.5)

H1("Appendix D. Decision-number trace and independent rebuild (textbook §16.13)")
P("Each value was recalculated with new code written from the written definitions (plain-Python cell rates and picker; label recomputed from US box office ÷ budget), not by rerunning the pipeline's functions. Notebook: `Sorensen-A10.ipynb` §11.", 10)
T([
    ["#", "Claim (report section)", "Formula and denominator", "Independent recalculation", "Result"],
    ["D1", "4,941 films; 856 test films, 35.7% winners (§2, §3)", "306 ÷ 856", "Population rebuilt from the written rules", "Matches (0 differences). First run found 18 films misplaced by the budget-floor order; pipeline fixed, all numbers rerun"],
    ["D2", "Rule catches 32.0% of test winners (§1, §4)", "98 ÷ 306", "Plain-Python cell table and picker", "Matches; 57.3% of picks won"],
    ["D3", "Model 44.4%; +12.4 pts; 79.5% won; 38 extra winners; 4.4 per 100 films (§1, §4, §6)", "136 ÷ 306; (136 − 98) ÷ 306; 136 ÷ 171; 38 ÷ 856", "Picks recounted with the plain-Python picker", "Matches exactly"],
    ["D4", "95% CI +8.1 to +16.9 (§1, §4)", "Bootstrap over test films, picks re-made per year", "New loop, seed 1125, 1,000 resamples", "+7.8 to +17.3; no resample ≤ 0"],
    ["D5", "Logistic regression, AUC 0.829 (§4)", "—", "Refit in statsmodels, unregularized, patsy spline", "AUC 0.827, recall 43.8%; 157 of 171 picks shared"],
    ["D6", "Budget and US box office are right (§3)", "10 random test films", "Box Office Mojo / The Numbers / Wikipedia lookups; Matt re-checked 3 values", "No label flips; 2 value errors that don't change a label; 1 budget unverifiable"],
], [0.3, 1.6, 1.25, 1.55, 1.8], size=8)
P("**D6 detail:** *Along with the Gods* US gross is $224K in our data vs $1.91M on Box Office Mojo; *Live by Night* budget is $108M vs $65M (The Numbers). Both stay far below 1.25× either way. Ten films is a spot check (95% CI for the label error rate 0–34%), not a measured error rate. Report section and briefing time for each claim are listed in Appendix K.", 10)

H1("Appendix E. Launch Contract and impact assessment")
T([
    ["Field (Table 13.2)", "Policy"],
    ["Approved use", "Rank each year's slate by chance of being a winner; top 20% reviewed first; every film still gets standard review. Supports review priority only."],
    ["Not approved", "Ranking or excluding named people; automatic rejection; causal claims; films outside the population; reading the chance as a literal probability."],
    ["Population and timing", "US theatrical feature films, budget ≥ $1M, scored before release once the studio has set the inputs (A6)."],
    ["Action and owner", "Head of Acquisitions owns use, monitoring and stopping; analysts see rank and drivers, make every call, log overrides."],
    ["Capacity", "Top 20% by rank each year, stable tie order; plus the group review lane (≈ 21 films a year in 2016–19)."],
    ["Release evidence", "Frozen 12-feature logistic regression trained 2000–15; must reproduce AUC 0.829 and recall 44.4% vs 32.0% before use (notebook asserts)."],
    ["Monitoring", "Picks that won; recall vs rule and studio rule; calibration gap; input drift; group check; override log. Yearly, once US box office is final."],
    ["Fallback", "Genre × budget rule or standard review for every film."],
    ["Change and retirement", "Recalibrate yearly after checking on the latest held-out year; stop or redirect below +5 pts over two years combined or a calibration gap > 10 pts after recalibration; single bad year → owner review."],
], [1.5, 5.0], size=8.5)
T([
    ["Stakeholder", "Benefit", "Harm or burden", "Control and remedy"],
    ["Film projects and makers", "Consistent first read", "Specialty, independent and foreign projects rarely tagged (2 of 39 specialty winners; 0 of 7 non-US)", "Group lane; never rejects; re-review on challenge"],
    ["Acquisitions analysts", "Review time goes where winners are likelier", "Automation pressure to rubber-stamp expensive late sequels", "Show rank and drivers, not a probability; overrides logged without penalty"],
    ["The financier", "+12.4 pts of winners caught at the same capacity", "Missed breakouts; herding into the same studio sequels", "Monitoring, stop rule, fallback"],
    ["Audiences and the sector", "More capital for films audiences show up for", "If widely used, less money for original and independent films", "Approved use only; blind spot disclosed"],
], [1.3, 1.5, 2.0, 1.7], size=8.5)
P("**Human in the loop (Ch 15):** time (fixed, known workload), authority (final call by policy), information (rank, drivers, known misses), training (what the screen cannot see), and a safe way to disagree (logged overrides).", 10)

H1("Appendix F. Material AI correction (textbook §16.8)")
B("**What the AI did (Nov 17):** Claude Code defined \"usable\" films as budget ≥ $100K, revenue > 0 and ≥ 50 TMDB votes, and used it for the first counts and join test. **Why it looked plausible:** a vote floor is a common way to drop junk entries.")
B("**Why it was wrong (Ch 4 check: leakage and timing):** vote count is recorded after release and rises with success, so a vote filter selects rows on the outcome. Measured on today's population: it would drop **378 of 4,941 films (7.7%)**; only **10.6%** of them are winners vs **34.8%** of those kept (median return 0.09× vs 0.78×), and it would hit training and stress years (8.4%, 10.0%) harder than the test (3.4%).")
B("**How it was caught:** by Claude Code's own red-team in the decision-statement-builder step that Matt ran, before the contract froze and before any modeling. The process caught it because the challenge step was scheduled.")
B("**The fix:** the vote rule was removed from the population; votes, scores and popularity are banned as inputs; `vote_count` is kept for audit only. **Lesson kept:** every row filter gets the same time-order test as every input.")
P("**A smaller near miss (Nov 28):** Claude reported about 290 \"garbled characters\" in a notebook; a re-check showed the files were clean and the garbling came from its own check reading them in the wrong encoding. Caught before any file was changed (Sorensen §12b).", 10)

H1("Appendix G. Readiness gate and early-review test")
T([
    ["Check", "Evidence", "Result"],
    ["Source, rights, grain", "Data Receipt (Appendix B); one row per film", "Pass (three licenses not recorded: disclosed)"],
    ["Join quality (S3)", "0 of 50 random pairs wrong", "Pass"],
    ["Label defined and filled", "Winner filled for 100% of the population", "Pass"],
    ["Enough films per split", "3,714 / 856 / 371; 33% winners", "Pass"],
    ["Post-release leakage kept out", "Column roles; reviews, votes, box office never inputs", "Pass"],
    ["Rows reconciled", "6,852 → 986 excluded → 925 no US box office → 4,941; nothing deleted", "Pass"],
    ["Missing outcomes (S4)", "925 of 5,866 usable films (15.8%) have no US box office; 54% non-English; median worldwide 0.49× vs 1.67×", "Skew confirmed → claim restricted (A7)"],
], [1.6, 3.3, 1.6], size=8.5)
P("**Disposition: GO, narrowed** to films released in US theaters. Written after modeling as a record of decisions in force since 2026-11-24. **Early-review test (plan step 11):** 25.4% of critic reviews for training films predate the US release, but the median is only 2 days early (embargo reviews); the pre-release % fresh ranks winners at AUC 0.59. Rejected as an input: A6 prohibits it (critics, not the studio, control it) and it arrives after the release plan is set.", 10)

H1("Appendix H. Predictor profile: all 12 model inputs (training years 2000–15 only)")
P("Computed in `Sorensen-A10.ipynb` §16 on the 3,714 training films; the test and stress years were not used. Numbers and yes/no inputs are ranked by the **absolute** size of their correlation with the winner flag (point-biserial r), so negative relationships count; unordered categories use the winner-rate spread across levels with at least 30 films and a chi-squared test. These are one-at-a-time associations: inputs overlap, so the model's own drop-one ablation (§4.4) measures what each adds once the others are in.", 10)
T([
    ["Numeric / yes-no input", "Missing", "Range (median)", "Unusual values", "r with winner", "r with log multiple"],
    ["Company: earlier hit rate", "12.6% (no record)", "0–1 (0.40)", "none", "+0.26", "+0.36"],
    ["Major producer (0/1)", "0%", "0/1", "none", "+0.24", "+0.39"],
    ["Director: earlier hit rate", "52.4% (no record)", "0–1 (0.50)", "none", "+0.19", "+0.25"],
    ["Sequel (0/1)", "0%", "0/1", "none", "+0.16", "+0.18"],
    ["Company: has a record (0/1)", "0%", "0/1", "none", "+0.13", "+0.23"],
    ["Company: earlier films", "0%", "0–518 (34)", "none", "+0.10", "+0.21"],
    ["Director: has a record (0/1)", "0%", "0/1", "none", "+0.08", "+0.17"],
    ["Rating-overlap competition (× typical)", "0%", "0–2.7 (1.0)", "none", "−0.08", "−0.13"],
    ["Director: earlier films", "0%", "0–26 (0)", "none", "+0.07", "+0.14"],
    ["Runtime (min)", "0.7%", "61–339 (105)", "2 over 240 min, real films", "−0.06", "−0.01"],
    ["Budget ($M)", "0%", "1–533 (20)", "1 over $500M (see below)", "+0.04", "+0.24 (log budget)"],
], [2.0, 0.95, 1.0, 1.15, 0.7, 0.8], size=8)
T([
    ["Categorical input", "Levels", "Largest levels", "Winner rate: highest vs lowest", "Spread", "Chi-squared (p)"],
    ["MPAA rating", "6", "R 43%, PG-13 34%, PG 12%", "G 52% vs NR 2%", "50 pts", "203 (< 0.00001)"],
    ["Distributor group", "5", "Major 42%, Mini-major 19%, Specialty 16%", "Major 46% vs Blank 10%", "36 pts", "337 (< 0.00001)"],
    ["Origin", "4", "US only 55%, co-production 28%, non-US 17%", "US only 42% vs non-US 9%", "33 pts", "252 (< 0.00001)"],
    ["Primary genre", "19", "Drama 27%, Comedy 23%, Action 13%", "Horror 53% vs Drama 25%", "29 pts", "134 (< 0.00001)"],
    ["Release weekday", "3", "Friday 78%, Wednesday 12%, other 10%", "Wednesday 43% vs Friday 31%", "12 pts", "26 (0.000003)"],
], [1.2, 0.5, 1.8, 1.45, 0.55, 1.1], size=8)
FIG("report/figures/fig2_predictor_profile.png", "**Figure 2. Winner rate across each predictor**, training films 2000–15 (n = 3,714; dashed line = overall 33%). Numbers in bands, categories by level (genre: 8 largest). Source: Sorensen-A10 §16.", width=6.5)
B("**Quality:** no duplicate film ids; the one repeated title and year (*Underdogs*, 2013) is two different films and both stay. The only real gaps are the track-record hit rates, where a blank means \"no earlier scored film\", so the model gets a *has a record* flag instead of a guess. Two runtimes over 240 minutes are real theatrical releases (*Carlos*, *River of Fundament*). *Star Wars: The Force Awakens* carries a $533M budget after the repair rule, above other published figures ($245–447M); it is a winner under any of them, so the label holds, but it shows a limit of the rule.")
B("**Interpretation:** company record, major producer, the director's record and sequel status have the strongest straight-line relationships; competition from same-rating films is the strongest negative one. Rating (50 points), distributor (36) and origin (33) separate winners most among the categories. **Budget's near-zero straight-line r is misleading:** films under $10M win about 25% of the time against 33–38% above, a step a straight line misses, which is why budget enters the model as a curve and is its strongest input in the ablation. The director's record is a real signal alone (r 0.19) but adds almost nothing once company record and distributor are known (S2): they carry the same information.")

H1("Appendix I. Feature-engineering record")
P("Every input is known before release and built from earlier films only where it uses outcomes (A6). Evidence is from the training years (screens in `Edwards-A10.ipynb` §10–17 and `01_clean` §12b; tests in master §4d; ablation in Sorensen §6d).", 10)
T([
    ["Feature", "How it was built", "Why, and training evidence"],
    ["Budget", "Transformed: log10, then a 5-knot spline; median fill", "Curved effect (small films lose); strongest input in the ablation (0.026 AUC)"],
    ["Primary genre", "Created: first listed genre; genres with < 40 training films → Other; one-hot", "+0.077 AUC over budget alone"],
    ["MPAA rating", "Cleaned to G / PG / PG-13 / R / NR; NC-17 → R; blank → NR; one-hot", "50-point winner-rate spread; strong LR test"],
    ["Distributor group", "Created: 100+ distributor names grouped into Major / Mini-major / Specialty / Other; blank → Other", "+0.169 AUC, the strongest screen; second in the ablation"],
    ["Major producer", "Created: a major, or a label it owned that year (Touchstone, New Line, Marvel…), among producers", "+0.107 AUC after the label fix (+0.040 before); odds 1.36× per SD"],
    ["Origin", "Created: US only / US co-production / non-US from production countries", "Median return 1.02× / 0.70× / 0.11×"],
    ["Sequel", "Created: earlier franchise film already released, or an installment number in the title", "3.25× the odds of winning after period and budget"],
    ["Runtime", "Kept as is; median fill; standardized", "Weak alone, passes the LR test with the others"],
    ["Release weekday", "Created: Wednesday / Friday / other day", "+0.020 AUC"],
    ["Director and company track records", "Created: number of earlier films, share that were winners (earlier films only), has-a-record flag", "Company record strong (r 0.26); director record adds little (S2)"],
    ["Rating-overlap competition", "Created: films in the same or neighboring rating within ±6 weeks ÷ typical for that rating", "+0.012 AUC; lower winner rate in every rating"],
], [1.35, 2.75, 2.4], size=8)
P("**Selected out on training data** (likelihood-ratio test and AIC, master §4d): release month, writer track record, original language, and source group once blanks were merged. **Deliberately not built or kept out:** cast (5% coverage in 2020–23), TMDB keywords, reviews, votes, scores and popularity (post-release, A6), the `_missing` flags (a leak worth +0.037 AUC, §4.4), and competitor budgets, release season and tentpole flags (no gain in the screens). **Left unchanged on purpose:** runtime (no transformation helped) and the raw track-record counts (a has-a-record flag handles films with no history instead of an invented rate).", 10)

H1("Appendix J. Iteration Ledger (textbook §16.11)")
T([
    ["#", "Meaningful change", "Evidence (training CV unless noted)", "Disposition"],
    ["1", "Genre × budget-tier rule (b)", "AUC 0.609; 29.2% of winners", "Baseline to beat"],
    ["2", "Five model types on candidate pre-release features", "AUC 0.708–0.775", "Logistic regression chosen (tied, best calibrated, explainable)"],
    ["3", "Feature selection (LR tests, AIC); blanks merged", "12 features; AUC 0.774; 39.3% of winners", "Locked 2026-11-27"],
    ["4", "Sealed test 2016–19 (run once)", "44.4% vs 32.0%, +12.4 (CI +8.1 to +16.9)", "S1 passed"],
    ["5", "Stress test 2020–23", "+17.3 pts; chances 17 pts high", "Rank only; recalibrate yearly"],
    ["6", "Sensitivity and harder slices", "Label 1×/1.5× hold; studio-only +1.4 (CI incl. 0)", "Pilot broad slate; satisfice studio-only"],
    ["7", "Pipeline fixes after test (budget floor; major-producer labels)", "Population 4,933 → 4,941; headline test numbers unchanged", "Disclosed; same specification, nothing tuned"],
    ["8", "Regression for log US multiple (specified before running, after the test was opened)", "Test R² 0.38 vs 0.04 for the rule; top 20% by predicted multiple catches 40.5% vs 44.4%", "Kept as a second model; classifier sets the queue"],
    ["9", "Next: further public-data features", "Ideas touch few films", "Stopped; the pilot is the cheaper evidence"],
], [0.3, 2.1, 2.3, 1.8], size=8.5)
P("Human and AI time per iteration was not logged separately; it is in the AI transcripts (`ai_logs/`).", 10)

H1("Appendix K. Traceability: report numbers → notebook cells")
T([
    ["Report number", "Section", "Notebook locator"],
    ["44.4% vs 32.0%; +12.4 (CI +8.1 to +16.9); 79.5%; AUC 0.829", "1, 4.2, 6", "A10-master §5a (test results and bootstrap cells)"],
    ["Stress 2020–23 table; +17.3 (CI +9.1 to +27.7); 43% vs 26%", "1, 4.2", "A10-master §5b; Sorensen §5a–5d"],
    ["CV model comparison (Table 5); odds ratios", "4.1", "A10-master §4c, §4f"],
    ["Regression: R² 0.38; MAE 1.21 vs 1.48 (CI +0.20 to +0.35); 40.5% of winners", "4.3", "Sorensen §15, §15a"],
    ["Exploration findings (Table 3); Figure 1", "3.2, 4.2", "A10-master §2c–2g, §5a–5b; Sorensen §3"],
    ["Predictor profile: types, missing, ranges, |r|, winner-rate spreads, Figure 2", "App. H", "Sorensen §16, §16a"],
    ["Feature-engineering evidence (screens, LR tests, ablation)", "App. I", "Edwards-A10 §10–17; 01_clean §12b; A10-master §4d; Sorensen §6d"],
    ["Population funnel 6,852 → 4,941; split sizes", "3.3", "A10-master §3d–3e; Sorensen §13"],
    ["Label sensitivity, leak +0.037, ablation, $100K floor", "4.4", "Sorensen §6a–6d"],
    ["Studio-only +1.4; budget tiers; group blind spot", "4.5", "Sorensen §7a–7c, §8b"],
    ["S2: 1.0 pt higher without director", "1, 4.4", "Sorensen §8a"],
    ["Group lane: 21 films a year; 36 of 84 won", "5", "Sorensen §8b (lane cell), §8d"],
    ["d = 4.4 (2.9–6.0); break-even table", "6", "Sorensen §9"],
    ["Test calibration 34.9% vs 35.7%", "4.2, 6", "Sorensen §10; A10-master §5a"],
    ["Appendix D values D1–D6", "4.6, App. D", "Sorensen §11"],
    ["Votes filter: 378 films, 10.6% vs 34.8%", "7, App. F", "Sorensen §12"],
    ["S4: 925 films, 0.49× vs 1.67×; early reviews", "3.1, App. G", "Sorensen §14"],
], [3.0, 0.9, 2.6], size=8.5)

doc.save(OUT)
print("saved", OUT)
