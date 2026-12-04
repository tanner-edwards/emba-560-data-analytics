"""A10 briefing deck v8: story-first rebuild of v7 in Green Light's look.

Run:  .venv/bin/python tools/build_deck_v8.py   ->  deck/A10_Briefing_v8.pptx
Every number traces to a notebook output on main (fresh data, 2026-12-03):
  master = notebooks/A10-master.ipynb  (§4 CV, §5a test, §5b stress)
  sorensen = notebooks/Sorensen-A10.ipynb (§5d, §6a-d, §7c, §8c, §9a, §11a, §12a, §15a)
  edwards = notebooks/Edwards-A10.ipynb (§14b trends)
Film-level ranks come from the final logistic model (master §4f) scored on 2016-23.
Screenshots in deck/v8_assets come from the live app (greenlight-sage-ten.vercel.app).
"""
import math
from pathlib import Path
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "deck" / "v8_assets"
OUT = ROOT / "deck" / "A10_Briefing_v8.pptx"

# --- Safeguard: Tanner edits speaker notes directly in PowerPoint. Before rebuilding, back up the current deck
# and pull its notes, keyed by slide name, so his saved notes always win over the notes written in this script.
import shutil, datetime
SAVED_NOTES = {}
if OUT.exists():
    bdir = ROOT / "deck" / "backups"
    bdir.mkdir(exist_ok=True)
    shutil.copy2(OUT, bdir / f"A10_Briefing_v8_{datetime.datetime.now():%Y%m%d-%H%M%S}.pptx")
    for _sl in Presentation(OUT).slides:
        _key = _sl._element.cSld.get("name")
        if _key and _sl.has_notes_slide:
            SAVED_NOTES[_key] = _sl.notes_slide.notes_text_frame.text
    print(f"backed up existing deck; pulled notes for {len(SAVED_NOTES)} named slides")

# Green Light dark theme (app/web/src/index.css, .dark)
BG, CARD, CARD2, LINE = "0B0D12", "15181E", "1D2129", "2A2F38"
FG, MUTED, DIM = "F3F2EE", "A3A8B2", "6B717C"
GREEN, AMBER, RED, BLUE, GRAY = "34D872", "F4B41A", "F0453F", "7088DD", "5F6470"
HEAD, BODY = "Bebas Neue", "Geist"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W = 13.333


def rgb(h):
    return RGBColor.from_string(h)


def new_slide():
    s = prs.slides.add_slide(BLANK)
    f = s.background.fill
    f.solid()
    f.fore_color.rgb = rgb(BG)
    return s


def tb(s, x, y, w, h, paras, size=16, color=FG, font=BODY, bold=False, align=PP_ALIGN.LEFT,
       anchor=MSO_ANCHOR.TOP, spacing=1.08, after=4):
    """paras: str | list of paragraphs; a paragraph is str or list of (text, dict(size,color,bold,font))."""
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.line_spacing = spacing
        para.space_after = Pt(after)
        runs = [(p, {})] if isinstance(p, str) else p
        for text, o in runs:
            r = para.add_run()
            r.text = text
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold)
            r.font.name = o.get("font", font)
            r.font.color.rgb = rgb(o.get("color", color))
    return box


