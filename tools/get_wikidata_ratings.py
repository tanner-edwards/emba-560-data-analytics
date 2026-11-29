"""Snapshot Wikidata MPA ratings (P1657) for population films whose rating is missing in every other source.

Run from the repo root after 01_clean_dataset.ipynb:  python tools/get_wikidata_ratings.py
Reads films with mpaa_rating_missing from data/clean/films_clean.csv, queries Wikidata with
tools/wikidata_ratings.rq, and writes data/raw/wikidata/wikidata_film_ratings_<date>.csv.
A film Wikidata has no rating for is listed with a blank rating: treat it as genuinely unrated (NR).
The snapshot is committed: Wikidata is live and has no versions.
"""
import datetime as dt
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd
import truststore

truststore.inject_into_ssl()

ROOT = Path(__file__).resolve().parent.parent
QUERY = (ROOT / "tools" / "wikidata_ratings.rq").read_text()
OUT = ROOT / "data" / "raw" / "wikidata" / f"wikidata_film_ratings_{dt.date.today()}.csv"
BATCH = 200


def run(ids: list[str]) -> list[dict]:
    q = QUERY.replace("{IDS}", " ".join(f'"{i}"' for i in ids))
    req = urllib.request.Request(
        "https://query.wikidata.org/sparql",
        data=urllib.parse.urlencode({"query": q, "format": "json"}).encode(),
        headers={"User-Agent": "a10-film-class-project/0.1 (academic research)",
                 "Accept": "application/sparql-results+json"},
    )
    for attempt in range(4):
        try:
            res = json.load(urllib.request.urlopen(req, timeout=180))
            return [{k: v["value"] for k, v in b.items()} for b in res["results"]["bindings"]]
        except Exception as e:  # rate limit or timeout: back off and retry
            print(f"  retry {attempt + 1}: {e}")
            time.sleep(10 * (attempt + 1))
    raise RuntimeError("Wikidata query failed 4 times")


def main() -> None:
    films = pd.read_csv(ROOT / "data" / "clean" / "films_clean.csv",
                        usecols=["film_uid", "title", "year", "in_population", "mpaa_rating_missing"], low_memory=False)
    miss = films[films["in_population"] & films["mpaa_rating_missing"].eq(True) & films["film_uid"].str.startswith("tmdb-")].copy()
    miss["tmdb_id"] = miss["film_uid"].str.removeprefix("tmdb-")
    ids = miss["tmdb_id"].unique().tolist()
    rows = []
    for i in range(0, len(ids), BATCH):
        rows += run(ids[i:i + BATCH])
        print(f"  {min(i + BATCH, len(ids)):,} / {len(ids):,} ids, {len(rows):,} rows")
        time.sleep(1)
    found = pd.DataFrame(rows, columns=["tmdb", "rating", "ratingLabel"]).rename(columns={"tmdb": "tmdb_id", "ratingLabel": "wd_rating"})
    out = miss[["film_uid", "tmdb_id", "title", "year"]].merge(found[["tmdb_id", "wd_rating"]], on="tmdb_id", how="left")
    out.to_csv(OUT, index=False)
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(out):,} films, {out['wd_rating'].notna().sum():,} rated in Wikidata")


if __name__ == "__main__":
    main()
