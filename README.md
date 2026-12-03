# emba-560-data-analytics

EMBA 560 **A10** team project: a pre-release screen that picks the films most likely to be **winners** (US box office ≥ 1.25× budget).
Due **Fri Dec 4, 2026, 3:30 PM**.

- Frozen scope: [`A10_purpose_contract_FROZEN_2026-11-17.md`](A10_purpose_contract_FROZEN_2026-11-17.md)
- Plan, status and session handoff: [`PLAN.md`](PLAN.md)

**Resuming work?** Read the **Handoff** at the top of [`PLAN.md`](PLAN.md#handoff) first: it says where we are and the next steps. To start a Claude Code session, open this folder in VS Code and type **start A10 session**.

## Setup (once per machine)

Requires Python 3.12. [`uv`](https://docs.astral.sh/uv/) is recommended, but plain `venv` + `pip` works too.

```bash
# 1. Environment
uv venv --python 3.12 .venv
uv pip install --python .venv -r requirements.txt
#   Windows without uv:  py -3.12 -m venv .venv && .venv\Scripts\pip install -r requirements.txt

# 2. Strip notebook outputs on commit (git filter config is local; each person must run this)
.venv/bin/nbstripout --install          # Windows: .venv\Scripts\nbstripout --install

# 3. Download raw data from Kaggle into data/raw/ (about 1.3 GB, gitignored)
.venv/bin/python tools/get_data.py      # Windows: .venv\Scripts\python tools\get_data.py

# 4-5. Build the data: run the pipeline notebooks in order (see "Run order" below)
```

## Run order

Run these top to bottom, in this order. Each step reads only the output of the step before it. Every output is gitignored, so each person builds their own copy.

| # | Run | Reads | Writes | Rerun when |
|---|---|---|---|---|
| 1 | `tools/get_data.py` | Kaggle, Box Office Mojo | `data/raw/` | Once per machine, or when a source is added |
| 2 | `notebooks/00_build_dataset.ipynb` (**assemble**) | `data/raw/` | `data/clean/films_unified.csv`, `data/clean/reviews_unified.csv` | You pulled changes to it, or step 1 re-ran |
| 3 | `notebooks/01_clean_dataset.ipynb` (**clean**) | `films_unified.csv` | `data/clean/films_clean.csv`, `data/clean/films_clean_columns.csv` | You pulled changes to it, or step 2 re-ran |
| 4 | Your notebook (`<LastName>-A10.ipynb`) or `A10-master.ipynb` (CRISP-DM: business understanding, EDA, data preparation, modeling…) | `films_clean.csv` | nothing shared | Any time |

**Rule of thumb:** if you pulled changes to step N, rerun step N and every step after it.

- **Assemble vs clean:** `00` only joins sources (one row per film, every source's columns side by side). `01` combines repeated columns into one per fact, standardizes formats and adds missing flags. It never drops films.
- `films_clean_columns.csv` lists every column's group and role (key, input, label, description, source detail). Only `input` columns (and `fin_budget`) can go into a model.
- **Side study:** `notebooks/Edwards-A10-reviews.ipynb` (Tanner) explores return vs critic and audience reviews. Reviews are post-release, so it's description and a possible second label only, never model inputs.
- **Model rows:** `in_population` = True (4,941 films: released in the US, 2000–2023, budget ≥ $1M, after the cleaning rules). **Label:** `winner` = US box office ≥ 1.25 × budget (contract amendments A7, A9); `us_multiple` for the 1× / 1.5× checks. `loser` (= not winner) is an old column kept only so older exploration runs; don't use it.

Behind a TLS-inspecting proxy (e.g. Zscaler), `get_data.py` uses `truststore` so Python trusts the OS certificate store.

## Folder layout

| Folder | Contents | In git? |
|---|---|---|
| `data/raw/` | Kaggle downloads. **Read-only, never edit.** | No (too large) |
| `data/clean/` | Cleaned and derived datasets written by notebooks | Small files only |
| `notebooks/` | Analysis notebooks (outputs stripped on commit) | Yes |
| `tools/` | Helper scripts (`get_data.py`, transcript export) | Yes |
| `ai_logs/` | Unedited AI session transcripts (required in the final zip) | Yes |
| `report/` | Problem scan, contract drafts, Data Receipt, final report | Yes |
| `deck/` | Presentation | Yes |

## Data sources

| File in `data/raw/` | Kaggle dataset | Notes |
|---|---|---|
| `TMDB_movie_dataset_v11.csv` | [asaniczka/tmdb-movies-dataset-2023-930k-movies](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies) | Core: budget, revenue, genre, dates. No cast/crew. |
| `rotten_tomatoes_movie_reviews.csv` | [priyamchoksi/rotten-tomato-movie-reviews-1-44m-rows](https://www.kaggle.com/datasets/priyamchoksi/rotten-tomato-movie-reviews-1-44m-rows) | 1.44M critic reviews, slug `id` key |
| `rotten_tomatoes_movies.csv` | [andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews](https://www.kaggle.com/datasets/andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews) | Director, writer, boxOffice (domestic) |
| `stefanoleone992/rotten_tomatoes_movies.csv` | [stefanoleone992/rotten-tomatoes-movies-and-critic-reviews-dataset](https://www.kaggle.com/datasets/stefanoleone992/rotten-tomatoes-movies-and-critic-reviews-dataset) | Adds `actors`, `production_company`. Same filename as the andrezaza file but **different data**, hence the subfolder. |
| `stefanoleone992/rotten_tomatoes_critic_reviews.csv` | (same as above) | Critic reviews |
| `boxofficemojo/revenues_per_day.csv.gz` | [tjwaterman99/boxofficemojo-scraper](https://github.com/tjwaterman99/boxofficemojo-scraper) (GitHub release, not Kaggle) | Daily **domestic** grosses, 2000–2025, about 7.2k titles. `id` is per row, not per film; join on title + year. |
| `the_numbers/Top Movies (Cleaned Data).csv` | [michaelmatta0/movies-ultimate-metrics-features-and-metadata](https://www.kaggle.com/datasets/michaelmatta0/movies-ultimate-metrics-features-and-metadata) | Scraped from the-numbers.com: production budget, domestic/international/**worldwide** gross, production companies, MPAA, source, franchise. About 6.6k films. |
| `wikidata/wikidata_film_financials_2026-11-21.csv` | Wikidata SPARQL query `tools/wikidata_films.rq`, run 2026-11-21. SHA-256 `c2fa656a…1ef9dd7` | USD budget and box office for 2,570 films with a TMDB id. **Committed to git**: Wikidata is live with no versions, so this snapshot is the source of record. License: CC0. |
| `wikidata/wikidata_film_people_2026-11-24.csv` | `python tools/get_wikidata_people.py` (query `tools/wikidata_people.rq`), run 2026-11-24 after `00_build`. SHA-256 `75a54270…4777be2d2` | Director, writer, runtime and "based on" for 6,486 usable films, by TMDB id. Used to fill blanks and to flag wrong matches. **Committed to git** (same reason). License: CC0. |
| `wikidata/wikidata_film_oscars_2026-11-27.csv` | `python tools/get_wikidata_oscars.py` (query `tools/wikidata_oscars.rq`), run 2026-11-27. | Academy Award nominations and wins in 6 main categories (Best Picture, Director, Actor, Actress, Supporting Actor/Actress) for usable films, by TMDB id, from film and actor records. Used only in the reviews side study. **Committed to git.** License: CC0. |

Licenses, access dates and grain are recorded in the Data Receipt (`report/`, plan step 8).

## Notebook workflow

**Rules for everyone, including AI assistants working in this repo:**

0. **Data comes from one place.** The pipeline notebooks (`00_build_dataset.ipynb` → `01_clean_dataset.ipynb`, see **Run order**) produce `data/clean/films_clean.csv`, one row per film. Analysis notebooks start from that file and never re-merge or re-clean raw data. To change the data, change the pipeline notebook (team-owned, via PR) instead.
1. **Personal notebooks are for exploration.** Each person works in their own `notebooks/<LastName>-A10.ipynb` (e.g. `Sorensen-A10.ipynb`, `Edwards-A10.ipynb`). Only the owner edits it.
2. **`notebooks/A10-master.ipynb` is the team's final notebook.** It's what gets submitted. Only work that is solid (verified, runs top to bottom, agreed by both members) moves into it.
3. **Promoting work to the master:** copy the finished cells from your personal notebook into the matching section of the master, make them run standalone (no dependence on the personal notebook's state), Run All, then open a PR. The other member reviews before merging.
4. **Never edit someone else's personal notebook,** and never write exploratory or half-finished work into the master.
5. **Notebook outputs are stripped on commit** (`nbstripout`). Run `nbstripout --install` once after cloning (see Setup).

## Standing rules
- `data/raw/` is never modified. All cleaning happens in notebooks and writes to `data/clean/`.
- The purpose contract is frozen. Changes need a dated amendment with a reason.
- No post-release inputs in the model (revenue, votes, popularity, scores, reviews, keywords).
- Export every AI session to `ai_logs/`.

## File inventory

| File | Description | Owner |
|---|---|---|
| `README.md` | This file | Tanner / Matt |
| `FEATURE_IDEAS.md` | Running list of candidate model features with a time-order check for each. AI assistants add ideas automatically when they come up | Tanner / Matt |
| `PLAN.md` | Project plan, live status checklist, session handoff, and session procedure | Matt |
| `data/raw/TMDB_movie_dataset_v11.csv` | TMDB movie metadata, 1,538,765 rows (Kaggle: https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies, accessed 2026-11-17). License: ODC Attribution (ODC-By) 1.0, https://opendatacommons.org/licenses/by/1-0/ | Matt |
| `data/raw/rotten_tomatoes_movie_reviews.csv` | Rotten Tomatoes critic reviews, 1,444,963 rows (Kaggle: https://www.kaggle.com/datasets/andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews, accessed 2026-11-17). License: CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/ | Matt |
| `data/raw/rotten_tomatoes_movies.csv` | Rotten Tomatoes movie metadata, 143,258 rows (same Kaggle dataset, accessed 2026-11-17). License: CC0 1.0 | Matt |
| `notebooks/Sorensen-A10.ipynb` | Matt's personal notebook. §2: Data Receipt and physical checks. §3: univariate profile of all 51 fields, flag register, approved dispositions. §4: TMDB–RT join and its verification (§2–4 read the raw files, 2026-11-18/19). §5: 2020–23 COVID stress test (standalone, reads `films_clean.csv`; 2026-11-28). §6 sensitivity checks, §7 studio-only and budget-tier tests, §8 decision policy and responsible use, §9 value break-even, §10 verdict, §11 Appendix D (2026-11-28, PR #14) | Matt |
| `data/clean/tmdb_rt_crosswalk.csv` | TMDB id ↔ RT id, 4,673 one-to-one pairs with match rule and year/runtime differences. Rebuilt by notebook §4 on every run (not in git) | Matt |
| `data/clean/appendixD_handcheck.csv` | Appendix D source check: 10 random 2016–19 films' budget and US gross vs Box Office Mojo / The Numbers / Wikipedia (web lookup by Claude Code for Matt, 2026-11-28). Written once by §11; force-added to git (PR #14 branch) | Matt |
| `report/appendix_preparation_log.csv` | Data Preparation Log (textbook Ch 7): 15 cleaning rules with field, rule, reason, source, rows affected, subgroup effect, owner and reversal path; counts computed in `Sorensen-A10.ipynb` §13, rewritten on every run. On branch `matt/sensitivity-checks` (PR #14) | Matt (rules by Tanner) |
| `data/clean/join_handcheck.csv` | 60 matched pairs (random 50 + 10 rule-2b) hand-checked by Matt, 2026-11-19: all correct. Written once by §4; never overwritten. Force-added to git because it can't be regenerated | Matt |
| `report/A10_problem_scan_2026-11-17.md` | CRISP-DM problem scan: 9 ranked candidate decisions (Phase 1, step 5) | Matt |
| `A10_purpose_contract_FROZEN_2026-11-17.md` | Project Purpose Contract with red-team, frozen 2026-11-17 (Phase 1) | Matt |
| `tools/export_session.py` | Exports a Claude Code session by id: `.md` to `ai_logs/`, raw `.jsonl` to `ai_logs/raw/` | Matt |
| `notebooks/A10-master.ipynb` | Team's final notebook; only promoted, verified work (see Notebook workflow). §1–3 business understanding, data understanding, preparation; §4 modeling and §5a test set (PR #11); §5b stress test (PR #12) | Tanner / Matt |
| `notebooks/00_build_dataset.ipynb` | Shared pipeline: matches The Numbers, Wikidata, Box Office Mojo and both RT files to TMDB and writes the unified dataset (assemble only). Usable films 5,766 → 6,838 | Tanner / Matt |
| `notebooks/01_clean_dataset.ipynb` | Shared pipeline: combines repeated columns into one per fact (rules C1–C18 from `Edwards-A10.ipynb` §4b), standardizes formats, adds `_src` and `_missing` columns. Never drops films | Tanner / Matt |
| `notebooks/Edwards-A10.ipynb` | Tanner's Data Understanding (Matt's §2–§3 on the unified data) and missing-value / combine-rule analysis (§4); reads `films_unified.csv` | Tanner |
| `data/clean/films_unified.csv` | **The unified dataset:** one row per 2000–2023 film, keyed by `film_uid` (`tmdb-<id>` or `tn-<The Numbers slug>`; stable across rebuilds), with any financial value (TMDB films plus The Numbers-only films, which have `in_tmdb` = False), all sources attached, combined `fin_budget` / `fin_revenue`, `usable` flag, per-film review summaries (`rtrev_*`, `slrev_*`). Column prefixes explained in `00_build_dataset.ipynb`. Rebuilt every run (not in git) | Tanner / Matt |
| `data/clean/reviews_unified.csv` | One row per critic review (both RT review files stacked, `source` column), keyed by `film_uid`. Only exact copies of the same review are dropped. Post-release: descriptive only. Rebuilt every run (not in git) | Tanner / Matt |
| `data/clean/films_clean.csv` | **The analysis dataset:** same films as `films_unified.csv`, columns grouped key → population → money → input → provenance → description → source detail. Rebuilt every run (not in git) | Tanner / Matt |
| `data/clean/films_clean_columns.csv` | Dictionary: every column of `films_clean.csv` with its group, role and fill rate. Rebuilt every run (not in git) | Tanner / Matt |
| `data/clean/edwards_tn_handcheck.csv` | 50 The Numbers ↔ TMDB matches (25 risky) for hand-checking. Written once, never overwritten | Tanner |
| `tools/get_data.py` | Downloads all raw datasets (Kaggle + Box Office Mojo) into `data/raw/` | Tanner |
| `tools/redact_emails.py` | Replaces gmail/cricut email addresses in exported transcripts with `[redacted email]` (keeps JSON valid); run after every export, since the repo is public | Matt |
| `report/A10_Report_Sorensen_Edwards.docx` | **Final report** (Word): main body ≈ 6.5 pages in textbook Table 16.8 order; appendices A–I (Purpose Contract, Data Receipt and join check, Preparation Log, Appendix D trace, Launch Contract and impact assessment, AI correction, readiness gate, Iteration Ledger, traceability index). Numbers from the 4,941-film rerun, 2026-12-03. Drafted with Claude Code in Matt's session, incl. the data and modeling sections from Tanner's notebooks | Matt / Tanner |
| `report/figures/fig1_winners_caught.png` | Report Figure 1: share of winners caught in the top 20% each year (random / genre × budget rule / model), 2016–19 test and 2020–23 stress years. Made from A10-master §5a–5b numbers | Matt |
| `report/figures/fig2_predictor_profile.png` | Report Figure 2: winner rate across each of the 12 predictors, training films 2000–15. Written by `Sorensen-A10.ipynb` §16 on every run | Matt |
| `deck/A10_Briefing_Sorensen_Edwards.pptx` | **Briefing deck**: 10 slides, decision first, speaker notes timed to about 9 minutes; same numbers as the report. Submitted as a view-only link | Matt / Tanner |
| `tools/build_report.py` | Regenerates the report from its text and `report/appendix_preparation_log.csv` (python-docx) | Matt |
| `tools/build_deck.py` | Regenerates the deck with native charts and speaker notes (python-pptx) | Matt |
| `A10_contract_amendments_PROPOSED.md` | Evidence record for contract amendments A1–A9 (A8 marked NOT ADOPTED); agreed amendments are copied into the frozen contract | Tanner / Matt |
| `CLAUDE.md`, `AGENTS.md` | Standing instructions for AI assistants working in the repo (run order, notebook rules, feature-ideas rule) | Tanner |
| `notebooks/Edwards-worth-seeing.ipynb` | Side study (extension, not part of the graded model): what reviews do, and a "worth seeing" model and slider (PR #16) | Tanner |
| `data/raw/wikidata/wikidata_film_ratings_2026-11-29.csv`, `tools/get_wikidata_ratings.py`, `tools/wikidata_ratings.rq` | MPA ratings looked up on Wikidata for films missing one, used by the worth-seeing side study. Snapshot committed; CC0 | Tanner |
| `app/` (`pipeline/`, `web/`), `.vercelignore` | **Greenlight** reporting web app (extension, PRs #17–#20): `app/pipeline/` exports model and film data to JSON, `app/web/` is the React site, deployed to Vercel. Not part of the graded analysis; its `export_app_data.py` still uses the pre-#21 `major_producer` pattern | Tanner |

## AI conversations

Every AI conversation about A10. **FINAL** means the transcript is complete (Claude Code sessions are finalized by re-exporting at the start of the next session).

| # | Date | Who / tool | Session id | Topic | File in `ai_logs/` | Raw original | Status |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-17 | Matt / Claude.ai chat | (web chat) | Assignment scoping, question framing, handoff to Claude Code | `Sorensen_ClaudeChat_A10-planning-handoff_2026-11-17.md` | (verbatim paste) | FINAL |
| 2 | 2026-11-17 | Matt / Claude Code | b61e1644-fb70-4c84-834f-dab72e7c5879 | Data profiling, join test, master plan, problem scan, Purpose Contract, Data Receipt | `Sorensen_ClaudeCode_data-scoping-join-masterplan_2026-11-17.md` | `raw/…2026-11-17.jsonl` | FINAL |
| 3 | 2026-11-18 | Matt / Claude Code | 6c37400e-06fc-46b6-b6bf-d83573cd0c9e | Resume check, transcript re-export, session procedure, folder cleanup, separation from A7 workspace | `Sorensen_ClaudeCode_session-procedure_2026-11-18.md` | `raw/…2026-11-18.jsonl` | FINAL |
| 4 | 2026-11-18 | Matt / Claude Code | fde2d022-bd22-439c-90ff-8b7608779760 | Failed "start session": Claude Code launched in the A7 folder by mistake, so it had no A10 memory and offered to work on A7. Kept as a record of the procedure failure | `Sorensen_ClaudeCode_wrong-folder-start_2026-11-18.md` | `raw/…wrong-folder-start_2026-11-18.jsonl` | FINAL |
| 5 | 2026-11-18 to 11-19 | Matt / Claude Code | fb9b8a75-3b2f-4715-8305-2e18a342c311 | Procedure test, wrong-folder fix, univariate profile (step 9), TMDB–RT join and hand-check (step 10), executive summary for teammates | `Sorensen_ClaudeCode_profile-and-join_2026-11-18.md` | `raw/…profile-and-join_2026-11-18.jsonl` | FINAL |
| 6 | 2026-11-21 to 11-24 | Tanner / Claude Code | cae33d13-a6d1-4106-9e4d-52dd46dca9db | Unified dataset (film_uid, reviews table, second-pass matcher), cleaning notebook, contract amendments A1–A7, input review (§5–7), outlier rules (§8), missing-value fills incl. Wikidata and source_group (§9) | `Edwards_ClaudeCode_data-exploration-cleaning_2026-11-24.md` | `raw/…data-exploration-cleaning_2026-11-24.jsonl` | FINAL |
| 7 | 2026-11-24 to 11-27 | Tanner / Claude Code | cae33d13-a6d1-4106-9e4d-52dd46dca9db | Same session as #6, after the 2026-11-24T23:26Z checkpoint: amendments adopted, cleaning promoted to pipeline, CRISP-DM master notebook, label EDA, trends, feature screen, reviews side study, Box Office Mojo fix, engineered features, model comparison and fit tests | `Edwards_ClaudeCode_label-eda-features-model_2026-11-27.md` | `raw/…label-eda-features-model_2026-11-27.jsonl` | PARTIAL |
| 8 | 2026-11-28 | Matt / Claude Code | f1a57453-a131-4d74-b763-520873978545 | Picked up Tanner's work (pull, pipeline rebuild, test-set reproduction), promoted Edwards §18–21 into master §4–5a with stable tie-break (PR #11), COVID stress test in Sorensen §5 and master §5b (PR #12), plan status overview and handoff. Launched from `Documents\Repos`, not the repo folder | `Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md` | `raw/…eval-master-stress-test_2026-11-28.jsonl` | FINAL |
| 9 | 2026-11-28 | Matt / Claude Code | 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 | Finalized prior transcripts; Phase 5 steps 21–25 in Sorensen §6–11: label sensitivity, $100K floor sizing, `_missing`-flag leak, ablation, studio-only and budget-tier tests, stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, value break-even, verdict, Appendix D with outside source check (PR #14); installed/located `gh` | `Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md` | `raw/…sensitivity-policy-verdict-appendixD_2026-11-28.jsonl` | FINAL |
| 10 | 2026-11-28 to 12-03 | Matt / Claude Code | 8f6bfb06-f2fe-4b0b-b391-5720684e6420 | Nov 28: D6 confirmed by Matt; §8/§10 review fixes; §12 AI correction; §13 Preparation Log; §14 readiness gate; A8 closed; transcripts exported; email redaction. Dec 3: merged Tanner's budget-floor, major_producer and franchise fixes and reran everything; §15 regression model; §16 predictor profile; final report and deck (PRs #22–#30); role statement, AI Disclosure and workload response | `Sorensen_ClaudeCode_review-fixes-ledger-ai-correction_2026-11-28.md` | `raw/…review-fixes-ledger-ai-correction_2026-11-28.jsonl` | PARTIAL |
| 11 | 2026-11-24 | Matt / Claude Code | 4197a19c-3a7c-42f0-84aa-6f43425c7038 | Pipeline check, amendments A1–A7 sign-off and PR #7 review, A8 draft (question change; later not adopted), master-plan reset, textbook reading (exported 2026-11-28) | `Sorensen_ClaudeCode_pipeline-check-amendments-A8-draft_2026-11-24.md` | `raw/…pipeline-check-amendments-A8-draft_2026-11-24.jsonl` | FINAL |
| 12 | 2026-11-24 | Matt / Claude Code | c08f31b6-43af-42a5-b8f1-71e3903276e9 | One-prompt "resume last session" (no work done) (exported 2026-11-28) | `Sorensen_ClaudeCode_resume-attempt_2026-11-24.md` | `raw/…resume-attempt_2026-11-24.jsonl` | FINAL |
| 13 | 2026-11-24 | Matt / Claude Code | 8b91e2a8-9b5c-40f4-a762-8df2be202225 | Chapter skills files location, step-approval rule, fresh pull from GitHub, "Tanner wins conflicts" rule. Launched from `Documents\Repos` (exported 2026-11-28) | `Sorensen_ClaudeCode_skills-files-github-refresh_2026-11-24.md` | `raw/…skills-files-github-refresh_2026-11-24.jsonl` | FINAL |
| 14 | 2026-11-24 | Matt / Claude Code | 1603a6c0-8189-4894-9aae-b38ec9484bbf | Session start; Matt approves Tanner's outlier and missing-value rules (Edwards §4–9). Launched from `Documents\Repos` (exported 2026-11-28) | `Sorensen_ClaudeCode_approve-cleaning-rules_2026-11-24.md` | `raw/…approve-cleaning-rules_2026-11-24.jsonl` | FINAL |
| 15 | 2026-11-24 | Matt / Claude Code | cef042d7-3140-4348-b09b-a68abe61521a | GitHub commit status, plan review, steps not blocked by Tanner. Launched from `Documents\Repos` (exported 2026-11-28) | `Sorensen_ClaudeCode_github-status-plan-review_2026-11-24.md` | `raw/…github-status-plan-review_2026-11-24.jsonl` | FINAL |
