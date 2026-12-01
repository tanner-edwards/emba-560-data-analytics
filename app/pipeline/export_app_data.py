"""Export everything the A10 web app needs as static JSON (app/web/public/data/).

Run from the repo root:  .venv/bin/python app/pipeline/export_app_data.py
Reads data/clean/films_clean.csv (+ poster paths from the read-only raw TMDB file) and app/pipeline/inputs/.
Never re-cleans data: every model input comes from films_clean.csv as the pipeline built it.
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.interpolate import BSpline, PPoly
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import KFold

from model_spec import CATS_F, NUMS_F, fit_final

ROOT = Path(__file__).resolve().parents[2]
INPUTS = Path(__file__).resolve().parent / "inputs"
OUT = ROOT / "app" / "web" / "public" / "data"
FIXTURE = ROOT / "app" / "web" / "src" / "model" / "__tests__"
OUT.mkdir(parents=True, exist_ok=True)
FIXTURE.mkdir(parents=True, exist_ok=True)

RAW_INPUTS = ["fin_budget", "log_budget", "runtime_min", "sequel", "major_producer", "director_prior_films", "director_prior_hit_rate",
              "company_prior_films", "company_prior_hit_rate", "rating_overlap_competition"] + CATS_F

films = pd.read_csv(ROOT / "data" / "clean" / "films_clean.csv", low_memory=False)
films["release_date"] = pd.to_datetime(films["release_date"], format="mixed", errors="coerce")
POP = films[films["in_population"]].reset_index(drop=True)


def write(name, obj):
    p = OUT / name
    p.write_text(json.dumps(obj, separators=(",", ":"), allow_nan=False))
    print(f"  {name}: {p.stat().st_size / 1e6:.2f} MB")


def clean(v):
    """JSON-safe scalar: NaN -> None, numpy -> python, floats rounded."""
    if v is None or (isinstance(v, float) and np.isnan(v)) or v is pd.NaT:
        return None
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return round(float(v), 6)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    return v


# 1. Sanity check: this copy of fit_final reproduces A10-master §5a (2016-19 test AUC 0.829, after the 2026-11-29 budget-floor fix) ------------------------
score15, _ = fit_final(POP[POP["year"].le(2015)])
test = POP[POP["year"].between(2016, 2019)]
auc = roc_auc_score(test["winner"].astype(int), score15(test))
print(f"Sanity check: train <=2015, test 2016-19 AUC = {auc:.4f} (master: 0.829)")
assert abs(auc - 0.829) < 0.0006, "model_spec.fit_final no longer matches A10-master"

# 2. App model: refit on all 2000-2023 population films (Tanner, 2026-11-29) ----------------------------------------
score_app, parts = fit_final(POP)
pipe = parts["model"]
pre, lr = pipe[0], pipe[1]
coef = dict(zip(pre.get_feature_names_out(), lr.coef_[0]))

bud_pipe = pre.named_transformers_["budget"]
bud_cols = [n for n in pre.get_feature_names_out() if n.startswith("budget__")]
# Spline x coefficients = one cubic B-spline; convert to exact piecewise cubics. extrapolation="constant" -> clip to range.
knots = bud_pipe[1].bsplines_[0].t
assert bud_pipe[1].extrapolation == "constant" and bud_pipe[1].degree == 3
pp = PPoly.from_spline(BSpline(knots, np.array([coef[n] for n in bud_cols]), 3))
bud_lo, bud_hi = float(knots[3]), float(knots[-4])

num_pipe = pre.named_transformers_["num"]
imp, sc = num_pipe[0], num_pipe[1]
numeric = {f: {"median": float(imp.statistics_[i]), "mean": float(sc.mean_[i]), "scale": float(sc.scale_[i]),
               "coef": float(coef[f"num__{f}"])} for i, f in enumerate(NUMS_F)}

ohe = pre.named_transformers_["cat"]
categorical = {}
for i, f in enumerate(CATS_F):
    infreq = set(ohe.infrequent_categories_[i]) if ohe.infrequent_categories_[i] is not None else set()
    levels = {}
    for cat in ohe.categories_[i]:
        key = f"cat__{f}_infrequent_sklearn" if cat in infreq else f"cat__{f}_{cat}"
        levels[str(cat)] = float(coef.get(key, 0.0))
    categorical[f] = {"levels": levels, "mode": parts["modes"][f]}

model_json = {
    "trained_on": "in_population films 2000-2023 (A10-master §4f spec, refit for the app)",
    "intercept": float(lr.intercept_[0]),
    "budget_curve": {"lo": bud_lo, "hi": bud_hi, "breaks": pp.x.tolist(), "coefs": pp.c.T.tolist(),
                     "median": float(bud_pipe[0].statistics_[0])},
    "numeric": numeric, "categorical": categorical,
    "keep_genres": parts["keep_genres"],
    "competition_typical": float(POP["rating_overlap_competition"].median()),
}


def flat_score(df):
    """Score with the flattened JSON math (mirrors src/model/score.ts) to prove the export is exact."""
    d = df.copy()
    d["mpaa_rating"] = d["mpaa_rating"].replace({"NC-17": "R"})
    d["primary_genre"] = d["primary_genre"].where(d["primary_genre"].isin(model_json["keep_genres"]), "Other")
    for c in ["director", "company"]:
        d[f"{c}_has_history"] = d[f"{c}_prior_hit_rate"].notna().astype(int)
    z = np.full(len(d), model_json["intercept"])
    bc = model_json["budget_curve"]
    lb = d["log_budget"].fillna(bc["median"]).clip(bc["lo"], bc["hi"]).values
    i = np.clip(np.searchsorted(bc["breaks"], lb, side="right") - 1, 0, len(bc["coefs"]) - 1)
    dx = lb - np.array(bc["breaks"])[i]
    c = np.array(bc["coefs"])[i]
    z += ((c[:, 0] * dx + c[:, 1]) * dx + c[:, 2]) * dx + c[:, 3]
    for f, p in numeric.items():
        z += (d[f].astype(float).fillna(p["median"]) - p["mean"]) / p["scale"] * p["coef"]
    for f, p in categorical.items():
        v = d[f].astype(object).where(d[f].notna(), p["mode"]).astype(str)
        if f == "distributor_group":
            v = v.replace("Blank", "Other")
        z += v.map(p["levels"]).fillna(0.0).values
    return 1 / (1 + np.exp(-z))


diff = np.abs(flat_score(POP) - score_app(POP)).max()
print(f"Flattened model vs sklearn on {len(POP):,} films: max |diff| = {diff:.2e}")
assert diff < 1e-9, "flattened model does not match sklearn"
write("model.json", model_json)

# 3. Honest chances: 5-fold out-of-fold over 2000-23 population; non-population films scored by the app model ----------
oof = np.full(len(POP), np.nan)
for tr, te in KFold(5, shuffle=True, random_state=0).split(POP):
    s, _ = fit_final(POP.iloc[tr])
    oof[te] = s(POP.iloc[te])
print(f"Out-of-fold AUC 2000-23: {roc_auc_score(POP['winner'].astype(int), oof):.3f}")
oof_by_uid = dict(zip(POP["film_uid"], oof))

# 4. films.json ----------------------------------------------------------------------------------------------------
lookup = films[films["usable"] & films["exclude_reason"].ne("not_a_film")].copy()
raw = pd.read_csv(ROOT / "data" / "raw" / "TMDB_movie_dataset_v11.csv", usecols=["id", "poster_path", "backdrop_path"])
raw = raw.drop_duplicates("id").set_index("id")
lookup["poster"] = lookup["id"].map(raw["poster_path"]).where(lookup["in_tmdb"])
lookup["app_chance"] = score_app(lookup)
rows = []
for _, r in lookup.iterrows():
    in_pop = bool(r["in_population"])
    rows.append({k: clean(v) for k, v in {
        "uid": r["film_uid"], "id": r["id"] if r["in_tmdb"] else None, "title": r["title"], "year": int(r["year"]),
        "date": r["release_date"].strftime("%Y-%m-%d") if pd.notna(r["release_date"]) else None, "poster": r["poster"],
        "budget": r["fin_budget"], "gross": r["domestic_gross"], "mult": r["us_multiple"],
        # Worldwide gross (post-release; shown on the movie page's balance sheet only, never a model input)
        "world": r["fin_revenue"] if pd.notna(r["fin_revenue"]) and pd.notna(r["domestic_gross"]) and r["fin_revenue"] >= r["domestic_gross"] else None,
        # Rotten Tomatoes scores (post-release; shown on the movie page only, never a model input)
        "critics": r["critic_pct_fresh"] if pd.notna(r["critic_pct_fresh"]) else None,
        "audiences": r["audience_score"] if pd.notna(r["audience_score"]) else None,
        "winner": bool(r["winner"]) if in_pop and pd.notna(r["winner"]) else None, "inPop": in_pop,
        "genre": r["primary_genre"], "genres": r["genres_all"], "rating": r["mpaa_rating"], "studio": r["distributor_studio"],
        "director": r["director"], "companies": r["production_companies"],
        "chance": oof_by_uid[r["film_uid"]] if in_pop else r["app_chance"], "chanceSrc": "oof" if in_pop else "app",
        "x": {c: clean(r[c]) for c in RAW_INPUTS},
    }.items() if clean(v) is not None})
write("films.json", rows)

# 5. history.json: per director / company, earlier films with hit flag (mirrors 01_clean cell 38) --------------------
real = films["usable"] & films["exclude_reason"].isna()
order = films.loc[real & films["release_date"].notna()].sort_values("release_date", kind="stable")
hit = order["us_multiple"].ge(1.25).astype(float).where(order["in_population"])


def people(s):
    return [t.strip().lower() for t in str(s).split(",") if t.strip()] if pd.notna(s) else []


history = {}
for col, key in [("director", "director"), ("production_companies", "company")]:
    h = {}
    for d, names, x in zip(order["release_date"], order[col], hit):
        for nm in people(names):
            h.setdefault(nm, []).append([d.strftime("%Y-%m-%d"), None if np.isnan(x) else int(x)])
    history[key] = h
write("history.json", history)

# 6. studios.json: distributor grouping (01_clean cell 36) + post-2023 alias map --------------------------------------
STUDIO = {"Warner Bros.": "Warner Bros.", "Warner Bros. Pictures": "Warner Bros.", "20th Century Fox": "20th Century Fox",
          "Fox": "20th Century Fox", "Twentieth Century Fox": "20th Century Fox", "20th Century Studios": "20th Century Fox",
          "Universal Pictures": "Universal", "Universal Studios": "Universal", "Universal": "Universal",
          "Walt Disney": "Disney", "Walt Disney Pictures": "Disney", "Buena Vista Pictures": "Disney", "Buena Vista": "Disney",
          "Touchstone Pictures": "Disney", "Walt Disney Studios Motion Pictures": "Disney",
          "Sony Pictures Entertainment": "Sony", "Columbia Pictures": "Sony", "Sony Pictures": "Sony", "Sony Pictures Releasing": "Sony",
          "Paramount Pictures": "Paramount", "Paramount": "Paramount", "Lionsgate Films": "Lionsgate", "Lionsgate": "Lionsgate",
          "Lions Gate Films": "Lionsgate"}
groups = {"Major": ["Disney", "Warner Bros.", "Universal", "Sony", "Paramount", "20th Century Fox"],
          "Mini-major": ["Lionsgate", "Weinstein Co.", "Miramax Films", "New Line Cinema", "DreamWorks SKG", "Summit Entertainment",
                         "Relativity Media", "Metro-Goldwyn-Mayer", "STX Entertainment", "Open Road", "FilmDistrict", "CBS Films",
                         "Screen Gems", "Dimension Films", "Amazon MGM Studios"],  # Tanner 2026-11-29: Amazon MGM = MGM's successor
          "Specialty": ["Sony Pictures Classics", "Fox Searchlight", "Focus Features", "IFC Films", "Magnolia Pictures",
                        "Roadside Attractions", "A24", "Samuel Goldwyn Company", "ThinkFilm", "Warner Independent", "Paramount Vantage",
                        "First Look", "Anchor Bay", "Freestyle Releasing", "Overture Films", "Artisan Entertainment",
                        "Lionsgate Premiere", "Neon", "Searchlight Pictures"]}  # Searchlight = Fox Searchlight renamed (app only)
amap = pd.read_csv(INPUTS / "studio_alias_map.csv")
alias = {str(a).lower(): str(b).lower() for a, b in zip(amap["new_name"], amap["canonical_name_in_our_data"])
         if pd.notna(b) and str(a).lower() != str(b).lower()}
write("studios.json", {"studio": STUDIO, "groups": groups, "alias": alias,
                       "major_producer_pattern": "warner|universal|walt disney|disney|pixar|columbia|sony pictures|paramount|20th century|twentieth century|fox"})

# 7. budget_medians.json and rating_norms.json (fallbacks for films not in our data) ---------------------------------
b = films[real].copy()
b["band"] = pd.cut(b["year"], [1999, 2007, 2015, 2023], labels=["2000-07", "2008-15", "2016-23"]).astype(str)
b["dgroup"] = b["distributor_group"].replace("Blank", "Other")
levels = [["primary_genre", "dgroup", "sequel", "band"], ["primary_genre", "dgroup", "sequel"], ["primary_genre", "dgroup"], ["primary_genre"]]
med = {"overall": float(b["fin_budget"].median())}
for cols in levels:
    g = b.groupby(cols)["fin_budget"].agg(["median", "size"])
    med["|".join(cols)] = {"|".join(map(str, k if isinstance(k, tuple) else (k,))): [round(float(m)), int(n)]
                           for k, (m, n) in g.iterrows() if n >= 5}
write("budget_medians.json", med)
rn = POP.dropna(subset=["mpaa_rating"]).groupby("primary_genre")["mpaa_rating"].agg(lambda s: s.mode()[0])
write("rating_norms.json", {"by_genre": rn.to_dict(), "overall": POP["mpaa_rating"].mode()[0]})

# 8. upcoming.json: 20 researched films, Tanner's input decisions applied (2026-11-29) --------------------------------
up = pd.read_csv(INPUTS / "upcoming_films_inputs.csv")
upcoming = []
for _, r in up.iterrows():
    dist_group = "Mini-major" if "Amazon MGM" in str(r["distributor"]) else r["distributor_group"]
    late = pd.Timestamp(r["release_date"]) >= pd.Timestamp("2027-02-01")
    comp = model_json["competition_typical"] if late else r["rating_overlap_competition"]
    guess = lambda col: bool(re.search(r"GUESS|ESTIMATE", str(r.get(col, "")), re.I))
    x = {"fin_budget": r["fin_budget"], "log_budget": np.log10(r["fin_budget"]), "runtime_min": r["runtime_min"],
         "sequel": int(r["sequel_literal"]), "major_producer": int(r["major_producer"]),
         "director_prior_films": r["director_prior_films"], "director_prior_hit_rate": r["director_prior_hit_rate"],
         "company_prior_films": r["company_prior_films"], "company_prior_hit_rate": r["company_prior_hit_rate"],
         "rating_overlap_competition": comp, "mpaa_rating": r["mpaa_rating"], "primary_genre": r["primary_genre"],
         "origin_group": r["origin_group"], "distributor_group": dist_group, "release_weekday": r["release_weekday"]}
    upcoming.append({
        "id": int(r["tmdb_id"]), "title": r["title"], "date": r["release_date"], "director": r["director"],
        "companies": r["production_companies"], "distributor": r["distributor"],
        "budgetLow": clean(r["budget_low"]), "budgetHigh": clean(r["budget_high"]), "budgetConfidence": r["budget_confidence"],
        "expected": {"fin_budget": r["budget_confidence"] != "high", "runtime_min": guess("runtime_min_basis"),
                     "mpaa_rating": guess("mpaa_rating_basis")},
        "notes": clean(r["model_quirks"]), "x": {k: clean(v) for k, v in x.items()}})
write("upcoming.json", upcoming)

# 9. phrases.json from surprise-phrases.md ------------------------------------------------------------------------
phrases, key = {}, None
for line in (INPUTS / "surprise-phrases.md").read_text().splitlines():
    m = re.match(r"## (Low|High|Middle) chance → (.+)", line)
    if m:
        key = f"{m.group(1).lower()}|{m.group(2).strip().lower().replace(' ', '')}"
        phrases[key] = []
    elif key and line.startswith("- "):
        phrases[key].append(line[2:].strip())
write("phrases.json", phrases)

# 10. Parity fixture for the TypeScript scorer -----------------------------------------------------------------------
fx = POP.sample(300, random_state=1)
fixture = [{"x": {c: clean(r[c]) for c in RAW_INPUTS}, "p": float(p)} for (_, r), p in zip(fx.iterrows(), score_app(fx))]
(FIXTURE / "parity_fixture.json").write_text(json.dumps(fixture, allow_nan=False))
print(f"  parity_fixture.json: {len(fixture)} films")
