"""The A10 final model (A10-master §4f), copied from `fit_final` in A10-master §5b.

Only change from the notebook: `fit_final` returns the fitted pieces as well, so the app export can
flatten them to JSON. The sanity check in export_app_data.py proves this copy reproduces the master's test AUC.
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler

TIERS = ([0, 5e6, 20e6, 60e6, np.inf], ["$1-5M", "$5-20M", "$20-60M", "$60M+"])
NUMS_F = ["runtime_min", "sequel", "major_producer", "director_prior_films", "director_prior_hit_rate", "director_has_history",
          "company_prior_films", "company_prior_hit_rate", "company_has_history", "rating_overlap_competition"]
CATS_F = ["mpaa_rating", "primary_genre", "origin_group", "distributor_group", "release_weekday"]


def fit_final(train):
    """§4f model with every data choice learned from `train`. Returns (score(df) -> probs, parts dict)."""
    y = train["winner"].astype(int).values
    keep = set(train["primary_genre"].value_counts().loc[lambda s: s >= 40].index)

    def base_prep(df):
        d = df.copy()
        d["mpaa_rating"] = d["mpaa_rating"].replace({"NC-17": "R"})
        d["primary_genre"] = d["primary_genre"].where(d["primary_genre"].isin(keep), "Other")
        for c in ["director", "company"]:
            d[f"{c}_has_history"] = d[f"{c}_prior_hit_rate"].notna().astype(int)
        for c in CATS_F:
            d[c] = d[c].astype(object).fillna("(blank)").astype(str)
        return d

    dt = base_prep(train)
    modes = {c: dt.loc[dt[c] != "(blank)", c].mode()[0] for c in CATS_F}

    def prep_w(df):
        d = base_prep(df)
        for c in CATS_F:
            d[c] = d[c].replace("(blank)", modes[c])
        d["distributor_group"] = d["distributor_group"].replace("Blank", "Other")
        return d[["log_budget"] + NUMS_F + CATS_F]

    pre = ColumnTransformer([
        ("budget", make_pipeline(SimpleImputer(strategy="median"), SplineTransformer(n_knots=5, degree=3)), ["log_budget"]),
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMS_F),
        ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=20), CATS_F)])
    model = make_pipeline(pre, LogisticRegression(max_iter=3000, C=0.5)).fit(prep_w(train), y)
    score = lambda df: model.predict_proba(prep_w(df))[:, 1]
    return score, {"model": model, "keep_genres": sorted(keep), "modes": modes, "prep": prep_w}