def rect(s, x, y, w, h, fill=CARD, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid()
    r.fill.fore_color.rgb = rgb(fill)
    if line:
        r.line.color.rgb = rgb(line)
        r.line.width = Pt(0.75)
    else:
        r.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        r.adjustments[0] = radius
    r.shadow.inherit = False
    return r


def img(s, name, x, y, w=None, h=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    return s.shapes.add_picture(str(A / name), Inches(x), Inches(y), **kw)


def head(s, title, kicker=None, size=44):
    set_key(s, f"{kicker or ''}|{title}")
    if kicker:
        tb(s, 0.6, 0.38, 10, 0.3, kicker.upper(), size=12, color=GREEN, bold=True)
    tb(s, 0.6, 0.62, 12.1, 0.9, title.upper(), size=size, font=HEAD)


def source(s, text):
    tb(s, 0.6, 7.05, 12.1, 0.3, text, size=9, color=DIM)


def set_key(s, key):
    s._element.cSld.set("name", key)


def notes(s, text):
    key = s._element.cSld.get("name")
    if key in SAVED_NOTES and SAVED_NOTES[key].strip():
        text = SAVED_NOTES[key]
    s.notes_slide.notes_text_frame.text = text


def stat(s, x, y, w, big, label, color=FG, big_size=40, label_size=12):
    tb(s, x, y, w, 0.7, big, size=big_size, font=HEAD, color=color)
    tb(s, x, y + big_size / 72 + 0.05, w, 0.8, label, size=label_size, color=MUTED)


def style_chart(ch, size=11):
    ch.font.size = Pt(size)
    ch.font.name = BODY
    ch.font.color.rgb = rgb(MUTED)
    ch.has_title = False


def axis_dark(ax, grid=True, visible=True):
    ax.format.line.color.rgb = rgb(LINE)
    ax.tick_labels.font.color.rgb = rgb(MUTED)
    ax.tick_labels.font.size = Pt(11)
    ax.tick_labels.font.name = BODY
    ax.visible = visible
    if hasattr(ax, "has_major_gridlines"):
        ax.has_major_gridlines = grid
        if grid:
            ax.major_gridlines.format.line.color.rgb = rgb(CARD2)


def pill(s, x, y, text, color, w=None, size=11):
    w = w or (0.11 * len(text) + 0.35)
    r = rect(s, x, y, w, 0.32, fill=BG, line=color, radius=0.5)
    tf = r.text_frame
    tf.margin_top = tf.margin_bottom = 0
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size, run.font.bold, run.font.name = Pt(size), True, BODY
    run.font.color.rgb = rgb(color)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return r


# ====================================================================== 1. Title
s = new_slide()
set_key(s, "title")
tb(s, 0.6, 0.55, 8, 0.3, "EMBA 560 · A10 · DECEMBER 4, 2026", size=12, color=GREEN, bold=True)
tb(s, 0.6, 1.0, 8.2, 1.9, [[("PICKING ", {}), ("WINNERS", {"color": GREEN})]], size=110, font=HEAD, spacing=0.9)
tb(s, 0.6, 2.85, 7.6, 1.0, "Can a model help a film co-financier decide which movies to review first, before they're released?",
   size=22, color=FG, spacing=1.1)
rect(s, 0.6, 4.15, 7.4, 0.95, fill=CARD, line=GREEN, radius=0.12)
tb(s, 0.85, 4.27, 7.0, 0.75, [[("Our ask: ", {"bold": True, "color": GREEN}),
                               ("approve a one-year shadow pilot of the model on the broad film slate.", {})]], size=17,
   anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.6, 5.55, 7.6, 1.2, [
    [("Matt Sorensen", {"bold": True}), (", Project Lead   ·   ", {"color": MUTED}), ("Tanner Edwards", {"bold": True}),
     (", Data Scientist", {"color": MUTED})],
    [("Executive Sponsors: ", {"color": MUTED}), ("Tyler Allison · Collett Carter · Cameron Jefferies · Marcus Lucena", {})]],
   size=14)
rect(s, 8.95, 0.95, 3.8, 5.6, fill=CARD, line=LINE)
img(s, "qr.png", 9.45, 1.3, w=2.8)
tb(s, 9.15, 4.3, 3.4, 0.5, "FOLLOW ALONG IN GREENLIGHT", size=24, font=HEAD, align=PP_ALIGN.CENTER)
tb(s, 9.15, 4.85, 3.4, 1.4, ["Our model, live, on 4,941 real films and this year's upcoming releases.",
                             [("greenlight-sage-ten.vercel.app", {"color": GREEN, "bold": True})]],
   size=12, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "[0:00-0:20] Good afternoon. Our question: can a model help a film co-financier decide which movies deserve a "
         "closer look before they're released? Our answer is yes, with limits, and we're asking for a one-year shadow "
         "pilot. If you scan the QR code you'll get Greenlight, the app we built on the model. It has every film we "
         "studied plus this year's upcoming releases, so you can follow along and look up movies you care about.")

# ====================================================================== 2. Hook: question
s = new_slide()
head(s, "What do these four movies have in common?", kicker="Start with four films you know")
films = [("hero_greek.png", "My Big Fat Greek Wedding", "2002 · PG · romantic comedy"),
         ("hero_sof.png", "Sound of Freedom", "2023 · PG-13 · drama"),
         ("hero_encanto.png", "Encanto", "2021 · PG · animation"),
         ("hero_indy.png", "Indiana Jones and the Dial of Destiny", "2023 · PG-13 · adventure")]
for i, (pic, t, sub) in enumerate(films):
    x = 0.6 + i * 3.08
    p = img(s, pic, x, 1.9, w=2.9)
    tb(s, x, 1.95 + p.height / 914400 + 0.15, 2.9, 0.9, [[(t, {"bold": True})], [(sub, {"color": MUTED, "size": 12})]],
       size=15)
tb(s, 0.6, 5.6, 12.1, 0.9, "Different decades, studios, genres and audiences. One number sorts them.", size=24,
   color=MUTED, font=HEAD)
notes(s, "[0:20-0:50] Four films. A 2002 romantic comedy, a 2023 faith-and-freedom drama from a Utah studio, a Disney "
         "musical, and the fifth Indiana Jones. Different decades, different studios, different audiences. What do "
         "they have in common? Think about it for a second. (Pause.) It isn't genre, rating or how much people liked "
         "them. It's one number, and it's the number this whole project is built on.")

# ====================================================================== 3. Hook: reveal
s = new_slide()
head(s, "Their return: US box office ÷ budget", kicker="The number behind the whole project")
reveal = [("hero_greek.png", "My Big Fat Greek Wedding", "$5M", "$241M", "48×", True),
          ("hero_sof.png", "Sound of Freedom", "$15M", "$184M", "12×", True),
          ("hero_encanto.png", "Encanto", "$150M", "$96M", "0.64×", False),
          ("hero_indy.png", "Indiana Jones 5", "$295M", "$174M", "0.59×", False)]
for i, (pic, t, b, g, m, win) in enumerate(reveal):
    x = 0.6 + i * 3.08
    rect(s, x, 1.75, 2.9, 3.55, fill=CARD, line=GREEN if win else RED)
    img(s, pic, x + 0.12, 1.87, w=2.66)
    tb(s, x + 0.2, 2.85, 2.5, 0.35, t, size=13, bold=True)
    tb(s, x + 0.2, 3.25, 2.5, 0.6, [[("Budget  ", {"color": MUTED}), (b, {})], [("US box office  ", {"color": MUTED}), (g, {})]],
       size=12, after=1)
    tb(s, x + 0.2, 3.85, 1.6, 0.9, m, size=54, font=HEAD, color=GREEN if win else RED)
    pill(s, x + 0.2, 4.78, "WINNER" if win else "NOT A WINNER", GREEN if win else RED)
rect(s, 0.6, 5.5, 7.3, 1.35, fill=CARD2, line=None)
tb(s, 0.8, 5.6, 7.0, 1.2, [[("A winner ", {"bold": True, "color": GREEN}),
                            ("earns at least 1.25× its budget at the US box office.", {})],
                           [("Theaters keep about half the ticket money and marketing isn't in the budget, so 1.25× in "
                             "the US is a stand-in for \"likely profitable.\" About 1 in 3 films makes it.",
                             {"color": MUTED, "size": 13})]], size=16)
rect(s, 8.1, 5.5, 4.63, 1.35, fill=CARD2, line=None)
tb(s, 8.3, 5.58, 4.3, 1.25, [[("Avengers: Endgame", {"bold": True}), (" made $858M in US theaters, more than these "
                                                                         "four combined, but cost $356M: ", {}),
                             ("2.4×.", {"bold": True})],
                            [("Most dollars ≠ best return.", {"color": AMBER, "bold": True})]], size=13)
source(s, "US box office and budgets: films_clean.csv (The Numbers, Box Office Mojo, TMDB). Winner label: contract amendments A7, A9.")
notes(s, "[0:50-1:50] The answer is their return: US box office divided by the production budget. My Big Fat Greek "
         "Wedding cost 5 million dollars and took 241 million in US theaters, 48 times its budget. Sound of Freedom, "
         "12 times. Encanto, which most of us loved, earned only 64 cents for every budget dollar in US theaters; it "
         "opened during COVID and went to Disney+ a month later. Indiana Jones 5: 59 cents. We call a film a winner if "
         "it earns at least 1.25 times its budget at the US box office. Why 1.25 and not 1? Theaters keep about half "
         "of every ticket, and marketing isn't in the budget, so 1.25 in the US is a practical stand-in for 'likely "
         "profitable.' About one film in three makes it. And notice Endgame: 858 million dollars in US theaters, more than these "
         "four combined, but it cost 356 million, so only 2.4 times. Most dollars isn't the same as best return. "
         "That's what we're trying to predict, before release.")

# ====================================================================== 4. Problem
s = new_slide()
head(s, "The problem: too many films, too little review time", kicker="The decision")
steps = [("1", "RANK", "Before release, the model scores each film using facts the studio already knows."),
         ("2", "PRIORITIZE", "The top 20% each year go to the front of the review queue. Every film still gets "
                             "its normal review."),
         ("3", "DECIDE", "People make every call. The model never approves, rejects or prices a film.")]
for i, (n, t, d) in enumerate(steps):
    y = 1.75 + i * 1.12
    rect(s, 0.6, y, 5.6, 0.98, fill=CARD)
    tb(s, 0.8, y + 0.1, 0.6, 0.8, n, size=44, font=HEAD, color=GREEN)
    tb(s, 1.4, y + 0.12, 4.6, 0.8, [[(t, {"font": HEAD, "size": 22})], [(d, {"color": MUTED, "size": 12})]], after=0)
tb(s, 0.6, 5.2, 5.6, 1.6, [[("Who decides: ", {"bold": True}), ("the Head of Acquisitions at a film co-financier "
                                                                  "(a stand-in role; we didn't interview a real one).", {"color": MUTED})],
                           [("The bar to beat: ", {"bold": True}), ("not random guessing, but a dumb baseline: each "
                                                                    "genre and budget tier's historical winner rate.", {"color": MUTED})]],
   size=13)
rect(s, 6.55, 1.75, 6.18, 5.05, fill=CARD)
tb(s, 6.8, 1.9, 5.7, 0.5, "HOW 4,941 FILMS ACTUALLY DID", size=22, font=HEAD)
img(s, "explore_hist.png", 6.75, 2.45, w=5.8)
tb(s, 6.8, 4.65, 5.7, 2.0, [[("33%", {"font": HEAD, "size": 34, "color": GREEN}),
                             ("  were winners (green bars).", {"size": 14})],
                            [("60% didn't earn their budget back in US theaters. The typical film returned 0.7×.",
                              {"color": MUTED, "size": 13})]])
source(s, "Histogram: Greenlight Explore page (all 4,941 films). Decision and owner: purpose contract and amendment A9.")
notes(s, "[1:50-2:35] The decision is about capacity. An acquisitions team can't study every project closely, so "
         "something has to decide what gets looked at first. Our screen works in three steps: before release, it "
         "ranks each film using only facts the studio already controls; the top 20 percent each year go to the "
         "front of the queue; and people still make every call. This chart, from Greenlight, is the market we're "
         "working in: a third of films are winners, and 60 percent never earn their budget back in US theaters. The "
         "bar we have to beat isn't random guessing. It's what we call a dumb baseline, something an analyst could build in a "
         "spreadsheet: how often each genre and budget size has won in the past.")

# ====================================================================== 5. Recommendation
s = new_slide()
head(s, "Our recommendation", kicker="The answer first")
recs = [(GREEN, "TEST IT", "Broad slates: studio, independent and foreign films together",
         "+12.4 pts", "more winners caught than the baseline on films it never saw (95% CI +8.1 to +16.9)",
         "Run a one-year shadow pilot: score every film, change no decisions, record what it would have changed."),
        (AMBER, "KEEP IT SIMPLE", "Studio-only slates: major and mini-major releases",
         "+1.4 pts", "over a baseline rebuilt on studio films only (95% CI −2.3 to +6.1, includes zero)",
         "Use the baseline. It's about as good and costs nothing."),
        (RED, "DROP IT", "The director-track-record claim",
         "0.0", "added by a director's past record once the studio's record, budget and rating are known "
                "(picks 0.7 pt better without it)",
         "Report it as a finding, not a feature. Never rank named people.")]
for i, (c, t, sub, big, bigl, act) in enumerate(recs):
    x = 0.6 + i * 4.1
    rect(s, x, 1.75, 3.9, 4.95, fill=CARD, line=c)
    tb(s, x + 0.25, 1.92, 3.4, 0.6, t, size=34, font=HEAD, color=c)
    tb(s, x + 0.25, 2.55, 3.4, 0.6, sub, size=13, color=MUTED)
    tb(s, x + 0.25, 3.2, 3.4, 0.8, big, size=54, font=HEAD)
    tb(s, x + 0.25, 4.05, 3.4, 1.1, bigl, size=12, color=MUTED)
    rect(s, x + 0.25, 5.25, 3.4, 0.02, fill=LINE, line=None, shape=MSO_SHAPE.RECTANGLE)
    tb(s, x + 0.25, 5.38, 3.4, 1.2, act, size=13)
source(s, "Test 2016–19, 856 films, top 20% each year: A10-master §5a; studio-only and director results: Sorensen-A10 §7c, §8c.")
notes(s, "[2:35-3:20] Here's our recommendation up front, in three parts. Test it: for a broad slate that mixes studio, "
         "independent and foreign films, the model caught 12.4 percentage points more of the eventual winners than "
         "the baseline, on films it had never seen. So we recommend a shadow pilot: it scores every film for a "
         "year but changes no decisions. Keep it simple: if you only look at major-studio releases, a baseline "
         "rebuilt on studio films does about as well, plus 1.4 points with a range that includes zero, so use the baseline there. Drop it: the original contract asked whether a director's track record predicts success. Once "
         "the model knows the studio's record, budget and rating, the director adds nothing. The rest of the talk "
         "is the evidence for these three calls.")

# ====================================================================== 5b. Recommendation with films (alternate)
s = new_slide()
head(s, "Our recommendation", kicker="The answer first · version with films")


def cap(s, x, y, w, text, color):
    tb(s, x, y, w, 0.25, text, size=9, bold=True, color=color)


cards = [(GREEN, "TEST IT", "Broad slates: studio, independent and foreign films"),
         (AMBER, "KEEP IT SIMPLE", "Studio-only slates: major and mini-major releases"),
         (RED, "DROP IT", "The director-track-record claim")]
for i, (c, t, sub) in enumerate(cards):
    x = 0.6 + i * 4.1
    rect(s, x, 1.65, 3.9, 5.2, fill=CARD, line=c)
    tb(s, x + 0.25, 1.78, 3.4, 0.6, t, size=32, font=HEAD, color=c)
    tb(s, x + 0.25, 2.33, 3.4, 0.35, sub, size=11, color=MUTED)
stats = [("+12.4 PTS", "more winners caught than the baseline, on films it never saw (95% CI +8.1 to +16.9)"),
         ("+1.4 PTS", "over a baseline rebuilt on studio films only (95% CI −2.3 to +6.1, includes zero)"),
         ("≈ 0 PTS", "lift from a director's track record (picks were 0.7 pts better without it)")]
examples = [(["poster_blackpanther.jpg", "poster_wonderpark.jpg"],
             [[("Model picked ", {}), ("Black Panther", {"bold": True}), (": 3.5×.", {"color": GREEN, "bold": True})],
              [("Baseline picked ", {}), ("Wonder Park", {"bold": True}), (" instead: 0.45×.", {"color": RED, "bold": True})]]),
            (["poster_quietplace.jpg"],
             [[("Both picked ", {}), ("A Quiet Place", {"bold": True}), (": 11×.", {"color": GREEN, "bold": True})],
              [("Among studio films they agreed on 49 of 87 picks.", {"color": MUTED})]]),
            (["poster_getout.jpg"],
             [[("Get Out", {"bold": True}), (": 39×.", {"color": GREEN, "bold": True})],
              [("Jordan Peele's first film, so no director record. The model picked it anyway.", {"color": MUTED})]])]
acts = ["Run a one-year shadow pilot: score every film, change no decisions, record what it would have changed.",
        "Use the baseline. It's about as good and costs nothing.",
        "Report it as a finding, not a feature. Never rank named people."]
for i in range(3):
    x = 0.6 + i * 4.1
    big, lab = stats[i]
    tb(s, x + 0.25, 2.7, 3.4, 0.8, big, size=54, font=HEAD)
    tb(s, x + 0.25, 3.5, 3.4, 0.7, lab, size=11, color=MUTED)
    rect(s, x + 0.25, 4.25, 3.4, 0.02, fill=LINE, line=None, shape=MSO_SHAPE.RECTANGLE)
    tb(s, x + 0.25, 4.33, 3.4, 0.25, "FOR EXAMPLE", size=9, bold=True, color=DIM)
    pics, cap_ = examples[i]
    px = x + 0.25
    for pic in pics:
        img(s, pic, px, 4.6, h=1.25)
        px += 0.9
    tb(s, px + 0.05, 4.62, x + 3.65 - px - 0.05, 1.3, cap_, size=10.5, after=3)
    tb(s, x + 0.25, 6.0, 3.4, 0.8, acts[i], size=11.5)
source(s, "Picks recounted from the final model and baseline (A10-master §5a; studio-only baseline rebuilt on studio films, Sorensen-A10 §7c).")
notes(s, "[ALTERNATE to the previous slide; keep one.] Our recommendation, in three calls. Test it: on a broad "
         "slate, the model caught 12.4 percentage points more of the eventual winners than the baseline, on films it "
         "had never seen, with a confidence range of plus 8 to plus 17. For example, the baseline skips "
         "150-million-dollar films because most of them miss, so it passed on Black Panther and picked Wonder Park, "
         "which returned 45 cents on the dollar. Keep it simple: on studio-only slates the lift shrinks to 1.4 points, "
         "and the range includes zero. Both methods find the same hits, like A Quiet Place, so use the free baseline "
         "there. Drop it: a director's track record adds about zero lift. Get Out was Jordan Peele's first film, with "
         "no director record at all, and the model still picked it.")

# ====================================================================== 6. Data + drivers
s = new_slide()
head(s, "The data, and what moves the odds", kicker="Data understanding")
stat(s, 0.6, 1.7, 2.6, "4,941", "US theatrical films, 2000–2023, budget ≥ $1M")
stat(s, 3.1, 1.7, 2.6, "6", "sources joined: TMDB, The Numbers, Box Office Mojo, two Rotten Tomatoes sets, Wikidata")
tb(s, 0.6, 3.2, 5.2, 0.3, "SPLIT BY TIME, LIKE REAL LIFE", size=18, font=HEAD)
seg = [(3714, "TRAIN 2000–15", "3,714 films", BLUE), (856, "TEST 2016–19", "856 · opened once", GREEN),
       (371, "STRESS 2020–23", "371 · COVID", AMBER)]
x0, tot = 0.6, 4941
for n, lab, sub, c in seg:
    w = 5.2 * n / tot
    rect(s, x0, 3.6, w - 0.04, 0.42, fill=c, line=None, radius=0.15)
    x0 += w
for k, (n, lab, sub, c) in enumerate(seg):
    lx = 0.6 + k * 1.75
    rect(s, lx, 4.15, 0.16, 0.16, fill=c, line=None, shape=MSO_SHAPE.RECTANGLE)
    tb(s, lx + 0.24, 4.1, 1.5, 0.6, [[(lab, {"bold": True, "size": 10})], [(sub, {"color": MUTED, "size": 10})]], after=0)
tb(s, 0.6, 4.85, 5.2, 1.9, [[("Refresher: ", {"bold": True, "color": GREEN}),
                             ("a model is only honest on cases it hasn't seen. We built everything on 2000–15, then "
                              "scored 2016–19 exactly once, like a new year's slate.", {})],
                            [("Inputs are only what a studio knows before release (amendment A6): no reviews, no "
                              "votes, no box office.", {"color": MUTED})]], size=13)
# odds chart (log scale, drawn)
rect(s, 6.15, 1.7, 6.58, 5.15, fill=CARD)
tb(s, 6.4, 1.82, 6.1, 0.4, "ODDS OF BEING A WINNER, ALL ELSE EQUAL", size=19, font=HEAD)
odds = [("Horror vs drama", 2.67), ("Documentary vs drama", 2.61), ("G vs PG-13", 2.21), ("Animation vs drama", 2.02),
        ("Comedy vs drama", 1.54), ("Wednesday vs Friday opening", 1.50), ("Major studio producing", 1.36),
        ("Sequel", 1.34), ("Studio's past hit rate (per SD)", 1.29),
        ("More same-rating competition (per SD)", 0.79), ("R vs PG-13", 0.58), ("Non-US film", 0.45),
        ("Bigger budget (per SD)", 0.43), ("Specialty vs major distributor", 0.35)]
cx, half = 9.95, 1.15   # center (1×) and inches per factor-of-~3 on log scale
lab_x = 6.35
y = 2.35
for name, o in odds:
    L = math.log(o) / math.log(3) * half
    c = GREEN if o > 1 else RED
    xs = cx if L > 0 else cx + L
    rect(s, xs, y + 0.04, abs(L), 0.2, fill=c, line=None, shape=MSO_SHAPE.RECTANGLE)
    tb(s, lab_x, y, 2.45, 0.28, name, size=10, color=FG)
    tb(s, (cx + L + 0.06) if L > 0 else (cx + L - 0.56), y + 0.02, 0.5, 0.25, f"{o:.2f}×".replace("0.", "0.") if o < 1 else f"{o:.1f}×",
       size=10, color=MUTED, align=PP_ALIGN.LEFT if L > 0 else PP_ALIGN.RIGHT)
    y += 0.29
rect(s, cx - 0.005, 2.33, 0.01, 4.1, fill=MUTED, line=None, shape=MSO_SHAPE.RECTANGLE)
tb(s, cx - 0.3, 2.1, 0.6, 0.25, "1×", size=10, color=MUTED, align=PP_ALIGN.CENTER)
tb(s, 6.4, 6.5, 6.1, 0.3, "Refresher: an odds ratio of 2× doubles the odds; 0.5× halves them. SD = one standard deviation.", size=10, color=MUTED)
source(s, "Final logistic regression, training years 2000–15: A10-master §4f (odds ratios, all 12 features pass a likelihood-ratio test, p ≤ 0.002).")
notes(s, "[3:20-4:10] Our data: 4,941 US theatrical films from 2000 to 2023, joined from six sources. We split them by "
         "time, the way the model would be used in real life: we built and tuned everything on 2000 to 2015, opened "
         "2016 to 2019 exactly once as a test, and kept 2020 to 2023 as a COVID stress test. A quick refresher: a "
         "model is only honest on cases it hasn't seen, which is why the test years stayed locked. Every input is "
         "something a studio knows before release: no reviews, no audience votes, no box office. On the right is what "
         "moves the odds, holding everything else equal. An odds ratio of 2 doubles the odds of being a winner. "
         "Horror, documentaries, G ratings and animation help a lot. R ratings, foreign films and specialty "
         "distributors hurt. And here's the surprise: once you know the distributor, rating and genre, a bigger "
         "budget lowers the odds. Big films only look safe because they come with major studios and sequels.")

# ====================================================================== 7. Two models scorecard
s = new_slide()
head(s, "Two questions, two models", kicker="Modeling · regression and classification")
cols = [("HOW MUCH WILL IT RETURN?", "Regression: predicts the return (US box office ÷ budget, on a log scale)", BLUE,
         [("R²", "0.38", "0.04", "share of the ups and downs in return the model explains"),
          ("Typical miss", "2.5×", "3.2×", "a film's actual return vs its prediction, up or down"),
          ("Error cut", "0.28", "—", "log units vs the baseline (95% CI 0.20 to 0.35)")]),
        ("WILL IT BE A WINNER?", "Classification: predicts the chance a film earns ≥ 1.25×", GREEN,
         [("AUC", "0.83", "0.62", "chance it ranks a random winner above a random non-winner; 0.5 = coin flip"),
          ("Winners caught", "44.4%", "32.0%", "share of all winners in its top 20% picks"),
          ("Picks that won", "79.5%", "57.3%", "share of its top 20% picks that were winners")])]
for i, (t, sub, c, rows) in enumerate(cols):
    x = 0.6 + i * 6.2
    rect(s, x, 1.7, 5.95, 4.15, fill=CARD, line=c)
    tb(s, x + 0.25, 1.85, 5.5, 0.5, t, size=28, font=HEAD, color=c)
    tb(s, x + 0.25, 2.38, 5.5, 0.5, sub, size=12, color=MUTED)
    tb(s, x + 2.35, 2.85, 1.3, 0.3, "MODEL", size=11, bold=True, color=c, align=PP_ALIGN.CENTER)
    tb(s, x + 3.6, 2.85, 1.3, 0.3, "BASELINE", size=11, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    for j, (name, m, b, ref) in enumerate(rows):
        y = 3.2 + j * 0.85
        tb(s, x + 0.25, y + 0.08, 2.1, 0.4, name, size=15, bold=True)
        tb(s, x + 2.35, y - 0.05, 1.3, 0.5, m, size=34, font=HEAD, color=c, align=PP_ALIGN.CENTER)
        tb(s, x + 3.6, y - 0.05, 1.3, 0.5, b, size=34, font=HEAD, color=MUTED, align=PP_ALIGN.CENTER)
        tb(s, x + 0.25, y + 0.45, 5.5, 0.35, ref, size=10, color=DIM)
rect(s, 0.6, 6.0, 12.15, 0.9, fill=CARD2, line=None)
tb(s, 0.85, 6.08, 11.7, 0.8, [[("How they work together: ", {"bold": True, "color": AMBER}),
                               ("ranking films by predicted return catches 40.5% of winners vs 44.4% for the classifier "
                                "(they share 139 of 171 picks). So the classifier sets the review queue; the regression "
                                "adds a size estimate, like \"about 2× budget, give or take.\"", {})]], size=13,
   anchor=MSO_ANCHOR.MIDDLE)
source(s, "2016–19 test, 856 films. Regression: Sorensen-A10 §15a. Classification: A10-master §5a. Logistic regression chosen over XGBoost, "
          "random forest and boosting (tied on accuracy; best calibrated, explainable): A10-master §4.")
notes(s, "[4:10-5:10] We built two models that answer two related questions. On the left, regression: how much will "
         "this film return? It predicts the return as a number. Quick refresher: R-squared is the share of the ups "
         "and downs in return the model explains. Ours explains 38 percent; the baseline explains 4. A typical "
         "film still lands about 2.5 times above or below its prediction, so it's a range, not a promise. On the "
         "right, classification: will this film be a winner? AUC is the chance the model ranks a random winner above "
         "a random non-winner; 0.5 is a coin flip. Ours is 0.83 against 0.62 for the baseline. Of all the winners, its top "
         "20 percent caught 44 percent, and 80 percent of its picks won. We tried five model types; the top four tied, "
         "so we chose logistic regression because it's the easiest to explain and its percentages were the most "
         "accurate. The two work together: the classifier is better at picking, so it sets the queue, and the "
         "regression gives a rough size estimate next to each film.")

# ====================================================================== 8. Did it work
s = new_slide()
head(s, "Did it work? On films it never saw, yes", kicker="Evaluation · the one-time test, 2016–19")
cd = CategoryChartData()
cd.categories = ["Random 20%", "Baseline", "Our model"]
cd.add_series("Winners caught (%)", (20.0, 32.0, 44.4))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(2.25), Inches(6.0), Inches(4.0), cd)
ch = gf.chart
style_chart(ch, 12)
ch.has_legend = False
pl = ch.plots[0]
pl.gap_width = 55
pl.has_data_labels = True
dl = pl.data_labels
dl.number_format, dl.number_format_is_linked = '0.0"%"', False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size, dl.font.bold, dl.font.color.rgb = Pt(18), True, rgb(FG)
for k, c in enumerate([GRAY, BLUE, GREEN]):
    pt = pl.series[0].points[k]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = rgb(c)
ch.value_axis.maximum_scale, ch.value_axis.minimum_scale = 60, 0
axis_dark(ch.value_axis)
ch.value_axis.tick_labels.number_format, ch.value_axis.tick_labels.number_format_is_linked = '0"%"', False
axis_dark(ch.category_axis, grid=False)
tb(s, 0.6, 1.75, 6.0, 0.45, "SHARE OF ALL WINNERS IN THE TOP 20% PICKS (best possible: 56%)", size=17, font=HEAD, color=MUTED)
# right side
rect(s, 6.9, 1.75, 5.83, 1.25, fill=CARD)
tb(s, 7.1, 1.85, 5.4, 1.1, [[("The bar, set before we looked: ", {"bold": True, "color": AMBER})],
                            [("beat the baseline by at least 5 points, with a 95% confidence interval above zero.",
                              {})]], size=14)
rect(s, 6.9, 3.15, 5.83, 1.65, fill=CARD, line=GREEN)
tb(s, 7.1, 3.2, 3.2, 0.9, "+12.4 PTS", size=58, font=HEAD, color=GREEN)
pill(s, 10.85, 3.42, "BAR PASSED", GREEN, w=1.6)
tb(s, 7.1, 4.12, 5.4, 0.65, [[("95% CI +8.1 to +16.9. ", {"bold": True}),
                              ("Refresher: the range of gains consistent with the data. Even its low end clears the "
                               "5-point bar.", {"color": MUTED})]], size=12)
stat(s, 6.9, 5.0, 2.8, "136 vs 98", "winners among 171 picks over four years: about 38 more, ~10 a year", color=FG,
     big_size=34, label_size=11)
stat(s, 9.85, 5.0, 2.9, "4 OF 4", "test years where it beat the baseline (precision 76–83% vs 45–70%)", color=FG,
     big_size=34, label_size=11)
source(s, "A10-master §5a (856 test films, 306 winners, 171 picks). Recount with independent code: Sorensen-A10 §11 (Appendix D) — matches exactly.")
notes(s, "[5:10-6:10] This is the core evidence. Before we opened the test years, we wrote down the bar: beat the baseline by at least 5 percentage points of winners caught, with a confidence interval above zero. Then we "
         "opened 2016 to 2019 once. Picking 20 percent at random catches 20 percent of winners. The baseline "
         "catches 32. Our model catches 44.4; the best anyone could do picking only 20 percent is 56. That's 12.4 "
         "points better. Refresher on the confidence interval: it's the range of gains that are consistent with the "
         "data, here plus 8 to plus 17. Even the low end clears our 5-point bar, so the result isn't luck. In plain "
         "numbers: of 171 picks over four years, 136 were winners, against 98 for the baseline. That's about 38 more "
         "winners, roughly ten a year, and it beat the baseline in every single test year.")

# ====================================================================== 9. COVID
s = new_slide()
head(s, "Then COVID hit the whole industry", kicker="Stress test · 2020–23")
yrs = [str(y) for y in range(2000, 2024)]
series = [("FILMS IN OUR DATA", [188, 195, 213, 199, 214, 229, 267, 255, 248, 251, 248, 249, 226, 257, 241, 234, 256, 209,
                                 207, 184, 67, 100, 105, 99], '0', 0, 300, BLUE),
          ("US BOX OFFICE ($ BILLIONS)", [7.40, 8.01, 8.96, 8.94, 9.06, 8.67, 9.08, 9.20, 9.57, 10.45, 10.03, 9.91, 10.49,
                                          10.85, 10.62, 10.54, 11.34, 10.72, 11.22, 11.12, 1.33, 4.60, 7.25, 7.77],
           '0.0', 0, 13, GREEN),
          ("SHARE OF FILMS THAT WERE WINNERS", [38, 36, 41, 39, 30, 35, 31, 29, 31, 30, 31, 28, 31, 33, 36, 34, 31, 32, 39,
                                                43, 16, 18, 32, 35], '0"%"', 0, 50, AMBER)]
from lxml import etree
from pptx.oxml.ns import qn
PX, PY, PW, PH = 0.07, 0.08, 0.88, 0.74   # manual inner plot-area layout (fractions of the chart frame)
for i, (t, vals, fmt, lo, hi, col) in enumerate(series):
    x = 0.6 + i * 4.1
    rect(s, x, 1.7, 3.9, 2.85, fill=CARD)
    tb(s, x + 0.2, 1.8, 3.5, 0.35, t, size=16, font=HEAD, color=MUTED)
    fx, fy, fw, fh = x + 0.1, 2.15, 3.7, 2.3
    # COVID band behind the chart: categories 2020-21 (index 20-21 of 24), points sit at band centers
    n = len(yrs)
    bx = fx + fw * (PX + PW * 20 / n)
    band = rect(s, bx, fy + fh * PY, fw * PW * 2 / n, fh * PH, fill="3A1A1C", line=None, shape=MSO_SHAPE.RECTANGLE)
    tb(s, bx - 0.3, fy + fh * PY - 0.2, fw * PW * 2 / n + 0.6, 0.2, "COVID", size=8, bold=True, color=RED,
       align=PP_ALIGN.CENTER)
    cd = CategoryChartData()
    cd.categories = yrs
    cd.add_series(t, vals)
    gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(fx), Inches(fy), Inches(fw), Inches(fh), cd)
    ch = gf.chart
    style_chart(ch, 9)
    ch.has_legend = False
    pa = ch._chartSpace.chart.plotArea
    lay = pa.find(qn("c:layout"))
    if lay is None:
        lay = etree.SubElement(pa, qn("c:layout"))
        pa.insert(0, lay)
    lay.append(etree.fromstring(
        '<c:manualLayout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:layoutTarget val="inner"/>'
        '<c:xMode val="edge"/><c:yMode val="edge"/>'
        f'<c:x val="{PX}"/><c:y val="{PY}"/><c:w val="{PW}"/><c:h val="{PH}"/></c:manualLayout>'))
    ser = ch.plots[0].series[0]
    ser.smooth = False
    ser.format.line.color.rgb = rgb(col)
    ser.format.line.width = Pt(2.25)
    ser.marker.size = 4
    ser.marker.format.fill.solid()
    ser.marker.format.fill.fore_color.rgb = rgb(col)
    ser.marker.format.line.color.rgb = rgb(col)
    for k in (19, 20, 23):
        dl = ser.points[k].data_label
        dl.has_text_frame = False
        dl.position = {19: XL_LABEL_POSITION.LEFT, 20: XL_LABEL_POSITION.BELOW}.get(k, XL_LABEL_POSITION.ABOVE)
        dl.number_format, dl.number_format_is_linked = fmt, False
        dl.show_value = True
        dl.font.size, dl.font.bold, dl.font.color.rgb = Pt(9), True, rgb(RED if k == 20 else FG)
    va = ch.value_axis
    va.minimum_scale, va.maximum_scale = lo, hi
    axis_dark(va, grid=True, visible=False)
    axis_dark(ch.category_axis, grid=False)
    ch.category_axis.tick_labels.font.size = Pt(8)
    cax = ch.category_axis._element
    anchor = cax.find(qn("c:noMultiLvlLbl"))
    for tag, val in (("c:tickLblSkip", "5"), ("c:tickMarkSkip", "5")):
        e = etree.Element(qn(tag))
        e.set("val", val)
        if anchor is not None:
            anchor.addprevious(e)
        else:
            cax.append(e)
rect(s, 0.6, 4.75, 6.0, 2.1, fill=CARD, line=GREEN)
tb(s, 0.85, 4.85, 5.6, 1.9, [[("THE RANKING HELD", {"font": HEAD, "size": 28, "color": GREEN})],
                             [("+17.3 pts", {"bold": True, "size": 20}), ("  more winners caught than the baseline, 2020–23", {})],
                             [("95% CI +9.1 to +27.7. It beat the baseline in every year, including 2020.",
                               {"color": MUTED, "size": 12})]], size=14)
rect(s, 6.75, 4.75, 5.98, 2.1, fill=CARD, line=RED)
tb(s, 7.0, 4.85, 5.6, 1.9, [[("THE PERCENTAGES DIDN'T", {"font": HEAD, "size": 28, "color": RED})],
                            [("Predicted 43% winners; 26% won.", {"bold": True, "size": 18})],
                            [("So the policy uses the rank only (top 20%), never the percentage as a forecast, and "
                              "recalibrates every year. On 2016–19 it was right on: 35% predicted, 36% won.",
                              {"color": MUTED, "size": 12})]], size=14)
source(s, "Yearly counts and box office: films_clean.csv, the 4,941-film population (Edwards-A10 §14b view). Stress results: Sorensen-A10 §5d; "
          "calibration: A10-master §5a–5b.")
notes(s, "[6:10-6:55] Then COVID hit. These are the same 4,941 films by year. In 2020 the number of films in our data "
         "fell from about 200 a year to 67, US box office fell from 11 billion dollars to 1.3, and only one film in "
         "six was a winner. The industry still hasn't fully recovered. So the real question: does a model trained on "
         "2000 to 2015 still work in a market that broke? The ranking did. It beat the baseline by 17 points and won in "
         "every single year. But its percentages didn't: it expected 43 percent winners and only 26 percent won, "
         "because it learned from a healthier market. That's why the policy uses only the rank, the top 20 percent, "
         "and never reads the percentage as a forecast, and why we recalibrate every year.")

# ====================================================================== 10. Why trust
s = new_slide()
head(s, "Why you can trust these numbers", kicker="Verification")
tiles = [("BEFORE-RELEASE INPUTS ONLY", None),
         ("CHOICES MADE ON 2000–15 ONLY", "Features, settings and model type were all chosen with cross-validation "
                                          "inside the training years. The test was opened once."),
         ("FIVE MODEL TYPES, ONE CHOICE", None),
         ("0 OF 50", "hand-checked title matches were wrong in the key data join."),
         ("5 OF 5", "key decision numbers recalculated by Matt with separate code (test counts, baseline, model, "
                    "confidence interval, AUC). All matched, after it caught an 18-film error we fixed."),
         ("1 AI ERROR CAUGHT", "An AI-suggested \"≥ 50 votes\" filter would have quietly removed 378 films, mostly "
                               "flops. Removed before modeling.")]
for i, (t, d) in enumerate(tiles):
    x = 0.6 + (i % 3) * 4.1
    y = 1.75 + (i // 3) * 2.6
    rect(s, x, y, 3.9, 2.4, fill=CARD)
    tb(s, x + 0.25, y + 0.2, 3.45, 0.9, t, size=26 if len(t) < 9 else 22, font=HEAD, color=GREEN)
    if d:
        tb(s, x + 0.25, y + 0.95, 3.45, 1.4, d, size=13, color=FG)
# tile 1: what we left out
tb(s, 0.85, 2.3, 3.45, 0.3, "Left out, because they're only known after release:", size=11, color=MUTED)
left_out = ["Critic and audience scores (Rotten Tomatoes)", "Votes and popularity (TMDB)",
            "Opening weekend and theater counts", "Worldwide box office", "Home-video sales",
            "\"Blank field\" flags (worth 0.037 AUC of fake skill)"]
tb(s, 0.85, 2.6, 3.45, 1.5, [[("•  " + f, {})] for f in left_out], size=11, after=1)
# tile 3: tiny model table
mx, my = 0.6 + 2 * 4.1 + 0.25, 1.75 + 0.62
mt = s.shapes.add_table(6, 3, Inches(mx), Inches(my), Inches(3.4), Inches(1.32)).table
for j, cw in enumerate((1.7, 0.7, 1.0)):
    mt.columns[j].width = Inches(cw)
mrows = [("Model (CV 2000–15)", "AUC", "Caught @20%"), ("Logistic (chosen)", "0.775", "39.1%"), ("XGBoost", "0.760", "37.5%"),
         ("Boosting", "0.759", "37.0%"), ("Random forest", "0.756", "38.7%"), ("Single tree", "0.708", "32.4%")]
for r_, row in enumerate(mrows):
    mt.rows[r_].height = Inches(0.22)
    for c_, v in enumerate(row):
        cell = mt.cell(r_, c_)
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(CARD2 if r_ == 0 else CARD)
        cell.margin_left = cell.margin_right = Inches(0.04)
        cell.margin_top = cell.margin_bottom = Inches(0.0)
        para = cell.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.LEFT if c_ == 0 else PP_ALIGN.CENTER
        run = para.add_run()
        run.text = v
        run.font.size, run.font.name = Pt(10), BODY
        run.font.bold = r_ <= 1
        run.font.color.rgb = rgb(MUTED if r_ == 0 else (GREEN if r_ == 1 else FG))
tb(s, 0.6 + 2 * 4.1 + 0.25, 3.72, 3.45, 0.4, "Top four tie. We kept the one we can explain, with the most accurate "
                                            "percentages.", size=10, color=MUTED)
source(s, "A10-master §2–4; Sorensen-A10 §4d (hand-check), §6c (blank-field leak), §11 (Appendix D rebuild), §12 (AI correction).")
notes(s, "[6:55-7:35] Why should you trust any of this? Six reasons. First, every input is something the studio knows "
         "before opening day; we even threw out a signal that looked useful, blank fields in the databases, because "
         "flops are simply the films nobody bothered to document, and keeping it would have faked about 0.04 of AUC. "
         "Second, every choice was made on the training years only. Third, four of five model types tied, and we "
         "picked the explainable one. Fourth, Matt hand-checked 50 title matches and found none wrong. Fifth, Matt "
         "rebuilt the five decision numbers with separate code; that caught an 18-film error, which we fixed and "
         "reran. And sixth, we caught an AI mistake: a vote-count filter would have quietly removed 378 films, mostly "
         "flops, which are exactly what the model needs to learn from.")

# ====================================================================== 11. Where it's wrong
s = new_slide()
head(s, "Where it gets it wrong", kicker="Failure slices and risks")
cases = [("hero_cars3.png", "CARS 3 (2017)", RED, "Model: top 4% of its year · 79% chance",
          "Actual: 0.87× in the US, but $384M worldwide.",
          "The label counts US theaters only. Expensive late sequels earn abroad."),
         ("hero_sof.png", "SOUND OF FREEDOM (2023)", GREEN, "Model: bottom 29% of its year · 27% chance",
          "Actual: 12× its budget.",
          "Small distributor, crowdfunded marketing: things public data can't see.")]
for i, (pic, t, c, m, a, why) in enumerate(cases):
    x = 0.6 + i * 3.75
    rect(s, x, 1.7, 3.55, 5.15, fill=CARD, line=c)
    img(s, pic, x + 0.12, 1.82, w=3.31)
    tb(s, x + 0.25, 3.15, 3.1, 0.4, t, size=24, font=HEAD, color=c)
    tb(s, x + 0.25, 3.6, 3.1, 3.2, [[(m, {"bold": True})], [(a, {})], [(why, {"color": MUTED})]], size=13, after=8)
rect(s, 8.1, 1.7, 4.63, 2.45, fill=CARD)
tb(s, 8.3, 1.8, 4.3, 2.3, [[("BLIND SPOTS", {"font": HEAD, "size": 24, "color": AMBER})],
                           [("Specialty and foreign films: ", {"bold": True}),
                            ("it picked 2 of 39 specialty-label winners and 0 of 7 non-US winners.", {})],
                           [("Studio-only slates: ", {"bold": True}), ("no clear edge over a studio-only baseline.", {})]],
   size=12, after=6)
rect(s, 8.1, 4.3, 4.63, 2.55, fill=CARD)
tb(s, 8.3, 4.4, 4.3, 2.4, [[("RISKS", {"font": HEAD, "size": 24, "color": RED})],
                           [("Franchise fatigue: ", {"bold": True}), ("it leans on \"sequel + major studio\"; in 2023 Fast X "
                                                                     "(0.43×) and Indiana Jones 5 (0.59×) missed.", {})],
                           [("Streaming-first releases ", {"bold": True}), ("shrink US theatrical returns.", {})],
                           [("Drift: ", {"bold": True}), ("percentages run high after market shocks.", {})]],
   size=12, after=5)
source(s, "Film ranks: final model (A10-master §4f) scored on 2016–23. Blind spots: Sorensen-A10 §8c; 2023 misses: §5d; studio-only: §7c.")
notes(s, "[7:35-8:15] Where does it get it wrong? Two real films. Cars 3: the model loved it, top 4 percent of 2017, a "
         "G-rated Pixar sequel from a studio with a great record. It made only 87 cents per budget dollar in US "
         "theaters, but 384 million worldwide. That's a limit of our label as much as the model: we only count US "
         "theaters. Sound of Freedom, the opposite: bottom 29 percent, and it earned 12 times its budget. It came "
         "from a small distributor with crowdfunded marketing, which no public dataset captures. Those are the "
         "blind spots: it almost never picks specialty or foreign winners, which is why the policy gives them their "
         "own review lane. And the risks we'd watch: franchise fatigue, since it leans on sequels from major studios; "
         "streaming-first releases; and percentages drifting high after shocks.")

# ====================================================================== 12. How it would run (live demo)
s = new_slide()
head(s, "How it would run: live", kicker="Deployment · Greenlight demo")
img(s, "doomsday.png", 0.6, 1.7, h=5.2)
x = 0.6 + 5.2 * 2242 / 1752 + 0.3
w = W - 0.6 - x
policy = [("RANK, DON'T DECIDE", "Top 20% by rank each year go first. Every film still gets its normal review."),
          ("REVIEW LANE", "The top 20% of specialty and foreign films get a look too: about 21 extra films a year, 42% "
                          "of them winners."),
          ("PEOPLE IN CHARGE", "The acquisitions head owns it. Analysts see each rank and why, make every call, and "
                               "log disagreements."),
          ("NEVER", "An automatic reject, or any score of named people."),
          ("STOP RULE · FALLBACK", "Stop if it's under +5 pts over the baseline for two years or drifts 10+ pts after a "
                                   "refit. Fallback: the baseline in a spreadsheet.")]
y = 1.7
for t, d in policy:
    tb(s, x, y, w, 1.0, [[(t, {"font": HEAD, "size": 18, "color": GREEN})], [(d, {"size": 11, "color": FG})]], after=0)
    y += 1.04
source(s, "Screenshot: Greenlight Coming Soon (live app). Policy: Sorensen-A10 §8d (Launch Contract); review lane: §8c.")
notes(s, "[8:15-9:30] LIVE DEMO. Switch to Greenlight. (1) Coming Soon: open Avengers: Doomsday, the biggest film "
         "coming. Show the chance, and the bars for what's driving it: the huge budget hurts, sequel and Disney's "
         "track record help. Point out it's a toss-up, not a lock, which is the Indiana Jones and Cars 3 lesson. "
         "(2) Click 'What if? Change it in Build a movie' and change one thing, like a smaller budget, to show how "
         "the score moves. This is the deployed version of the model: the policy on the right is how a team would "
         "use it. It ranks, people decide, specialty and foreign films get their own lane, and there's a stop rule "
         "and a spreadsheet fallback. Note: the app's percentages come from its own refit; the decision numbers in "
         "this deck come from the locked model.")

# ====================================================================== 13. Value
s = new_slide()
head(s, "Is it worth it?", kicker="Value and uncertainty")
rect(s, 0.6, 1.7, 5.4, 5.15, fill=CARD)
tb(s, 0.85, 1.85, 5.0, 0.4, "ONE SWAP, IN REAL MONEY", size=22, font=HEAD, color=AMBER)
img(s, "hero_cars3.png", 0.85, 2.35, w=4.9)
rows = [("Budget", "$175M"), ("US box office", "$153M"), ("Return", "0.87×  (not a winner)")]
yy = 3.95
for k, v in rows:
    tb(s, 0.85, yy, 2.0, 0.35, k, size=14, color=MUTED)
    tb(s, 2.9, yy, 2.9, 0.35, v, size=14, bold=True, color=RED if "0.87" in v else FG)
    yy += 0.42
tb(s, 0.85, 5.35, 5.0, 1.4, "Each corrected pick swaps a film like this out of the priority group for one that clears "
                            "1.25×. With a median budget of $20M, one good swap is worth far more than an analyst's time.",
   size=12, color=MUTED)
stat(s, 6.3, 1.65, 3.2, "4.4", "more winners in the priority group per 100 films scored (95% CI 2.9 to 6.1)",
     color=GREEN, big_size=54)
cd = CategoryChartData()
cd.categories = ["Every pick acted on", "1 in 2", "1 in 4", "1 in 10"]
cd.add_series("Break-even", (0.23, 0.45, 0.90, 2.25))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(9.55), Inches(2.0), Inches(3.2), Inches(2.6), cd)
ch = gf.chart
style_chart(ch, 10)
ch.has_legend = False
pl = ch.plots[0]
pl.gap_width = 45
pl.series[0].format.fill.solid()
pl.series[0].format.fill.fore_color.rgb = rgb(AMBER)
pl.has_data_labels = True
pl.data_labels.number_format, pl.data_labels.number_format_is_linked = '0.00"×"', False
pl.data_labels.font.size, pl.data_labels.font.color.rgb = Pt(10), rgb(FG)
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
axis_dark(ch.value_axis, grid=False, visible=False)
axis_dark(ch.category_axis, grid=False)
ch.category_axis.reverse_order = True
ch.value_axis.maximum_scale = 3.0
tb(s, 9.55, 1.65, 3.2, 0.4, "BREAK-EVEN: WHAT ONE SWAP MUST BE WORTH", size=13, font=HEAD, color=MUTED)
tb(s, 9.55, 4.6, 3.2, 0.6, "× the yearly running cost per 100 films, by how often a flagged pick changes a deal",
   size=9, color=DIM)
rect(s, 6.3, 5.3, 6.43, 1.55, fill=CARD2, line=None)
tb(s, 6.5, 5.4, 6.1, 1.4, [[("What we can't know without a pilot: ", {"bold": True, "color": AMBER}),
                            ("how often a flagged film changes a deal, and what one swap is worth. We don't invent "
                             "dollar figures. That's exactly why we ask for a pilot, not a launch.", {})]], size=13)
source(s, "Sorensen-A10 §9a (4.4 per 100, CI 2.9–6.1; break-even 0.23×/0.45×/0.90×/2.25×; median budget ~$20M). Cars 3: films_clean.csv.")
notes(s, "[9:30-10:10] Is it worth it? For every 100 films scored, the model puts about 4.4 more winners into the "
         "priority group than the baseline does, and pushes the same number of films like Cars 3 out. Cars 3 "
         "cost 175 million dollars and returned 87 cents on the dollar in US theaters. We deliberately don't invent "
         "dollar values. Instead, the chart shows break-even: if every flagged pick changes a deal, one swap only "
         "has to be worth about a quarter of a year's running cost per 100 films. Even if only one in ten changes a "
         "deal, it needs to be worth about two and a quarter times. With a median budget of 20 million dollars, "
         "that's a low bar. But two numbers, how often a flag changes a deal and what a swap is worth, only come "
         "from a pilot.")

# ====================================================================== 14. The ask
s = new_slide()
head(s, "Decision requested today", kicker="The ask and the next gate")
asks = [(GREEN, "APPROVE", "a one-year shadow pilot on the broad slate: score every film, change no decisions, and "
                           "record what the flag would have changed and what happened."),
        (AMBER, "USE", "the baseline (genre × budget tier) for studio-only slates."),
        (RED, "DROP", "the director-track-record claim; report it as a null finding.")]
for i, (c, v, d) in enumerate(asks):
    y = 1.75 + i * 1.15
    rect(s, 0.6, y, 8.1, 1.0, fill=CARD, line=c)
    tb(s, 0.85, y + 0.17, 1.9, 0.7, v, size=34, font=HEAD, color=c)
    tb(s, 2.8, y + 0.1, 5.7, 0.85, d, size=14, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.6, 5.35, 8.1, 1.5, [[("What would make us revisit: ", {"bold": True, "color": AMBER}),
                             ("the pilot's act-on rate and swap value · studio data we can't see (marketing, script, cast) "
                              "· profit instead of box office · two years under the bar · streaming-first releases "
                              "becoming the norm.", {"color": MUTED})]], size=13)
rect(s, 9.05, 1.75, 3.68, 5.1, fill=CARD)
img(s, "qr.png", 9.5, 2.0, w=2.8)
tb(s, 9.2, 4.95, 3.4, 0.5, "TRY IT YOURSELF", size=26, font=HEAD, align=PP_ALIGN.CENTER, color=GREEN)
tb(s, 9.2, 5.5, 3.4, 1.2, "Look up a movie you love and see what the model would have said.", size=12, color=MUTED,
   align=PP_ALIGN.CENTER)
notes(s, "[10:10-10:40] So, three decisions. Approve a one-year shadow pilot on the broad slate. Use the baseline "
         "for studio-only slates. And drop the director claim. Here's what would make us revisit: the pilot's "
         "numbers on how often a flag changes a deal and what a swap is worth; studio data we can't see, like "
         "marketing spend or scripts; profit instead of box office; two years under the bar; or streaming-first "
         "releases becoming the norm. The QR code is up again: look up a movie you love and see what the model would "
         "have said. Thank you. We're happy to take questions.")

# ====================================================================== Appendix
s = new_slide()
set_key(s, "appendix-divider")
tb(s, 0.6, 2.6, 12, 1.4, "APPENDIX", size=96, font=HEAD, color=GREEN)
tb(s, 0.6, 3.95, 12, 0.8, "The harder numbers, for questions. Not part of the timed briefing.", size=20, color=MUTED)
notes(s, "Appendix: reference slides for Q&A only.")


def table(s, x, y, w, rows, col_w, size=11, head_color=GREEN, hl_row=None):
    nr, nc = len(rows), len(rows[0])
    t = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches((0.31 if nr > 9 else 0.36) * nr)).table
    for j, cw in enumerate(col_w):
        t.columns[j].width = Inches(cw)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j)
            c.fill.solid()
            c.fill.fore_color.rgb = rgb(CARD2 if i == 0 else (CARD if i % 2 else BG))
            c.margin_left = c.margin_right = Inches(0.08)
            c.margin_top = c.margin_bottom = Inches(0.03)
            tf = c.text_frame
            tf.paragraphs[0].text = ""
            run = tf.paragraphs[0].add_run()
            run.text = str(v)
            run.font.size = Pt(size)
            run.font.name = BODY
            run.font.bold = (i == 0) or (hl_row is not None and i == hl_row)
            run.font.color.rgb = rgb(head_color if i == 0 else (GREEN if hl_row == i else FG))
            if j > 0:
                tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    return t


