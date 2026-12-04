"""Export the money <-> worth-seeing slider (notebooks/Edwards-worth-seeing.ipynb §10) for the web app.

Runs the notebook's own code cells (setup through §10, skipping the one-time 2016-19 test in §7), then writes
app/web/public/data/slider.json:
  - worth_model and money_model flattened to plain math (same layout as model.json)
  - the director presets and the fixed values the notebook scores recipes with
  - the 102 recipes x 3 director levels, with both chances, 90% bootstrap ranges and example films
  - every real film's 5 recipe keys, so the app can label a custom recipe solid / thin / guess

Run from the repo root:  .venv/bin/python app/pipeline/export_slider.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import numpy as np
from scipy.interpolate import BSpline, PPoly

ROOT = Path(__file__).resolve().parents[2]
NB = ROOT / "notebooks" / "Edwards-worth-seeing.ipynb"
OUT = ROOT / "app" / "web" / "public" / "data" / "slider.json"

# 1. Run the notebook's code (setup, features, screen, CV, final model, §8 slider, §10 slider v2) ----------------------
import os
os.chdir(NB.parent)  # the notebook uses paths relative to notebooks/
cells = json.loads(NB.read_text())["cells"]
SKIP_HEADINGS = ("## 7.",)  # the one-time test on 2016-19 stays run-once
ns = {"display": lambda *a, **k: None, "__name__": "__slider_export__"}
skipping = False
ran = 0
for c in cells:
    src = "".join(c["source"])
    if c["cell_type"] == "markdown":
        head = src.lstrip()
        if head.startswith("## 11"):
            break
        if head.startswith("#"):
            skipping = head.startswith(SKIP_HEADINGS)
        continue
    if skipping or "custom(" in src and "def custom" in src:
        continue
    src = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith(("%", "!")))
    exec(compile(src, f"<{NB.name} cell>", "exec"), ns)
    ran += 1
print(f"Ran {ran} notebook code cells")

worth_model, money_model = ns["worth_model"], ns["money_model"]
W_NUM, W_CAT, M_NUM, M_CAT = ns["W_NUM"], ns["W_CAT"], ns["M_NUM"], ns["M_CAT"]
S2, DIRECTOR, fixed, P2, KEY2, FILL = ns["S2"], ns["DIRECTOR"], ns["fixed"], ns["P2"], ns["KEY2"], ns["FILL"]
ALLW, XA_, frame = ns["ALLW"], ns["XA_"], ns["frame"]


# 2. Flatten a spline + scaler + one-hot logistic pipeline (same method as export_app_data.py) -----------------------
def flatten(pipe, nums, cats, X):
    pre, lr = pipe[0], pipe[-1]
    coef = dict(zip(pre.get_feature_names_out(), lr.coef_[0]))
    bud = pre.named_transformers_["budget"]
    spl = bud[1]
    assert spl.extrapolation == "constant" and spl.degree == 3
    knots = spl.bsplines_[0].t
    pp = PPoly.from_spline(BSpline(knots, np.array([coef[n] for n in coef if n.startswith("budget__")]), 3))
    imp, sc = pre.named_transformers_["num"][0], pre.named_transformers_["num"][1]
    numeric = {f: {"median": float(imp.statistics_[i]), "mean": float(sc.mean_[i]), "scale": float(sc.scale_[i]),
                   "coef": float(coef[f"num__{f}"])} for i, f in enumerate(nums)}
    ohe = pre.named_transformers_["cat"]
    categorical = {}
    for i, f in enumerate(cats):
        infreq = set(ohe.infrequent_categories_[i]) if ohe.infrequent_categories_[i] is not None else set()
        levels = {str(v): float(coef.get(f"cat__{f}_infrequent_sklearn" if v in infreq else f"cat__{f}_{v}", 0.0))
                  for v in ohe.categories_[i]}
        categorical[f] = {"levels": levels, "mode": str(X[f].mode()[0])}
    return {"intercept": float(lr.intercept_[0]),
            "budget_curve": {"lo": float(knots[3]), "hi": float(knots[-4]), "breaks": pp.x.tolist(), "coefs": pp.c.T.tolist(),
                             "median": float(bud[0].statistics_[0])},
            "numeric": numeric, "categorical": categorical}


def flat_prob(m, X):
    """Score rows with the flattened model, to check it matches sklearn."""
    lb = np.clip(X["log_budget"].astype(float).values, m["budget_curve"]["lo"], m["budget_curve"]["hi"])
    br, co = np.array(m["budget_curve"]["breaks"]), np.array(m["budget_curve"]["coefs"])
    idx = np.clip(np.searchsorted(br, lb, side="right") - 1, 0, len(co) - 1)
    dx = lb - br[idx]
    z = m["intercept"] + ((co[idx, 0] * dx + co[idx, 1]) * dx + co[idx, 2]) * dx + co[idx, 3]
    for f, s in m["numeric"].items():
        v = X[f].astype(float).fillna(s["median"]).values
        z = z + (v - s["mean"]) / s["scale"] * s["coef"]
    for f, s in m["categorical"].items():
        z = z + X[f].astype(str).map(s["levels"]).fillna(0).values
    return 1 / (1 + np.exp(-z))


wm = flatten(worth_model, W_NUM, W_CAT, XA_)
mm = flatten(money_model, M_NUM, M_CAT, XA_)
check = frame(S2["typical"], "typical")
for name, flat, pipe in [("worth", wm, worth_model), ("money", mm, money_model)]:
    d = np.abs(flat_prob(flat, check) - pipe.predict_proba(check)[:, 1]).max()
    print(f"{name} model: flattened vs sklearn max diff {d:.2e}")
    assert d < 1e-9


# 3. Recipes, directors, real-film keys ---------------------------------------------------------------------------------
def tmdb_id(uid):
    return int(uid.split("-")[1]) if isinstance(uid, str) and uid.startswith("tmdb-") else None


P2x = P2.assign(film_uid=ALLW["film_uid"].values, us_multiple=ALLW["us_multiple"].values)


def examples(rw, k=4):
    m = np.ones(len(P2x), bool)
    for c in KEY2:
        m &= (P2x[c] == rw[c]).values
    d = P2x[m].assign(both=lambda x: x["winner"] + x["worth"].fillna(0)).sort_values(["both", "us_multiple"], ascending=False).head(k)
    return [{"title": t, "year": int(y), "id": tmdb_id(u)} for t, y, u in d[["title", "year", "film_uid"]].values]


def num(v):
    return None if v is None or (isinstance(v, float) and np.isnan(v)) else float(v)


recipes = []
base = S2["typical"]
for i, rw in base.iterrows():
    r = {k: (int(rw[k]) if k in ("release_month", "sequel") else str(rw[k])) for k in KEY2 + FILL}
    r.update({"films": int(rw["films"]), "runtime_min": float(rw["runtime_min"]), "fin_budget": float(rw["fin_budget"]),
              "actual_money": num(rw["actual_money"]), "actual_worth": num(rw["actual_worth"]), "examples": examples(rw), "scores": {}})
    for d in DIRECTOR:
        s = S2[d].loc[i]
        r["scores"][d] = {k: round(float(s[k]), 4) for k in ["p_worth", "worth_lo", "worth_hi", "p_money", "money_lo", "money_hi"]}
    recipes.append(r)

# Director level of each real film, matching the three presets: no earlier films = first-timer; earlier critic average at
# or above the "proven" preset = proven with critics; everyone else = typical.
proven_cut = DIRECTOR["proven with critics"]["director_prior_critic"]
director_level = np.where(XA_["director_prior_films"].fillna(0).values == 0, "first-timer",
                          np.where(XA_["director_prior_critic"].values >= proven_cut, "proven with critics", "typical")).tolist()

out = {
    "source": "notebooks/Edwards-worth-seeing.ipynb §10 (wide releases 2000-19; side study, not the A10 model)",
    "worth_model": wm, "money_model": mm,
    "fixed": {k: num(v) if not isinstance(v, str) else v for k, v in fixed.items()},
    "directors": {d: {k: num(v) for k, v in p.items()} for d, p in DIRECTOR.items()},
    "recipes": recipes,
    # Every real film: its 5 recipe keys, then title, year, TMDB id, and a sort score (winner + worth seeing, then US multiple)
    "real_keys": [[None if isinstance(v, float) and np.isnan(v) else v for v in row] for row in P2[KEY2].astype({"release_month": int}).astype(object).values.tolist()],
    # Parallel list of the other 5 factors on the page: creative type, source, distributor, sequel, director level
    "real_more": [[str(c), str(so), str(di), int(sq), lv] for c, so, di, sq, lv in
                  zip(P2x["creative_type"], P2x["source_group"], P2x["distributor_group"], P2x["sequel"], director_level)],
    "real_films": [[t, int(y), tmdb_id(u), float(b), None if np.isnan(m) else round(float(m), 2)] for t, y, u, b, m in
                   P2x.assign(both=P2x["winner"] + P2x["worth"].fillna(0))[["title", "year", "film_uid", "both", "us_multiple"]].values],
    "options": {f: sorted(map(str, P2[f].dropna().unique())) for f in ["primary_genre", "mpaa_rating", "creative_type", "source_group", "distributor_group"]},
}
OUT.write_text(json.dumps(out, separators=(",", ":"), allow_nan=False, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
print(f"Wrote {OUT.relative_to(ROOT)}: {len(recipes)} recipes, {len(out['real_keys'])} real films, {OUT.stat().st_size / 1e3:.0f} KB")


# 4. Coming soon: "will people like it?" for the 20 upcoming films ------------------------------------------------------
# Same worth model, same prep mappings as the notebook. Kind of story, source and expected-wide come from research
# (inputs/upcoming_worth_inputs.csv); the director's critic record is computed like the notebook's critic_record,
# from films in our data released before the upcoming film's date.
import pandas as pd

UP_IN = ROOT / "app" / "pipeline" / "inputs" / "upcoming_worth_inputs.csv"
UP_OUT = ROOT / "app" / "web" / "public" / "data" / "upcoming_worth.json"
H, people = ns["H"], ns["people"]
upcoming = json.loads((ROOT / "app" / "web" / "public" / "data" / "upcoming.json").read_text())
research = pd.read_csv(UP_IN).set_index("tmdb_id")
cat_levels = {f: set(wm["categorical"][f]["levels"]) for f in W_CAT}
for f in ["creative_type", "source_group"]:
    bad = set(research[f]) - cat_levels[f]
    assert not bad, f"{f}: values the model doesn't know: {bad}"
assert set(research.index) == {u["id"] for u in upcoming}, "research rows don't match the upcoming films"


def director_critic(names, before):
    nm = people(names)
    prev = H[(pd.to_datetime(H["release_date"]) < before) & H["director"].map(lambda d: bool(set(people(d)) & set(nm)))]["critic"].dropna()
    return (float(prev.mean()) if len(prev) else np.nan), int(len(prev))


rows = []
for u in upcoming:
    x, r = u["x"], research.loc[u["id"]]
    crit, n = director_critic(u.get("director"), pd.Timestamp(u["date"]))
    genre = x.get("primary_genre")
    rows.append({
        "id": u["id"], "log_budget": np.log10(x["fin_budget"]), "runtime_min": x.get("runtime_min"),
        "release_month": pd.Timestamp(u["date"]).month, "director_prior_critic": crit, "director_prior_scored": n,
        "director_has_critic_history": int(n > 0),
        "primary_genre": genre if genre in cat_levels["primary_genre"] else "Other",
        "mpaa_rating": {"NC-17": "R"}.get(x.get("mpaa_rating"), x.get("mpaa_rating")),
        "creative_type": r["creative_type"], "source_group": r["source_group"],
        "distributor_group": "Other" if x.get("distributor_group") in (None, "Blank") else x["distributor_group"],
    })
UX = pd.DataFrame(rows)
p_sk = worth_model.predict_proba(UX)[:, 1]
p_flat = flat_prob(wm, UX)
assert np.abs(p_sk - p_flat).max() < 1e-9, "flattened worth model disagrees with sklearn on upcoming films"

up_out = {}
for row, p in zip(rows, p_sk):
    r = research.loc[row["id"]]
    up_out[str(row["id"])] = {
        "p_worth": round(float(p), 4), "creative_type": r["creative_type"], "source_group": r["source_group"],
        "director_critic": None if np.isnan(row["director_prior_critic"]) else round(row["director_prior_critic"], 1),
        "director_scored": row["director_prior_scored"], "expected_wide": str(r["expected_wide"]),
        "release_pattern": None if pd.isna(r.get("release_pattern")) else str(r["release_pattern"]),
        "confidence": str(r["confidence"]),
    }
UP_OUT.write_text(json.dumps(up_out, separators=(",", ":"), allow_nan=False))
print(f"Wrote {UP_OUT.relative_to(ROOT)}: {len(up_out)} films")
for u in sorted(upcoming, key=lambda u: -up_out[str(u["id"])]["p_worth"]):
    o = up_out[str(u["id"])]
    print(f"  {o['p_worth']:.0%}  {u['title']:<32} {o['creative_type']:<22} {o['source_group']:<17} "
          f"dir critic {o['director_critic']} ({o['director_scored']}) wide={o['expected_wide']}")
