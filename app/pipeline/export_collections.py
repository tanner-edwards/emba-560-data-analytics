"""Canned collections for the app's home page rows and /collection pages.

Reads data/clean/films_clean.csv, the Wikidata Oscar snapshot, and the app's films.json (for the film list and the
out-of-fold chances). Writes app/web/public/data/collections.json:
  collections: slug -> {title, blurb, group, films: [[uid, note], ...]}   (note = the short stat under each poster)
  groups:      [{name, slugs}]                                           (home page order)
  franchises:  [{slug, name, n, gross, win_rate, cover, films}]          (franchise index, biggest US gross first)

Money is US box office (the same basis as the winner line), so "profit" here = US gross minus budget.
Run from the repo root after export_app_data.py:  .venv/bin/python app/pipeline/export_collections.py
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "app" / "web" / "public" / "data"
OSCARS = sorted((ROOT / "data" / "raw" / "wikidata").glob("wikidata_film_oscars_*.csv"))[-1]
N = 60          # films per list
WIDE = 600      # a wide release played in 600+ theaters

films_app = {f["uid"]: f for f in json.loads((WEB / "films.json").read_text())}
F = pd.read_csv(ROOT / "data" / "clean" / "films_clean.csv", low_memory=False)
F = F[F["film_uid"].isin(films_app)].copy()
F["chance"] = F["film_uid"].map(lambda u: films_app[u]["chance"])
F["chance_src"] = F["film_uid"].map(lambda u: films_app[u]["chanceSrc"])
P = F[F["in_population"]].copy()  # 2000-23 films with a US box office and budget
P["mult"] = P["us_multiple"]
P["profit"] = P["domestic_gross"] - P["fin_budget"]
P["wide"] = P["bom_max_theaters"] >= WIDE


def M(v):
    a = abs(v)
    s = f"${a / 1e9:.2f}B" if a >= 1e9 else f"${a / 1e6:.0f}M" if a >= 1e6 else f"${a / 1e3:.0f}K"
    return s


def X(v):
    return f"{v:.0f}×" if v >= 10 else f"{v:.1f}×" if v >= 0.1 else f"{v:.2f}×"


def pick(df, hook, support):
    return [[u, hook(r), support(r)] for u, r in zip(df["film_uid"], df.to_dict("records"))]


def summary(df):
    """One line about the whole list: how the group did at the box office."""
    d = df[df["us_multiple"].notna()]
    if not len(d):
        return ""
    w = d["winner"].astype(bool)
    return f"Median return {X(d['us_multiple'].median())} · {int(w.sum())} of {len(d)} were winners (1.25×+)"


collections, groups = {}, []


# Lists picked by return or profit would get a pointless "60 of 60 were winners" line, so they skip the summary.
NO_SUMMARY = {"biggest-profit", "biggest-returns", "biggest-flops", "lowest-returns", "panned-but-paid",
              "loved-but-lost", "sure-things"}


def num(v):
    return None if pd.isna(v) else float(v)


def chart_rows(df):
    """Chart rows: uid, title, year, budget, US gross, return, critics %, audiences % (films with box office only)."""
    d = df[df["domestic_gross"].notna() & df["fin_budget"].notna()]
    return [[r["film_uid"], r["title"], int(r["year"]), float(r["fin_budget"]), float(r["domestic_gross"]),
             round(float(r["domestic_gross"] / r["fin_budget"]), 3), num(r["critic_pct_fresh"]), num(r["audience_score"])]
            for r in d.to_dict("records")]


def stats(df):
    """Numbers about the whole collection, for the stat strip."""
    d = df[df["domestic_gross"].notna() & df["fin_budget"].notna()]
    return {"n": len(df), "with_money": len(d), "budget": float(d["fin_budget"].sum()), "gross": float(d["domestic_gross"].sum()),
            "wins": int(d["winner"].astype(bool).sum()), "median_mult": num((d["domestic_gross"] / d["fin_budget"]).median()),
            "critics": num(df["critic_pct_fresh"].mean()), "audiences": num(df["audience_score"].mean())}


def add(group, slug, title, blurb, df, hook, support):
    collections[slug] = {"title": title, "blurb": blurb, "group": group, "summary": "" if slug in NO_SUMMARY else summary(df),
                         "stats": stats(df), "chart": chart_rows(df.head(15)), "films": pick(df, hook, support)}
    if not groups or groups[-1]["name"] != group:
        groups.append({"name": group, "slugs": []})
    groups[-1]["slugs"].append(slug)


# The season (listed first in December's spirit; move it down after the holidays) ------------------------------------
# Hand-picked (2026-12-03): titles with Christmas/holiday words, minus false hits (Me, Myself & Irene; Self/less;
# Mr. Bean's Holiday; Life Itself; Last Holiday; I Can Do Bad All By Myself), plus holiday films without the words
# in the title (Love Actually, The Family Stone, Daddy's Home 2, ...). Hanukkah's Eight Crazy Nights counts too.
HOLIDAY = [
    ("How the Grinch Stole Christmas", 2000), ("The Grinch", 2018), ("The Polar Express", 2004), ("Elf", 2003),
    ("The Holiday", 2006), ("A Christmas Carol", 2009), ("Last Christmas", 2019), ("The Nutcracker and the Four Realms", 2018),
    ("A Bad Moms Christmas", 2017), ("Bad Santa", 2003), ("Bad Santa 2", 2016), ("Office Christmas Party", 2016),
    ("Krampus", 2015), ("Arthur Christmas", 2011), ("The Santa Clause 2", 2002), ("The Santa Clause 3: The Escape Clause", 2006),
    ("Four Christmases", 2008), ("Christmas with the Kranks", 2004), ("A Very Harold & Kumar Christmas", 2011),
    ("Joyeux Noel", 2005), ("Black Christmas", 2006), ("Black Christmas", 2019), ("Surviving Christmas", 2004),
    ("Almost Christmas", 2016), ("The Best Man Holiday", 2013), ("The Nutcracker: The Untold Story", 2010),
    ("A Madea Christmas", 2013), ("This Christmas", 2007), ("The Christmas Candle", 2013),
    ("George Balanchine's The Nutcracker", 2011), ("Love Actually", 2003), ("The Family Stone", 2005), ("Fred Claus", 2007),
    ("Deck the Halls", 2006), ("The Nativity Story", 2006), ("Unaccompanied Minors", 2006), ("The Night Before", 2015),
    ("Daddy's Home 2", 2017), ("Violent Night", 2022), ("Love the Coopers", 2015), ("The Star", 2017), ("Carol", 2015),
    ("Eight Crazy Nights", 2002),
]
hol = P[[(t, int(y)) in set(HOLIDAY) for t, y in zip(P["title"], P["year"])]]
assert len(hol) == len(HOLIDAY), f"holiday list: matched {len(hol)} of {len(HOLIDAY)}"
add("The season", "holiday-movies", "Holiday movies", "Christmas and holiday films in our data, biggest return first. Exactly the kind of bet studios make every December.",
    hol.sort_values("mult", ascending=False), lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US", lambda r: f"on a {M(r['fin_budget'])} budget")


# Money ----------------------------------------------------------------------------------------------------------------
add("The money", "biggest-profit", "Biggest US profit", "US box office minus budget, biggest first.",
    P.nlargest(N, "profit"), lambda r: f"{M(r['profit'])} profit", lambda r: f"on a {M(r['fin_budget'])} budget ({X(r['mult'])})")
add("The money", "biggest-returns", "Biggest returns", "US box office as a multiple of budget, any budget.",
    P.nlargest(N, "mult"), lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US", lambda r: f"on a {M(r['fin_budget'])} budget")
add("The money", "biggest-flops", "Biggest flops", "Most money short of budget at the US box office, wide releases only.",
    P[P["wide"] & (P["profit"] < 0)].nsmallest(N, "profit"), lambda r: f"{M(-r['profit'])} lost", lambda r: f"on a {M(r['fin_budget'])} budget")
add("The money", "lowest-returns", "Lowest returns", "Smallest US return on budget, for wide releases with budgets of $20M or more.",
    P[P["wide"] & (P["fin_budget"] >= 20e6)].nsmallest(N, "mult"), lambda r: f"{r['mult']:.0%} of budget back", lambda r: f"{M(r['domestic_gross'])} US on {M(r['fin_budget'])}")
add("The money", "biggest-budgets", "Biggest budgets", "The most expensive films, and how they did.",
    P.nlargest(N, "fin_budget"), lambda r: f"{M(r['fin_budget'])} budget", lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US")

# Oscars (Wikidata snapshot: the six major categories) -------------------------------------------------------------------
o = pd.read_csv(OSCARS)
o["cat"] = o["awardLabel"].str.replace("Academy Award for Best ", "", regex=False)
o["uid"] = "tmdb-" + o["tmdb_id"].astype(str)
won = o[o["kind"] == "won"].groupby("uid")["cat"].apply(list)
bp = o[o["cat"] == "Picture"].groupby("uid")["kind"].apply(lambda s: "won" if (s == "won").any() else "nominated")
O = F[F["film_uid"].isin(bp.index) | F["film_uid"].isin(won.index)].copy()
O["bp"] = O["film_uid"].map(bp)
O["wins"] = O["film_uid"].map(won).apply(lambda v: v if isinstance(v, list) else [])
O["n_wins"] = O["wins"].str.len()
O = O.sort_values("release_date", ascending=False)


def rev(r):
    c, a = r.get("critic_pct_fresh"), r.get("audience_score")
    if pd.notna(c) and pd.notna(a):
        return f"Critics {c:.0f}% · Audiences {a:.0f}%"
    return f"on a {M(r['fin_budget'])} budget" if pd.notna(r.get("fin_budget")) else ""
add("Awards", "best-picture-winners", "Best Picture winners", "Oscar Best Picture winners in our data, newest first.",
    O[O["bp"] == "won"], lambda r: f"{X(r['us_multiple'])} return · {M(r['domestic_gross'])} US" if pd.notna(r['us_multiple']) else "no US box office", lambda r: rev(r))
add("Awards", "best-picture-nominees", "Best Picture nominees", "Every Best Picture nominee in our data, newest first.",
    O[O["bp"].notna()], lambda r: f"{X(r['us_multiple'])} return · {M(r['domestic_gross'])} US" if pd.notna(r['us_multiple']) else "no US box office", lambda r: ("Won · " if r["bp"] == "won" else "") + rev(r))
add("Awards", "most-oscars", "Most big-six Oscars", "Most wins across Picture, Director and the four acting awards.",
    O[O["n_wins"] >= 2].sort_values(["n_wins", "year"], ascending=[False, False]),
    lambda r: f"{r['n_wins']} Oscars", lambda r: f"{X(r['us_multiple'])} return · {M(r['domestic_gross'])} US" if pd.notna(r['us_multiple']) else "no US box office")

# Reviews vs. money (wide releases with both scores) ---------------------------------------------------------------------
R = P[P["wide"] & P["critic_pct_fresh"].notna() & P["audience_score"].notna()].copy()
R["gap"] = R["critic_pct_fresh"] - R["audience_score"]
scores = lambda r: f"Critics {r['critic_pct_fresh']:.0f}% · Audiences {r['audience_score']:.0f}%"
add("Reviews vs. money", "critics-not-audiences", "Critics loved, audiences didn't", "Biggest gap with critics on top.",
    R[R["gap"] >= 25].nlargest(N, "gap"), scores, lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US")
add("Reviews vs. money", "audiences-not-critics", "Crowd-pleasers critics hated", "Biggest gap with audiences on top.",
    R[R["gap"] <= -25].nsmallest(N, "gap"), scores, lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US")
add("Reviews vs. money", "panned-but-paid", "Panned, but paid off", "Critics gave them under 40%, and they were winners anyway. Biggest return first.",
    R[(R["critic_pct_fresh"] < 40) & R["winner"].astype(bool)].nlargest(N, "mult"), lambda r: f"Critics {r['critic_pct_fresh']:.0f}%", lambda r: f"still returned {X(r['mult'])} · {M(r['domestic_gross'])} US")
add("Reviews vs. money", "loved-but-lost", "Loved, but lost money",
    "Critics and audiences both 60%+, yet the US box office didn't cover the budget. Biggest loss first.",
    R[(R["critic_pct_fresh"] >= 60) & (R["audience_score"] >= 60) & (R["profit"] < 0)].nsmallest(N, "profit"),
    lambda r: f"{M(-r['profit'])} lost · {M(r['domestic_gross'])} US on {M(r['fin_budget'])}", scores)

# The model --------------------------------------------------------------------------------------------------------------
add("The model", "fooled-the-model", "Movies that fooled the model", "Low predicted chance, big return. Scored by a model that never saw the film.",
    P[(P["chance_src"] == "oof") & (P["chance"] < 0.2) & (P["mult"] >= 5) & (P["fin_budget"] >= 10e6)].nlargest(N, "mult"),
    lambda r: f"Model gave it {r['chance']:.0%}", lambda r: f"returned {X(r['mult'])} · {M(r['domestic_gross'])} US")
add("The model", "sure-things", "Sure things that delivered", "The model's most confident picks that came through.",
    P[(P["chance_src"] == "oof") & P["winner"].astype(bool)].nlargest(N, "chance"),
    lambda r: f"Model gave it {r['chance']:.0%}", lambda r: f"returned {X(r['mult'])} · {M(r['domestic_gross'])} US")

# Franchises (a film can belong to several, e.g. "Marvel Cinematic Universe|Avengers") --------------------------------
fr = P[P["franchise"].fillna("(none)") != "(none)"].assign(name=lambda d: d["franchise"].str.split("|")).explode("name")
fr["name"] = fr["name"].str.strip()
franchises = []
for name, g in fr.groupby("name"):
    if len(g) < 3:
        continue
    g = g.sort_values("release_date")
    best, worst = g.loc[g["mult"].idxmax()], g.loc[g["mult"].idxmin()]
    franchises.append({
        "slug": "franchise-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"), "name": name, "n": len(g),
        "gross": float(g["domestic_gross"].sum()), "budget": float(g["fin_budget"].sum()),
        "win_rate": float(g["winner"].astype(bool).mean()), "wins": int(g["winner"].astype(bool).sum()),
        "best": best["film_uid"], "worst": worst["film_uid"],
        "cover": g.loc[g["domestic_gross"].idxmax(), "film_uid"],
        # chart rows in release order: uid, short title, year, budget, US gross, return, critics, audiences
        "chart": [[r["film_uid"], r["title"], int(r["year"]), float(r["fin_budget"]), float(r["domestic_gross"]), round(float(r["mult"]), 3),
                   None if pd.isna(r["critic_pct_fresh"]) else float(r["critic_pct_fresh"]),
                   None if pd.isna(r["audience_score"]) else float(r["audience_score"])] for r in g.to_dict("records")],
        "films": pick(g, lambda r: f"{X(r['mult'])} return · {M(r['domestic_gross'])} US", lambda r: f"{int(r['year'])} · on a {M(r['fin_budget'])} budget"),
    })
franchises.sort(key=lambda f: -f["gross"])

for c in collections.values():
    assert c["films"], c["title"]
out = {"groups": groups, "collections": collections, "franchises": franchises}
(WEB / "collections.json").write_text(json.dumps(out, separators=(",", ":"), allow_nan=False))
print(f"Wrote collections.json: {len(collections)} collections, {len(franchises)} franchises, "
      f"{(WEB / 'collections.json').stat().st_size / 1e3:.0f} KB")
for g in groups:
    for s in g["slugs"]:
        c = collections[s]
        u, h, sp = c["films"][0]
        print(f"  {c['title']:<34} {len(c['films']):>3}  #1 {films_app[u]['title']}: {h} | {sp}   [{c['summary']}]")
print("  Top franchises:", ", ".join(f"{f['name']} ({f['n']})" for f in franchises[:8]))