def appendix(title, kicker, rows, col_w, src, note, size=11, hl=None, extra=None):
    s = new_slide()
    head(s, title, kicker=kicker, size=36)
    table(s, 0.6, 1.6, sum(col_w), rows, col_w, size=size + 2, hl_row=hl)
    rect(s, 0.6, 6.0, 12.15, 0.8, fill=CARD2, line=None)
    tb(s, 0.85, 6.05, 11.7, 0.7, [[("So what: ", {"bold": True, "color": AMBER}), (note, {})]], size=14,
       anchor=MSO_ANCHOR.MIDDLE)
    if extra:
        extra(s)
    source(s, src)
    notes(s, note)
    return s


appendix("Five model types, same features (cross-validation, 2000–15)", "Appendix A · model choice",
         [["Model", "AUC", "AUC 95% range", "Winners caught @20%", "Picks that won @20%", "Log loss"],
          ["Logistic regression (final)", "0.775", "0.761–0.790", "39.1%", "64.5%", "0.520"],
          ["XGBoost", "0.760", "0.745–0.776", "37.5%", "61.9%", "0.537"],
          ["Gradient boosting (sklearn)", "0.759", "0.744–0.775", "37.0%", "61.1%", "0.540"],
          ["Random forest", "0.756", "0.740–0.772", "38.7%", "63.8%", "0.544"],
          ["Decision tree", "0.708", "0.691–0.725", "32.4%", "53.4%", "0.575"],
          ["Baseline (genre × budget tier)", "0.609", "0.589–0.629", "29.2%", "48.2%", "—"]],
         [3.8, 1.3, 1.8, 2.0, 2.0, 1.3], "A10-master §4c (5-fold CV inside 2000–15, 3,714 films, seed 560).",
         "Four model types tie (overlapping ranges). Logistic regression kept: as accurate, lowest log loss (best "
         "calibrated), every effect testable as an odds ratio.", hl=1)

appendix("All 12 features pass a likelihood-ratio test", "Appendix B · feature fit",
         [["Feature", "Terms", "LR χ²", "AIC if removed (+ = worse)", "p-value"],
          ["Budget (log + curve)", "2", "162.1", "+158.1", "6e-36"], ["Distributor group", "3", "104.7", "+98.7", "2e-22"],
          ["MPAA rating", "4", "96.7", "+88.7", "5e-20"], ["Sequel", "1", "53.5", "+51.5", "3e-13"],
          ["Primary genre", "14", "50.0", "+22.0", "6e-06"], ["Company track record", "3", "40.9", "+34.9", "7e-09"],
          ["Origin (US / non-US)", "2", "36.3", "+32.3", "1e-08"], ["Major studio producing", "1", "30.5", "+28.5", "3e-08"],
          ["Runtime", "1", "25.7", "+23.7", "4e-07"], ["Same-rating competition", "1", "19.5", "+17.5", "1e-05"],
          ["Director track record", "3", "14.9", "+8.9", "0.002"], ["Release weekday", "2", "12.6", "+8.6", "0.002"]],
         [4.0, 1.2, 1.4, 3.0, 1.6], "A10-master §4f: 37 terms, McFadden pseudo-R² 0.197, AIC 3,857.",
         "Every feature improves fit on the training years. Director track record is the weakest and adds nothing to "
         "the picks once company record is known (Appendix F, S2).", size=10)

appendix("What carries the model: drop one feature at a time", "Appendix C · ablation (CV, 2000–15)",
         [["Feature dropped", "AUC lost", "Winners caught lost (pts)"],
          ["Budget (curve)", "0.026", "1.7"], ["Distributor group", "0.016", "0.2"], ["MPAA rating", "0.010", "1.1"],
          ["Sequel", "0.008", "0.9"], ["Company track record", "0.005", "0.2"],
          ["Origin, major producer", "0.004 each", "−0.2 to 0.2"], ["Runtime, same-rating competition", "0.003 each", "0.0 to 0.9"],
          ["Primary genre", "0.002", "−0.7"], ["Director track record", "0.001", "−0.2"], ["Release weekday", "0.000", "0.2"]],
         [5.0, 2.0, 3.0], "Sorensen-A10 §6d (full model AUC 0.770, recall 38.3% on the same folds).",
         "Five features carry the model: budget, distributor, rating, sequel, company record. No single feature is "
         "essential: dropping budget still leaves AUC 0.744.")

appendix("Leakage and time-order decisions", "Appendix D · variable discipline",
         [["Decision", "Why", "Effect"],
          ["Inputs limited to what a studio controls before release (A6)", "Reviews, votes, box office are post-release", "No post-release input in the model"],
          ["Blank-field (_missing) flags left out", "Blanks mark undocumented flops", "Would add +0.037 AUC of fake skill"],
          ["\"≥ 50 votes\" row filter removed (AI suggestion)", "Vote count is post-release; drops flops", "378 films kept (only 10.6% winners)"],
          ["Budget repaired before the $1M floor (PR #15)", "TMDB typos crossed the floor", "18 films corrected; numbers rerun"],
          ["Label = US box office (A7)", "618 \"worldwide\" figures were US-only", "Consistent label for all films"],
          ["All prep learned on 2000–15 only", "No peeking at test years", "Test opened once on a frozen model"]],
         [4.6, 4.0, 3.5], "A10-master §2f, §3; Sorensen-A10 §6c, §11, §12a.",
         "These are the choices a skeptic should ask about first.", size=10)


def calib_extra(s):
    pass


appendix("Calibration: predicted vs actual winners, by fifth", "Appendix E · uncertainty",
         [["Fifth of predicted chance", "Test 2016–19: predicted", "Test: actual", "Stress 2020–23: predicted", "Stress: actual"],
          ["Lowest 20%", "3%", "1%", "5%", "3%"], ["2", "17%", "25%", "24%", "19%"], ["3", "33%", "27%", "42%", "22%"],
          ["4", "49%", "46%", "61%", "31%"], ["Highest 20%", "73%", "80%", "82%", "58%"],
          ["All films", "35%", "36%", "43%", "26%"]],
         [3.4, 2.4, 1.8, 2.6, 1.8], "A10-master §5a (test), §5b (stress).",
         "On the test years the percentages are close; after COVID every fifth is too high. Hence: rank only, "
         "recalibrate yearly.", hl=6)

appendix("Every test year, and the COVID years", "Appendix F · per-year results",
         [["Year", "Films", "Winners", "Baseline: caught", "Model: caught", "Baseline: picks won", "Model: picks won", "Model AUC"],
          ["2016", "256", "79", "29%", "51%", "45%", "78%", "0.848"], ["2017", "209", "67", "31%", "48%", "50%", "76%", "0.793"],
          ["2018", "207", "80", "35%", "42%", "68%", "83%", "0.853"], ["2019", "184", "80", "32%", "38%", "70%", "81%", "0.806"],
          ["2020", "67", "11", "27%", "36%", "23%", "31%", "0.649"], ["2021", "100", "18", "33%", "67%", "30%", "60%", "0.872"],
          ["2022", "105", "34", "29%", "50%", "48%", "81%", "0.841"], ["2023", "99", "35", "23%", "31%", "40%", "55%", "0.701"]],
         [1.0, 1.0, 1.2, 1.6, 1.7, 1.9, 2.0, 1.4], "A10-master §5b (frozen model, top 20% each year).",
         "The model beats the baseline on both measures in every year. 2020 (67 films) and 2023 (franchise misses) are "
         "the weakest.")

appendix("Regression detail: predicting the return itself", "Appendix G · regression (log US multiple)",
         [["Out of sample", "MAE (log)", "RMSE (log)", "R²", "Typical miss"],
          ["CV 2000–15: regression", "1.18", "1.64", "0.38", "2.3×"], ["CV 2000–15: baseline (genre × tier average)", "1.45", "1.99", "0.09", "2.9×"],
          ["2016–19 test: regression", "1.21", "1.62", "0.38", "2.5×"], ["2016–19 test: baseline", "1.48", "2.02", "0.04", "3.2×"],
          ["2016–19 test: overall average", "1.57", "2.06", "−0.01", "3.6×"],
          ["2020–23 stress: regression", "1.30", "1.68", "0.24", "3.0×"], ["2020–23 stress: baseline", "1.33", "1.90", "0.03", "2.5×"]],
         [4.6, 1.6, 1.6, 1.2, 1.8], "Sorensen-A10 §15a. Error cut vs baseline on test: 0.28 log units (95% CI 0.20 to 0.35).",
         "Top fifth by predicted return: predicted median 2.24×, actual 2.11×, 74% winners. Picking top 20% by "
         "predicted return catches 40.5% of winners vs 44.4% for the classifier.", hl=3)

appendix("Robustness: other winner lines, and studio-only slates", "Appendix H · sensitivity and failure slice",
         [["Check", "Period", "Baseline → model (winners caught)", "Gain (95% CI)", "AUC baseline → model"],
          ["Winner line 1×", "2016–19", "28.3% → 37.3%", "+9.0 (+5.4 to +13.2)", "0.605 → 0.804"],
          ["Winner line 1× ", "2020–23", "30.6% → 36.3%", "+5.6 (−1.6 to +14.5)", "0.631 → 0.747"],
          ["Winner line 1.25× (main)", "2016–19", "32.0% → 44.4%", "+12.4 (+8.1 to +17.1)", "0.618 → 0.828"],
          ["Winner line 1.5×", "2016–19", "34.9% → 46.8%", "+11.9 (+8.1 to +18.7)", "0.632 → 0.830"],
          ["Studio-only vs studio baseline", "2016–19", "32.9% → 34.3%", "+1.4 (−2.3 to +6.1)", "0.672 → 0.796"],
          ["Studio-only vs studio baseline", "2020–23", "34.7% → 38.9%", "+4.2 (−1.5 to +16.9)", "0.649 → 0.708"]],
         [3.4, 1.4, 2.8, 2.6, 2.0], "Sorensen-A10 §6a (threshold), §7c (studio-only). Bootstrap draw order differs slightly from master §5a.",
         "The gain doesn't depend on where the winner line is drawn on the test years. Studio-only: no clear edge, "
         "hence 'keep it simple'.", hl=3, size=10)

prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
