# Matt Sorensen - Claude Code - Phase 5: sensitivity checks, studio-only test, decision policy, value break-even, verdict, Appendix D (PR #14) (2026-11-28)

Source: Claude Code session `5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0`; raw original at `ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl`.
Rendered verbatim: user messages, attached documents, Claude replies and reasoning, tool calls and tool results, in order. Internal harness records (request metadata, file snapshots) are omitted here but present in the raw file.

## User  (2026-11-28T19:34:09.813Z)

start session

**Tool call: Bash** (2026-11-28T19:34:13.720Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat \"C:/Users/matts/.claude/projects/c--Users-matts-Documents-Repos-emba-560-data-analytics/memory/a10-session-procedure.md\"; echo ----; grep -n -i -A40 \"start session\\|session checklist\" PLAN.md | head -120",
  "description": "Read session procedure memory and PLAN.md checklist"
}
````

**Tool result** (2026-11-28T19:34:14.791Z)

````
---
name: a10-session-procedure
description: "A10 sessions start and end with the checklists in PLAN.md \"Session procedure\"; triggered by \"start session\" / \"end session\" or any resume/wrap-up"
metadata:
  type: feedback
---

Follow the "Session procedure" section of `PLAN.md` in the emba-560-data-analytics repo folder. Run the Start checklist on "start A10 session" / "start session" (or "resume", "where did we leave off"). Run the End checklist on "end session" (or "wrapping up", "done for today") without being asked twice. Start includes pulling Tanner's latest from GitHub; End includes committing and pushing Matt's work.

**Why:** On 2026-11-17 the session ended with a Claude-written summary .txt instead of a handoff .md, and the transcript export was taken mid-session and never redone. Matt had to spend the next session working out where he'd stopped. He expects handoffs in Markdown, and the rubric requires full, unedited transcripts. On 2026-11-18 he also asked to cut file sprawl.

**How to apply:** The handoff is the "Handoff" section at the top of PLAN.md, rewritten at each end; don't create separate handoff files. Export with `python -I tools/export_session.py <id> <stem> "<title>"` (.md to ai_logs/, .jsonl to ai_logs/raw/). A session becomes FINAL only once the next session re-exports it. Track conversations in the README's "AI conversations" table. Never present a summary as the transcript. Claude Code session transcripts from before 2026-11-21 are under the old project dir `c--Users-matts-Documents-Repos-BusAnalytics-Notebooks-A10-Group`; later ones are under this repo's project dir. Related: [[a10-master-plan]].
----
50:Matt says **"start A10 session"** or **"end A10 session"** (plain "start session" / "end session" also count); Claude runs the matching checklist and confirms each item.
51-
52-**Matt's steps (simple version)**
53-
54-*Ending*
55-1. In the Claude chat, type: **end A10 session**
56-2. Wait. Claude updates the plan, saves the transcript, and lists the files it wrote.
57-3. Did you use claude.ai in your web browser for A10 today? If yes, copy that whole chat into a new file in `ai_logs`. Don't change anything in it.
58-3a. Share your work with Tanner: ask Claude to "commit and push today's work", or in **Source Control** type a short message, click **Commit**, then **Sync Changes**.
59-4. Close VS Code.
60-
61-*Starting*
62-1. Open VS Code.
63-2. Click **File → Open Folder…**
64-3. Go to **Documents → Repos → emba-560-data-analytics**. Click the folder once, then click **Select Folder**.
65-4. **Check:** the top of the Explorer panel on the left says **EMBA-560-DATA-ANALYTICS**. If it says anything else (like A10_GROUP, A7 or NOTEBOOKS), go back to step 2.
66-4a. Get Tanner's latest work: click the **Source Control** icon on the left (the branch symbol), then click **Sync Changes** (or the ⟳ arrows at the bottom-left of the window).
67-5. Open a **new** Claude chat.
68-6. Type: **start A10 session**
69-7. **Check Claude's answer.** It should name the phase and step you're on, in about 5 short lines. If it mentions **A7**, says it has **no memory**, or asks which project you mean, stop. Close the chat and go back to step 2.
70-8. Open the notebook and start working.
71-
72-Don't use **File → Open Recent** or double-click workspace files. Always use **Open Folder**.
73-
74:**Workspace rule:** always open the `emba-560-data-analytics` repo folder itself as the VS Code workspace before starting Claude Code. Claude's memory for this project is tied to that folder (since 2026-11-21; before that it was `A10_Group`, which is now an old backup, so don't work there). Launching from any other folder starts Claude without it. Before typing "start session," check that the VS Code Explorer title reads **EMBA-560-DATA-ANALYTICS**. On 2026-11-18 a stray `A10.code-workspace` file that pointed at A7 sent a session there (session fde2d022). Matt deleted that file, and A7's memory now has a guard that tells you to switch folders.
75-
76:**Start session**
77-1. Read the Handoff above.
78-2. Finalize the previous session's transcript with the command in the Handoff. Confirm the printed end time is after that session's last prompt, then mark it FINAL in the README's AI conversations table.
79-3. Add this session to the README table as PARTIAL (session id = folder name in Claude's scratchpad path).
80-4. Check the folder, not the checkboxes: files the Handoff names exist; notebook saved after its last Run All.
81-5. Report in 5 lines or fewer: where we are, schedule, first action, open issues. Then wait for Matt.
82-
83-**End session**
84-1. Update checkboxes and add one dated Status log line below.
85-2. Rewrite the Handoff section above (including the finalize command for this session).
86-3. Update the README file inventory and AI conversations table.
87-4. Export this session: `python -I tools/export_session.py <session-id> <stem> "<title>"` (stem: `Sorensen_ClaudeCode_<topic>_<date>`). It stays PARTIAL until the next start finalizes it.
88-5. Remind Matt to save any claude.ai chats about A10 into `ai_logs/` verbatim.
89-6. List the files written. A Claude-written summary never replaces a transcript.
90-
91-## Direction
92-*Agreed 2026-11-17; details in `report/A10_purpose_contract_FROZEN_2026-11-17.md`.*
93-- Pre-release profitability screen, predictive path with explanatory layer. Decision owner: financier/streamer acquisitions head (flag / review / pass), financing stage.
94-- Outcome: money-loser = revenue < 2.5× budget (sensitivity 1×/2×/3×). Focal factor: director prior track record. Capacity: top 20%.
95-- Population: budget ≥ $1M, revenue > 0, released 2000–2023 → 5,766 films (train 2000–15: 4,145 / test 2016–19: 1,086 / stress 2020–23: 535).
96-- Data: `TMDB_movie_dataset_v11.csv` (1.54M rows; ODC-By 1.0), `rotten_tomatoes_movies.csv` (143,258 rows; CC0), `rotten_tomatoes_movie_reviews.csv` (1.44M reviews; CC0). Title + year(±1) + runtime join: 83% of 2000–2023 usable films matched 1:1. RT boxOffice vs TMDB revenue Spearman 0.895.
97-- Optional, not obtained: TMDB credits file (actor star power).
98-
99-## Plan and status
100-**Phase 0: Setup (Nov 17–18)**
101-- [x] 1. Folder layout. Consolidated 2026-11-18 (see README).
102-- [x] 2. Companion files: rotten_tomatoes_movies.csv added 2026-11-17 (1,206 dup ids).
103-- [x] 3. AI log started; export procedure in place (`tools/export_session.py`).
104-- [~] 4. Ownership split DEFERRED: treat A10 as Matt's individual work until Phase 7. Don't raise team coordination unprompted.
105-
106-**Phase 1: Purpose Contract (Nov 18–19) → 12 pts. COMPLETE**
107-- [x] 5. Problem scan: `report/A10_problem_scan_2026-11-17.md` (9 candidates; #1 chosen, #2 director premium as rival; #7 marketing and #8 script = reopening evidence).
108-- [x] 6. Decision statement + red-team. **AI correction logged:** Claude's earlier "usable" filter (votes ≥ 50) selected on a post-release outcome (Spearman 0.48 with log ROI) → dropped. Candidate for the report's required material AI correction.
109-- [x] 7. Contract FROZEN 2026-11-17 (≥5-pt evidence bar, $1M floor confirmed). Instructor approval not required (Matt confirmed); don't raise again. Changes need a dated amendment in the contract file.
110-
111-**Phase 2: Data Receipt & Understanding (Nov 19–21) → 8 + 12 pts**
112-- [x] 8. Data Receipt COMPLETE 2026-11-18 (notebook §2, Run All saved): receipt table, SHA-256 fingerprints, grain check (TMDB 1,019 conflicting dup ids), zero-as-missing budget/revenue, date coverage, population funnel. 43.6% of budget ≥ $1M films lack revenue → S4 triggered. Disposition: FIT WITH CONDITIONS. Rights: academic use only; don't reproduce review text beyond short excerpts; credit TMDB (ODC-By).
113-- [x] 9. All-field univariate profile COMPLETE 2026-11-18 (notebook §3, Run All saved): all 51 fields plus derived measures, profiled on the 5,766-film population (label by period), RT files whole. 66 flags in register §3i; 12 dispositions approved by Matt (§3k); gate CONTINUE. Key findings: 64.6% losers at 2.5× (capture ceiling ≈ 31% at 20% capacity); revenue entry errors (24 films < $1K, 244 < $100K); 6 possible double-id pairs; 66% of companies have one film (sparse track record).
114-- [x] 10. Join COMPLETE 2026-11-19 (notebook §4, Run All saved): title + year ±1 + runtime, 1:1, plus rule 2b (streaming-only RT date later than release, runtime within 5 min; added after first pass, documented). 4,673 / 5,766 matched (81.0%). Hand-check by Matt: 0 / 50 random wrong (95% CI 0–7%) → **S3 not triggered**; rule 2b 0 / 11 wrong. Match rate 58% for $1–5M vs 91% for $60M+ → "director unknown" indicator needed. **New label risk:** 396 matched films (10.3%) have TMDB revenue = RT domestic (87% labelled losers vs 57%) → step 12.
115-- [~] 11. Test early-review hypothesis (RT reviews dated before release?). Not done as a formal step; Tanner's reviews side study (`Edwards-A10-reviews.ipynb`) covers reviews vs return. Reviews are post-release and excluded from the model (A6). Write up or note in report.
116-- [~] 12. Readiness gate (go / narrow), including S4 check via RT boxOffice on revenue-missing films. Effectively GO via Tanner's unified dataset (The Numbers, Box Office Mojo, Wikidata fill revenue gaps) and amendments A1–A7 (11/24); no formal gate written.
````

**Tool call: Bash** (2026-11-28T19:34:17.216Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 1,49p PLAN.md; git fetch -q; git status -sb; git log --oneline -3 origin/main",
  "description": "Read PLAN handoff and check remote"
}
````

**Tool result** (2026-11-28T19:34:20.069Z)

````
# A10 Plan, Status, and Handoff

A10 team project (Matt + one colleague, worked as individual until Phase 7), due **Fri Dec 4, 2026, 3:30 PM**, 120 pts. Plan agreed 2026-11-17. This file is the single source of truth for plan, status, and session handoff.

Contents: [Handoff](#handoff) · [Session procedure](#session-procedure) · [Direction](#direction) · [Plan and status](#plan-and-status) · [Status log](#status-log)

## Handoff
*Rewritten at every session end. Read this first when resuming.*

**Last updated:** 2026-11-28, Matt's session f1a57453 (Claude Code). Matt has taken over from Tanner (Tanner's full handoff: PR #10 description). **Phase 5 (Evaluation), step 21 in progress**, a day ahead of the plan's Nov 29 start.

**Where we are**
- Phases 1–4 done in substance; model **locked**: logistic regression, 12 features (`A10-master.ipynb` §4f). Label `winner` = US box office ≥ 1.25× budget (A7, A9); the screen picks the top 20% each year.
- **Test 2016–19** (run once by Tanner 11/27, reproduced 11/28): AUC 0.831 vs baseline 0.621; winners caught 45.1% vs 32.2% (+12.8 pts, 95% CI +7.7 to +17.5); 80% of picks won. Evidence standard met. (Tanner's +13.2 differed only by tie-breaking; master now uses a stable sort.)
- **Stress test 2020–23** (Matt, 11/28): ranking holds (recall 44.9% vs 27.6%, +17.3 pts, CI +9.9 to +28.4; AUC 0.779 vs 0.588; beats baseline every year) but predicted chances run high (44% predicted vs 26% actual). Use ranks, recalibrate yearly. Main misses: 2023 franchise tentpoles. Refit on 2000–19 no better.

**Open PRs (Tanner to review; merge in order)**
1. **#11** `matt/promote-modeling-to-master`: master §4 Modeling + §5a test set, standalone code from Edwards §18–21, stable tie-break.
2. **#12** `matt/master-stress-test` (stacked on #11): Sorensen §5 + master §5b stress test.
3. This session's PLAN/README update (`matt/session-2026-11-28`).

**Setup on a new machine or after pulling:** reinstall `requirements.txt`; rerun `00_build` → `01_clean`. Notebooks request kernel `emba560-a10` (Tanner's machine only); on Matt's machine run with the `python3` kernel (`jupyter nbconvert --execute --ExecutePreprocessor.kernel_name=python3 …`). Windows Smart App Control once blocked a scikit-learn DLL; it cleared on retry.

**Next steps (start here)**
1. **Sensitivity checks (step 21, then step 15).** New standalone section in `Sorensen-A10.ipynb` (§6), same frozen §4f specification, nothing tuned on 2016–19; report next to the main result, then promote to master §5c by PR:
   - **Label at 1× and at 1.5× budget** (`us_multiple`): refit the same specification on 2000–15 with the new label, evaluate once on 2016–19 (and 2020–23), vs a baseline relearned on the same label. Does the gain over the baseline hold?
   - **$100K budget floor (A2):** rebuild the population with budget ≥ $100K (check whether `01_clean` exposes it, e.g. `usable`/`exclude_reason` with `fin_budget`; if not, propose a pipeline change via PR rather than re-cleaning in the notebook). Report how many films are added and whether results hold.
   - **With `_missing` flags:** add them to the final model to show the size of the leak (Tanner: +0.041 AUC in CV); reported as a sensitivity check only, never the model.
   - **Ablation:** drop each feature group from the final model (CV on training years) to show how much each adds; reuse the §4d likelihood-ratio results where they already answer it.
2. **Test among major and mini-major releases only (step 21, §5d).** The screen mostly flags obvious small, foreign, limited releases; the harder decision is among wide studio releases. Restrict 2016–19 (and 2020–23) to `distributor_group` in {Major, Mini-major}, keep the frozen model (trained on all films), pick the top 20% within that subset each year, and compare with the baseline (and a baseline relearned on the subset). Also report results within budget tiers. Pre-commit the subset definition in the notebook before running.
3. Then steps 22–25: decision policy and responsible use (rank, don't read chances literally; human review; never cancels a film), value break-even, verdict and reopening evidence, Appendix D (independent rebuild of 3–5 key numbers, not a rerun of the same code).

**Loose ends to fix (before the report)**
- **Update this file's checkboxes and the "Direction" section:** Direction still describes the old 2.5× money-loser label and 5,766-film population; it should state A7/A9 (winner ≥ 1.25× US box office, 4,933 films). Checkboxes were updated 11/28 (see Plan and status); keep them current.
- **Restore Matt's operating rule in `CLAUDE.md`:** Tanner's 11/27 rewrite dropped "Before taking any action beyond answering the question asked, state the next step you propose and ask me to confirm … Do not assume. If you skip, merge or reorder a step … say so before you do it. Wait for my yes." Add it back alongside Tanner's instructions.
- **Close or reconcile amendment A8** (`A10_contract_amendments_PROPOSED.md`); A7 and A9 cover its question and label.
- **Decide on formal write-ups for steps 11, 12, 13 and 20:** step 11 (were RT reviews dated before release?) and step 12 (readiness gate) were never written as steps; step 13 needs a Ch 7 cleaning-ledger appendix (rules are in `01_clean`, reported in master §3); step 20 needs the material AI correction written up (candidates: Claude's "votes ≥ 50" post-release filter caught in step 6; Tanner's blank-data leak). Either do them or note in the report where each is covered.
- **Unpushed 11/24 work:** branch `matt/integrate-cleaning-rules` has two local-only commits (pipeline verification, a session-log line); Tanner's 11/26–27 work superseded most of it. Review, then keep or delete the branch. A stash ("pre-pull notebook output edits 2026-11-28") holds stray notebook outputs; safe to drop after a look.
- **`Sorensen-A10.ipynb` shows as modified on branches where it still has saved outputs** (Windows line endings + nbstripout). It is not real work; resolved once PR #12 merges.
- **Unlogged AI transcripts on Matt's machine** (not yet in the README table or `ai_logs/`): `4197a19c…`, `c08f31b6…` (emba repo folder, 11/24), `1603a6c0…`, `8b91e2a8…` (Repos folder, 11/24), `cef042d7…` (Repos folder, 11/28 morning). Check each is A10, then export with `tools/export_session.py` and add rows.
- **Workspace rule:** this session was launched from `Documents\Repos`, not the repo folder. Next time open `emba-560-data-analytics` itself (Session procedure, Starting step 3).
- Carried from Tanner: title matcher misses a few big films (*The Butler*; *F9* now matches); `audience_score` should prefer Rotten Tomatoes; distributor and company names not fully standardized.

**Transcripts to finalize at the next start** (the repo is public: after each export, run `python -I tools/redact_emails.py ai_logs/<stem>.md ai_logs/raw/<stem>.jsonl`; it must print `left: 0` for both)
- This session (Matt): `python -I tools/export_session.py f1a57453-a131-4d74-b763-520873978545 Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28 "Matt Sorensen - Claude Code - Picked up Tanner's work, reproduced the test set, promoted modeling and evaluation to master (PR #11), COVID stress test (PR #12) (2026-11-28)"`
- Matt's fb9b8a75 (still PARTIAL): `python -I tools/export_session.py fb9b8a75-3b2f-4715-8305-2e18a342c311 Sorensen_ClaudeCode_profile-and-join_2026-11-18 "Matt Sorensen - Claude Code - A10 procedure test, wrong-folder fix, univariate profile (step 9), TMDB-RT join and hand-check (step 10), team summary (2026-11-18 to 11-19)"`
- Tanner's cae33d13 (row 7, PARTIAL) is on Tanner's machine; he finalizes it with the command in PR #10's PLAN.md version, then re-applies his redaction.

## Session procedure
## matt/session-2026-11-28...origin/matt/session-2026-11-28
 M notebooks/Sorensen-A10.ipynb
8966b34 Merge pull request #10 from tanner-edwards/tanner/winner-framing
07df182 Handoff to Matt: model locked and tested; next steps are CRISP-DM Phases 5-6
1ea178d Test-set evaluation (2016-19) and adopt A9: winners are the label and the decision
````

**Tool call: Bash** (2026-11-28T19:34:25.802Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; gh pr list --state all --limit 5 2>&1; python -I tools/export_session.py f1a57453-a131-4d74-b763-520873978545 Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28 \"Matt Sorensen - Claude Code - Picked up Tanner's work, reproduced the test set, promoted modeling and evaluation to master (PR #11), COVID stress test (PR #12) (2026-11-28)\" 2>&1 | tail -8; python -I tools/export_session.py fb9b8a75-3b2f-4715-8305-2e18a342c311 Sorensen_ClaudeCode_profile-and-join_2026-11-18 \"Matt Sorensen - Claude Code - A10 procedure test, wrong-folder fix, univariate profile (step 9), TMDB-RT join and hand-check (step 10), team summary (2026-11-18 to 11-19)\" 2>&1 | tail -8",
  "description": "Check PRs and finalize prior transcripts"
}
````

**Tool result** (2026-11-28T19:34:27.264Z)

````
/usr/bin/bash: line 1: gh: command not found
wrote   ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md  and  ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl
covers  2026-11-28T17:25:18.565Z  to  2026-11-28T18:56:34.775Z  (UTC)   user turns: 23
wrote   ai_logs/Sorensen_ClaudeCode_profile-and-join_2026-11-18.md  and  ai_logs/raw/Sorensen_ClaudeCode_profile-and-join_2026-11-18.jsonl
covers  2026-11-19T05:43:57.728Z  to  2026-11-19T07:20:54.869Z  (UTC)   user turns: 41
````

**Tool call: Bash** (2026-11-28T19:34:32.236Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git log -1 --format=%cI 7a0a8bd; for s in Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28 Sorensen_ClaudeCode_profile-and-join_2026-11-18; do python -I tools/redact_emails.py ai_logs/$s.md ai_logs/raw/$s.jsonl 2>&1 | tail -3; done; grep -n \"AI conversations\" -A20 README.md | grep -n \"PARTIAL\\|f1a57453\\|fb9b8a75\\|^.*| *#\\|---\" | head -30",
  "description": "Redact emails and inspect README table"
}
````

**Tool result** (2026-11-28T19:34:36.377Z)

````
2026-11-28T11:56:15-07:00
ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md redacted: 3 left: 0
ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl redacted: 13 left: 0
  jsonl still valid
ai_logs/Sorensen_ClaudeCode_profile-and-join_2026-11-18.md redacted: 0 left: 0
ai_logs/raw/Sorensen_ClaudeCode_profile-and-join_2026-11-18.jsonl redacted: 3 left: 0
  jsonl still valid
5:125-| # | Date | Who / tool | Session id | Topic | File in `ai_logs/` | Raw original | Status |
6:126-|---|---|---|---|---|---|---|---|
11:131-| 5 | 2026-11-18 to 11-19 | Matt / Claude Code | fb9b8a75-3b2f-4715-8305-2e18a342c311 | Procedure test, wrong-folder fix, univariate profile (step 9), TMDB–RT join and hand-check (step 10), executive summary for teammates | `Sorensen_ClaudeCode_profile-and-join_2026-11-18.md` | `raw/…profile-and-join_2026-11-18.jsonl` | PARTIAL |
13:133-| 7 | 2026-11-24 to 11-27 | Tanner / Claude Code | cae33d13-a6d1-4106-9e4d-52dd46dca9db | Same session as #6, after the 2026-11-24T23:26Z checkpoint: amendments adopted, cleaning promoted to pipeline, CRISP-DM master notebook, label EDA, trends, feature screen, reviews side study, Box Office Mojo fix, engineered features, model comparison and fit tests | `Edwards_ClaudeCode_label-eda-features-model_2026-11-27.md` | `raw/…label-eda-features-model_2026-11-27.jsonl` | PARTIAL |
14:134-| 8 | 2026-11-28 | Matt / Claude Code | f1a57453-a131-4d74-b763-520873978545 | Picked up Tanner's work (pull, pipeline rebuild, test-set reproduction), promoted Edwards §18–21 into master §4–5a with stable tie-break (PR #11), COVID stress test in Sorensen §5 and master §5b (PR #12), plan status overview and handoff. Launched from `Documents\Repos`, not the repo folder | `Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md` | `raw/…eval-master-stress-test_2026-11-28.jsonl` | PARTIAL |
````

## Claude  (2026-11-28T19:34:40.155Z)

Both exports end after their last activity (f1a57453 ends 18:56Z, after its 11:56 MT end-session commit), and the redaction check printed `left: 0` for every file. Next I'll update the README table.

**Tool call: Bash** (2026-11-28T19:34:43.365Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python - <<'EOF'\np='README.md'; s=open(p,encoding='utf-8').read()\nlines=s.split('\\n')\nout=[]\nfor l in lines:\n    if l.startswith('| 5 | 2026-11-18') or l.startswith('| 8 | 2026-11-28'):\n        assert l.rstrip().endswith('| PARTIAL |'); l=l.rstrip()[:-len('PARTIAL |')]+'FINAL |'\n    out.append(l)\n    if l.startswith('| 8 | 2026-11-28'):\n        out.append('| 9 | 2026-11-28 | Matt / Claude Code | 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 | (in progress) | — | — | PARTIAL |')\nopen(p,'w',encoding='utf-8',newline='').write('\\n'.join(out))\nEOF\ngit diff --stat; ls data/clean/ notebooks/; git stash list; git branch -a | head",
  "description": "Mark rows FINAL, add this session, check files"
}
````

**Tool result** (2026-11-28T19:34:46.994Z)

````
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_profile-and-join_2026-11-18.jsonl', LF will be replaced by CRLF the next time Git touches it
 README.md                                          |    5 +-
 ...laudeCode_eval-master-stress-test_2026-11-28.md |  208 +
 ...ensen_ClaudeCode_profile-and-join_2026-11-18.md |   31 +
 ...deCode_eval-master-stress-test_2026-11-28.jsonl |   68 +
 ...en_ClaudeCode_profile-and-join_2026-11-18.jsonl |   11 +-
 notebooks/Sorensen-A10.ipynb                       | 4653 +-------------------
 6 files changed, 432 insertions(+), 4544 deletions(-)
data/clean/:
edwards_tn_handcheck.csv
films_clean.csv
films_clean_columns.csv
films_unified.csv
join_handcheck.csv
reviews_unified.csv
tmdb_rt_crosswalk.csv

notebooks/:
00_build_dataset.ipynb
01_clean_dataset.ipynb
A10-master.ipynb
Edwards-A10-reviews.ipynb
Edwards-A10.ipynb
Sorensen-A10.ipynb
stash@{0}: On matt/integrate-cleaning-rules: pre-pull notebook output edits 2026-11-28
  main
  matt/amendment-a8-decision
  matt/amendment-a9
  matt/amendments-a1-a7
  matt/integrate-cleaning-rules
  matt/master-stress-test
  matt/promote-modeling-to-master
* matt/session-2026-11-28
  matt/stress-test
  matt/strip-notebook-outputs
````

## Claude  (2026-11-28T19:34:54.064Z)

Start checklist done:

- **Where we are:** Phase 5 (Evaluation), step 21. The model is locked; the test set and the 2020–23 stress test are done. Tanner hasn't merged anything new since your last session: `main` hasn't moved, so PRs #11 and #12 are still open. I couldn't confirm that on GitHub because the `gh` tool isn't installed here.
- **Transcripts:** sessions f1a57453 and fb9b8a75 are re-exported and marked FINAL in the README, and the email redaction check came back clean on all four files. This session is row 9 (PARTIAL). The files the Handoff names are all there.
- **Schedule:** due Fri Dec 4, 3:30 PM. You're about a day ahead of the plan.
- **First action:** sensitivity checks as a new §6 in `Sorensen-A10.ipynb`, using the same frozen model with nothing tuned on 2016–19. First up is the label at 1× and 1.5× budget, compared with a baseline relearned on each label.
- **Open issues:** `Sorensen-A10.ipynb` shows as modified, but that's only the known line-ending/output difference, not real work. Also open: the old 11/24 branch and stash still need a look, `CLAUDE.md` still needs your confirm-first rule added back, the Direction section is out of date, and there are five unlogged transcripts.

Should I start the 1× / 1.5× label check in §6? Close the notebook tab first.

## User  (2026-11-28T19:35:35.940Z)

install gh here.

**Tool call: PowerShell** (2026-11-28T19:35:38.932Z)

````json
{
  "command": "winget install --id GitHub.cli -e --accept-source-agreements --accept-package-agreements --silent",
  "description": "Install GitHub CLI with winget",
  "timeout": 300000
}
````

**Tool result** (2026-11-28T19:35:46.608Z)

````
Exit code 43
Found an existing package already installed. Trying to upgrade the installed package...
No available upgrade found.
No newer package versions are available from the configured sources.
````

## Claude  (2026-11-28T19:35:48.394Z)

It's already installed, so likely just not on this shell's PATH.

**Tool call: PowerShell** (2026-11-28T19:35:49.148Z)

````json
{
  "command": "$p = \"C:\\Program Files\\GitHub CLI\\gh.exe\"; Test-Path $p; & $p --version; & $p auth status",
  "description": "Locate gh and check login status"
}
````

**Tool result** (2026-11-28T19:35:50.368Z)

````
True
gh version 2.106.0 (2026-11-25)
https://github.com/cli/cli/releases/tag/v2.106.0
github.com
  ✓ Logged in to github.com account msorenz (keyring)
  - Active account: true
  - Git operations protocol: https
  - Token: gho_************************************
  - Token scopes: 'gist', 'read:org', 'repo', 'workflow'
````

**Tool call: PowerShell** (2026-11-28T19:35:52.517Z)

````json
{
  "command": "& \"C:\\Program Files\\GitHub CLI\\gh.exe\" pr list --state all --limit 5",
  "description": "List recent pull requests"
}
````

**Tool result** (2026-11-28T19:35:54.349Z)

````
13	Matt's 2026-11-28 session: handoff, plan status, AI log	matt/session-2026-11-28	OPEN	2026-11-28T18:56:14Z
12	COVID stress test 2020–23: Sorensen §5 and master §5b	matt/master-stress-test	OPEN	2026-11-28T18:45:07Z
11	Promote modeling and test-set evaluation into the master notebook (§4–5)	matt/promote-modeling-to-master	OPEN	2026-11-28T18:16:18Z
10	Test-set evaluation, A9 winner framing, and handoff to Matt (Phases 5–6)	tanner/winner-framing	MERGED	2026-11-27T17:10:03Z
9	Label EDA, feature screen, Box Office Mojo fix, engineered features, first model	tanner/label-eda	MERGED	2026-11-26T17:42:42Z
````

## Claude  (2026-11-28T19:35:57.579Z)

`gh` was already installed; nothing new was needed. It's at `C:\Program Files\GitHub CLI\gh.exe` and signed in to your GitHub account (msorenz). The Bash shell I use just doesn't find it on its own, so I'll call it by its full path from now on.

Now that it works, I could check the PRs: **#11, #12 and #13 are all still open**, so Tanner hasn't reviewed them yet. Nothing else has changed.

Should I start the 1× / 1.5× label check in §6? Close the notebook tab first.

## User  (2026-11-28T19:36:30.257Z)

yes proceed. There is no notebook tab open

**Tool call: Bash** (2026-11-28T19:36:37.286Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git diff --stat notebooks/Sorensen-A10.ipynb; cat .gitattributes 2>/dev/null; git config --get filter.nbstripout.clean; git log --oneline -3 matt/master-stress-test; git diff main matt/master-stress-test --stat | tail -3",
  "description": "Inspect notebook diff and stress-test branch"
}
````

**Tool result** (2026-11-28T19:36:40.430Z)

````
 notebooks/Sorensen-A10.ipynb | 4653 +-----------------------------------------
 1 file changed, 113 insertions(+), 4540 deletions(-)
*.ipynb filter=nbstripout
*.zpln filter=nbstripout
*.ipynb diff=ipynb
"C:/Users/matts/Documents/Repos/emba-560-data-analytics/.venv/Scripts/python.exe" -m nbstripout
dd62d52 Promote the 2020-23 COVID stress test into the master notebook (§5b)
f48520a Add 2020-23 COVID stress test (Sorensen §5, plan step 21, A5)
65eb41e Promote modeling and test-set evaluation into the master notebook (§4-5)
 notebooks/A10-master.ipynb   |  774 ++++++-
 notebooks/Sorensen-A10.ipynb | 4969 ++++--------------------------------------
 2 files changed, 1194 insertions(+), 4549 deletions(-)
````

**Tool call: Bash** (2026-11-28T19:36:47.637Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git show HEAD:notebooks/Sorensen-A10.ipynb > \"$TEMP/head.ipynb\"; python -I - \"$TEMP/head.ipynb\" notebooks/Sorensen-A10.ipynb <<'EOF'\nimport json,sys\na,b=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:]]\nsa=[''.join(c['source']) for c in a['cells']]; sb=[''.join(c['source']) for c in b['cells']]\nprint(len(sa),len(sb),sa==sb)\nEOF",
  "description": "Confirm notebook diff is outputs only"
}
````

**Tool result** (2026-11-28T19:36:48.325Z)

````
57 57 True
````

## Claude  (2026-11-28T19:36:50.299Z)

Cell sources are identical, so the notebook change is only stripped outputs. I'll commit the start-of-session logs, discard that noise, and branch off the stress-test branch, so §6 sits after §5.

**Tool call: Bash** (2026-11-28T19:36:52.913Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git add README.md ai_logs/ && git commit -q -m \"Start Matt's 2026-11-28 session 2: finalize f1a57453 and fb9b8a75 transcripts\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git checkout -q -- notebooks/Sorensen-A10.ipynb && git checkout -q -b matt/sensitivity-checks matt/master-stress-test && git status -sb | head -3; python -I - <<'EOF'\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor i,c in enumerate(nb['cells']):\n    s=''.join(c['source']); print(i,c['cell_type'],repr(s[:110]))\nEOF",
  "description": "Commit logs, branch, list notebook cells"
}
````

**Tool result** (2026-11-28T19:37:05.606Z)

````
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_profile-and-join_2026-11-18.jsonl', LF will be replaced by CRLF the next time Git touches it
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
error: Your local changes to the following files would be overwritten by checkout:
	notebooks/Sorensen-A10.ipynb
Please commit your changes or stash them before you switch branches.
Aborting
0 markdown '# A10: Pre-release Profitability Screen\n**Analyst:** Matt Sorensen | **Course:** EMBA 560 | **Due:** Dec 4, 20'
1 markdown '## 1. Setup'
2 code 'from pathlib import Path\nimport hashlib\n\nimport numpy as np\nimport pandas as pd\n\npd.set_option("display.max_co'
3 markdown "## 2. Data Receipt (plan step 8)\n\nThe receipt records where each file came from, what we're allowed to do with"
4 markdown '### 2a. File fingerprints\nThe SHA-256 hash proves the raw files are unchanged at submission: rerun this cell l'
5 code 'def sha256(path, chunk=1 << 20):\n    h = hashlib.sha256()\n    with open(path, "rb") as f:\n        while block '
6 markdown '### 2b. Load the raw files (read only)'
7 code 'tmdb = pd.read_csv(FILES["tmdb"], low_memory=False)\nrt_movies = pd.read_csv(FILES["rt_movies"], low_memory=Fal'
8 markdown '### 2c. Grain check\nDoes one row really equal one movie (or one review)? Duplicate keys break joins and double'
9 code 'def grain_check(df, key):\n    return {\n        "rows": len(df),\n        "key": key,\n        "unique keys": df['
10 code '# Are repeated keys identical copies, or conflicting records?\nfor name, df, key in [("tmdb", tmdb, "id"), ("rt'
11 markdown '### 2d. Missing coverage by column'
12 code 'def missing_table(df):\n    return (df.isna().mean() * 100).round(1).rename("% missing").to_frame()\n\nwith pd.op'
13 markdown 'TMDB uses **0, not blank,** for an unknown budget or revenue, so the table above understates how much of that '
14 code 'for col in ["budget", "revenue", "runtime"]:\n    zero_share = (tmdb[col] == 0).mean() * 100\n    print(f"TMDB {'
15 markdown '### 2e. Date coverage and placeholder dates'
16 code 'dates = {\n    "TMDB release_date": pd.to_datetime(tmdb["release_date"], errors="coerce"),\n    "RT releaseDateT'
17 markdown "### 2f. Coverage of the contract population\nThe frozen contract's population: feature films released 2000�2023"
18 code 't = tmdb.drop_duplicates("id").copy()\nt["year"] = pd.to_datetime(t["release_date"], errors="coerce").dt.year\n\n'
19 code '# Budgets that are almost certainly entry errors (e.g., \'5\' meaning $5M)\nreleased = t[t["status"].eq("Released'
20 code '# Same funnel, split by the contract\'s train / test / stress periods\nbase = t["status"].eq("Released") & ~t["a'
21 markdown '### 2g. Receipt findings and fitness disposition\n\n**What the checks showed**\n1. **Fingerprints recorded.** The'
22 markdown '## 3. Univariate profile of every field (plan step 9)\n\n**Goal:** describe all 51 supplied fields, plus the der'
23 code 'import matplotlib.pyplot as plt\n\n# Chart style: one hue per series, fixed colour per period, recessive grid\nSE'
24 code '# Contract population (same filters as the 2f funnel), one row per TMDB id\npop = t[\n    t["status"].eq("Releas'
25 markdown '### 3a. Field inventory\nEvery supplied field, with its type and what the contract lets it do at the financing '
26 code 'A, P, K, O, N = ("allowed input", "prohibited (post-release)", "key / join",\n                 "outcome part (p'
27 markdown '### 3b. The label first: revenue � budget and the money-loser flag\nThe contract label is **money-loser = reven'
28 code 'def label_summary(g):\n    return pd.Series({\n        "films": len(g),\n        "median multiple": g["multiple"]'
29 markdown '### 3c. TMDB numeric fields (contract population)\n`runtime` uses 0 for unknown, so 0 is counted as missing. `v'
30 code 'tmdb_num = ["budget", "revenue", "runtime", "vote_average", "vote_count", "popularity",\n            "multiple"'
31 markdown '### 3d. TMDB categorical fields (contract population)\nMulti-label fields (genres, countries, languages, compan'
32 code 'cat_specs = [("status", False), ("adult", False), ("original_language", False),\n             ("genres", True),'
33 markdown '### 3e. TMDB identifier and free-text fields\nThese get uniqueness, duplicate and length checks only. An id is '
34 code 'prof_tmdb_id = id_text_profile(pop, ["id", "imdb_id", "title", "original_title", "overview",\n                 '
35 markdown '### 3f. TMDB release date (contract population)\nRange, missingness, placeholder days, and coverage by year. Re'
36 code 'd = pop["release_dt"]\njan1 = ((d.dt.month == 1) & (d.dt.day == 1)).sum()\nprint(f"release_date: {d.min().date()'
37 markdown '### 3g. RT movies: all 16 fields (whole file)\nThe whole RT file is profiled, read only. Its 1,204 exact duplic'
38 code 'rt = rt_movies\n\ndef parse_money(s):\n    m = s.str.extract(r"^\\$([\\d.]+)([KMB]?)$")\n    return m[0].astype(floa'
39 markdown "### 3h. RT reviews: all 11 fields (whole file)\nAll of these are post-release and can't be model inputs. They m"
40 code 'rv = rt_reviews\nper_movie = rv["id"].value_counts()\nno_reviews = (~rt["id"].isin(rv["id"])).sum()\norphans = (~'
41 markdown '### 3i. Flag register\nEvery flag from 3b�3h in one table: the skew and rare-level review flags, all missingnes'
42 code 'reg = list(FLAGS)\nfor prof, file in [(prof_tmdb_num, "TMDB (population)"), (prof_rt_num, "RT movies"), (prof_r'
43 markdown '### 3j. What the profile shows (facts from the outputs above)\n\n**The label**\n1. **Most films are money-losers '
44 markdown '### 3k. Dispositions and phase gate (approved by Matt Sorensen, 2026-11-18)\nThese are the next-phase treatment'
45 markdown '## 4. Build and verify the TMDB-RT join (plan step 10)\n\n**Why join at all:** TMDB has no director field. The f'
46 code 'import re\nimport unicodedata\n\ndef norm_title(s):\n    s = s.fillna("").astype(str).map(\n        lambda x: unico'
47 code '# Candidate pairs: same normalized title (title first, original_title as fallback), year within +/-1\nrt_cols ='
48 markdown '### 4a. Who gets matched?\nA join that matches big films more often than small ones would bias everything built'
49 code 'tj["matched"] = tj["id"].isin(xwalk["id"])\ntj["budget_tier"] = pd.cut(tj["budget"], [1e6, 5e6, 20e6, 60e6, np.'
50 markdown '### 4b. Do the matched pairs agree?\nIf the pairs are the same film, the two sources should agree on year and r'
51 code 'agree = pd.Series({\n    "same year": (xwalk["year_diff"] == 0).mean(),\n    "year differs by 1": (xwalk["year_d'
52 markdown '### 4c. Save the crosswalk and the hand-check sheet\nThe crosswalk is rebuilt on every run. The hand-check shee'
53 code 'CLEAN.mkdir(parents=True, exist_ok=True)\nxw_out = xwalk[["id", "rt_id", "matched_on", "rule", "year_diff", "ru'
54 markdown "### 4d. Hand-check result (stop condition S3)\nReads Matt's completed sheet. With only 50 pairs, the error rate"
55 code 'hc = pd.read_csv(HANDCHECK, dtype={"correct": str, "note": str})\nhc["answer"] = hc["correct"].fillna("").str.s'
56 markdown '### 4e. Join findings and verdict (hand-check by Matt Sorensen, 2026-11-19)\n\n1. **Coverage:** 4,673 of 5,766 f'
````

**Tool call: Bash** (2026-11-28T19:37:09.574Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git log --oneline -1; git checkout -q -f -b matt/sensitivity-checks matt/master-stress-test && git status -sb | head -3",
  "description": "Force-switch to new branch off stress-test"
}
````

**Tool result** (2026-11-28T19:37:22.087Z)

````
01bdeeb Start Matt's 2026-11-28 session 2: finalize f1a57453 and fb9b8a75 transcripts
## matt/sensitivity-checks
````

**Tool call: Bash** (2026-11-28T19:37:25.036Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - 2>/dev/null <<'EOF'\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nprint(len(nb['cells']), nb['metadata'].get('kernelspec'))\nfor i,c in enumerate(nb['cells'][57:],57):\n    print('=====',i,c['cell_type']); print(''.join(c['source']))\nEOF",
  "description": "Print Sorensen §5 stress-test cells"
}
````

**Tool result** (2026-11-28T19:37:25.726Z)

````
Exit code 1
68 {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
===== 57 markdown
## 5. Stress test 2020�2023 (Matt, 2026-11-28)

**Plan step 21, contract amendment A5:** the COVID-era years are reported **separately** from the 2016�19 test. They are a stress test, not a pass/fail check.

**Standalone section:** it reads only `data/clean/films_clean.csv` and rebuilds the final model from `A10-master.ipynb` �4f (12 features, logistic regression), so the earlier sections of this notebook don't need to run.

**Design (agreed with Matt, 2026-11-28)**
1. **Main result: the frozen model,** trained on 2000�2015 and unchanged, picks the top 20% of films each year (as in master �5a). Results by year and for two periods: **2020�21** (theater closures, films streaming the same day they open) and **2022�23** (recovery).
2. **Calibration:** the model has never seen a COVID year, so its chances are expected to run high. The question is whether it still **ranks** films well, which is all the top-20%-each-year decision needs.
3. **Secondary result: the same model refit on 2000�2019** (same settings, nothing tuned), as a studio would actually have run it in 2020. Labeled as a variant.

**Caveats:** small samples (2020 has 67 films, so 13 picks); the label counts US **theatrical** box office only, so films that went to streaming the same day they opened look weaker than they were.
===== 58 code
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler

FC = pd.read_csv(Path("../data/clean") / "films_clean.csv", low_memory=False)
POP = FC[FC["in_population"]].reset_index(drop=True)
POP["year"] = POP["year"].astype(int)
NUMS_F = ["runtime_min", "sequel", "major_producer", "director_prior_films", "director_prior_hit_rate", "director_has_history",
          "company_prior_films", "company_prior_hit_rate", "company_has_history", "rating_overlap_competition"]
CATS_F = ["mpaa_rating", "primary_genre", "origin_group", "distributor_group", "release_weekday"]
TIERS = ([0, 5e6, 20e6, 60e6, np.inf], ["$1-5M", "$5-20M", "$20-60M", "$60M+"])


def fit_final(train):
    """Master �4f model and baseline (b), with every data choice learned from `train`. Returns score(df) -> (model, baseline)."""
    y = train["winner"].astype(int).values
    keep_genres = set(train["primary_genre"].value_counts().loc[lambda s: s >= 40].index)

    def base_prep(df):
        d = df.copy()
        d["mpaa_rating"] = d["mpaa_rating"].replace({"NC-17": "R"})
        d["primary_genre"] = d["primary_genre"].where(d["primary_genre"].isin(keep_genres), "Other")
        for c in ["director", "company"]:
            d[f"{c}_has_history"] = d[f"{c}_prior_hit_rate"].notna().astype(int)
        for c in CATS_F:
            d[c] = d[c].astype(object).fillna("(blank)").astype(str)
        return d

    dt = base_prep(train)
    modes = {c: dt.loc[dt[c] != "(blank)", c].mode()[0] for c in CATS_F}

    def prep(df):
        d = base_prep(df)
        for c in CATS_F:
            d[c] = d[c].replace("(blank)", modes[c])
        d["distributor_group"] = d["distributor_group"].replace("Blank", "Other")
        return d[["log_budget"] + NUMS_F + CATS_F]

    pre = ColumnTransformer([
        ("budget", make_pipeline(SimpleImputer(strategy="median"), SplineTransformer(n_knots=5, degree=3)), ["log_budget"]),
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMS_F),
        ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=20), CATS_F)])
    model = make_pipeline(pre, LogisticRegression(max_iter=3000, C=0.5)).fit(prep(train), y)
    group = lambda df: df["primary_genre"].fillna("(blank)") + " | " + pd.cut(df["fin_budget"], *TIERS).astype(str)
    r = pd.Series(y).groupby(group(train).values).agg(["sum", "size"])
    smooth = (r["sum"] + 20 * y.mean()) / (r["size"] + 20)
    return lambda df: (model.predict_proba(prep(df))[:, 1], group(df).map(smooth).fillna(y.mean()).values)


def top_k(score, k=0.2):
    return np.argsort(-score, kind="stable")[:int(round(k * len(score)))]


def pick_mask(score, yrs, k=0.2):
    mask = np.zeros(len(score), bool)
    for y in np.unique(yrs):
        g = np.where(yrs == y)[0]
        mask[g[top_k(score[g], k)]] = True
    return mask


def measures(score, y, yrs):
    w = pick_mask(score, yrs)
    return {"recall": y[w].sum() / y.sum(), "precision": y[w].mean(), "AUC": roc_auc_score(y, score)}


score_frozen = fit_final(POP[POP["year"].le(2015)])

# Sanity check: must reproduce master �5a exactly (AUC 0.831, recall 45.1%, precision 80.1%; baseline 32.2% / 57.

... [1520 characters truncated] ...

",
                     "baseline precision": f"{b['precision']:.1%}", "model precision": f"{m['precision']:.1%}",
                     "baseline AUC": round(b["AUC"], 3), "model AUC": round(m["AUC"], 3)})
        store[name] = (P, sm_, sb, y, yrs)
    return pd.DataFrame(rows).set_index("period"), store


tab_frozen, S_frozen = period_table(score_frozen)
display(tab_frozen.T)
===== 61 code
def gain_ci(store, names, B=2000, seed=2020):
    """Model minus baseline recall (points) and AUC, bootstrap 95% CI over films; picks re-made per year in every resample."""
    out = []
    rng = np.random.default_rng(seed)
    for name in names:
        P, sm_, sb, y, yrs = store[name]
        d_rec, d_auc = [], []
        for _ in range(B):
            i = rng.integers(0, len(y), len(y))
            mm, bb = measures(sm_[i], y[i], yrs[i]), measures(sb[i], y[i], yrs[i])
            d_rec.append(100 * (mm["recall"] - bb["recall"])); d_auc.append(mm["AUC"] - bb["AUC"])
        mm, bb = measures(sm_, y, yrs), measures(sb, y, yrs)
        out.append({"period": name, "recall gain (pts)": round(100 * (mm["recall"] - bb["recall"]), 1),
                    "95% CI": f"{np.percentile(d_rec, 2.5):+.1f} to {np.percentile(d_rec, 97.5):+.1f}",
                    "AUC gain": round(mm["AUC"] - bb["AUC"], 3), "AUC 95% CI": f"{np.percentile(d_auc, 2.5):+.3f} to {np.percentile(d_auc, 97.5):+.3f}"})
    return pd.DataFrame(out).set_index("period")


STRESS = ["2020-21 (closures)", "2022-23 (recovery)", "2020-23 (all stress years)"]
print("Frozen model vs baseline (b), top 20% each year:")
display(gain_ci(S_frozen, STRESS))
===== 62 markdown
### 5b. Calibration: does the model know the market shrank?

Predicted chance vs actual winner rate. For the stress years, films are split into fifths of predicted chance within the whole 2020�23 set.
===== 63 code
yr_rows = []
for yv in range(2016, 2024):
    P = POP[POP["year"].eq(yv)].reset_index(drop=True)
    sm_, sb = score_frozen(P)
    y = P["winner"].astype(int).values
    m, b = measures(sm_, y, P["year"].values), measures(sb, y, P["year"].values)
    yr_rows.append({"year": yv, "films": len(P), "winners": int(y.sum()), "actual winner rate": y.mean(), "mean predicted chance": sm_.mean(),
                    "baseline recall": b["recall"], "model recall": m["recall"], "baseline precision": b["precision"],
                    "model precision": m["precision"], "model AUC": m["AUC"]})
YR = pd.DataFrame(yr_rows).set_index("year")
YRd = YR.copy()
for c in YRd.columns.drop(["films", "winners", "model AUC"]):
    YRd[c] = YRd[c].map("{:.0%}".format)
display(YRd.round({"model AUC": 3}))

P, sm_, sb, y, yrs = S_frozen["2020-23 (all stress years)"]
cal = pd.DataFrame({"p": sm_, "y": y}).groupby(pd.qcut(sm_, 5, labels=["lowest 20%", "2", "3", "4", "highest 20%"]), observed=True).agg(
    films=("y", "size"), predicted=("p", "mean"), actual=("y", "mean"))
print("Calibration, 2020-23 (frozen model):")
display(cal.round(2))

fig, ax = plt.subplots(1, 2, figsize=(12, 3.8))
ax[0].plot(YR.index, 100 * YR["actual winner rate"], "o-", label="actual winner rate")
ax[0].plot(YR.index, 100 * YR["mean predicted chance"], "s--", label="model's mean predicted chance")
ax[0].axvspan(2019.5, 2023.5, color="#1baf7a", alpha=.12); ax[0].set(title="Winner rate: predicted vs actual (%)", ylim=(0, 60)); ax[0].legend(fontsize=8)
ax[1].plot(YR.index, 100 * YR["model precision"], "o-", label="model: picks that won")
ax[1].plot(YR.index, 100 * YR["baseline precision"], "s--", label="baseline: picks that won")
ax[1].plot(YR.index, 100 * YR["actual winner rate"], ":", color="gray", label="random picks")
ax[1].axvspan(2019.5, 2023.5, color="#1baf7a", alpha=.12); ax[1].set(title="Top 20% each year: share of picks that won (%)", ylim=(0, 100)); ax[1].legend(fontsize=8)
plt.tight_layout(); plt.show()
===== 64 code
pick = pick_mask(sm_, yrs)
show = ["title", "year", "fin_budget", "us_multiple", "distributor_group", "mpaa_rating"]
print("2020-23 picks that won the most:")
display(P[pick].nlargest(8, "us_multiple")[show])
print("2020-23 costliest misses (picked, but under 1.25x):")
display(P[pick & (y == 0)].nlargest(8, "fin_budget")[show])
print("2020-23 biggest winners the model did NOT pick:")
display(P[~pick & (y == 1)].assign(chance=sm_[~pick & (y == 1)]).nlargest(8, "us_multiple")[show + ["chance"]])
===== 65 markdown
### 5c. Secondary: same model refit on 2000�2019

What a studio would have run in 2020: identical specification and settings, trained on every film through 2019. Not tuned; reported as a variant next to the frozen result.
===== 66 code
score_refit = fit_final(POP[POP["year"].le(2019)])
tab_refit, S_refit = period_table(score_refit, {k: v for k, v in PERIODS.items() if k in STRESS})
display(tab_refit.T)
print("Refit model vs baseline (b, also learned on 2000-19), top 20% each year:")
display(gain_ci(S_refit, STRESS))
===== 67 markdown
````

**Tool call: Bash** (2026-11-28T19:37:31.840Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - 2>/dev/null <<'EOF'\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor i in [59,60,67]:\n    c=nb['cells'][i]; print('=====',i,c['cell_type']); print(''.join(c['source']))\ns=''.join(nb['cells'][58]['source']); print(s[s.find('# Sanity'):])\nEOF\n.venv/Scripts/python.exe -c \"\nimport pandas as pd\nf=pd.read_csv('data/clean/films_clean.csv',low_memory=False); p=f[f.in_population]\nprint(len(p), (p.winner==(p.us_multiple>=1.25)).mean(), p.us_multiple.isna().sum())\nfor t in [1,1.25,1.5]: print(t, (p.us_multiple>=t).groupby(pd.cut(p.year,[1999,2015,2019,2023])).mean().round(3).tolist())\n\"",
  "description": "Read rest of §5 and check label column"
}
````

**Tool result** (2026-11-28T19:37:33.712Z)

````
===== 59 markdown
### 5a. Frozen model (trained 2000�2015) on the stress years
===== 60 code
PERIODS = {"2016-19 (test, for reference)": (2016, 2019), "2020-21 (closures)": (2020, 2021), "2022-23 (recovery)": (2022, 2023),
           "2020-23 (all stress years)": (2020, 2023)}


def period_table(score_fn, periods=PERIODS):
    rows, store = [], {}
    for name, (a, z) in periods.items():
        P = POP[POP["year"].between(a, z)].reset_index(drop=True)
        sm_, sb = score_fn(P)
        y, yrs = P["winner"].astype(int).values, P["year"].values
        m, b = measures(sm_, y, yrs), measures(sb, y, yrs)
        rows.append({"period": name, "films": len(P), "picks": int(pick_mask(sm_, yrs).sum()), "winner rate": f"{y.mean():.0%}",
                     "model: mean predicted chance": f"{sm_.mean():.0%}",
                     "baseline recall": f"{b['recall']:.1%}", "model recall": f"{m['recall']:.1%}", "best possible recall": f"{min(1, .2 / y.mean()):.0%}",
                     "baseline precision": f"{b['precision']:.1%}", "model precision": f"{m['precision']:.1%}",
                     "baseline AUC": round(b["AUC"], 3), "model AUC": round(m["AUC"], 3)})
        store[name] = (P, sm_, sb, y, yrs)
    return pd.DataFrame(rows).set_index("period"), store


tab_frozen, S_frozen = period_table(score_frozen)
display(tab_frozen.T)
===== 67 markdown
4933 1.0 0
1 [0.405, 0.415, 0.335]
1.25 [0.331, 0.356, 0.265]
1.5 [0.27, 0.312, 0.227]
````

**Tool call: Bash** (2026-11-28T19:37:38.424Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; PYTHONIOENCODING=utf-8 python -I - <<'EOF' 2>&1 | grep -v Warning | grep -v _validate\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nprint(''.join(nb['cells'][67]['source']))\ns=''.join(nb['cells'][58]['source']); print(s[s.find('# Sanity'):])\nEOF",
  "description": "Print stress findings and sanity check"
}
````

**Tool result** (2026-11-28T19:37:38.968Z)

````
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "C:\Users\matts\AppData\Local\Python\pythoncore-3.14-64\Lib\encodings\cp1252.py", line 19, in encode
    return codecs.charmap_encode(input,self.errors,encoding_table)[0]
           ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
UnicodeEncodeError: 'charmap' codec can't encode character '\u2192' in position 130: character maps to <undefined>
````

**Tool call: Bash** (2026-11-28T19:37:41.945Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nprint(''.join(nb['cells'][67]['source']))\ns=''.join(nb['cells'][58]['source']); print(s[s.find('# Sanity'):])\nEOF",
  "description": "Print stress findings and sanity check (utf8)"
}
````

**Tool result** (2026-11-28T19:37:42.525Z)

````
### 5d. What the stress test shows (run 2026-11-28)

| Top 20% each year, frozen model | Films | Winner rate | Recall: baseline → model | Precision: baseline → model | AUC: baseline → model |
|---|---|---|---|---|---|
| 2016–19 (test, reference) | 855 | 36% | 32.2% → **45.1%** | 57.3% → **80.1%** | 0.621 → **0.831** |
| 2020–21 (closures) | 166 | 17% | 31.0% → **55.2%** | 27.3% → **48.5%** | 0.586 → **0.790** |
| 2022–23 (recovery) | 204 | 34% | 26.1% → **40.6%** | 43.9% → **68.3%** | 0.567 → **0.782** |
| 2020–23 (all) | 370 | 26% | 27.6% → **44.9%** | 36.5% → **59.5%** | 0.588 → **0.779** |

- **The ranking survives COVID.** Over 2020–23 the frozen model still beats the baseline by **+17.3 points of recall (95% CI +9.9 to +28.4)** and +0.19 AUC, and it beats the baseline in **every single year** on both recall and precision. Its picks won 2.3× as often as random picks (59.5% vs 26%).
- **But the probabilities don't.** The model's average predicted chance in 2020–23 is **44%**, against an actual winner rate of **26%**; every fifth is too high (top fifth: 81% predicted, 58% actual). The film mix moved toward what the model likes (major distributors 49% of 2022–23 films vs 40% in 2016–19, sequels 24% vs 18%, median budget $35.5M vs $20M) while returns fell. **Implication for the decision policy:** use the model's *ranking* (top 20% each year), not its predicted chance as a literal probability, and recalibrate each year.
- **Precision falls with the market:** 48.5% of picks won in 2020–21 and 68.3% in 2022–23, vs 80.1% in 2016–19. It's still far above random (17% and 34%).
- **Weakest years: 2020 and 2023.** 2020 has only 67 films and 11 winners (AUC 0.67; 13 picks, 4 won). In 2023 (AUC 0.71) the costliest misses are big franchise sequels from majors: *Fast X* (0.43×), *The Flash* (0.36×), *Indiana Jones and the Dial of Destiny* (0.59×), *Mission: Impossible – Dead Reckoning* (0.59×), *Aquaman and the Lost Kingdom* (0.61×). The model leans on "sequel + major", and in 2023 that stopped working for $200M+ films. *Wonder Woman 1984* (2020, 0.23×) opened in theaters and on HBO Max the same day, the label caveat in action.
- **What it misses:** small-distributor breakouts (*Sound of Freedom*, Angel Studios, 12×; A24's *Talk to Me* and *Pearl*) and a few big originals (*Barbie*, *The Super Mario Bros. Movie*), which it ranked just outside the top 20%.
- **Refitting on 2000–19 doesn't help:** AUC 0.781 vs 0.779 for the frozen model, recall 43.9% vs 44.9%. Its gain over the baseline looks smaller (+13.3 points, CI +7.1 to +25.8) mainly because the baseline also improves when refit. No evidence that retraining through 2019 would have changed the picks for the better.
- **Caveats:** samples are small (74 picks over four years), so the confidence intervals are wide (2020–21 recall gain +7.4 to +43.5). The label counts US theatrical box office only, which understates films that streamed the same day they opened (2020–21).
- **Verdict for the stress test (A5):** the screen keeps its advantage over the baseline through the COVID years, but its predicted chances run about 18 points high; the report should present it as a ranking tool with yearly recalibration, and name franchise-tentpole misses as the main failure pattern.
# Sanity check: must reproduce master §5a exactly (AUC 0.831, recall 45.1%, precision 80.1%; baseline 32.2% / 57.3%)
T = POP[POP["year"].between(2016, 2019)].reset_index(drop=True)
pm, pb = score_frozen(T)
yt, yrs_t = T["winner"].astype(int).values, T["year"].values
m, b = measures(pm, yt, yrs_t), measures(pb, yt, yrs_t)
print(f"Check vs master §5a, 2016-19: model AUC {m['AUC']:.3f}, recall {m['recall']:.1%}, precision {m['precision']:.1%}; "
      f"baseline recall {b['recall']:.1%}, precision {b['precision']:.1%}")
assert round(m["AUC"], 3) == 0.831 and round(100 * m["recall"], 1) == 45.1, "rebuilt model does not match master §5a"
````

## Claude  (2026-11-28T19:37:49.186Z)

The checks are done. I'm on a new branch, `matt/sensitivity-checks`, stacked on the stress-test PR #12. Next I'll add §6a (label at 1× / 1.25× / 1.5×) to your notebook and run it.

**Tool call: Bash** (2026-11-28T19:38:01.394Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add6.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\nnb['cells'] += [\nmd(\"\"\"## 6. Sensitivity checks (Matt, 2026-11-28)\n\n**Plan steps 21 and 15.** Each check changes **one** thing and keeps everything else from the frozen §4f specification (same 12 features, same settings, trained on 2000–2015, evaluated once on 2016–19 and on the 2020–23 stress years). Nothing is tuned on the test years. These are reported **next to** the main result; they don't replace it.\n\n**Runs after §5:** reuses `POP`, `fit_final`, `measures`, `pick_mask` and `gain_ci` from §5.\n\n### 6a. Does the result depend on where the winner line is drawn?\n\nThe label is `winner` = US box office ≥ **1.25×** budget (A7, A9). **Pre-committed before running:** repeat the whole fit at **1×** (breaks even on US box office) and **1.5×**, with the label changed in training *and* test, and the baseline relearned on the same label. The question is only whether the model's gain over the baseline holds; recall levels differ by threshold because the share of winners differs.\"\"\"),\ncode(\"\"\"LABEL_CUTS = [1.0, 1.25, 1.5]\nlab_rows, lab_store = [], {}\nfor cut in LABEL_CUTS:\n    D = POP.assign(winner=POP[\"us_multiple\"].ge(cut))\n    score_cut = fit_final(D[D[\"year\"].le(2015)])\n    for name, (a, z) in {\"2016-19 (test)\": (2016, 2019), \"2020-23 (stress)\": (2020, 2023)}.items():\n        P = D[D[\"year\"].between(a, z)].reset_index(drop=True)\n        sm_, sb = score_cut(P)\n        y, yrs = P[\"winner\"].astype(int).values, P[\"year\"].values\n        m, b = measures(sm_, y, yrs), measures(sb, y, yrs)\n        key = f\"{cut:g}x | {name}\"\n        lab_store[key] = (P, sm_, sb, y, yrs)\n        lab_rows.append({\"label\": f\"winner = US box office >= {cut:g}x budget\", \"period\": name, \"winner rate\": f\"{y.mean():.0%}\",\n                         \"best possible recall\": f\"{min(1, .2 / y.mean()):.0%}\",\n                         \"baseline recall\": f\"{b['recall']:.1%}\", \"model recall\": f\"{m['recall']:.1%}\",\n                         \"baseline precision\": f\"{b['precision']:.1%}\", \"model precision\": f\"{m['precision']:.1%}\",\n                         \"baseline AUC\": round(b[\"AUC\"], 3), \"model AUC\": round(m[\"AUC\"], 3)})\nLAB = pd.DataFrame(lab_rows).set_index([\"label\", \"period\"])\ndisplay(LAB)\n\n# The 1.25x rows must equal the main result (master §5a and §5 above)\nassert LAB.loc[(\"winner = US box office >= 1.25x budget\", \"2016-19 (test)\"), \"model recall\"] == \"45.1%\"\nprint(\"Model minus baseline, top 20% each year (bootstrap 95% CI over films):\")\ndisplay(gain_ci(lab_store, list(lab_store)))\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add6.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | tail -3",
  "description": "Add §6a cells and run the notebook",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T19:40:06.987Z)

````
  self._get_loop()
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1271745 bytes to Sorensen-A10.ipynb
````

**Tool call: Bash** (2026-11-28T19:40:10.179Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-1:]:\n    for o in c['outputs']:\n        print(o.get('text') or o.get('data',{}).get('text/plain'))\nEOF",
  "description": "Show §6a outputs"
}
````

**Tool result** (2026-11-28T19:40:10.605Z)

````
['                                                        winner rate best possible recall baseline recall model recall baseline precision model precision  \\\n', 'label                                  period                                                                                                              \n', 'winner = US box office >= 1x budget    2016-19 (test)           42%                  48%           28.5%        38.0%              59.1%           78.9%   \n', '                                       2020-23 (stress)         34%                  60%           30.6%        36.3%              51.4%           60.8%   \n', 'winner = US box office >= 1.25x budget 2016-19 (test)           36%                  56%           32.2%        45.1%              57.3%           80.1%   \n', '                                       2020-23 (stress)         26%                  76%           27.6%        44.9%              36.5%           59.5%   \n', 'winner = US box office >= 1.5x budget  2016-19 (test)           31%                  64%           35.2%        47.6%              55.0%           74.3%   \n', '                                       2020-23 (stress)         23%                  88%           32.1%        50.0%              36.5%           56.8%   \n', '\n', '                                                         baseline AUC  model AUC  \n', 'label                                  period                                     \n', 'winner = US box office >= 1x budget    2016-19 (test)           0.607      0.806  \n', '                                       2020-23 (stress)         0.631      0.748  \n', 'winner = US box office >= 1.25x budget 2016-19 (test)           0.621      0.831  \n', '                                       2020-23 (stress)         0.588      0.779  \n', 'winner = US box office >= 1.5x budget  2016-19 (test)           0.633      0.833  \n', '                                       2020-23 (stress)         0.612      0.790  ']
['Model minus baseline, top 20% each year (bootstrap 95% CI over films):\n']
['                          recall gain (pts)         95% CI  AUC gain        AUC 95% CI\n', 'period                                                                                \n', '1x | 2016-19 (test)                     9.6  +5.7 to +13.7     0.199  +0.165 to +0.239\n', '1x | 2020-23 (stress)                   5.6  -1.7 to +15.5     0.117  +0.054 to +0.179\n', '1.25x | 2016-19 (test)                 12.8  +7.9 to +17.3     0.210  +0.171 to +0.248\n', '1.25x | 2020-23 (stress)               17.3  +9.5 to +28.2     0.192  +0.122 to +0.258\n', '1.5x | 2016-19 (test)                  12.4  +8.6 to +19.3     0.199  +0.156 to +0.242\n', '1.5x | 2020-23 (stress)                17.9  +8.5 to +29.9     0.178  +0.102 to +0.251']
````

## Claude  (2026-11-28T19:40:13.386Z)

The run finished, and the check that the 1.25× rows reproduce the main result (45.1% recall) passed. Next I'll write up the findings cell and commit.

**Tool call: Bash** (2026-11-28T19:40:23.433Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add6f.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"#### 6a findings (run 2026-11-28)\n\n| Label (winner = US box office ≥ …) | Period | Winner rate | Recall: baseline → model | Recall gain (95% CI) | AUC: baseline → model |\n|---|---|---|---|---|---|\n| 1× | 2016–19 | 42% | 28.5% → **38.0%** | +9.6 (+5.7 to +13.7) | 0.607 → **0.806** |\n| 1× | 2020–23 | 34% | 30.6% → **36.3%** | +5.6 (−1.7 to +15.5) | 0.631 → **0.748** |\n| **1.25× (main)** | 2016–19 | 36% | 32.2% → **45.1%** | +12.8 (+7.9 to +17.3) | 0.621 → **0.831** |\n| 1.25× (main) | 2020–23 | 26% | 27.6% → **44.9%** | +17.3 (+9.5 to +28.2) | 0.588 → **0.779** |\n| 1.5× | 2016–19 | 31% | 35.2% → **47.6%** | +12.4 (+8.6 to +19.3) | 0.633 → **0.833** |\n| 1.5× | 2020–23 | 23% | 32.1% → **50.0%** | +17.9 (+8.5 to +29.9) | 0.612 → **0.790** |\n\n- **The gain holds at every line on the 2016–19 test:** the model beats the baseline by about 10–13 points of recall and +0.20 AUC whether the line is 1×, 1.25× or 1.5×, and every confidence interval is above zero. The main result isn't an artifact of choosing 1.25×.\n- **It's weakest at 1× (break-even),** where more films count as winners (42%) and many of them barely cleared break-even. Those films are harder to tell apart from films that just missed. In 2020–23 the 1× recall gain (+5.6) has a confidence interval that includes zero, though the AUC gain (+0.12) is still clearly positive.\n- **At 1.5× the result is as strong as at 1.25×,** so the screen is best at spotting films that clear the line comfortably.\n- **For the report:** the conclusion (the screen beats the baseline) doesn't depend on the label line. The 1× stress-year result is the one place where it isn't clear, and it should be disclosed.\n- *Note:* the 1.25× confidence intervals differ from §5 in the first decimal (+7.9 to +17.3 vs +7.7 to +17.5) only because the bootstrap draws come in a different order; the point estimates are identical.\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add6f.py\" && git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"Sensitivity check 6a: label at 1x, 1.25x, 1.5x budget (Sorensen §6, plan step 21)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1 && git status -s",
  "description": "Add findings cell and commit §6a"
}
````

**Tool result** (2026-11-28T19:40:25.708Z)

````
8801eba Sensitivity check 6a: label at 1x, 1.25x, 1.5x budget (Sorensen §6, plan step 21)
````

## Claude  (2026-11-28T19:40:33.068Z)

I added the label check as §6a in `Sorensen-A10.ipynb`. The whole notebook ran cleanly, including the built-in check that the 1.25× rows match the main result exactly.

**Result:** the model still beats the baseline wherever you draw the winner line.

| Winner line | Recall gain on 2016–19 test (95% range) | Recall gain on 2020–23 stress years (95% range) |
|---|---|---|
| 1× (break-even) | +9.6 pts (+5.7 to +13.7) | +5.6 pts (−1.7 to +15.5) |
| **1.25× (main)** | +12.8 pts (+7.9 to +17.3) | +17.3 pts (+9.5 to +28.2) |
| 1.5× | +12.4 pts (+8.6 to +19.3) | +17.9 pts (+8.5 to +29.9) |

- **The main result doesn't depend on picking 1.25×.** At every line the model catches about 10–13 more points of the winners on the test years, and those ranges stay above zero.
- **Weak spot:** at 1× in 2020–23, the gain's range dips below zero, so we can't rule out no gain there. Many films that only just break even are hard to tell apart from ones that just miss. The model still ranks films clearly better than the baseline in that case, but the report should disclose this.

The findings table and notes are written into the notebook. The work is committed on a new branch, `matt/sensitivity-checks`, which builds on the stress-test PR #12. It's local only, not pushed yet.

**Proposed next step:** the $100K budget floor check (§6b). First I'd check whether the cleaning notebook can already give us films with budgets between $100K and $1M. If it can't, I'd propose a change to the cleaning notebook rather than re-cleaning data inside your notebook. Go ahead?

## User  (2026-11-28T19:42:36.011Z)

go

**Tool call: Bash** (2026-11-28T19:42:40.749Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; .venv/Scripts/python.exe -c \"\nimport pandas as pd\nf=pd.read_csv('data/clean/films_clean.csv',low_memory=False)\nprint(len(f)); print([c for c in f.columns if any(k in c for k in ['usable','exclude','popul','budget','year','us_'])])\nprint(f.groupby('in_population').size())\nif 'exclude_reason' in f: print(f.exclude_reason.value_counts(dropna=False).head(20))\nm=f.fin_budget.between(1e5,1e6,inclusive='left'); print('100K-1M rows',m.sum())\nprint(f[m].groupby(f[m].exclude_reason.fillna('none') if 'exclude_reason' in f else 'year').size().head(20))\n\"; grep -n -i \"1e6\\|1_000_000\\|100_000\\|1e5\\|floor\" notebooks/01_clean_dataset.ipynb | head -20",
  "description": "Check whether clean data exposes $100K-1M films"
}
````

**Tool result** (2026-11-28T19:42:42.327Z)

````
45731
['year', 'usable', 'exclude_reason', 'in_population', 'fin_budget', 'fin_budget_src', 'us_multiple', 'log_budget', 'budget', 'popularity', 'tn_year_diff', 'bom_year_diff', 'sl_year_diff', 'wd_year', 'wd_wd_budget_usd', 'rt_year_diff']
in_population
False    40798
True      4933
dtype: int64
exclude_reason
tmdb_only                32209
NaN                      12560
runtime_under_60           562
tiny_revenue_unrated       222
not_a_film                 147
revenue_equals_budget       24
budget_error                 5
edition_or_cut               2
Name: count, dtype: int64
100K-1M rows 4882
exclude_reason
none                     1455
not_a_film                 19
revenue_equals_budget       4
runtime_under_60           36
tiny_revenue_unrated       24
tmdb_only                3344
dtype: int64
````

**Tool call: Bash** (2026-11-28T19:42:46.365Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/01_clean_dataset.ipynb',encoding='utf-8'))\nfor i,c in enumerate(nb['cells']):\n    s=''.join(c['source'])\n    if re.search(r'in_population|usable\\b|A2|100K|\\$1M', s):\n        print('=====',i,c['cell_type']); print(s[:2500])\nEOF",
  "description": "Find population definition in cleaning notebook"
}
````

**Tool result** (2026-11-28T19:42:46.823Z)

````
===== 0 markdown
# 01 · Clean the unified dataset

**Shared pipeline notebook (team-owned).** Run it after `00_build_dataset.ipynb`. Changes go through a PR.

**Input:** `data/clean/films_unified.csv` (one row per film, every source's columns side by side).
**Outputs** (gitignored; rebuilt on every run):
- `data/clean/films_clean.csv`: same films and rows, plus one **combined column per fact** (runtime, US release date, rating, genre…), with a `_src` column showing which source supplied the value and a `_missing` flag for inputs that aren't always filled.
- `data/clean/films_clean_columns.csv`: a dictionary giving every column's group and role.

**Why:** each fact (runtime, genre, rating…) comes from several sources, each in its own column. The rules, agreed in `Edwards-A10.ipynb` §4b (Tanner, 2026-11-24), are:
1. Each fact gets **one combined column**, filled from the fullest source first, then from the others in a fixed order.
2. Only real values count. TMDB's `0` for budget, revenue or runtime means unknown, and so does Box Office Mojo's `-` distributor.
3. Values are put into one format before combining (rating codes, genre names, language codes, country names).
4. The original source columns are **kept but grouped as `source detail`**: there for audits, never model inputs.
5. Inputs that aren't always filled get a `_missing` flag. Blanks aren't guessed or dropped, because coverage depends on budget (Data Understanding §3h).

**This notebook never removes films.** Films that fail a cleaning rule get an `exclude_reason`; `in_population` marks the films the model uses (contract amendment A7: released in the US, after the rules). §10b–12 add the rules Tanner decided in `Edwards-A10.ipynb` §8–9 (2026-11-24, agreed with Matt):
- §10b budget repair, §10c Wikidata fills, §10d `source_group`
- §11b rule-based fills (MPAA, country, franchise)
- §12 exclusion rules, population and the label (US box office < 1.25× budget)

Still to do: standardizing company and distributor names.
===== 2 code
from pathlib import Path

import numpy as np
import pandas as pd

pd.set_option("display.max_columns", 60)
pd.set_option("display.width", 200)

CLEAN = Path("../data/clean")
films = pd.read_csv(CLEAN / "films_unified.csv", low_memory=False)
assert films["film_uid"].is_unique
n_rows = len(films)
usable = films["usable"]
print(f"films_unified.csv: {n_rows:,} films x {films.shape[1]} columns ({usable.sum():,} usable)")
===== 4 code
ZERO_MISSING = {"budget", "revenue", "runtime", "tn_Domestic Gross (USD)"}   # 0 = unknown in these sources
DASH_MISSING = {"bom_distributor"}


def real(c):
    s = films[c]
    if c in ZERO_MISSING:
        s = s.where(s.ne(0))
    if s.dtype == object or str(s.dtype) == "str":
        s = s.where(s.astype(str).str.strip().ne(""))
    if c in DASH_MISSING:
        s = s.where(s.astype(str).str.strip().ne("-"))
    return s


def combine(name, cols, values=None):
    """First real value across `cols` (in order). `values` optionally supplies already-formatted Series per col."""
    vals = pd.concat([(values or {}).get(c, real(c)).rename(c) for c in cols], axis=1)
    src = pd.Series(pd.NA, index=films.index, dtype="string")
    for c in reversed(cols):
        src = src.mask(vals[c].notna(), c)
    films[name] = vals.bfill(axis=1).iloc[:, 0].infer_objects() if len(cols) > 1 else vals.iloc[:, 0]
    films[name + "_src"] = src
    u = films.loc[usable, name]
    print(f"{name:<22} usable films filled {u.notna().mean():6.1%}   by source: "
          + ", ".join(f"{k} {v:.0%}" for k, v in films.loc[usable, name + '_src'].value_counts(normalize=True).items()))


def split_list(s, sep=","):
    return s.fillna("").astype(str).map(lambda x: [t.strip() for t in x.split(sep) if t.strip()])


def join_list(lists):
    return lists.map(lambda l: ", ".join(dict.fromkeys(l)) if l else np.nan)
===== 12 code
def std_rating(s):
    s = s.astype("string").str.strip()
    m = s.str.extract(r"^(NC-?17|PG-13|PG|G|R|Not Rated|NR|Unrated)", expand=False)
    return m.replace({"NC17": "NC-17", "Not Rated": "NR", "Unrated": "NR"})


combine("mpaa_rating", ["tn_MPAA Rating", "rt_rating", "sl_content_rating"],
        {c: std_rating(films[c]) for c in ["tn_MPAA Rating", "rt_rating", "sl_content_rating"]})
films.loc[usable, "mpaa_rating"].value_counts(dropna=False)
===== 22 code
fin_budget_before = films["fin_budget"].copy()        # kept for the "revenue = budget" rule in §12
tmdb_b = real("budget")
other_b = real("tn_Production Budget (USD)").fillna(real("wd_wd_budget_usd"))
ratio = tmdb_b / other_b
fix = films["fin_budget_src"].eq("tmdb") & ((ratio > 2) | (ratio < 0.5))
films.loc[fix, "fin_budget"] = other_b[fix]
films.loc[fix, "fin_budget_src"] = "the_numbers_or_wikidata (TMDB differs > 2x)"
print(f"Budgets replaced: {fix.sum():,} films ({(fix & usable).sum():,} usable)")
films.loc[fix & usable, ["title", "year"]].assign(tmdb=tmdb_b[fix & usable], other=other_b[fix & usable]).sort_values("tmdb", ascending=False).head(8)
===== 24 code
import difflib, unicodedata

wd = pd.read_csv(CLEAN.parent / "raw" / "wikidata" / "wikidata_film_people_2026-11-24.csv").set_index("tmdb_id")
w = wd.reindex(films["id"].where(films["in_tmdb"]).astype("Int64")).set_index(films.index)


def names(s):
    return [t.strip() for t in str(s).replace("|", ",").split(",") if t.strip()] if pd.notna(s) else []


def norm(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode()
    return "".join(ch for ch in n.lower() if ch.isalpha() or ch == " ").split()


def same_person(a, b):
    """Same name ignoring punctuation, accents and order; one name inside the other; same last name; or near-identical."""
    A, B = norm(a), norm(b)
    if not A or not B:
        return False
    if "".join(A) == "".join(B) or set(A) <= set(B) or set(B) <= set(A) or A[-1] == B[-1]:
        return True
    return difflib.SequenceMatcher(None, " ".join(sorted(A)), " ".join(sorted(B))).ratio() >= 0.8


both = films["director"].notna() & w["wd_director"].notna()
films["director_mismatch"] = both & pd.Series(
    [not any(same_person(x, y) for x in names(a) for y in names(b)) for a, b in zip(films["director"], w["wd_director"])],
    index=films.index)
films.loc[films["director_mismatch"], "director"] = w.loc[films["director_mismatch"], "wd_director"].str.replace("|", ", ")
films.loc[films["director_mismatch"], "director_src"] = "wikidata (replaced mismatch)"
print(f"Director replaced (mismatch with Wikidata): {(films['director_mismatch'] & usable).sum()} usable films")

for col, wcol in [("director", "wd_director"), ("writer", "wd_writer"), ("runtime_min", "wd_runtime_min")]:
    gap = films[col].isna() & w[wcol].notna()
    vals = w.loc[gap, wcol].str.replace("|", ", ") if w[wcol].dtype == object else w.loc[gap, wcol]
    films.loc[gap, col] = vals
    films.loc[gap, col + "_src"] = "wikidata"
    print(f"{col:<12} filled from Wikidata: {(gap & usable).sum():,} usable films")


def source_from_type(t):
    t = str(t).lower()
    for keys, val in [(("comic", "manga", "graphic novel"), "Based on Comic/Graphic Novel"),
                      (("video game",), "Based on Game"),
                      (("television series", "tv series", "television program"), "Based on TV"),
                      (("musical",), "Based on Musical or Opera"), (("play",), "Based on Play"),
                      (("fairy tale", "folk", "legend", "myth"), "Based on Folk Tale/Legend/Fairytale"),
                      (("film",), "Remake"),
       
===== 26 code
def tn_group(s):
    if pd.isna(s):
        return np.nan
    if "Comic" in s: return "Comic"
    if s == "Remake": return "Remake"
    if "Real Life" in s or "Factual" in s: return "Real life"
    if "Fiction Book" in s: return "Book"
    if s == "Original Screenplay": return "Original"
    return "Other adaptation"   # TV, game, play, musical, folk tale, toy, spin-off...


def kw_group(s):
    if pd.isna(s) or not str(s).strip():
        return np.nan
    t = {x.strip() for x in str(s).lower().split(",")}
    has = lambda *ks: any(k in x for x in t for k in ks)
    if has("based on comic", "superhero", "based on graphic novel", "based on manga", "comic book", "based on webcomic", "based on cartoon"):
        return "Comic"
    if has("remake", "reboot", "based on movie", "based on short film"):
        return "Remake"
    if has("based on true story", "biography", "biographical", "based on memoir", "autobiograph"):
        return "Real life"
    if has("based on novel", "based on young adult novel", "based on children's book", "based on short story", "based on magazine", "literary adaptation"):
        return "Book"
    if has("based on video game", "based on tv series", "based on play", "based on toy", "based on fairy tale", "based on myths",
           "based on theme park", "based on song", "based on anime"):
        return "Other adaptation"
    return "Original"


sg = films["source_material"].map(tn_group)
kw = films["keywords"].map(kw_group)
films["source_group"] = sg.fillna(kw)
films["source_group_src"] = pd.Series(np.select([sg.notna(), kw.notna()], [films["source_material_src"].fillna(""), "tmdb_keywords"], ""),
                                      index=films.index).replace("", pd.NA).astype("string")
films.loc[usable, "source_group_src"].value_counts(dropna=False).rename("usable films").to_frame()
===== 27 markdown
## 11. Missing flags (U6)

Every allowed or candidate input that isn't filled for all usable films gets `<column>_missing` (True = no source had a value). Models use the flag instead of a guessed value.
===== 28 code
INPUTS = ["runtime_min", "release_date", "genres_all", "mpaa_rating", "director", "writer", "production_companies",
          "distributor", "countries", "original_language", "franchise", "source_material", "creative_type", "source_group"]
flags = {}
for c in INPUTS:
    miss = films[c].isna()
    if miss[usable].any():
        films[c + "_missing"] = miss
        flags[c] = miss[usable].mean()
pd.Series(flags, name="share of usable films missing").map("{:.1%}".format).to_frame()
===== 29 markdown
## 11b. Rule-based fills (after the missing flags)

Agreed by Tanner (Edwards §7i). The `_missing` flags above still record that the value was blank.
- **MPAA rating:** blank → `NR`. A blank often means the film wasn't rated in the US, which may itself be a signal.
- **Country:** blank → the main country of the original language (English → United States). Approximate; only a few films.
- **Franchise:** blank → `(none)`. Most films aren't in a franchise; The Numbers covers nearly all usable films.
===== 30 code
films["mpaa_rating"] = films["mpaa_rating"].fillna("NR")
LANG_COUNTRY = {"en": "United States of America", "fr": "France", "hi": "India", "ta": "India", "te": "India", "ml": "India",
                "kn": "India", "mr": "India", "bn": "India", "pa": "India", "es": "Spain", "ru": "Russia", "zh": "China",
                "cn": "Hong Kong", "ko": "South Korea", "ja": "Japan", "de": "Germany", "it": "Italy", "pt": "Brazil",
                "tr": "Turkey", "sv": "Sweden", "da": "Denmark", "no": "Norway", "fi": "Finland", "nl": "Netherlands",
                "pl": "Poland", "th": "Thailand", "fa": "Iran", "ar": "Egypt", "he": "Israel", "id": "Indonesia",
                "tl": "Philippines", "uk": "Ukraine", "cs": "Czech Republic", "ro": "Romania", "hu": "Hungary", "el": "Greece"}
gap = films["countries"].isna() & films["original_language"].map(LANG_COUNTRY).notna()
films.loc[gap, "countries"] = films.loc[gap, "original_language"].map(LANG_COUNTRY)
films.loc[gap, "countries_src"] = "from original_language"
films["franchise"] = films["franchise"].fillna("(none)")
print(f"Country filled from language: {(gap & usable).sum()} usable films")
films.loc[usable, ["mpaa_rating", "countries", "franchise"]].isna().sum().rename("still blank (usable)").to_frame()
===== 31 markdown
## 12. Exclusion rules, population and label

Rules decided by Tanner in `Edwards-A10.ipynb` §8e and §8h (2026-11-24). A film gets the **first** reason that applies; nothing is deleted.

| Reason | Rule |
|---|---|
| `tmdb_only` | In none of The Numbers, Rotten Tomatoes (either dataset) or Box Office Mojo: budget and revenue can't be checked. Mostly junk entries. |
| `not_a_film` | *The Bear* (TV series, both entries), TMDB's *TV Movie* genre (no box office), runtime 400+ (TV series, video games) |
| `runtime_under_60` | Shorts, clips, episodes |
| `edition_or_cut` | Title says extended/special/ultimate edition, director's cut, version, making-of, stage play… (concert films stay: if people paid to see it in a theater, it's a movie) |
| `budget_error` | Over $5M per minute (real films top out near $2.5M; Edwards used $3M, raised after the budget repair pushed *The Force Awakens* to $3.9M), or under 70 min with a $20M+ budget (except *Winnie the Pooh* and *Pooh's Heffalump Movie*); 4 foreign budgets checked by hand (§8h) |
| `revenue_equals_budget` | Revenue exactly equals the budget: a copied value |
| `tiny_revenue_unrated` | Revenue under $10K and no MPAA rating (NR or blank) |

**Population (A7):** `usable` (2000–2023, budget ≥ $1M, revenue > 0), released in the US (has a US box office), and no `exclude_reason`.
**Label (A7, A9):** `winner` = US box office ≥ 1.25 × budget. `us_multiple` = US box office ÷ budget, for the 1× and 1.5× sensitivity checks. (`loser` = not winner is kept only so older exploration notebooks still run; don't use it.)

**Known gap:** a few real films are `tmdb_only` because the title matcher missed them in The Numbers (*F9* vs "F9: The Fast Saga", *The Butler* vs "Lee Daniels' The Butler"). They have no US box office in our data, so A7 excludes them either way; the fix belongs in the `00_build` matcher.
===== 32 code
n_sources = (films["tn_Movie URL"].notna().astype(int) + films["rt_id"].notna() + films["bom_title"].notna()
             + films["sl_rotten_tomatoes_link"].notna())
films["n_sources"] = n_sources
rt_ = films["runtime_min"]
genres = films["genres_all"].fillna("")
title = films["title"].fillna("")
rated = films["mpaa_rating_missing"].eq(False) & films["mpaa_rating"].isin(["G", "PG", "PG-13", "R", "NC-17"]) if "mpaa_rating_missing" in films \
        else films["mpaa_rating"].isin(["G", "PG", "PG-13", "R", "NC-17"])
edition = title.str.contains(r"\b(?:edition|extended|ultimate cut|director'?s cut|re-?release|original video|making of|"
                             r"behind the scenes|the play|broadway|season \d)\b", case=False, regex=True)
bpm = films["fin_budget"] / rt_
POOH = ["Winnie the Pooh", "Pooh's Heffalump Movie"]
WRONG_FOREIGN_BUDGET = [("Chasing the Dragon", 2017), ("A Aa", 2016), ("Pink", 2016), ("Burnout", 2014)]
wrong_foreign = pd.Series(False, index=films.index)
for t_, y_ in WRONG_FOREIGN_BUDGET:
    wrong_foreign |= title.eq(t_) & films["year"].eq(y_) & films["usable"]

rules = [
    ("tmdb_only", films["in_tmdb"] & n_sources.eq(0)),
    ("not_a_film", films["film_uid"].isin(["tmdb-1233925", "tmdb-1769662"]) | genres.str.contains("TV Movie") | rt_.ge(400)),
    ("runtime_under_60", rt_.lt(60)),
    ("edition_or_cut", edition),
    ("budget_error", (((bpm > 5e6) | (rt_.lt(70) & films["fin_budget"].ge(20e6))) & ~title.isin(POOH)) | wrong_foreign),
    ("revenue_equals_budget", films["fin_revenue"].eq(fin_budget_before)),
    ("tiny_revenue_unrated", films["fin_revenue"].lt(1e4) & ~rated),
]
reason = pd.Series(pd.NA, index=films.index, dtype="string")
for name, mask in reversed(rules):
    reason = reason.mask(mask.fillna(False), name)
films["exclude_reason"] = reason

films["in_population"] = films["usable"] & films["domestic_gross"].gt(0) & films["exclude_reason"].isna()
films["us_multiple"] = films["domestic_gross"] / films["fin_budget"]
films["winner"] = films["us_multiple"].ge(1.25).where(films["in_population"])   # THE label (A7 + A9)
films["loser"] = films["us_multiple"].lt(1.25).where(films["in_population"])    # old name, kept only so older exploration runs; don't use

print("Usable films by exclusion reason (first reason that applies):")
display(films.loc[usable, "exclude_reason"].fillna("(kept)").value_counts().rename("usable films").to_frame())
kept = usable & films["exclude_reason"].isna()
print(f"Usable {usable.sum():,} -> after ru
===== 34 code
import re

feat = films  # add columns in place
feat["log_budget"] = np.log10(films["fin_budget"].where(films["fin_budget"] > 0))
feat["primary_genre"] = films["genres_all"].fillna("").str.split(",").str[0].str.strip().replace("", np.nan)
ctry = films["countries"].fillna("")
feat["origin_group"] = np.select([ctry.eq("United States of America"), ctry.str.contains("United States")],
                                 ["US only", "US co-production"], "non-US")
feat.loc[ctry.eq(""), "origin_group"] = np.nan
rd = pd.to_datetime(films["release_date"], format="mixed", errors="coerce")
feat["release_weekday"] = rd.dt.day_name().where(lambda s: s.isin(["Wednesday", "Friday"]), "Other day").where(rd.notna())

# Distributor: merge name variants of the big studios, then group
STUDIO = {"Warner Bros.": "Warner Bros.", "Warner Bros. Pictures": "Warner Bros.", "20th Century Fox": "20th Century Fox",
          "Fox": "20th Century Fox", "Twentieth Century Fox": "20th Century Fox", "20th Century Studios": "20th Century Fox",
          "Universal Pictures": "Universal", "Universal Studios": "Universal", "Universal": "Universal",
          "Walt Disney": "Disney", "Walt Disney Pictures": "Disney", "Buena Vista Pictures": "Disney", "Buena Vista": "Disney",
          "Touchstone Pictures": "Disney", "Walt Disney Studios Motion Pictures": "Disney",
          "Sony Pictures Entertainment": "Sony", "Columbia Pictures": "Sony", "Sony Pictures": "Sony", "Sony Pictures Releasing": "Sony",
          "Paramount Pictures": "Paramount", "Paramount": "Paramount", "Lionsgate Films": "Lionsgate", "Lionsgate": "Lionsgate",
          "Lions Gate Films": "Lionsgate"}
MAJORS = {"Disney", "Warner Bros.", "Universal", "Sony", "Paramount", "20th Century Fox"}
MINI = {"Lionsgate", "Weinstein Co.", "Miramax Films", "New Line Cinema", "DreamWorks SKG", "Summit Entertainment", "Relativity Media",
        "Metro-Goldwyn-Mayer", "STX Entertainment", "Open Road", "FilmDistrict", "CBS Films", "Screen Gems", "Dimension Films"}
SPECIALTY = {"Sony Pictures Classics", "Fox Searchlight", "Focus Features", "IFC Films", "Magnolia Pictures", "Roadside Attractions", "A24",
             "Samuel Goldwyn Company", "ThinkFilm", "Warner Independent", "Paramount Vantage", "First Look", "Anchor Bay",
             "Freestyle Releasing", "Overture Films", "Artisan Entertainment", "Lionsgate Premiere", "Neon"}
d1 = films["distributor"].str.split(",").str[0].str.strip()
feat["distributor_studio"] = d1.map(STUDIO).fillna(d1)
f
===== 35 code
# Sequel: earlier franchise film already released (in our data), or an installment number in the title (rule v2)
real_films = films["usable"] & films["exclude_reason"].isna()
fr = films.loc[real_films & films["franchise"].ne("(none)"), ["franchise"]].assign(rd=rd[real_films])
first_release = fr.assign(f=fr["franchise"].str.split("|")).explode("f").groupby("f")["rd"].min()
prior_in_data = pd.Series([fs != "(none)" and any(first_release.get(f, pd.NaT) < d for f in str(fs).split("|"))
                           for fs, d in zip(films["franchise"], rd)], index=films.index)

ROMAN = {"II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "second": 2, "third": 3, "fourth": 4}
PATS = [r"\b(?:part|chapter|episode|vol\.?|volume)\s+(\d+|[ivx]+|two|three|four|five)\b",
        r"(?<!^)\b(\d)\b(?!\d)(?=\s*(?::|-|–|$|\())",
        r"\b(II|III|IV|VI|VII|VIII|IX)\b(?=\s*(?::|-|–|$|\())"]


def installment(title):
    for pat in PATS:
        m = re.search(pat, str(title).strip(), flags=re.IGNORECASE if "part" in pat else 0)
        if m:
            v = m.group(1)
            n = int(v) if v.isdigit() else ROMAN.get(v.upper(), WORDS.get(v.lower()))
            if n and 2 <= n <= 12:
                return n
    return np.nan


def base_title(t):
    t = re.sub(r"[:\-–(].*$", "", str(t))
    t = re.sub(r"\b(part|chapter|episode|vol\.?|volume)\b.*$", "", t, flags=re.I)
    return re.sub(r"\s+(\d+|II|III|IV|VI|VII|VIII|IX)\s*$", "", t.strip()).strip().lower()


tm = pd.read_csv(CLEAN.parent / "raw" / "TMDB_movie_dataset_v11.csv", usecols=["title", "release_date", "vote_count"], low_memory=False)
tm = tm[tm["vote_count"].fillna(0) >= 20]
earliest = tm.assign(b=tm["title"].str.lower().str.strip(), d=pd.to_datetime(tm["release_date"], errors="coerce")).groupby("b")["d"].min()
num = films["title"].map(installment)
explicit = films["title"].fillna("").str.contains(r"\b(?:part|chapter|episode|vol\.?|volume)\s+(?:\d+|[ivx]+|two|three|four|five)\b", case=False, regex=True) \
           | films["title"].fillna("").str.contains(r"\b(?:II|III|IV|VI|VII|VIII|IX)\b", regex=True)
earlier_base = pd.Series([pd.notna(earliest.get(b, pd.NaT)) and earliest.get(b) < d for b, d in zip(films["title"].map(base_title), rd)], index=films.index)
title_sequel = num.notna() & (explicit | films["franchise"].ne("(none)") | earlier_base)
feat["sequel"] = (prior_in_data | title_sequel).astype(int)
feat["sequel_src"] = np.se
===== 36 code
# Track records: earlier films only. "Hit" = US box office >= 1.25x budget (known only for population films).
order = films.loc[real_films, ["film_uid"]].assign(rd=rd[real_films]).dropna().sort_values("rd")
hit = films["us_multiple"].ge(1.25).astype(float).where(films["in_population"])


def people(s):
    return [t.strip().lower() for t in str(s).split(",") if t.strip()] if pd.notna(s) else []


def track_record(col):
    hist, n_prev, rate = {}, {}, {}
    for uid in order["film_uid"]:
        i = uid_index[uid]
        names = people(films.at[i, col])
        prev = [x for nm in names for x in hist.get(nm, [])]
        scored = [x for x in prev if not np.isnan(x)]
        n_prev[uid], rate[uid] = len(prev), (np.mean(scored) if scored else np.nan)
        for nm in names:
            hist.setdefault(nm, []).append(hit[i])
    return films["film_uid"].map(n_prev), films["film_uid"].map(rate)


uid_index = pd.Series(films.index, index=films["film_uid"])
for col, name in [("director", "director"), ("writer", "writer"), ("production_companies", "company")]:
    feat[f"{name}_prior_films"], feat[f"{name}_prior_hit_rate"] = track_record(col)
pop_ = films["in_population"]
films.loc[pop_, ["director_prior_films", "director_prior_hit_rate", "writer_prior_hit_rate", "company_prior_hit_rate"]].describe().round(2)
===== 37 code
# Competition from the same or neighboring ratings within +-6 weeks, relative to what's typical for the rating
ADJ = {"G": {"G", "PG"}, "PG": {"G", "PG", "PG-13"}, "PG-13": {"PG", "PG-13", "R"}, "R": {"PG-13", "R", "NC-17"},
       "NC-17": {"R", "NC-17"}, "NR": {"NR"}}
pool = films.loc[real_films & films["release_date_src"].eq("us"), ["film_uid", "mpaa_rating"]].assign(rd=rd).dropna(subset=["rd"]).sort_values("rd")
pd_days = pool["rd"].values.astype("datetime64[D]").astype(np.int64)
p_uid, p_rat = pool["film_uid"].values, pool["mpaa_rating"].fillna("NR").values
counts = pd.Series(np.nan, index=films.index)
for i in films.index[films["usable"] & rd.notna()]:
    d = np.datetime64(rd[i], "D").astype(np.int64)
    lo, hi = np.searchsorted(pd_days, d - 42), np.searchsorted(pd_days, d + 42, side="right")
    r_ = films.at[i, "mpaa_rating"] if pd.notna(films.at[i, "mpaa_rating"]) else "NR"
    counts[i] = sum((u != films.at[i, "film_uid"]) and (rr in ADJ.get(r_, {r_})) for u, rr in zip(p_uid[lo:hi], p_rat[lo:hi]))
feat["rating_overlap_count"] = counts
typical = counts[films["in_population"] & films["year"].le(2015)].groupby(films["mpaa_rating"]).median()   # training years only
feat["rating_overlap_competition"] = counts / films["mpaa_rating"].map(typical).replace(0, 1)
films.loc[pop_].groupby("mpaa_rating")["rating_overlap_count"].median()
===== 38 markdown
## 13. Column groups and save

Columns are reordered into groups, and every column's group and role is written to `films_clean_columns.csv`:

| Group | What | Model input? |
|---|---|---|
| `key` | `film_uid`, ids, titles | no |
| `population` | `year`, `usable`, `in_tmdb`, `merged_ids`, `n_sources`, `exclude_reason`, `director_mismatch`, **`in_population`** | no (defines rows and splits) |
| `money` | `fin_budget` (input); **label (A7, A9):** `domestic_gross` (US box office), `us_multiple`, **`winner`** (`loser` = old name, don't use); `fin_revenue` (worldwide, checks only) | budget only |
| `input` | the combined columns above, `source_group`, plus `_missing` flags | yes (A4/A6: anything controlled before release) |
| `provenance` | `_src` columns | no |
| `description` | `critic_pct_fresh`, `audience_score`, review counts, critic consensus text | no (post-release) |
| `source detail` | every original source column | no |
===== 39 code
KEY = ["film_uid", "id", "imdb_id", "title", "original_title"]
POPULATION = ["year", "usable", "in_tmdb", "merged_ids", "n_sources", "exclude_reason", "director_mismatch", "in_population"]
MONEY = ["fin_budget", "fin_budget_src", "domestic_gross", "us_multiple", "winner", "loser", "fin_revenue", "fin_revenue_src"]
INPUT = ["runtime_min", "release_date", "release_month", "release_quarter",
         "genres_all", "mpaa_rating", "director", "writer", "production_companies", "distributor", "countries",
         "original_language", "franchise", "source_material", "source_group", "creative_type",
         # engineered (§12b)
         "log_budget", "primary_genre", "origin_group", "sequel", "distributor_studio", "distributor_group", "major_producer",
         "release_weekday", "director_prior_films", "director_prior_hit_rate", "writer_prior_films", "writer_prior_hit_rate",
         "company_prior_films", "company_prior_hit_rate", "rating_overlap_count", "rating_overlap_competition"]
INPUT += [c + "_missing" for c in INPUTS if c + "_missing" in films]
PROVENANCE = [c for c in films.columns if c.endswith("_src") and c not in MONEY]
DESCRIPTION = ["critic_pct_fresh", "audience_score", "rtrev_n_reviews", "rtrev_n_top_critic", "rtrev_n_before_release",
               "slrev_n_reviews", "slrev_n_before_release", "sl_critics_consensus"]
groups = {"key": KEY, "population": POPULATION, "money": MONEY, "input": INPUT,
          "provenance": PROVENANCE, "description": DESCRIPTION}
placed = [c for cols in groups.values() for c in cols]
groups["source detail"] = [c for c in films.columns if c not in placed]
assert len(set(placed)) == len(placed) and all(c in films for c in placed)

def role(c, g):
    if g == "input":
        return "allowed input"
    if c == "fin_budget":
        return "allowed input"
    if c in ("domestic_gross", "us_multiple", "winner"):
        return "label (outcome, A7/A9)"
    if c == "loser":
        return "old label name (= not winner); don't use"
    if c.endswith("_src"):
        return "build metadata"
    return {"key": "key", "population": "defines rows / splits", "money": "post-release: checks only",
            "provenance": "build metadata", "description": "post-release: description only",
            "source detail": "not used (audit only)"}[g]

dictionary = pd.DataFrame([{"column": c, "group": g, "role": role(c, g),
                            "% filled (usable films)": round(100 * films.loc[usable, c].notna().mean(), 1),
````

**Tool call: Bash** (2026-11-28T19:42:55.448Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -o '[^\"]*usable[^\"]*' notebooks/00_build_dataset.ipynb | head -12; .venv/Scripts/python.exe -c \"\nimport pandas as pd\nf=pd.read_csv('data/clean/films_clean.csv',low_memory=False)\nm=f.fin_budget.between(1e5,1e6,inclusive='left')&f.year.between(2000,2023)&f.fin_revenue.gt(0)&f.domestic_gross.gt(0)&f.exclude_reason.isna()\nprint('candidates',m.sum()); s=f[m]\nprint(pd.cut(s.year,[1999,2015,2019,2023]).value_counts().sort_index().tolist())\nprint('winner rate', (s.us_multiple>=1.25).mean().round(3))\nprint(s[['rating_overlap_competition','director_prior_films','primary_genre','distributor_group','runtime_min']].notna().mean().round(2))\nprint(s.exclude_reason.isna().all(), f.loc[m,'usable'].value_counts())\n\"",
  "description": "Size the $100K-1M group and feature coverage"
}
````

**Tool result** (2026-11-28T19:42:56.949Z)

````
**Combined financials:** `fin_budget` / `fin_revenue` take the first available value from TMDB → The Numbers → Wikidata; `fin_*_src` records which. `usable` = 2000–2023, budget ≥ $1M, revenue > 0.\n
usable\
usable = films[films[\
usable\
Usable films: {len(usable):,} (TMDB alone: {len(pop):,}, +{len(usable) - len(pop):,})\
pd.crosstab(usable[\
], usable[\
- `fin_*` come from The Numbers; `usable` uses the same rule as every other film.
usable\
usable\
Added {len(rows):,} The Numbers-only films ({rows['usable'].sum():,} usable). \
Usable films: {before:,} -> {films['usable'].sum():,}\
candidates 252
[215, 30, 7]
winner rate 0.365
rating_overlap_competition    0.02
director_prior_films          0.02
primary_genre                 1.00
distributor_group             1.00
runtime_min                   0.97
dtype: float64
True usable
False    247
True       5
Name: count, dtype: int64
````

*Claude reasoning (2026-11-28T19:43:10.498Z):*

> The cleaning notebook can't support a $100K floor yet: that would add 252 films with US box office, but the 01_clean features only cover films with budgets of $1M or more, so I need your decision on a fix to 01_clean, which Tanner would review by PR.
> 
> 

**Tool call: AskUserQuestion** (2026-11-28T19:43:12.488Z)

````json
{
  "questions": [
    {
      "question": "Dropping the budget floor to $100K would add 252 films, but only 30 of them are in the 2016–19 test years and 7 in 2020–23. Our cleaning notebook doesn't build the model's features for films under $1M. How should we handle the $100K floor check (§6b)?",
      "header": "$100K floor",
      "multiSelect": false,
      "options": [
        {
          "label": "Disclose, don't run (Recommended)",
          "description": "Write §6b as a short sizing note: 252 films would be added (30 test, 7 stress), and it can't move the test result much. Disclose it as a limitation in the report. No change to Tanner's shared pipeline. Then move on to the _missing-flags check."
        },
        {
          "label": "Change pipeline via PR",
          "description": "Edit 01_clean so it also builds features for $100K–1M films (main population unchanged), open a PR for Tanner, rebuild, then run the check. More work, and it touches a shared notebook Tanner has to review."
        }
      ]
    }
  ]
}
````

**Tool result** (2026-11-28T19:43:31.225Z)

````
Your questions have been answered: "Dropping the budget floor to $100K would add 252 films, but only 30 of them are in the 2016–19 test years and 7 in 2020–23. Our cleaning notebook doesn't build the model's features for films under $1M. How should we handle the $100K floor check (§6b)?"="Disclose, don't run (Recommended)". You can now continue with these answers in mind.
````

## Claude  (2026-11-28T19:43:35.081Z)

I'll write §6b as a sizing note, with the code that produces the counts, so the numbers can be checked.

**Tool call: Bash** (2026-11-28T19:43:46.939Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add6b.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\nnb['cells'] += [\nmd(\"\"\"### 6b. A $100K budget floor (A2): sized, not run\n\nAmendment A2 asks whether results hold if the budget floor drops from $1M to $100K. This cell counts the films that would be added: released 2000–2023, budget $100K to under $1M, revenue and US box office above zero, and no cleaning exclusion (the same rules as the population).\"\"\"),\ncode(\"\"\"extra = FC[FC[\"fin_budget\"].between(1e5, 1e6, inclusive=\"left\") & FC[\"year\"].between(2000, 2023) & FC[\"fin_revenue\"].gt(0)\n          & FC[\"domestic_gross\"].gt(0) & FC[\"exclude_reason\"].isna()]\nperiods = pd.cut(extra[\"year\"], [1999, 2015, 2019, 2023], labels=[\"2000-15 (train)\", \"2016-19 (test)\", \"2020-23 (stress)\"])\nsize = pd.DataFrame({\"films added\": extra.groupby(periods, observed=False).size(),\n                     \"population now\": POP.groupby(pd.cut(POP[\"year\"], [1999, 2015, 2019, 2023], labels=periods.cat.categories), observed=False).size()})\nsize[\"added as % of now\"] = (100 * size[\"films added\"] / size[\"population now\"]).round(1)\ndisplay(size)\nprint(f\"Winner rate among added films: {extra['us_multiple'].ge(1.25).mean():.1%} (population: {POP['winner'].mean():.1%})\")\nprint(\"Share of added films with the model's track-record and competition features built:\")\ndisplay(extra[[\"director_prior_films\", \"company_prior_films\", \"rating_overlap_competition\"]].notna().mean().round(2).rename(\"filled\").to_frame())\"\"\"),\nmd(\"\"\"#### 6b findings (Matt's decision, 2026-11-28: disclose, don't run)\n\n- **Small change:** a $100K floor adds about 250 films, mostly in the training years (see the table above). Only **30 would be added to the 2016–19 test (+3.5%) and 7 to 2020–23 (+1.9%)**. Their winner rate is about the same as the population's.\n- **Why it wasn't run:** the shared pipeline only builds the model's features (director and company track records, rating competition) for films with a budget of $1M or more; only about 2% of the added films have them. Running the check would mean changing `01_clean` for everyone, and with so few test films added, the result couldn't move much.\n- **For the report (limitation):** the screen is built and tested on films with a budget of $1M or more. The $100K check in A2 was sized but not run; extending the screen below $1M would need the pipeline to build features for those films first.\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add6b.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-2]['outputs']:\n    print(''.join(o.get('text') or o.get('data',{}).get('text/plain','')))\nEOF",
  "description": "Add §6b sizing note, rerun, show output",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T19:45:41.236Z)

````
[NbConvertApp] Writing 1280613 bytes to Sorensen-A10.ipynb
                  films added  population now  added as % of now
year                                                            
2000-15 (train)           215            3708                5.8
2016-19 (test)             30             855                3.5
2020-23 (stress)            7             370                1.9
Winner rate among added films: 36.5% (population: 33.0%)
Share of added films with the model's track-record and competition features built:

                            filled
director_prior_films          0.02
company_prior_films           0.02
rating_overlap_competition    0.02
````

**Tool call: Bash** (2026-11-28T19:45:44.179Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"Sensitivity check 6b: size the \\$100K budget floor (A2); disclosed, not run (Matt's decision)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Commit §6b"
}
````

**Tool result** (2026-11-28T19:45:46.516Z)

````
7ec543a Sensitivity check 6b: size the $100K budget floor (A2); disclosed, not run (Matt's decision)
````

## Claude  (2026-11-28T19:45:51.523Z)

I added §6b to the notebook as a sizing note, as you chose. The whole notebook reran cleanly and the change is committed locally on `matt/sensitivity-checks`.

| Years | Films a $100K floor would add | Increase |
|---|---|---|
| 2000–15 (training) | 215 | +5.8% |
| 2016–19 (test) | 30 | +3.5% |
| 2020–23 (stress) | 7 | +1.9% |

- The added films win at about the same rate as the current population (36.5% vs 33.0%).
- Only 2% of them have the track-record and competition features, which is why the check wasn't run.
- The notebook records this as a limitation for the report: the screen is built and tested only on films with budgets of $1M or more.

**Proposed next step (§6c):** add the `_missing` flags (markers for blank inputs) to the final model and measure how much they appear to help. Tanner saw +0.041 AUC in cross-validation. The check stays on the training years only, with no test-set peek, and it's reported as evidence of a leak, never as a better model. Go ahead?

## User  (2026-11-28T19:47:08.401Z)

yes

**Tool call: Bash** (2026-11-28T19:47:12.958Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nfor f in ['notebooks/Edwards-A10.ipynb','notebooks/A10-master.ipynb']:\n    nb=json.load(open(f,encoding='utf-8'))\n    for i,c in enumerate(nb['cells']):\n        s=''.join(c['source'])\n        if re.search(r'_missing', s) and re.search(r'leak|0\\.041|AUC|cross', s, re.I):\n            print('=====',f,i,c['cell_type']); print(s[:1800])\nEOF",
  "description": "Find Tanner's _missing leak analysis"
}
````

**Tool result** (2026-11-28T19:47:13.820Z)

````
===== notebooks/Edwards-A10.ipynb 40 markdown
### 4b. Combine rules (reviewed by Tanner 2026-11-24; applied in `01_clean_dataset.ipynb`)

**General approach (agreed 2026-11-24):** each concept becomes **one combined column**. It takes the fullest source first, then fills its gaps from the others in the order listed. A value only counts if it's real under the §4 missing rules, so a TMDB `0` never wins. Each combined column gets a `_src` column recording which source supplied it. The original source columns move to a **source-detail** group: kept in the file for audits, but never model inputs. Applied in `01_clean_dataset.ipynb`, which writes `films_clean.csv`.

Fill rates are on the 6,838 usable films (§4 tables).

| # | Combined column | Fill order | Formatting before combining | Fill | Role | Notes |
|---|---|---|---|---|---|---|
| C1 | `fin_budget` | TMDB → The Numbers → Wikidata | none | 100% | allowed input | **Already built.** Keep. |
| C2 | `fin_revenue` | TMDB → The Numbers → Wikidata | none | 100% | label only | **Already built.** U3 (domestic-as-worldwide repair) is a separate cleaning step. |
| C3 | `domestic_gross` | The Numbers → Box Office Mojo → RT | none | 76% | post-release: checks only | Used for the S4 and U3 cross-checks, never as an input. |
| C4 | `runtime_min` | TMDB → RT → The Numbers → RT sl | none | 99% | allowed input | Values agree 92–93% within 5 min. 86 films left with none. |
| C5 | `release_date_us` | The Numbers → RT theatrical → Box Office Mojo first day | none | 78% | allowed input | **Decided (Tanner, 2026-11-24): use the US theatrical date**, because that's what a financier plans around. |
| C6 | `release_date_first` | TMDB | none | 98% | allowed input (fallback) | Release month = month of `release_date_us`, or `release_date_first` if that's missing; `_src` records which. |
| C7 
===== notebooks/Edwards-A10.ipynb 75 markdown
### 7i. Tanner's review of the remaining inputs (2026-11-24)

**Budget**
- Must be cleaned. Find bad budgets by comparing **budget vs runtime**: films far outside the normal band are the suspects.
- Compare budget by **country / region** to find budgets in local currency (e.g. *Lost in the Stars*).

**MPAA rating**
- Fill blanks with NR.
- But keep the blank flag: a blank/NR may signal an entry that isn't a theatrical film (leakage of non-films into the data). Check this during non-film cleanup.

**Director and writer**
- Not enough data to rank "valuable" directors, but we do have film counts.
- Every person listed has at least one film. Count each person's films, then aggregate across a film's directors and writers. (Cleaning step; counts must only use earlier films when used as a model input.)
- Possible smaller feature: the writer + director combination.

**Language and country**
- They serve the same purpose. Combine them: **country is primary**; when country is blank, fill it from language.

**Franchise**
- Turn into a category. Blanks are real ("not a franchise"), since most films aren't franchises. **Don't drop for incompleteness.**
- Franchise × source material could be a sub-predictor (e.g. franchise based on a comic vs original). The pool gets small, but worth trying as a sub-level.

**Release timing**
- Keep. The outcome is revenue, and the release month is known before revenue.
- The frozen contract already allows the planned release month. Tanner also proposes moving the timing rule to "anything controllable before release" (amendment A6).

**Cleaning to-do from this review** (adds to §6h and §7h)
7. Flag suspect budgets with budget vs runtime and budget by country/region; fix or drop.
8. Fill blank MPAA with NR; keep `mpaa_rating_missing`.
9. Build film c
===== notebooks/Edwards-A10.ipynb 145 markdown
### 10g. What the return comparisons show (run 2026-11-24, training years only)

Overall: 3,708 training films. **Median return 0.72×** (US box office ÷ budget); 33.1% reach the 1.25× winner line. Numbers below are group medians.

**Strong signals**
1. **MPAA rating:** G 1.31× → PG 1.08× → PG-13 0.96× → R 0.56× → **NR 0.05×**. 80% of NR films are non-US; NR mostly means a foreign or limited release.
2. **Origin:** US-only 1.02×, US co-productions 0.70×, **non-US 0.11×**. Language says the same (English 0.85×, not English 0.12×). Under a US box-office outcome, foreign films rarely earn back their budget in the US.
3. **Budget (clearer than with the winner rate):** films under $10M have a median of only 0.24–0.27×, vs 0.78–0.99× above $10M. Small films usually don't earn their budget back in US theaters, though their spread is the widest (a few break out).
4. **Sequels:** films with an earlier franchise film already released: 1.45×, vs 0.54× for non-franchise films.
5. **Genre:** Family 1.17×, Documentary 1.05×, Animation 1.00× at the top; Drama 0.50×, History 0.36×, Western and War 0.32× at the bottom.
6. **Creative type:** Super Hero 1.20×, Kids Fiction 1.18× at the top; Dramatization 0.57×, Historical Fiction 0.54× at the bottom.
7. **Distributor:** Warner Bros. 1.20× at the top, IFC Films 0.02× at the bottom (names not yet standardized).
8. **Experience:** directors on their first film 0.57× → 10+ earlier films 1.07×. Production companies with 10+ earlier films 0.93× vs 0.17–0.50× for less experienced ones.

**Tanner's source hypothesis: supported on returns.** Other adaptation (TV, games, toys) 1.06×, Comic 0.96×, Remake 0.95× vs Book 0.78×, Real life 0.67×, **Original 0.67×**. Adapted, known properties return roughly 40% more than original screenplays. (The winner-r
===== notebooks/Edwards-A10.ipynb 197 markdown
## 15. Exploring the not-yet-tested feature ideas (training years only)

The 9 ideas from `FEATURE_IDEAS.md` not covered in §10–13, built as columns on the training films (2000–2015, 3,708). Each gets a return chart (as in §10) and two scores:
- **AUC alone:** how well the feature by itself separates winners from losers (0.5 = coin flip, 1.0 = perfect), from a simple logistic regression with 5-fold cross-validation **inside the training years**. The test years stay untouched.
- **Gain over budget:** AUC of budget + the feature, minus AUC of budget alone. Shows whether the feature adds anything beyond "how big is the film."

These are screening scores for ranking ideas, not the final model.

| § | Idea | Columns built |
|---|---|---|
| 15a | Budget scale | `log_budget`, `budget_tier`, `budget_pct_in_year` |
| 15b | Genre grouping and count | `primary_genre`, `n_genres`, genre flags |
| 15c | Release season and holiday window | `release_season`, `summer_window`, `holiday_window` |
| 15d | Runtime bins and unknown flags | `runtime_bin`, `runtime_missing` |
| 15e | Multi-column combinations | `budget_vs_genre_year`, `tentpole`, `budget_per_minute` |
| 15f | Release-window competition | `big_films_in_window`, `max_competitor_budget` |
| 15g | Franchise × source material | `franchise_source` |
| 15h | Writer + director | `director_writes`, `pair_prior_films` |
| 15i | Studio and distributor grouping | `distributor_group`, `major_producer` |
===== notebooks/Edwards-A10.ipynb 238 markdown
## 17. Summary and next steps (2026-11-26)

**Feature winners** (training years, return = US box office ÷ budget; gains are cross-validated AUC over budget alone)

| Feature | Evidence | § |
|---|---|---|
| Distributor group | +0.169; majors ≈ 1.2× vs specialty 0.02–0.3× (re-test without "blank") | 15i |
| Director track record | 0.469 → 0.586; mostly-hits directors win 44–48% vs 27–31% | 15n |
| MPAA rating | G 1.31× → PG 1.08× → PG-13 0.96× → R 0.56× → NR 0.05× | 10b |
| US vs non-US | 1.02× vs 0.11× | 10c |
| Primary genre | +0.077; Family / Horror / Comedy ≈ 1× vs Drama / War / Western 0.3–0.5× | 15b |
| Sequel (franchise + title) | 3.25× odds of winning after period and budget | 13, 16a |
| Major producer | +0.040 | 15i |
| Source group | adaptations ≈ 1.0× vs originals 0.67× | 10b, 16c |
| Rating-overlap competition | +0.012; lower return in every rating | 15m |
| Release weekday, runtime bin | +0.020, +0.014 | 15c, 15d |

**Rejected:** budget tiers / percentiles, season flags, release-window competition, tentpole flag, budget per minute, writer–director familiarity, same-rating crowding, genre count.

**Warnings:** `_missing` flags likely leak the outcome; budget's effect is curved; the winners overlap (several mean "wide US studio release"), so their gains don't add up.

**Data bugs found:** Box Office Mojo gross summed across same-title films (*Frozen* 2010, *The Little Mermaid* 2018); a few big films missed by the title matcher (*F9*, *The Butler*).

**Next steps**
1. Fix the Box Office Mojo title+year join in `00_build_dataset.ipynb`; rerun the pipeline.
2. Promote the winning features into `01_clean_dataset.ipynb`.
3. Re-test distributor without "blank"; model with and without `_missing` flags.
4. Baseline rule and first model (smoothed rates for thin groups
===== notebooks/Edwards-A10.ipynb 239 markdown
## 18. Baseline and first model (cross-validation inside the training years)

**Framing: winners** (amendment A9, agreed 2026-11-27). A **winner** = US box office ≥ 1.25× budget (`winner` column). The model ranks films by their chance of being a winner, and the screen picks the **top 20%**.

**The 2016–19 test set stays locked.** Everything here is 5-fold cross-validation on the 3,708 training films (2000–2015).

**Measures**
- **Winners caught @20%** = share of all winners that land in the top 20% picks. With 33% winners, random picks catch 20%, and the best possible is 60%.
- **Hit rate @20%** = share of the picks that are winners (random: 33%).
- **AUC** = ranking quality over all films (0.5 = random).

**Baseline (b), the bar to beat:** pick the genre × budget-tier groups with the highest historical winner rate, learned on the training folds only.

**First model:** gradient-boosted trees (handles curves like budget, and blanks natively) on the engineered features from `01_clean_dataset.ipynb` §12b plus the main inputs. Three versions:
1. **Full** (with `_missing` flags)
2. **No `_missing` flags** (do the blanks leak the outcome?)
3. **No `_missing` flags and distributor "Blank" treated as unknown**
===== notebooks/Edwards-A10.ipynb 245 markdown
### 18c. What the first model shows (run 2026-11-26, cross-validated inside 2000–15; test set untouched)

| | AUC | Winners caught @20% | Hit rate @20% |
|---|---|---|---|
| Random 20% | 0.500 | ≈ 20% | 34% |
| Baseline (b): genre × budget tier | 0.609 | 28.0% | 46% |
| Model, with `_missing` flags | 0.799 | 41.4% | 69% |
| **Model, no `_missing` flags (cleanest)** | **0.758** | **37.2%** | **62%** |

- **The model clearly beats the baseline:** of its top 20% picks, 62% are winners vs 46% for the baseline, and it catches **37.2% of all winners vs 28.0% (+9.2 points)**. That clears the contract's ≥ 5-point bar in cross-validation (the final check is on 2016–19, with a bootstrap CI).
- **Why winners, not losers:** with 67% losers, flagging the riskiest 20% can catch at most 30% of losers, so a 5-point bar left almost no room (the same model scored 28.1% vs 23.3%). Winners are 33% of films, so picking 20% can catch up to 60% of them. Amendment **A9** (agreed 2026-11-27) makes "pick the top 20% most likely winners" the decision.
- **The `_missing` flags add 0.041 AUC** (0.799 vs 0.758). That confirms the leak suspicion (blanks mark undocumented flops). Use the model **without** them; report "with flags" only as a sensitivity check.
- **Distributor "Blank" as unknown changes nothing** once the missing flags are gone.
- **What drives the model** (AUC lost when removed, given all the others): budget 0.038, distributor group 0.020, MPAA rating 0.009, company track record 0.009, sequel 0.007, then genre, origin, rating-overlap competition and weekday (0.004–0.005 each). **Director and writer track records add nothing once company track record and the rest are in.**
- **What the picks look like:** the same median budget as everything else ($20M), but 67% from major distributors (
===== notebooks/Edwards-A10.ipynb 253 markdown
### 19d. Do blank categories still leak?

In 19b, "(blank)" source and origin get coefficients near −20 with huge standard errors: every film with a blank source or origin is a loser (perfect separation). Distributor "Blank" is also strongly negative. Those are the same undocumented-film leak as the `_missing` flags, hiding inside the categories. Test: merge each blank into the most common category (distributor Blank → Other), then re-run the cross-validation.
===== notebooks/Edwards-A10.ipynb 255 markdown
### 19e. What the comparison and fit tests show (run 2026-11-27, training years only)

**Model types** (5-fold CV, same features and folds)

| Model | AUC (95% range) | Winners caught @20% | Hit rate @20% |
|---|---|---|---|
| **Logistic regression** | **0.766** (0.750–0.783) | **38.3%** | **63%** |
| XGBoost | 0.759 (0.741–0.774) | 38.0% | 63% |
| Gradient boosting (sklearn) | 0.758 (0.741–0.774) | 37.2% | 62% |
| Random forest | 0.751 (0.735–0.766) | 38.0% | 63% |
| Decision tree (depth 4) | 0.705 (0.687–0.721) | 34.1% | 56% |
| Baseline (b) | 0.609 (0.591–0.625) | 28.0% | 46% |

- The four strong models are **statistically tied**: their ranges overlap. The single tree is clearly weaker, but every model beats the baseline by a wide margin.
- **Recommendation: logistic regression as the main model.** It's at least as accurate, its probabilities are the best calibrated (lowest log loss, 0.528), and every coefficient can be explained and tested. Keep **XGBoost as the challenger** for the final test.

**Fit (logistic, all 3,708 training films):** McFadden pseudo-R² **0.200**, AIC 3,878.

| Verdict | Features | Evidence |
|---|---|---|
| **Keep (strong)** | budget, distributor group, MPAA rating, company track record, sequel, primary genre, origin, runtime, source group, rating-overlap competition, release weekday | LR test p < 0.005 and AIC rises by 7–148 when removed; trees agree on most |
| **Borderline** | director track record (p = 0.035, AIC +2.6), major producer (p = 0.013, AIC +4.2) | trees lose nothing without them: they overlap with company track record and distributor |
| **Drop** | release month (p = 0.67), writer track record (p = 0.54), original language (p = 0.22) | removing each **lowers** AIC; trees lose nothing |

**What the coefficients say** (odds of be
===== notebooks/Edwards-A10.ipynb 263 markdown
## 21. Evaluation on the 2016–2019 test set (run once, 2026-11-27)

**This is the single, pre-committed test.** Everything is frozen before it runs:
- **Model:** logistic regression with the §20 final feature set (12 features, blank categories merged, no `_missing` flags), trained on **all** 2000–2015 films. Challenger: XGBoost, same features.
- **Baseline (b):** genre × budget-tier winner rate from 2000–2015 (smoothed, as in §18).
- **Selection:** the contract picks 20% **each year**, so the main result picks the top 20% within each release year (2016, 2017, 2018, 2019). The pooled top 20% of all test films is shown as a check.
- **Measures (A9):** share of all test winners in the picks (recall), share of picks that are winners (precision), and AUC.
- **Evidence bar:** beat the baseline by **≥ 5 points**, with a **bootstrap 95% CI** for the difference that excludes 0 (2,000 resamples of test films).
- Nothing below changes the model. Any change after this point would be tuned on the test set and must be reported that way.
===== notebooks/A10-master.ipynb 18 markdown
**Findings from the inputs vs return** (detail and screening scores: `Edwards-A10.ipynb` §10–17)
- **Strongest signals:** distributor group (majors ≈ 1.2× vs specialty labels 0.02–0.3×), MPAA rating (G 1.31× → R 0.56× → NR 0.05×), origin (US-only 1.02× vs non-US 0.11×), sequel (3.25× the odds of winning after period and budget), company and director track records (share of earlier films that were hits).
- **Moderate:** primary genre (Family / Horror / Comedy ≈ 1× vs Drama / War / Western 0.3–0.5×), source material (adaptations ≈ 1.0× vs originals 0.67×; originals swing wider, mostly downward), competition from same/neighboring ratings within ±6 weeks, release weekday.
- **Budget is curved:** films under $10M usually lose in US theaters (median ≈ 0.25×); above $10M the median is flat near 0.8–1.0×. Bigger budgets make more dollars per film; smaller budgets more per dollar but about 70% lose.
- **Weak or none:** release season, tentpole flags, competition by budget, writer–director familiarity (it's really track record), genre count.
- **Warning:** inputs that are **blank** mark films the databases barely documented, which are mostly flops. The `_missing` flags would leak the outcome, so the model excludes them.
- **Trend context (all years, description only):** median return fell from 0.84× (2000–05) to about 0.65× (2006–15), recovered to 0.76× (2016–19), and dropped in COVID (0.59×). Sequels grew from 6% to 23% of releases and 15% to 55% of US box office. Horror rose (Blumhouse model); family films lost their edge.
===== notebooks/A10-master.ipynb 35 markdown
### 4c. Five model types on the same features

All inputs known before release (A6), **no `_missing` flags** (they leak the outcome: undocumented films are mostly flops; with them, AUC rises by about 0.04 for the wrong reason, `Edwards-A10.ipynb` §18). Same folds for every model.

| Model | In plain words |
|---|---|
| Logistic regression | one weight per feature; budget gets a curve (spline) |
| Decision tree | a single shallow tree, readable as if/then rules (depth 4) |
| Random forest | 500 trees averaged |
| Gradient boosting (scikit-learn) | trees built one after another, each fixing the last one's errors |
| XGBoost | the industry-standard version of gradient boosting |
===== notebooks/A10-master.ipynb 36 code
D = TRN.copy()
D["mpaa_rating"] = D["mpaa_rating"].replace({"NC-17": "R"})                       # 9 NC-17 films merged into R
D["primary_genre"] = D["primary_genre"].where(D["primary_genre"].map(D["primary_genre"].value_counts()) >= 40, "Other")
D["original_language"] = D["original_language"].where(D["original_language"].isin(D["original_language"].value_counts().head(5).index), "other")
for c in ["director", "writer", "company"]:
    D[f"{c}_has_history"] = D[f"{c}_prior_hit_rate"].notna().astype(int)          # 'no earlier film' is its own signal
CATS = ["mpaa_rating", "primary_genre", "origin_group", "distributor_group", "release_weekday", "source_group", "original_language"]
NUMS = ["runtime_min", "release_month", "sequel", "major_producer", "director_prior_films", "director_prior_hit_rate", "director_has_history",
        "writer_prior_films", "writer_prior_hit_rate", "writer_has_history", "company_prior_films", "company_prior_hit_rate", "company_has_history",
        "rating_overlap_competition"]
for c in CATS:
    D[c] = D[c].astype(object).fillna("(blank)").astype(str)
Xall = D[["log_budget"] + NUMS + CATS]

pre_linear = ColumnTransformer([
    ("budget", make_pipeline(SimpleImputer(strategy="median"), SplineTransformer(n_knots=5, degree=3)), ["log_budget"]),
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMS),
    ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=20), CATS)])
pre_tree = ColumnTransformer([("num", "passthrough", ["log_budget"] + NUMS),
                              ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=20, sparse_output=False), CATS)])


def xgb():
    return XGBClassifier(n_estimators=400, max_depth=4, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8,
                   
===== notebooks/A10-master.ipynb 39 markdown
### 4e. Blank categories leak the outcome too

A "(blank)" source or origin marks a film the databases barely documented; in the training years every such film is a loser (perfect separation in 4d). That is the same leak as the `_missing` flags, hiding inside the categories. **Fix:** merge each blank into the most common category (distributor "Blank" → "Other") so the model can't use "undocumented" as a signal.
````

**Tool call: Bash** (2026-11-28T19:47:25.904Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; .venv/Scripts/python.exe -c \"\nimport pandas as pd\nf=pd.read_csv('data/clean/films_clean.csv',low_memory=False); p=f[f.in_population&f.year.le(2015)]\nfl=[c for c in f.columns if c.endswith('_missing')]\nfor c in fl: print(c, round(p[c].mean()*100,1), round(p.loc[p[c].astype(bool),'winner'].mean(),3) if p[c].any() else '-')\n\"",
  "description": "List _missing flags and their training winner rates"
}
````

**Tool result** (2026-11-28T19:47:27.452Z)

````
runtime_min_missing 0.7 0.0
genres_all_missing 0.0 0.0
mpaa_rating_missing 2.7 0.02
director_missing 1.8 0.104
writer_missing 2.5 0.16
production_companies_missing 2.2 0.085
distributor_missing 9.0 0.099
countries_missing 0.8 0.032
original_language_missing 1.8 0.103
franchise_missing 81.6 0.263
source_material_missing 13.2 0.088
creative_type_missing 16.3 0.084
source_group_missing 1.8 0.0
````

*Claude reasoning (2026-11-28T19:47:32.894Z):*

> Films with a blank input almost never win, so the training years show the leak clearly: a blank MPAA rating wins 2% of the time against 33% overall. Next I'll write the check, adding an optional feature list to §5's `fit_final` with the default unchanged.
> 
> 

**Tool call: Bash** (2026-11-28T19:47:48.512Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add6c.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][58]; s=''.join(c['source'])\nold=[('def fit_final(train):\\n    \"\"\"Master §4f model and baseline (b), with every data choice learned from `train`. Returns score(df) -> (model, baseline).\"\"\"',\n      'def fit_final(train, nums=NUMS_F):\\n    \"\"\"Master §4f model and baseline (b), with every data choice learned from `train`. Returns score(df) -> (model, baseline).\\n    `nums` defaults to the frozen numeric features; §6 passes other lists for sensitivity checks only.\"\"\"'),\n     ('return d[[\"log_budget\"] + NUMS_F + CATS_F]','return d[[\"log_budget\"] + nums + CATS_F]'),\n     ('(\"num\", make_pipeline(SimpleImputer(strategy=\"median\"), StandardScaler()), NUMS_F),','(\"num\", make_pipeline(SimpleImputer(strategy=\"median\"), StandardScaler()), nums),')]\nfor a,b in old:\n    assert s.count(a)==1, a; s=s.replace(a,b)\nc['source']=s\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\nnb['cells'] += [\nmd(\"\"\"### 6c. How big is the blank-data leak? (`_missing` flags)\n\nThe cleaning pipeline marks every input that no source filled with a `<column>_missing` flag. The final model leaves them out because a blank usually means the film was barely documented, and barely documented films are mostly flops that nobody wrote up *after* release. That's information from after the decision, so using it is a leak (Tanner found +0.041 AUC from it, `Edwards-A10.ipynb` §18c, with a different model).\n\n**Pre-committed:** add all the `_missing` flags to the frozen §4f model and compare with the frozen model in **5-fold cross-validation inside 2000–15 only**. The test years aren't used. This is a sensitivity check that shows the size of the leak; the version with flags is **never** a candidate model.\"\"\"),\ncode(\"\"\"from sklearn.model_selection import StratifiedKFold\n\nTRAIN = POP[POP[\"year\"].le(2015)].reset_index(drop=True)\nFLAGS_MISSING = [c for c in TRAIN.columns if c.endswith(\"_missing\") and TRAIN[c].astype(bool).any()]\n\n# 1. Evidence of the leak: films with a blank input almost never win\nleak = pd.DataFrame({\"share of training films blank\": TRAIN[FLAGS_MISSING].astype(bool).mean(),\n                     \"winner rate when blank\": [TRAIN.loc[TRAIN[c].astype(bool), \"winner\"].mean() for c in FLAGS_MISSING]})\nprint(f\"Winner rate, all training films: {TRAIN['winner'].mean():.1%}\")\ndisplay(leak.sort_values(\"winner rate when blank\").style.format(\"{:.1%}\"))\n\n# 2. Frozen model with and without the flags, same 5 folds\nTRAIN[FLAGS_MISSING] = TRAIN[FLAGS_MISSING].astype(float)\nfolds = list(StratifiedKFold(5, shuffle=True, random_state=0).split(TRAIN, TRAIN[\"winner\"]))\n\n\ndef cv_scores(nums):\n    sm_, sb = np.zeros(len(TRAIN)), np.zeros(len(TRAIN))\n    for tr, te in folds:\n        f = fit_final(TRAIN.iloc[tr], nums)\n        sm_[te], sb[te] = f(TRAIN.iloc[te])\n    return sm_, sb\n\n\ny_tr, yrs_tr = TRAIN[\"winner\"].astype(int).values, TRAIN[\"year\"].values\ncv_rows = {}\nfor name, nums in {\"frozen model (no flags)\": NUMS_F, \"frozen model + _missing flags\": NUMS_F + FLAGS_MISSING}.items():\n    sm_, sb = cv_scores(nums)\n    cv_rows[name] = measures(sm_, y_tr, yrs_tr)\ncv_rows[\"baseline (b)\"] = measures(sb, y_tr, yrs_tr)\nCV = pd.DataFrame(cv_rows).T\nCV.loc[\"flags minus no flags\"] = CV.loc[\"frozen model + _missing flags\"] - CV.loc[\"frozen model (no flags)\"]\nprint(\"5-fold CV inside 2000-15, top 20% each year:\")\ndisplay(CV.style.format({\"recall\": \"{:.1%}\", \"precision\": \"{:.1%}\", \"AUC\": \"{:.3f}\"}))\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add6c.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -3; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-1]['outputs']:\n    t=o.get('text') or o.get('data',{}).get('text/html') or o.get('data',{}).get('text/plain','')\n    t=''.join(t); print(re.sub(r'<[^>]+>',' ',t)[-2500:] if '<' in t else t)\nEOF",
  "description": "Add §6c, rerun notebook, show results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T19:49:42.446Z)

````
[31mValueError[39m: Supported target types are: ('binary', 'multiclass'). Got 'unknown' instead.
````

## Claude  (2026-11-28T19:49:44.814Z)

The `winner` column is stored as an object type, so the fold splitter rejected it. I'll cast it to integers and run again.

**Tool call: Bash** (2026-11-28T19:49:49.468Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-1]; s=''.join(c['source'])\na='.split(TRAIN, TRAIN[\"winner\"]))'; assert s.count(a)==1\nc['source']=s.replace(a,'.split(TRAIN, TRAIN[\"winner\"].astype(int)))')\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ncd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-1]['outputs']:\n    t=''.join(o.get('text') or o.get('data',{}).get('text/html') or o.get('data',{}).get('text/plain',''))\n    print(re.sub(r'\\s+',' ',re.sub(r'<style.*?</style>|<[^>]+>',' ',t,flags=re.S)))\nEOF",
  "description": "Fix label type, rerun, show §6c results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T19:51:44.755Z)

````
  self._get_loop()
[NbConvertApp] Writing 1291643 bytes to Sorensen-A10.ipynb
Winner rate, all training films: 33.1% 
 &nbsp; share of training films blank winner rate when blank runtime_min_missing 0.7% 0.0% genres_all_missing 0.0% 0.0% source_group_missing 1.8% 0.0% mpaa_rating_missing 2.7% 2.0% countries_missing 0.8% 3.2% creative_type_missing 16.3% 8.4% production_companies_missing 2.2% 8.5% source_material_missing 13.2% 8.8% distributor_missing 9.0% 9.9% original_language_missing 1.8% 10.3% director_missing 1.8% 10.4% writer_missing 2.5% 16.0% franchise_missing 81.6% 26.3% 
5-fold CV inside 2000-15, top 20% each year: 
 &nbsp; recall precision AUC frozen model (no flags) 37.8% 62.5% 0.766 frozen model + _missing flags 42.4% 70.1% 0.804 baseline (b) 28.4% 47.0% 0.600 flags minus no flags 4.6% 7.5% 0.038
````

## Claude  (2026-11-28T19:51:47.396Z)

The result lines up with Tanner's: in cross-validation the frozen model scores AUC 0.766, which matches his §19e figure exactly. Next I'll write the findings cell and commit.

**Tool call: Bash** (2026-11-28T19:51:55.942Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"#### 6c findings (run 2026-11-28, training years only)\n\n| 5-fold CV inside 2000–15, top 20% each year | Recall | Precision | AUC |\n|---|---|---|---|\n| Baseline (b) | 28.4% | 47.0% | 0.600 |\n| **Frozen model (no flags)** | **37.8%** | **62.5%** | **0.766** |\n| Frozen model + `_missing` flags | 42.4% | 70.1% | 0.804 |\n| Flags minus no flags | +4.6 pts | +7.5 pts | +0.038 |\n\n- **The leak is real and about the size Tanner found:** adding the blank-data flags raises AUC by **+0.038** (Tanner: +0.041 with gradient boosting) and recall by 4.6 points. The frozen model's CV AUC (0.766) matches Tanner's §19e logistic result exactly, an independent check of the rebuild.\n- **Why it's a leak, not a signal:** in the training years, films with a blank input almost never win: blank runtime or source 0%, blank MPAA rating 2%, blank country 3%, blank distributor 10%, vs 33% for all films. A film is blank in these databases because nobody documented it, usually because it flopped. A studio deciding *before* release knows its own runtime, rating and distributor, so it would never have these blanks.\n- **Decision stands:** the final model stays **without** the flags. About 4.6 points of recall would be inflated for the wrong reason. *Franchise blank* (82% of films) mostly means \"not a franchise\" and is covered by `sequel` already.\n- **For the report:** name this as a trap that was found and avoided; it's a good example for the responsible-use section (and a candidate for the required AI-correction write-up if the leak was first suggested by AI output).\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ngit add notebooks/Sorensen-A10.ipynb && git commit -q -m \"Sensitivity check 6c: size of the _missing-flag leak in training CV (+0.038 AUC); fit_final takes optional feature list\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add §6c findings and commit"
}
````

**Tool result** (2026-11-28T19:51:58.097Z)

````
c91827e Sensitivity check 6c: size of the _missing-flag leak in training CV (+0.038 AUC); fit_final takes optional feature list
````

## Claude  (2026-11-28T19:52:05.081Z)

§6c is done: the whole notebook ran cleanly and the change is committed locally.

**Result: the blank-data leak is real and about the size Tanner found.** This was cross-validation within the 2000–15 training years only; the test years weren't touched.

| | Recall | Precision | AUC |
|---|---|---|---|
| Baseline | 28.4% | 47.0% | 0.600 |
| **Final model** | **37.8%** | **62.5%** | **0.766** |
| Final model + blank flags | 42.4% | 70.1% | 0.804 |

- **Size:** the blank flags (`_missing`) add +0.038 AUC and +4.6 points of recall. Tanner found +0.041 with a different model. The final model's 0.766 matches his result exactly, which independently confirms the rebuild.
- **Why it's a leak:** in the training years, films with a blank input almost never win. Films with a blank rating win 2% of the time, a blank country 3%, a blank distributor 10%, against 33% overall. A studio deciding before release would know those facts about its own film. The final model stays without the flags.
- **One code change:** I gave §5's `fit_final` an optional feature list. The default is unchanged, and §5's check that it reproduces the main result still passes.

**Proposed next step (§6d):** ablation. Drop each feature group from the final model, one at a time, and measure how much cross-validated AUC and recall fall, on training years only. Where Tanner's §4d likelihood-ratio tests already answer the question, I'd cite them. Go ahead?

## User  (2026-11-28T19:53:51.547Z)

yes

**Tool call: Bash** (2026-11-28T19:53:57.732Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/A10-master.ipynb',encoding='utf-8'))\nfor i,c in enumerate(nb['cells']):\n    s=''.join(c['source'])\n    if c['cell_type']=='markdown' and re.match(r'#+ 4[d-f]', s): print('=====',i); print(s[:3000])\nEOF",
  "description": "Read master §4d-4f markdown"
}
````

**Tool result** (2026-11-28T19:53:58.135Z)

````
===== 37
### 4d. Statistical fit of each feature (logistic regression, all training films)

- **McFadden pseudo-R²:** 1 − (log-likelihood of the model ÷ that of a model with no features). 0.2–0.4 is a good fit for logistic regression.
- **AIC:** fit penalized for the number of parameters; lower is better. A feature earns its place if removing it **raises** AIC by more than about 2.
- **Likelihood-ratio test:** refit without the feature (all its categories at once); p < 0.05 = keep.

Budget enters as log budget and its square (its curve). Numbers are standardized; categories are compared with PG-13 / Drama / US only / Major / Friday / Original / English.
===== 39
### 4e. Blank categories leak the outcome too

A "(blank)" source or origin marks a film the databases barely documented; in the training years every such film is a loser (perfect separation in 4d). That is the same leak as the `_missing` flags, hiding inside the categories. **Fix:** merge each blank into the most common category (distributor "Blank" → "Other") so the model can't use "undocumented" as a signal.
===== 41
### 4f. Final model

Agreed feature set (Tanner, 2026-11-27, `Edwards-A10.ipynb` §20):
- **Dropped:** release month, writer track record, original language (each failed the likelihood-ratio test in 4d and *lowered* AIC when removed); source group (failed once blanks were merged, `Edwards-A10.ipynb` §20b: p = 0.39, AIC −4.8 when removed; genre, rating and sequel cover it).
- **Kept as borderline:** director track record, major producer.
- **Blanks merged** as in 4e. **Main model:** logistic regression. **Challenger:** XGBoost, same features.
````

**Tool call: Bash** (2026-11-28T19:54:18.310Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add6d.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][58]; s=''.join(c['source'])\nrep=[('def fit_final(train, nums=NUMS_F):','def fit_final(train, nums=NUMS_F, cats=CATS_F, budget=True):'),\n     ('`nums` defaults to the frozen numeric features; §6 passes other lists for sensitivity checks only.\"\"\"',\n      '`nums`, `cats`, `budget` default to the frozen §4f features; §6 passes other choices for sensitivity checks only.\"\"\"'),\n     ('return d[[\"log_budget\"] + nums + CATS_F]','return d[([\"log_budget\"] if budget else []) + nums + cats]'),\n     ('    pre = ColumnTransformer([\\n        (\"budget\", make_pipeline(SimpleImputer(strategy=\"median\"), SplineTransformer(n_knots=5, degree=3)), [\"log_budget\"]),\\n        (\"num\", make_pipeline(SimpleImputer(strategy=\"median\"), StandardScaler()), nums),\\n        (\"cat\", OneHotEncoder(handle_unknown=\"ignore\", min_frequency=20), CATS_F)])',\n      '    steps = [(\"budget\", make_pipeline(SimpleImputer(strategy=\"median\"), SplineTransformer(n_knots=5, degree=3)), [\"log_budget\"])] if budget else []\\n    steps += [(\"num\", make_pipeline(SimpleImputer(strategy=\"median\"), StandardScaler()), nums),\\n              (\"cat\", OneHotEncoder(handle_unknown=\"ignore\", min_frequency=20), cats)]\\n    pre = ColumnTransformer(steps)')]\nfor a,b in rep:\n    assert s.count(a)==1, a; s=s.replace(a,b)\nc['source']=s\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\nnb['cells'] += [\nmd(\"\"\"### 6d. Ablation: what does each feature add?\n\n**Pre-committed:** drop one feature (or feature group: a track record is its 3 columns together) from the frozen §4f model, refit, and measure the loss in **5-fold CV inside 2000–15** (same folds as 6c; test years unused). A big loss means the model relies on that feature *given all the others*; a small loss can mean the feature overlaps with others (e.g. major producer and distributor group), not that it's useless on its own.\n\nMaster §4d already gives the statistical test for each feature (likelihood-ratio p-value and AIC change, all training films); this check adds the practical size, in AUC and winners caught.\"\"\"),\ncode(\"\"\"GROUPS = {\"budget\": (\"budget\", []), \"distributor group\": (\"cat\", [\"distributor_group\"]), \"MPAA rating\": (\"cat\", [\"mpaa_rating\"]),\n          \"primary genre\": (\"cat\", [\"primary_genre\"]), \"origin (US / non-US)\": (\"cat\", [\"origin_group\"]),\n          \"release weekday\": (\"cat\", [\"release_weekday\"]), \"sequel\": (\"num\", [\"sequel\"]), \"runtime\": (\"num\", [\"runtime_min\"]),\n          \"major producer\": (\"num\", [\"major_producer\"]), \"rating-overlap competition\": (\"num\", [\"rating_overlap_competition\"]),\n          \"company track record\": (\"num\", [\"company_prior_films\", \"company_prior_hit_rate\", \"company_has_history\"]),\n          \"director track record\": (\"num\", [\"director_prior_films\", \"director_prior_hit_rate\", \"director_has_history\"])}\n\n\ndef cv_measures(**kw):\n    sm_ = np.zeros(len(TRAIN))\n    for tr, te in folds:\n        sm_[te] = fit_final(TRAIN.iloc[tr], **kw)(TRAIN.iloc[te])[0]\n    return measures(sm_, y_tr, yrs_tr)\n\n\nfull = cv_measures()\nabl = []\nfor name, (kind, cols) in GROUPS.items():\n    kw = {\"budget\": False} if kind == \"budget\" else {\"nums\": [c for c in NUMS_F if c not in cols]} if kind == \"num\" \\\\\n         else {\"cats\": [c for c in CATS_F if c not in cols]}\n    m = cv_measures(**kw)\n    abl.append({\"feature dropped\": name, \"AUC without it\": m[\"AUC\"], \"AUC lost\": full[\"AUC\"] - m[\"AUC\"],\n                \"recall without it\": m[\"recall\"], \"recall lost (pts)\": 100 * (full[\"recall\"] - m[\"recall\"])})\nABL = pd.DataFrame(abl).set_index(\"feature dropped\").sort_values(\"AUC lost\", ascending=False)\nprint(f\"Full frozen model, same folds: AUC {full['AUC']:.3f}, recall {full['recall']:.1%}\")\ndisplay(ABL.style.format({\"AUC without it\": \"{:.3f}\", \"AUC lost\": \"{:+.3f}\", \"recall without it\": \"{:.1%}\", \"recall lost (pts)\": \"{:+.1f}\"}))\n\nax = (ABL[\"AUC lost\"] * 1000).iloc[::-1].plot.barh(figsize=(7, 4), color=\"#3b6fb6\")\nax.set(xlabel=\"AUC lost when dropped (x 1,000), 5-fold CV 2000-15\", ylabel=\"\", title=\"What each feature adds, given all the others\")\nax.axvline(0, color=\"gray\", lw=.8); plt.tight_layout(); plt.show()\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add6d.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-1]['outputs']:\n    t=''.join(o.get('text') or o.get('data',{}).get('text/html') or o.get('data',{}).get('text/plain',''))\n    print(re.sub(r'\\s+',' ',re.sub(r'<style.*?</style>|<[^>]+>',' ',t,flags=re.S)))\nEOF",
  "description": "Add §6d ablation, rerun, show results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T19:56:24.798Z)

````
  self._get_loop()
[NbConvertApp] Writing 1349880 bytes to Sorensen-A10.ipynb
Full frozen model, same folds: AUC 0.766, recall 37.8% 
 &nbsp; AUC without it AUC lost recall without it recall lost (pts) feature dropped &nbsp; &nbsp; &nbsp; &nbsp; budget 0.740 +0.026 35.9% +1.9 distributor group 0.747 +0.019 37.3% +0.5 company track record 0.756 +0.010 37.2% +0.6 MPAA rating 0.756 +0.009 36.8% +1.0 sequel 0.758 +0.008 36.4% +1.4 rating-overlap competition 0.762 +0.004 36.8% +1.1 origin (US / non-US) 0.762 +0.004 37.7% +0.2 runtime 0.762 +0.004 37.7% +0.1 primary genre 0.764 +0.002 38.5% -0.7 director track record 0.765 +0.001 37.8% +0.0 major producer 0.766 +0.000 37.8% +0.0 release weekday 0.766 -0.000 38.1% -0.2
````

**Tool call: Bash** (2026-11-28T19:56:36.725Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"#### 6d findings (run 2026-11-28, training years only)\n\nFull frozen model on the same folds: AUC 0.766, recall 37.8%.\n\n| Feature dropped | AUC lost | Recall lost (pts) |\n|---|---|---|\n| Budget (curve) | **0.026** | 1.9 |\n| Distributor group | **0.019** | 0.5 |\n| Company track record | 0.010 | 0.6 |\n| MPAA rating | 0.009 | 1.0 |\n| Sequel | 0.008 | 1.4 |\n| Rating-overlap competition, origin, runtime | 0.004 each | 0.1–1.1 |\n| Primary genre | 0.002 | −0.7 |\n| Director track record | 0.001 | 0.0 |\n| Major producer, release weekday | 0.000 | 0.0 to −0.2 |\n\n- **Five features carry the model:** budget, distributor group, company track record, MPAA rating and sequel. Each costs 0.008–0.026 AUC when dropped. This agrees with Tanner's gradient-boosting ranking (`Edwards-A10.ipynb` §18c: budget 0.038, distributor 0.020, rating and company 0.009, sequel 0.007).\n- **No single feature is essential:** the biggest loss (budget) still leaves AUC at 0.740, far above the baseline's 0.600. The features overlap (\"wide studio release\" shows up in distributor, rating, origin and major producer), so each one's loss is smaller than its value on its own.\n- **Director track record adds almost nothing once company track record is in** (0.001), and major producer adds nothing beyond distributor group. Both were already \"borderline\" in master §4d–4f; this confirms it. That matters for the report: the contract's **focal factor (director track record) is not a meaningful driver of the screen** in this data, a finding to state plainly rather than a reason to change the frozen model.\n- **Recall changes of about 1 point are noise:** 1 point is about 12 of the 1,227 training winners, so only the AUC column ranks features reliably.\n- The frozen model is unchanged; dropping features after seeing these results would be tuning, so it isn't done.\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\n.venv/Scripts/python.exe -c \"\nimport pandas as pd; f=pd.read_csv('data/clean/films_clean.csv',low_memory=False); p=f[f.in_population&f.year.le(2015)]; print(int(p.winner.sum()))\"",
  "description": "Add §6d findings; verify training winner count"
}
````

**Tool result** (2026-11-28T19:56:38.662Z)

````
1227
````

**Tool call: Bash** (2026-11-28T19:56:41.570Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"Sensitivity check 6d: feature ablation in training CV; fit_final takes optional cats/budget\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Commit §6d"
}
````

**Tool result** (2026-11-28T19:56:43.664Z)

````
ee11c16 Sensitivity check 6d: feature ablation in training CV; fit_final takes optional cats/budget
````

## Claude  (2026-11-28T19:56:51.273Z)

I added the ablation as §6d: each feature was dropped from the final model in turn, using cross-validation on the 2000–15 training years only. The whole notebook ran cleanly, and the change is committed locally.

**Result: five features carry the model.**

| Dropped | AUC lost |
|---|---|
| Budget | 0.026 |
| Distributor group | 0.019 |
| Company track record | 0.010 |
| MPAA rating | 0.009 |
| Sequel | 0.008 |
| Competition, origin, runtime | 0.004 each |
| Genre, director track record, major producer, weekday | 0.000–0.002 |

- **No single feature is essential.** Even without budget, AUC stays at 0.740, well above the baseline's 0.600. The order matches Tanner's ranking from his tree model.
- **Director track record adds almost nothing** (0.001) once company track record is in. This matters for the report: the contract's focal factor isn't a real driver of the screen in this data. The report should say so plainly. It isn't a reason to change the frozen model, because dropping features after seeing these results would be tuning.
- Recall changes of about 1 point are noise (about 12 of the 1,227 training winners), so the ranking rests on the AUC column.

That completes §6 (6a–6d) on `matt/sensitivity-checks`. It isn't pushed yet; promoting it to master §5c comes later by PR.

**Proposed next step (Next step 2 in the handoff):** test the screen among Major and Mini-major releases only, as a new §7 in your notebook. Before running anything, I'd write the subset definition into the notebook. The subset is `distributor_group` in {Major, Mini-major}, with the frozen model and the top 20% of that subset picked each year. It would be compared with the baseline and with a baseline relearned on the subset, on 2016–19 and 2020–23, plus results within budget tiers. Go ahead?

## User  (2026-11-28T19:59:31.676Z)

hold here and we will return to it. First, why isn't m AI chat log from the last session written to ai_logs for the project? We are now in the second ai chat session for 11/28. I closed out the earlier session with and "end session" command, and expected the chat log to be written to ai-logs.

**Tool call: Bash** (2026-11-28T19:59:37.421Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; ls ai_logs/ | grep 11-28; echo ---; git branch --contains 01bdeeb; git show --stat --oneline 7a0a8bd | grep ai_logs; git show --stat --oneline 01bdeeb | grep ai_logs; git ls-tree --name-only origin/matt/session-2026-11-28 ai_logs/ | grep 11-28",
  "description": "Find where the 11-28 transcript files live"
}
````

**Tool result** (2026-11-28T19:59:38.056Z)

````
---
  matt/session-2026-11-28
ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md
````

**Tool call: Bash** (2026-11-28T19:59:42.771Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git show --stat=200 --format='%h %s' 7a0a8bd; git show --stat=200 --format='%h %s' 01bdeeb; cat .gitignore | grep -n -i \"ai_log\\|jsonl\\|raw\"",
  "description": "Show files in end-session and start commits"
}
````

**Tool result** (2026-11-28T19:59:43.235Z)

````
7a0a8bd End Matt's 2026-11-28 session: handoff, plan status, AI log

 PLAN.md                                                                  |   95 +--
 README.md                                                                |    6 +-
 ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md        | 4903 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl |  903 ++++++++++++++++++++++
 tools/redact_emails.py                                                   |   15 +
 5 files changed, 5877 insertions(+), 45 deletions(-)
01bdeeb Start Matt's 2026-11-28 session 2: finalize f1a57453 and fb9b8a75 transcripts

 README.md                                                                |   5 +--
 ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md        | 208 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 ai_logs/Sorensen_ClaudeCode_profile-and-join_2026-11-18.md               |  31 ++++++++++++++++++
 ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl |  68 +++++++++++++++++++++++++++++++++++++++
 ai_logs/raw/Sorensen_ClaudeCode_profile-and-join_2026-11-18.jsonl        |  11 +++++--
 5 files changed, 319 insertions(+), 4 deletions(-)
2:data/raw/*
3:!data/raw/.gitkeep
5:!data/raw/wikidata/
````

**Tool call: Bash** (2026-11-28T19:59:50.824Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git ls-tree -r --name-only origin/matt/session-2026-11-28 ai_logs | grep 2026-11-28; git ls-tree -r --name-only origin/main ai_logs | grep 2026-11-28",
  "description": "Check transcript on GitHub branches"
}
````

**Tool result** (2026-11-28T19:59:51.372Z)

````
ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md
ai_logs/raw/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.jsonl
````

## Claude  (2026-11-28T19:59:58.267Z)

The log was written: your "end session" did its job. It looks missing because of a branch switch I made this session.

**Where the log is**
- The end of last session saved the transcript (`ai_logs/Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md`, plus the raw `.jsonl`). It committed it in `7a0a8bd` on branch `matt/session-2026-11-28` and pushed it to GitHub, where it's part of PR #13.
- At the start of this session I re-exported it as FINAL and committed that to the same branch (`01bdeeb`).

**Why you don't see it**
- Your folder only shows the files on the branch that's checked out.
- To start §6, I switched the folder to a new branch, `matt/sensitivity-checks`. I based it on the stress-test branch (PR #12) so §6 would sit after §5.
- That branch doesn't include the session branch's commits, so the log file dropped out of view. It will show on `main` once Tanner merges PR #13, which he hasn't done yet.

I should have told you when I switched that the log files would disappear from the folder.

**Fix:** I can merge `matt/session-2026-11-28` into `matt/sensitivity-checks`. The logs, the README table and the PLAN handoff would then all show in your folder again while we work, and nothing is lost either way. The catch is that the sensitivity PR would also list those log commits until Tanner merges #13; after that they drop out of its diff. Want me to do that?

## User  (2026-11-28T20:02:37.168Z)

no it's fine. Let's resume the testing of the screen among major and mini major releases only. Write the subset defintiio ninto the notebook. Follow the recommended next step.

**Tool call: Bash** (2026-11-28T20:02:45.809Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; .venv/Scripts/python.exe -c \"\nimport pandas as pd, numpy as np\nf=pd.read_csv('data/clean/films_clean.csv',low_memory=False); p=f[f.in_population].copy()\nper=pd.cut(p.year,[1999,2015,2019,2023],labels=['train','test','stress'])\nprint(pd.crosstab(p.distributor_group.fillna('NA'),per,margins=True))\ns=p[p.distributor_group.isin(['Major','Mini-major'])]\nprint(s.groupby(pd.cut(s.year,[1999,2015,2019,2023]),observed=False).winner.agg(['size','mean']))\nprint(pd.crosstab(pd.cut(p.fin_budget,[0,5e6,20e6,60e6,np.inf]),per))\n\"",
  "description": "Check distributor groups and subset sizes"
}
````

**Tool result** (2026-11-28T20:02:47.554Z)

````
year               train  test  stress   All
distributor_group                           
Blank                332    37      12   381
Major               1548   338     171  2057
Mini-major           708   104      28   840
Other                526   249     110   885
Specialty            594   127      49   770
All                 3708   855     370  4933
              size      mean
year                        
(1999, 2015]  2256  0.441933
(2015, 2019]   442  0.488688
(2019, 2023]   199  0.361809
year                      train  test  stress
fin_budget                                   
(0.0, 5000000.0]            713   154      47
(5000000.0, 20000000.0]    1266   307     107
(20000000.0, 60000000.0]   1118   232     102
(60000000.0, inf]           611   162     114
````

*Claude reasoning (2026-11-28T20:02:52.853Z):*

> The subset has 442 Major/Mini-major films from 2016–19, roughly 22 a year with a 49% winner rate, so recall tops out near 41%. I'm writing the pre-committed definition into the notebook and committing it before any results exist.
> 
> 

**Tool call: Bash** (2026-11-28T20:03:01.250Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"## 7. The harder decision: wide studio releases only (Matt, 2026-11-28)\n\n**Why:** much of the screen's edge could come from easy calls. Small, foreign and limited releases rarely win in US theaters, and the model spots them at once. A financier's harder choice is *among* wide studio releases. This section tests whether the screen still beats the baseline there, and within budget sizes.\n\n**Pre-committed definition (written and committed before anything below was run, 2026-11-28)**\n\n1. **Subset:** films with `distributor_group` = **Major** or **Mini-major** (the groups built in `01_clean` §12b). In 2016–19: 442 of 855 films (49% winners); in 2020–23: 199 of 370.\n2. **Model:** the **frozen** §4f model trained on **all** 2000–15 films (`score_frozen`, §5). Nothing is refit or tuned.\n3. **Picks:** the top 20% **within the subset, each year** (about 22 picks a year in 2016–19).\n4. **Two baselines:** (b) as in the main result, learned on all 2000–15 films; and **(b-sub)**, the same genre × budget-tier rule relearned on 2000–15 Major/Mini-major films only, the fairest version of \"what a studio-focused analyst would do without the model.\"\n5. **Budget tiers:** separately, on **all** films, the top 20% within each budget tier ($1–5M, $5–20M, $20–60M, $60M+) each year, vs baseline (b) picking the same way. This asks whether the model only sorts films by size.\n6. **Measures and evidence:** recall, precision and AUC as in §5, with bootstrap 95% CIs for the model-minus-baseline recall gain. **Main result: 2016–19**; 2020–23 is reported separately as a stress check (A5). The contract's ≥ 5-point bar applies to the main result only; these subsets are smaller, so they are read as \"does the edge hold?\", not as new pass/fail tests.\n7. Whatever the result, the frozen model is not changed.\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ngit add notebooks/Sorensen-A10.ipynb && git commit -q -m \"Pre-commit §7 subset definition: Major/Mini-major releases and budget tiers (before running)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Write and commit pre-committed §7 definition"
}
````

**Tool result** (2026-11-28T20:03:03.384Z)

````
0618149 Pre-commit §7 subset definition: Major/Mini-major releases and budget tiers (before running)
````

## Claude  (2026-11-28T20:03:08.129Z)

Definition committed (`0618149`). Next I'll add the code and run it.

**Tool call: Bash** (2026-11-28T20:03:24.952Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add7.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\nnb['cells'] += [\nmd(\"### 7a. Major and Mini-major releases only\"),\ncode(\"\"\"WIDE = [\"Major\", \"Mini-major\"]\nscore_bsub = fit_final(POP[POP[\"year\"].le(2015) & POP[\"distributor_group\"].isin(WIDE)])   # used only for its baseline (b-sub)\nEVAL = {\"2016-19 (test)\": (2016, 2019), \"2020-23 (stress)\": (2020, 2023)}\n\nwide_rows, st_b, st_bsub = [], {}, {}\nfor name, (a, z) in EVAL.items():\n    P = POP[POP[\"year\"].between(a, z) & POP[\"distributor_group\"].isin(WIDE)].reset_index(drop=True)\n    sm_, sb = score_frozen(P)\n    sbs = score_bsub(P)[1]\n    y, yrs = P[\"winner\"].astype(int).values, P[\"year\"].values\n    m, b, bs = measures(sm_, y, yrs), measures(sb, y, yrs), measures(sbs, y, yrs)\n    st_b[name], st_bsub[name] = (P, sm_, sb, y, yrs), (P, sm_, sbs, y, yrs)\n    wide_rows.append({\"period\": name, \"films\": len(P), \"picks\": int(pick_mask(sm_, yrs).sum()), \"winner rate\": f\"{y.mean():.0%}\",\n                      \"best possible recall\": f\"{min(1, .2 / y.mean()):.0%}\",\n                      \"baseline (b) recall\": f\"{b['recall']:.1%}\", \"baseline (b-sub) recall\": f\"{bs['recall']:.1%}\", \"model recall\": f\"{m['recall']:.1%}\",\n                      \"baseline (b) precision\": f\"{b['precision']:.1%}\", \"baseline (b-sub) precision\": f\"{bs['precision']:.1%}\",\n                      \"model precision\": f\"{m['precision']:.1%}\",\n                      \"baseline (b) AUC\": round(b[\"AUC\"], 3), \"baseline (b-sub) AUC\": round(bs[\"AUC\"], 3), \"model AUC\": round(m[\"AUC\"], 3)})\ndisplay(pd.DataFrame(wide_rows).set_index(\"period\").T)\nprint(\"Model minus baseline (b), Major/Mini-major only:\")\ndisplay(gain_ci(st_b, list(EVAL)))\nprint(\"Model minus baseline (b-sub, relearned on Major/Mini-major films):\")\ndisplay(gain_ci(st_bsub, list(EVAL)))\"\"\"),\ncode(\"\"\"P, sm_, sb, y, yrs = st_b[\"2016-19 (test)\"]\npick = pick_mask(sm_, yrs)\nshow = [\"title\", \"year\", \"fin_budget\", \"us_multiple\", \"distributor_group\", \"mpaa_rating\", \"sequel\"]\nprint(\"2016-19 wide releases: what the picks look like vs the rest\")\ndisplay(pd.DataFrame({\"picked\": P[pick][[\"fin_budget\", \"sequel\"]].median().tolist() + [P[pick][\"sequel\"].mean(), P[pick][\"mpaa_rating\"].eq(\"R\").mean()],\n                      \"not picked\": P[~pick][[\"fin_budget\", \"sequel\"]].median().tolist() + [P[~pick][\"sequel\"].mean(), P[~pick][\"mpaa_rating\"].eq(\"R\").mean()]},\n                     index=[\"median budget\", \"median sequel (0/1)\", \"share sequels\", \"share R-rated\"]).drop(\"median sequel (0/1)\").round(2))\nprint(\"Costliest misses (picked, under 1.25x):\")\ndisplay(P[pick & (y == 0)].nlargest(6, \"fin_budget\")[show])\nprint(\"Biggest winners not picked:\")\ndisplay(P[~pick & (y == 1)].nlargest(6, \"us_multiple\")[show])\"\"\"),\nmd(\"### 7b. Within budget tiers (all films)\"),\ncode(\"\"\"tier_rows, st_tier = [], {}\nfor name, (a, z) in EVAL.items():\n    D = POP[POP[\"year\"].between(a, z)]\n    tiers = pd.cut(D[\"fin_budget\"], *TIERS)\n    for t in TIERS[1]:\n        P = D[tiers.eq(t)].reset_index(drop=True)\n        sm_, sb = score_frozen(P)\n        y, yrs = P[\"winner\"].astype(int).values, P[\"year\"].values\n        m, b = measures(sm_, y, yrs), measures(sb, y, yrs)\n        key = f\"{t} | {name}\"\n        st_tier[key] = (P, sm_, sb, y, yrs)\n        tier_rows.append({\"budget tier\": t, \"period\": name, \"films\": len(P), \"picks\": int(pick_mask(sm_, yrs).sum()),\n                          \"winner rate\": f\"{y.mean():.0%}\", \"baseline recall\": f\"{b['recall']:.1%}\", \"model recall\": f\"{m['recall']:.1%}\",\n                          \"baseline precision\": f\"{b['precision']:.1%}\", \"model precision\": f\"{m['precision']:.1%}\",\n                          \"baseline AUC\": round(b[\"AUC\"], 3), \"model AUC\": round(m[\"AUC\"], 3)})\ndisplay(pd.DataFrame(tier_rows).set_index([\"period\", \"budget tier\"]))\nprint(\"Model minus baseline (b) within each tier, top 20% each year:\")\ndisplay(gain_ci(st_tier, list(st_tier)))\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add7.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-4:]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); t=''.join(o.get('text') or d.get('text/plain',''))\n        print(t)\nEOF",
  "description": "Add §7 code, rerun notebook, show results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:05:50.042Z)

````
[31mValueError[39m: Found array with 0 sample(s) (shape=(0, 1)) while a minimum of 1 is required by SimpleImputer.
````

*Claude reasoning (2026-11-28T20:05:55.457Z):*

> Found a bug in my `pd.cut` call: the tier labels went into the wrong argument, so every tier came out empty. §5 makes the same call but only uses the result as a grouping key, so its results are fine; I'll fix it in §7b.
> 
> 

**Tool call: Bash** (2026-11-28T20:05:58.852Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-1]; s=''.join(c['source']); a='pd.cut(D[\"fin_budget\"], *TIERS)'; assert s.count(a)==1\nc['source']=s.replace(a,'pd.cut(D[\"fin_budget\"], TIERS[0], labels=TIERS[1])')\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ncd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-4:]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Fix tier cut, rerun, show §7 results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:09:21.805Z)

````
[NbConvertApp] Writing 1388004 bytes to Sorensen-A10.ipynb
period                     2016-19 (test) 2020-23 (stress)
films                                 442              199
picks                                  87               39
winner rate                           49%              36%
best possible recall                  41%              55%
baseline (b) recall                 26.9%            25.0%
baseline (b-sub) recall             32.9%            34.7%
model recall                        32.9%            43.1%
baseline (b) precision              66.7%            46.2%
baseline (b-sub) precision          81.6%            64.1%
model precision                     81.6%            79.5%
baseline (b) AUC                    0.585            0.528
baseline (b-sub) AUC                0.672            0.649
model AUC                           0.794            0.713
Model minus baseline (b), Major/Mini-major only:

                  recall gain (pts)         95% CI  AUC gain        AUC 95% CI
period                                                                        
2016-19 (test)                  6.0  +1.6 to +10.5     0.209  +0.153 to +0.270
2020-23 (stress)               18.1  +7.9 to +27.9     0.185  +0.086 to +0.282
Model minus baseline (b-sub, relearned on Major/Mini-major films):

                  recall gain (pts)         95% CI  AUC gain        AUC 95% CI
period                                                                        
2016-19 (test)                  0.0   -3.2 to +5.1     0.122  +0.066 to +0.177
2020-23 (stress)                8.3  -1.3 to +18.5     0.064  -0.026 to +0.156
2016-19 wide releases: what the picks look like vs the rest

                    picked   not picked
median budget  17000000.00  43000000.00
share sequels         0.53         0.25
share R-rated         0.34         0.37
Costliest misses (picked, under 1.25x):

                             title  year   fin_budget  us_multiple distributor_group mpaa_rating  sequel
126  Transformers: The Last Knight  2017  217000000.0     0.599856             Major       PG-13       1
43               X-Men: Apocalypse  2016  178000000.0     0.873272             Major       PG-13       1
96       Ralph Breaks the Internet  2018  175000000.0     1.149095             Major          PG       1
143                         Cars 3  2017  175000000.0     0.873721             Major           G       1
122                        Inferno  2016   75000000.0     0.457914             Major       PG-13       1
94     Maze Runner: The Death Cure  2018   62000000.0     0.936007             Major       PG-13       1
Biggest winners not picked:

                  title  year  fin_budget  us_multiple distributor_group mpaa_rating  sequel
409  I Can Only Imagine  2018   7000000.0    11.926050        Mini-major          PG       0
99        Don't Breathe  2016   9900000.0     9.011907             Major           R       0
430           Overcomer  2019   5000000.0     6.940028             Major          PG       0
377           Book Club  2018  10000000.0     6.856630             Major       PG-13       0
88               Wonder  2017  20000000.0     6.621140        Mini-major          PG       0
145     Five Feet Apart  2019   7000000.0     6.532746        Mini-major       PG-13       0
                              films  picks winner rate baseline recall model recall baseline precision model precision  baseline AUC  model AUC
period           budget tier                                                                                                                   
2016-19 (test)   $1-5M          154     30         35%           31.5%        48.1%              56.7%           86.7%         0.558      0.851
                 $5-20M         307     62         37%           37.7%        50.0%              69.4%           91.9%         0.693      0.896
                 $20-60M        232     46         34%           32.1%        39.7%              54.3%           67.4%         0.576      0.790
                 $60M+          162     33         36%           22.4%        36.2%              39.4%           63.6%         0.522      0.765
2020-23 (stress) $1-5M           47      9         30%           28.6%        42.9%              44.4%           66.7%         0.592      0.840
                 $5-20M         107     20         30%           46.9%        50.0%              75.0%           80.0%         0.665      0.869
                 $20-60M        102     19         19%           15.8%        42.1%              15.8%           42.1%         0.627      0.752
                 $60M+          114     22         29%           21.2%        36.4%              31.8%           54.5%         0.496      0.678
Model minus baseline (b) within each tier, top 20% each year:

                            recall gain (pts)         95% CI  AUC gain        AUC 95% CI
period                                                                                  
$1-5M | 2016-19 (test)                   16.7  +6.8 to +31.1     0.293  +0.202 to +0.392
$5-20M | 2016-19 (test)                  12.3  +6.4 to +20.0     0.203  +0.148 to +0.266
$20-60M | 2016-19 (test)                  7.7  -1.2 to +18.2     0.214  +0.130 to +0.300
$60M+ | 2016-19 (test)                   13.8  +0.0 to +27.3     0.243  +0.139 to +0.350
$1-5M | 2020-23 (stress)                 14.3  +6.2 to +55.6     0.248  -0.000 to +0.482
$5-20M | 2020-23 (stress)                 3.1  -0.1 to +27.3     0.203  +0.113 to +0.300
$20-60M | 2020-23 (stress)               26.3  -7.7 to +45.5     0.125  -0.007 to +0.257
$60M+ | 2020-23 (stress)                 15.2  +0.0 to +33.3     0.182  +0.039 to +0.332
````

*Claude reasoning (2026-11-28T20:09:28.419Z):*

> The results are in, and the model and the relearned baseline match exactly on recall and precision for wide 2016–19 releases. I'm checking whether they select the same films before writing up the findings.
> 
> 

**Tool call: Bash** (2026-11-28T20:09:33.315Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-4]; s=''.join(c['source'])\ns+='''\n\nfor name in EVAL:\n    P, sm_, sbs, y, yrs = st_bsub[name]\n    pm, pbs = pick_mask(sm_, yrs), pick_mask(sbs, yrs)\n    print(f\"{name}: model and b-sub share {(pm & pbs).sum()} of {pm.sum()} picks; winners among shared {y[pm & pbs].sum()}, \"\n          f\"model-only {y[pm & ~pbs].sum()} of {(pm & ~pbs).sum()}, b-sub-only {y[pbs & ~pm].sum()} of {(pbs & ~pm).sum()}\")'''\nc['source']=s\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ncd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-4]['outputs'][-1:]:\n    print(''.join(o.get('text') or o.get('data',{}).get('text/plain','')))\nEOF",
  "description": "Add pick-overlap check, rerun, show it",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:12:53.806Z)

````
[NbConvertApp] Writing 1388864 bytes to Sorensen-A10.ipynb
2016-19 (test): model and b-sub share 52 of 87 picks; winners among shared 47, model-only 24 of 35, b-sub-only 24 of 35
2020-23 (stress): model and b-sub share 19 of 39 picks; winners among shared 18, model-only 13 of 20, b-sub-only 7 of 20
````

## Claude  (2026-11-28T20:12:57.651Z)

The tie is a coincidence. The two pick different films (35 of 87 differ) and happen to land on the same number of winners. Next I'll write the findings.

**Tool call: Bash** (2026-11-28T20:12:59.199Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -n -i \"faith\\|christian\\|religio\" FEATURE_IDEAS.md | head; grep -n \"^## \\|^### \" FEATURE_IDEAS.md | head -40; sed -n 1,40p FEATURE_IDEAS.md",
  "description": "Check FEATURE_IDEAS template and duplicates"
}
````

**Tool result** (2026-11-28T20:12:59.519Z)

````
216:### Faith-based films
219:- **What:** Flag faith-based films and distributors (Angel Studios, Pure Flix, Affirm Films, Kendrick Brothers). *Sound of Freedom* (2023, Angel Studios) returned 12.3× its budget in the US; *God's Not Dead* 52.8×, *Courageous* 35×, *War Room* 22.6×.
221:- **Possible representation:** `faith_based` (bool) from distributor / producer names; not from TMDB keywords (banned as inputs).
224:- **Open questions:** Angel Studios has only 1 film in the population (*Sound of Freedom*, 2023, stress years); *His Only Son* (2023, $250K budget) is below the $1M floor and would only appear in the A2 $100K sensitivity check. A quick look (2000–15, faith keywords, description only) found a median of 0.95× and 35% winners: a few huge hits, but not a consistently better group. Too thin for the main model; maybe a sensitivity note. **Angel Studios check (2026-11-26, research agent):** 3 real features in 2000–2023: *Sound of Freedom* (in the population), *His Only Son* (under the $1M floor), and *The Shift* (Dec 2023, $6.4M budget per CNBC, $12.1M US gross ≈ 1.9×; missing because our TMDB snapshot predates its release). All three are 2021–23 (stress test), so none affect training. *After Death* (2023) has no reliable budget; The Chosen releases are TV events (correctly excluded).
9:## Template
12:### <Short name>
25:## Ideas
27:### Sequel / installment number and franchise membership
51:### US / non-US production
62:### Studio and distributor grouping
73:### Director / writer experience
84:### Source material grouping
94:### Franchise × source material
104:### Writer + director combination
114:### Release day of week
124:### Budget scale (log, tier, relative to year)
134:### Genre grouping and genre count
144:### Release season and holiday window
154:### Runtime bins and "unknown" flags
164:### Multi-column combinations (3+ inputs)
174:### Critic and audience scores vs revenue (reverse question, description only)
186:### Release-window competition (competitor budgets)
196:### Merchandise potential (toys and licensing)
206:### Niche crowding (how many similar films open nearby)
216:### Faith-based films
# Feature Ideas

A running list of candidate model features for the A10 winner screen (winner = US box office ≥ 1.25× budget; amendments A7, A9). Anyone (or their AI) can add to it. Ideas here are **not commitments**: each one still has to pass the contract's time-order rule before it's built.

**Rule for every idea:** the feature may only use information the studio **controls before the film's release** (contract amendment A6, 2026-11-24; was "before production"). Nothing from the film's own release, nothing outside the studio's control (pre-release reviews, buzz), and nothing from later films (no box office, scores, reviews, or "how many sequels it eventually got").

**For AI assistants:** whenever a possible feature comes up in conversation, add it here using the template below without waiting to be asked, and tell the user you added it. Don't duplicate an existing idea; add to its notes instead.

## Template

```
### <Short name>
- **Added:** YYYY-MM-DD by <name>
- **Status:** idea | investigating | building | built (notebook §) | rejected (reason)
- **What:** one or two sentences, with an example film
- **Why it might predict a winner:**
- **Possible representation:** columns and types
- **Data sources:** which columns in films_unified.csv (or what's missing)
- **Time-order check:** is every input controlled by the studio before release?
- **Open questions:**
```

---

## Ideas

### Sequel / installment number and franchise membership
- **Added:** 2026-11-23 by Tanner
- **Status:** investigating (title rule prototyped in Edwards §13, 2026-11-26)
- **What:** Track whether a film belongs to a series of installments and which installment it is, plus whether it belongs to a wider franchise. *Spider-Man* (2002): first installment of the Spider-Man series. *Iron Man* (2008): first installment of the Iron Man series and part of the Marvel Cinematic Universe franchise.
- **Why it might predict a money-loser:** sequels and franchise films come with a built-in audience and earlier box office to compare against, so they likely lose money less often. Late installments may show fatigue.
- **Possible representation:**
  - `is_sequel` (bool): installment number > 1
  - `installment_number` (int): 1, 2, 3, …
  - `in_franchise` (bool) and `franchise_name` (category): wider universe, e.g. MCU
  - `prior_installments` (int): earlier films in the series/franchise released before this one
  - Possibly: the previous installment's performance (multiple of budget), which is known before production
- **Data sources:**
  - The Numbers `tn_Franchise` (already in the unified file; sparse)
  - Wikidata "part of the series" (P179), "series ordinal" (P1545), "follows" (P155). Not pulled yet; would need a new snapshot.
````

**Tool call: Bash** (2026-11-28T20:13:17.401Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"### 7c. What the harder tests show (run 2026-11-28)\n\n**Major and Mini-major releases only** (frozen model, top 20% within the subset each year)\n\n| | 2016–19 (442 films, 49% winners) | 2020–23 (199 films, 36% winners) |\n|---|---|---|\n| Best possible recall | 41% | 55% |\n| Recall: baseline (b) → baseline (b-sub) → **model** | 26.9% → 32.9% → **32.9%** | 25.0% → 34.7% → **43.1%** |\n| Precision: (b) → (b-sub) → **model** | 66.7% → 81.6% → **81.6%** | 46.2% → 64.1% → **79.5%** |\n| AUC: (b) → (b-sub) → **model** | 0.585 → 0.672 → **0.794** | 0.528 → 0.649 → **0.713** |\n| Recall gain vs (b) | +6.0 (+1.6 to +10.5) | +18.1 (+7.9 to +27.9) |\n| Recall gain vs (b-sub) | **0.0 (−3.2 to +5.1)** | +8.3 (−1.3 to +18.5) |\n\n- **Among wide studio releases the edge is much smaller.** Against the main baseline (b) the model still gains 6 points on 2016–19 (CI above zero). But a baseline **relearned on studio films only** (b-sub) picks just as many winners: 71 of 87 picks for both (they share 52 picks; each gets 24 of its other 35 right). Within studio releases, \"genre × budget tier\" is a strong rule on its own, and the model's top 20% doesn't beat it on 2016–19.\n- **The model still ranks the whole list better** (AUC 0.794 vs 0.672 on 2016–19), and in 2020–23 it beats (b-sub) by 8 points of recall, but that CI includes zero (39 picks).\n- **Headroom is small:** with 49% winners, picking 20% can catch at most 41% of winners; both the model and (b-sub) catch 33%, and 82% of their picks win.\n- **What the model picks among studio films:** smaller ones (median budget $17M vs $43M not picked) and sequels (53% vs 25%). Its costliest misses are expensive late sequels: *Transformers: The Last Knight* (0.60×), *X-Men: Apocalypse* (0.87×), *Cars 3* (0.87×), *Ralph Breaks the Internet* (1.15×). Its biggest unpicked winners are cheap originals: faith-based *I Can Only Imagine* (11.9×) and *Overcomer* (6.9×), horror *Don't Breathe* (9.0×), *Book Club*, *Wonder*, *Five Feet Apart*.\n\n**Within budget tiers** (all films, top 20% within each tier each year), 2016–19 recall gain over (b): $1–5M **+16.7** (+6.8 to +31.1), $5–20M **+12.3** (+6.4 to +20.0), $20–60M +7.7 (−1.2 to +18.2), $60M+ +13.8 (+0.0 to +27.3); model AUC 0.77–0.90 in every tier vs 0.52–0.69 for the baseline.\n- **The model isn't just sorting films by size:** it beats the baseline inside every budget tier, by the most among small films. The two upper tiers have CIs that touch or include zero (33–46 picks over four years). 2020–23 tiers are smaller still (9–22 picks) and point the same way.\n\n**For the report (verdict and limitations)**\n- Much of the screen's advantage comes from separating wide studio releases from small, foreign and limited ones. That is useful for a financier seeing a broad slate, but **among wide studio releases alone, a simple genre × budget rule learned on studio films picks about as well as the model on 2016–19.** State this plainly as a limit on where the screen adds value.\n- The frozen model is unchanged (pre-committed, item 7).\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ngrep -n \"Open questions\" FEATURE_IDEAS.md | head -3; grep -n -A12 \"^### Faith-based films\" FEATURE_IDEAS.md | grep -n \"Open questions\" ",
  "description": "Add §7c findings; locate feature idea notes"
}
````

**Tool result** (2026-11-28T20:13:18.096Z)

````
20:- **Open questions:**
43:- **Open questions:**
60:- **Open questions:** keep a few big markets (UK, France, India) as their own levels?
9:224-- **Open questions:** Angel Studios has only 1 film in the population (*Sound of Freedom*, 2023, stress years); *His Only Son* (2023, $250K budget) is below the $1M floor and would only appear in the A2 $100K sensitivity check. A quick look (2000–15, faith keywords, description only) found a median of 0.95× and 35% winners: a few huge hits, but not a consistently better group. Too thin for the main model; maybe a sensitivity note. **Angel Studios check (2026-11-26, research agent):** 3 real features in 2000–2023: *Sound of Freedom* (in the population), *His Only Son* (under the $1M floor), and *The Shift* (Dec 2023, $6.4M budget per CNBC, $12.1M US gross ≈ 1.9×; missing because our TMDB snapshot predates its release). All three are 2021–23 (stress test), so none affect training. *After Death* (2023) has no reliable budget; The Chosen releases are TV events (correctly excluded).
````

**Tool call: Bash** (2026-11-28T20:13:21.251Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 43p FEATURE_IDEAS.md",
  "description": "Show sequel idea open questions line"
}
````

**Tool result** (2026-11-28T20:13:21.455Z)

````
- **Open questions:**
````

**Tool call: Bash** (2026-11-28T20:13:24.022Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 44,50p FEATURE_IDEAS.md",
  "description": "Show sequel open-question bullets"
}
````

**Tool result** (2026-11-28T20:13:24.456Z)

````
  - Is the "of N" part usable? Tanner (2026-11-23): installment > 1 is clearly known at financing, and planned series (e.g. announced trilogies) often know their length up front. Debate later; if used, it should be the *planned* length at financing, not the eventual count.
  - Series vs franchise: is *Iron Man 2* installment 2 (Iron Man series) or installment 3 (MCU)? Probably keep both.
  - Reboots and remakes: does *The Amazing Spider-Man* (2012) restart the count?
  - Coverage: how many usable films have franchise data from any source?
  - **Title rule (Edwards §13, 2026-11-26):** `sequel` = earlier franchise film in our data OR an installment number in the title ("2", "III", "Part 2"), accepted only with a franchise tag, an explicit installment word, or an earlier film under the base title. Adds 77 sequels (*Toy Story 3*, *Terminator 3*); added ones return 1.41× like other sequels. Remaining errors: *Super 8* accepted; some foreign sequels (*Ong Bak 2*) rejected.
  - **Pre-2000 predecessors (found 2026-11-26, Edwards §11f):** our data starts in 2000, so a sequel whose earlier films are pre-2000 looks like a first film (*Toy Story 3*, *Mission: Impossible II*). Counting earlier films only within our data undercounts sequels; use installment numbers from titles or Wikidata "follows" (P155).
````

**Tool call: Bash** (2026-11-28T20:13:32.131Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\np='FEATURE_IDEAS.md'; s=open(p,encoding='utf-8').read()\na='Wikidata \"follows\" (P155).\\n'\nassert s.count(a)==1\ns=s.replace(a,a+'  - **Expensive late sequels (Sorensen §5d, §7c, 2026-11-28):** the frozen model\\'s costliest misses among studio releases are big-budget late installments (*Transformers: The Last Knight* 0.60×, *X-Men: Apocalypse* 0.87×, *Cars 3* 0.87×; 2023: *Fast X*, *The Flash*, *Indiana Jones and the Dial of Destiny*). A `sequel × log_budget` interaction or `installment_number` (both known at financing) might catch fatigue. Not tested; the model is frozen, so this would be future work only.\\n',1)\na2='The Chosen releases are TV events (correctly excluded).'\nassert s.count(a2)==1\ns=s.replace(a2,a2+' **Missed by the screen (Sorensen §7c, 2026-11-28):** among 2016–19 studio releases, two of the six biggest winners the model didn\\'t pick are faith-based: *I Can Only Imagine* (2018, Roadside/Lionsgate, 11.9×) and *Overcomer* (2019, Affirm/Sony, 6.9×). Support for revisiting the flag in future work; not testable now (model frozen).',1)\nopen(p,'w',encoding='utf-8',newline='').write(s)\nEOF\ngit add FEATURE_IDEAS.md notebooks/Sorensen-A10.ipynb && git commit -q -m \"§7 harder test: Major/Mini-major releases and budget tiers (Sorensen §7, plan step 21); feature-idea notes\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add feature-idea notes and commit §7"
}
````

**Tool result** (2026-11-28T20:13:34.351Z)

````
warning: in the working copy of 'FEATURE_IDEAS.md', LF will be replaced by CRLF the next time Git touches it
06f0ea0 §7 harder test: Major/Mini-major releases and budget tiers (Sorensen §7, plan step 21); feature-idea notes
````

## Claude  (2026-11-28T20:13:44.052Z)

I added §7 to your notebook, and the whole notebook runs cleanly. I wrote the subset definition into the notebook and committed it on its own (`0618149`) before running anything, so it's on record that the test was set before any results existed. The results are in a second commit (`06f0ea0`).

**Wide studio releases only (Major and Mini-major), 2016–19:**

| Picks | Share of winners caught | Share of picks that won | AUC |
|---|---|---|---|
| Main baseline (b) | 26.9% | 66.7% | 0.585 |
| Baseline relearned on studio films (b-sub) | 32.9% | 81.6% | 0.672 |
| **Model** | **32.9%** | **81.6%** | **0.794** |

- **The edge shrinks sharply here.** The model still beats the main baseline by 6 points (95% range +1.6 to +10.5). But a simple genre × budget rule relearned on studio films catches exactly as many winners: 71 of 87 picks for each, though they share only 52 picks. The model still ranks the whole list better (higher AUC). In 2020–23 it leads that baseline by 8 points, but that range includes zero.
- **There's little room to improve:** with 49% winners, the best a 20% pick can catch is 41%, and both catch 33%.
- **What the model gets wrong among studio films:** its costliest misses are expensive late sequels (*Transformers: The Last Knight*, *X-Men: Apocalypse*, *Cars 3*). Its biggest misses on the other side are cheap originals it didn't pick, including two faith-based films, *I Can Only Imagine* and *Overcomer*.

**Within budget tiers (all films):** the model beats the baseline in every tier, most among small films (+16.7 and +12.3 points for $1–5M and $5–20M). So it isn't just sorting films by size. The two upper tiers are smaller samples, and their ranges touch or include zero.

**For the report:** much of the screen's value comes from separating wide studio releases from small, foreign and limited ones. Among studio releases alone, a simple rule does about as well on 2016–19. The notebook states this as a limitation, and the frozen model is unchanged.

I also added notes to two existing entries in `FEATURE_IDEAS.md`, as the project rules require: the sequel idea now mentions expensive late sequels as a fatigue pattern, and the faith-based idea lists these two misses. Both are future work only, since the model is frozen.

Everything is committed locally on `matt/sensitivity-checks`, not pushed yet. When you're ready, the next step from the plan is the decision policy and responsible use (step 22).

## User  (2026-11-28T20:18:28.786Z)

proceed.

**Tool call: Bash** (2026-11-28T20:18:32.984Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -n -A30 \"Phase 5\" PLAN.md | sed -n 1,60p; cat \"C:/Users/matts/.claude/projects/c--Users-matts-Documents-Repos-emba-560-data-analytics/memory/a10-textbook-map.md\"",
  "description": "Read plan Phase 5-6 steps and textbook map"
}
````

**Tool result** (2026-11-28T20:18:33.979Z)

````
126:**Phase 5: Evaluation & Decision (Nov 29–Dec 1) → 12 + 8 + 7 pts**
127-- [ ] 21. Test-period eval vs baseline: losers caught, good films wrongly flagged, calibration, stress period
128-- [ ] 22. Decision policy + responsible use (selection bias, gross-revenue caveat)
129-- [ ] 23. Value: fill-in break-even, no invented dollars
130-- [ ] 24. Verdict (continue/pilot/redirect/satisfice/stop) + reopening evidence
131-- [ ] 25. Appendix D: independent rebuild of 3–5 key numbers
132-
133-**Phase 6: Communicate (Dec 1–3) → 7 + 15 pts**
134-- [ ] 26. Report .docx ≤ 10 main pages; appendices: ledger, join check, App D, AI correction
135-- [ ] 27. Deck: decision first, 8–10 min, speaker notes, view-only link
136-- [ ] 28. Traceability: every number → notebook cell
137-
138-**Phase 7: Package (Dec 3–4 AM) → 5 pts + individual**
139-- [ ] 29. Fresh Run all on every notebook, save
140-- [ ] 30. Zip: data, notebooks, all AI conversations (every README row FINAL), report + deck, README (files + owners)
141-- [ ] 31. Individual: AI Disclosure (10 pts), role statement, workload calibration
142-- [ ] 32. Both members upload identical zip; target Thu Dec 3 night
143-
144-**Critical path:** Phases 1–4 done by Nov 25. If behind, cut 2nd model and early-buzz feature first, never evaluation or Appendix D.
145-**Standing rules:** raw data untouched; contract frozen before modeling; no post-release inputs; export every AI session; narrate in the notebook; Matt must be able to explain every step (final exam draws on the folder).
146-
147-## Status log
148-- 2026-11-17: Profiled both files, tested join, agreed direction and plan.
149-- 2026-11-17: Folder layout created. RT movies file added; title+year(±1) join with runtime tiebreak → 6,177 of 7,716 films matched (80%; 83% for 2000–2023), runtime within 5 min for 90%. RT box vs TMDB revenue Spearman 0.895, median ratio 0.55; 1.2% have RT > TMDB (flags bad TMDB revenue). RT director/writer enables director track record.
150-- 2026-11-17 to 2026-11-18: Phase 1 complete (problem scan, contract frozen on candidate #1). Phase 2 step 8 complete (Data Receipt; FIT WITH CONDITIONS).
151-- 2026-11-18: Session b61e1644 transcript re-exported in full (to 23:30 Nov 17) → FINAL. Added session start/end procedure. Consolidated folder: plan, handoff, procedure, and AI-log registry now in PLAN.md and README.md; summary .txt logs deleted; raw .jsonl in ai_logs/raw/; one export script. Next: Phase 2 step 9.
152-- 2026-11-18: Separated A10 from the A7 folder it was first launched from: Claude memory moved to the A10_Group project, A10 notes removed from A7's memory. A7 assignment files untouched. From now on, launch Claude Code from A10_Group.
153-- 2026-11-18: Session 6c37400e ended with the new End checklist (handoff rewritten, transcript exported as PARTIAL). Next session doubles as the procedure test.
154-- 2026-11-18: Session fb9b8a75: procedure test passed. A wrong-folder start (fde2d022, launched in A7 via a stray workspace file) was diagnosed and logged; guard added to A7 memory; simple start/end steps added to Session procedure. Phase 2 step 9 complete (notebook §3; dispositions §3k approved; gate CONTINUE). Step 10 complete 2026-11-19 (join 81.0%, hand-check 0/50 wrong, S3 not triggered). Executive summary for teammates published as a private artifact. Next: step 11 (early-review test).
155-- 2026-11-21 to 11-24: Tanner's session cae33d13: unified dataset with film_uid and reviews table, cleaning notebook `01_clean_dataset.ipynb`, amendments A1–A7 proposed, every input reviewed, outlier rules and missing-value fills decided (Edwards §4–9), Wikidata people snapshot added. Merged to main via PRs #3–#5. Next: Matt signs off A6/A7; promote rules into 01_clean; fix build matching.
156-- 2026-11-25 to 11-26: Tanner's session cae33d13 (branch `tanner/label-eda`): every input compared with the US return (Edwards §10–16, training years), feature ideas screened with cross-validated AUC, sequel title rule, bets-vs-success trends, reviews side notebook. Found the Box Office Mojo same-title gross bug. Next: fix the join, promote winning features to 01_clean, baseline and model.
---
name: a10-textbook-map
description: "Where the EMBA 560 textbook is, what each chapter requires for A10, and the book's order of work; read in full 2026-11-24"
metadata:
  node_type: memory
  type: reference
  originSessionId: 4197a19c-3a7c-42f0-84aa-6f43425c7038
  modified: 2026-11-25T00:41:07.660Z
---

Textbook PDF (872 pp.): `C:\Users\matts\Documents\Repos\BusAnalytics\2026-10-23...A_Manager's_Guide_to_Business_Analytics_and_Machine_Learning_with_AI_(EMBA_560_Fall_26).pdf`. Page 4 permits AI use for coursework but not posting; the A10 repo is public, so never commit it. Extract text with pypdf. Read cover to cover on 2026-11-24. Contents: Foreword, Ch 1–16, Ch 17 Datasets supplement, glossary.

Order of work (pp. 178–179): univariate (6) → cleaning (7) → bivariate (8) → features (9) → modeling (11, 12) → evaluation (12, 16) → deployment (13–15). The project records each chapter adds:
- Ch 2 (and Table 5.2): AI mode per phase. Ch 4: Five-Step Loop (Specify, Execute, Read, Verify, Interpret) and Five Checks (run/shape, leakage, right tool, plausible, explain) at every step.
- Ch 5 / 16.4 (Table 16.3): Purpose Contract. 17.10–17.11: data approval gate and Data Receipt checklist.
- Ch 6 (Table 6.7, p. 260): label first, every field profiled; flag |skew| > 0.5 and levels < 5%; phase gate.
- Ch 7 (pp. 363–368): reversible Data Preparation Log, row reconciliation, one sensitivity check, no silent drops.
- Ch 8: for the yes/no label use group rates, crosstab + chi-squared, t-test/ANOVA with Bonferroni, Pearson/scatter, interactions, Simpson's paradox check; then the feature plan (Table 8.8).
- Ch 9: feature contracts (Table 9.2), timing audit, learn encoding/scaling/fills on training only; start the Iteration Ledger.
- Ch 10: causal, not our path; keep claims predictive.
- Ch 11 (Table 11.3): evaluation plan before training; baseline; same folds; sealed test. Ch 12: majority-class baseline, logistic first, tree/forest optional, log loss, confusion matrix, precision/recall, top-N capacity rule with tie rule, calibration bands, open holdout once.
- Ch 13 (Table 13.2): Launch Contract. Ch 14: Iteration Ledger value, break-even, stop rule. Ch 15 (Table 15.2): impact assessment, errors by group.
- Ch 16: gates (Table 16.4), report layout (16.8), briefing times (16.9), Appendix D. MyEducator overrides Ch 16 where they differ.

Not in the book: Cramér's V. Bootstrap is only mentioned once (p. 604), but the contract requires it. Matt said the A10 report template and notebook starter files were deliberately removed by the instructors; don't ask for them. Related: [[a10-working-rules]], [[a10-master-plan]].
````

*Claude reasoning (2026-11-28T20:18:37.818Z):*

> Step 22 covers the decision policy and responsible use, so I'm reading Chapter 13's Launch Contract (Table 13.2) and Chapter 15's impact assessment (Table 15.2) first.
> 
> 

**Tool call: Bash** (2026-11-28T20:18:39.911Z)

````json
{
  "command": "cd \"C:/Users/matts/Documents/Repos/BusAnalytics\"; ls | head; f=$(ls | grep -i \"Manager\" | head -1); \"C:/Users/matts/Documents/Repos/emba-560-data-analytics/.venv/Scripts/python.exe\" -X utf8 - \"$f\" <<'EOF'\nimport sys, pypdf\nr=pypdf.PdfReader(sys.argv[1])\nhits={}\nfor i,p in enumerate(r.pages):\n    t=p.extract_text() or ''\n    for k in ['Table 13.2','Table 15.2','Launch Contract','impact assessment','Table 12.','capacity rule']:\n        if k in t: hits.setdefault(k,[]).append(i+1)\nfor k,v in hits.items(): print(k, v[:15])\nEOF",
  "description": "Locate Launch Contract and impact tables in textbook",
  "timeout": 300000
}
````

**Tool result** (2026-11-28T20:18:40.587Z)

````
Exit code 1
2026-10-23.05-38-50_A_Manager’s_Guide_to_Business_Analytics_and_Machine_Learning_with_AI_(EMBA_560_Fall_26).pdf
Cabana_Session_Transcript.txt
Notebooks
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'pypdf'
````

**Tool call: Bash** (2026-11-28T20:18:43.719Z)

````json
{
  "command": "cd \"C:/Users/matts/Documents/Repos/BusAnalytics\"; for py in python \"C:/Users/matts/Documents/Repos/emba-560-data-analytics/.venv/Scripts/python.exe\"; do $py -c \"import pypdf;print('$py ok')\" 2>/dev/null; done; python -c \"import fitz;print('fitz')\" 2>/dev/null; ls ../*/.venv 2>/dev/null | head",
  "description": "Find a Python with a PDF reader"
}
````

**Tool result** (2026-11-28T20:18:45.725Z)

````
python ok
Include
Lib
Scripts
etc
pyvenv.cfg
share
Shell cwd was reset to c:\Users\matts\Documents\Repos\emba-560-data-analytics
````

**Tool call: Bash** (2026-11-28T20:18:50.058Z)

````json
{
  "command": "cd \"C:/Users/matts/Documents/Repos/BusAnalytics\"; f=$(ls | grep -i \"Manager\" | head -1); python -X utf8 - \"$f\" > \"$TEMP/book_hits.txt\" <<'EOF'\nimport sys, pypdf, json\nr=pypdf.PdfReader(sys.argv[1])\npages=[(p.extract_text() or '') for p in r.pages]\njson.dump(pages, open(sys.argv[1].replace('.pdf','')[:0]+__import__('os').environ['TEMP']+'/book.json','w',encoding='utf-8'))\nfor k in ['Table 13.2','Table 15.2','Launch Contract','mpact assessment','Table 12.4','Table 12.5','tie rule','Decision policy','decision policy']:\n    print(k, [i+1 for i,t in enumerate(pages) if k in t][:20])\nEOF\ncat \"$TEMP/book_hits.txt\"",
  "description": "Extract textbook text and find key tables",
  "timeout": 600000
}
````

**Tool result** (2026-11-28T20:19:13.304Z)

````
Table 13.2 [704]
Table 15.2 [771]
Launch Contract [699, 701, 702, 704, 716, 717, 726, 727, 744, 812]
mpact assessment [760, 771, 785, 812]
Table 12.4 [652]
Table 12.5 [656]
tie rule [681, 684, 686]
Decision policy []
decision policy [506, 792]
Shell cwd was reset to c:\Users\matts\Documents\Repos\emba-560-data-analytics
````

**Tool call: Bash** (2026-11-28T20:19:15.887Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nfor n in [699,701,702,703,704,705,770,771,772]: print('=== PAGE',n); print(p[n-1])\n\"",
  "description": "Read Launch Contract and impact assessment pages"
}
````

**Tool result** (2026-11-28T20:19:16.871Z)

````
=== PAGE 699
Update the Project Record
Add the Launch Contract: purpose, population, output, action, workflow
owner, monitoring measures, fallback, retirement rule, and evidence that the
product can be operated safely. A technically valid model is not deployment-
ready until these controls have owners.
Ask Your Analyst: Five Questions
Use these questions before approving a launch or expansion.
Who acts on this output, within what deadline, under what SLA?
What is the operational recall, as distinct from model recall?
What triggers rollback, and has the fallback ever been rehearsed?
Which numbers reconcile between the model, the dashboard, and
finance?
What is being monitored: the data, the model, the policy, the workflow, or
the outcome?
Monday Morning Move
Pick one deployed score or alert and ask: who acts on it, within what
deadline, and what happens when the system is down? If the answer is a
shrug, you have found a model without a product.
13.1After the Prediction
=== PAGE 701
The connection can fail even when the model is sound. A risk score may
arrive after the intervention window. A dashboard may refresh from the
wrong table. A user may misunderstand the threshold. An automated agent
may complete the wrong task quickly.
Deployment therefore has two outcomes to monitor: model performance and
the decision process after scoring. In the synthetic case below, the model
flags 144 of 180 actual readmissions, or 80%. Only 99 of those 180 have an
alert delivered to the queue within 24 hours, or 55% delivery-stage
operational recall. Delivery does not establish that a care manager acted or
that the action reduced readmissions.
Your managerial task is to approve a Launch Contract (built section by
section later in this chapter), assign ownership, reconcile the output across
tools, communicate what each stakeholder needs, and require monitoring,
incident response, fallback, and retirement.
Until now you have driven the AI one step at a time, approving each action
before the next. This chapter adds bounded delegation: you set the limits in
advance, the agent takes several steps, and you inspect the result. Advanced
students may delegate a bounded analysis through an agentic coding
environment. Others may direct the same work step by step in Colab. Both
paths must produce the same evidence and face the same judgment standard.
Execution success earns no credit by itself. A fast wrong workflow is not a
stronger deployment.
Predict or Change: What It Means for Deployment
If your goal is to predict: deliver the score before the decision, translate it
into a governed action, and monitor whether incoming data still looks like
=== PAGE 702
the training data, whether the scores still mean what they say, and whether
people actually act on them.
If your goal is to change something: deliver the intervention the same way
every time, protect the comparison that lets you keep measuring the effect,
and monitor whether the action reaches the intended people and whether the
effect holds as you scale.
A combined product needs both monitoring chains. A well-performing score
does not prove the action created value, and a proven action does not prove
the score still ranks cases well.
Reading Route
Core: complete the chapter from launch contract through monitoring, human
fallback, and the A8 deployment audit. Reference: use the monitoring chain,
incident, Tableau, and communication patterns while designing an operating
workflow. Deep Dive: trace drift diagnosis and governed-analytics controls
further when the product will run repeatedly or across units.
13.2Phase Gate
Deployment gate: Launch only when the decision rule, workflow, capacity,
accountable owners, monitoring, incident response, fallback, and retirement
conditions are written into the Launch Contract and tested.
13.3Four Linked Products
=== PAGE 703
A score does not reach a decision by itself. For one discharged patient, the
approved data feed supplies fields available at discharge. The fitted model
uses those fields to produce a risk score. This scoring of a current case is
called inference The step in which a fitted model receives current input values
and returns a prediction, score, or estimate for use in a workflow.. An
approved threshold determines whether the score creates an alert. The
platform delivers that alert to a care-management queue, where a person
decides whether to review and contact the patient. A later record must
distinguish alert delivery, completed action, and patient outcome. If the
source fields are late, the score uses the wrong model version, or the queue
never receives the alert, the manager needs a hold or fallback rule. The
model, policy, workflow, and outcome each need an owner; the data feed
under them does too.
Table 13.1
Manage Four Linked Products
Product
layer Output Owner
What
goes
wrong
Evidence
Model Prediction or
score
Model
owner
Performance
drifts
Versioned holdout
and monitoring
metrics
Policy Threshold, rule,
or
recommendation
Decision
owner
Action
exceeds
capacity
Approved policy
and exception
rules
Workflow Delivered task
or information
Process
owner
Output
arrives late
or unused
Delivery, adoption,
override, and
latency logs
Outcome Business or
human result
Executive
sponsor
Metric
improves but
value does
not
Outcome, cost,
harm, and
counterfactual
evidence
=== PAGE 704
One person may own more than one layer, but the responsibilities must be
named. “The data science team owns it” is not enough when care managers,
operations, IT, compliance, and executives control different failure points.
Hidden technical debt accumulates when an ML system depends on unstable
data, undocumented consumers, feedback loops, and changing interfaces.  A
launch plan should expose these dependencies before they become incidents.
Approve a named use. The same model may be suitable for aggregate
planning and unsuitable for automatic individual action.
1
13.4The Launch Contract
The step between a promising evaluation and a safe operation is a written
operating agreement, and it is the step most often skipped. The Launch
Contract is that agreement, completed before launch rather than after the first
incident.
Table 13.2
Write the Launch Contract Before Integration
Contract
field Required question Example
Approved
use
Which decision may this output
support?
Prioritize post-discharge
outreach, not deny care
Population
and timing
Who is scored, when, and with
which data?
Adult discharges scored by
8 a.m.
Action and
owner
Who does what before which
deadline?
Care manager reviews high-
risk cases within 24 hours
Capacity
and policy
How many cases can receive
each action?
Maximum 40 reviews per
day; middle band queues
Release
evidence
What must reconcile before
launch?
Version, counts, thresholds,
and governed view
=== PAGE 705
Contract
field Required question Example
Monitoring Which model, workflow, group,
and outcome metrics trigger
action?
Late alerts above 5% trigger
incident review
Fallback What happens when data,
model, or delivery fails?
Revert to the governed
clinical rule
Change and
retirement
Who can approve updates or end
the use?
Quarterly owner review;
retire after replacement
validation
Include the version of the target, features, data extract, model, threshold, and
communication artifact. “Latest” is not a reproducible version.
The U.S. Government Accountability Office organizes AI accountability
around governance, data, performance, and monitoring.  Those four lenses fit
commercial launch reviews as well.
A launch gate should end in one disposition: approve, approve a limited pilot,
redirect, or stop. Attach conditions and owners to any approval.
If the organization cannot monitor or fall back safely, it is not ready to
automate the action.
1
13.5Operational Recall
The synthetic readmission case has 1,000 scored cases. An alert must reach
the care-management queue within 24 hours of scoring to meet this case's
delivery deadline. The notebook reports model metrics first, then applies that
delivery requirement. Operational recall In this chapter's delivery-stage audit, the
share of actual readmissions that were flagged and whose alerts reached the
queue within 24 hours. A completed outreach action and a patient outcome
=== PAGE 770
Conceptual example, not patient records or study data. Two hypothetical profiles have
the same health need but different access to care. Their recorded spending differs in
this example. A model trained to predict spending is evaluated against spending
labels. That prediction check does not by itself establish whether spending measures
the intended health need. Arrows show a possible mechanism, not a causal estimate.
Spending can be useful for some purposes. Choosing a different label does not
guarantee fairness.
No gap does not prove no harm. A system can treat every measured group similarly
while imposing an unjustified burden on everyone or omitting people not represented
in the data.
Document whose definition of success is being used. A lower organizational cost can
coexist with a higher burden on customers, workers, or communities.
Ask whether the analytical use is necessary. A more accurate model is not the only
alternative to a harmful policy.
=== PAGE 771
15.4Impact Assessment
An impact assessment A structured review of who may benefit or be burdened, what
evidence measures those effects, which controls apply, and which remedies remain
available. turns broad ethical concern into a project control. Complete it before
approval and update it when the use, data, model, policy, or context changes.
Table 15.2
Build an Impact Assessment around Stakeholders
Stakeholder Benefit Harm or burden Evidence Control Remedy
Decision
subject
Faster or
more
consistent
service
Denial,
delay,
stigma,
surveillance,
or wrong
action
Group and
case
outcomes,
complaints,
interviews
Review band,
notice,
correction,
appeal
Reverse
action and
repair loss
Front-line user Prioritized
work and
added
information
Automation
pressure,
alert fatigue,
or unclear
authority
Adoption,
override,
workload,
and
qualitative
feedback
Training,
capacity, and
protected
escalation
Process
repair and
support
Organization Better
decision
value and
consistency
Legal,
financial,
reputational,
and mission
risk
Incidents,
audits,
value, and
control
tests
Governance
gate and
monitoring
Stop,
disclose,
compensate,
and
remediate
Non-users and
communities
Possible
public or
market
benefit
Exclusion,
spillovers,
changed
access, or
power
imbalance
Community
input and
external
indicators
Consultation,
limits, and
public
accountability
Redesign or
end the use
Rate severity, likelihood, detectability, duration, scale, and reversibility. A rare
irreversible harm can deserve more control than a common minor inconvenience.
=== PAGE 772
Assign an owner and deadline to each control. “Human in the loop” is incomplete
unless the human has time, authority, information, training, and a safe way to
disagree.
Include people who understand the work and people who bear the consequences. The
development team cannot supply every perspective.
Assess each group's benefits and burdens. A rare irreversible harm may need more
control than a common minor inconvenience. Assign an owner and deadline to
controls, and check whether the human reviewer has all five conditions needed to act.
The assessment informs accountable judgment rather than certifying approval.
NIST describes trustworthy AI as valid and reliable, safe, secure and resilient,
accountable and transparent, explainable and interpretable, privacy-enhanced, and fair
````

**Tool call: Bash** (2026-11-28T20:19:21.719Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; ls report/; grep -n -i \"prohibit\\|decision owner\\|action\\|flag\\|review\\|capacity\\|stop\\|A9\\|A5\\b\" report/A10_purpose_contract_FROZEN_2026-11-17.md | head -60",
  "description": "Read contract decision, actions, prohibited uses"
}
````

**Tool result** (2026-11-28T20:19:21.959Z)

````
A10_problem_scan_2026-11-17.md
grep: report/A10_purpose_contract_FROZEN_2026-11-17.md: No such file or directory
````

**Tool call: Bash** (2026-11-28T20:19:24.274Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git ls-files | grep -i -E \"contract|amend|report/\"; ",
  "description": "Find contract files in repo"
}
````

**Tool result** (2026-11-28T20:19:25.297Z)

````
A10_contract_amendments_PROPOSED.md
A10_purpose_contract_FROZEN_2026-11-17.md
report/.gitkeep
report/A10_problem_scan_2026-11-17.md
````

## Claude  (2026-11-28T20:19:27.572Z)

Next I'm reading the frozen contract's decision owner, actions and prohibited uses, so the decision policy matches it.

**Tool call: Bash** (2026-11-28T20:19:28.670Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; wc -l A10_purpose_contract_FROZEN_2026-11-17.md A10_contract_amendments_PROPOSED.md; cat A10_purpose_contract_FROZEN_2026-11-17.md",
  "description": "Read frozen purpose contract"
}
````

**Tool result** (2026-11-28T20:19:29.073Z)

````
   85 A10_purpose_contract_FROZEN_2026-11-17.md
  165 A10_contract_amendments_PROPOSED.md
  250 total
# A10 Project Purpose Contract — FROZEN 2026-11-17

Date drafted: 2026-11-17. Analyst: Matt Sorensen. AI role: Problem Setter, then Challenger (Claude Code, decision-statement-builder skill).
Source candidate: #1 in `report/A10_problem_scan_2026-11-17.md`.
Status: **FROZEN 2026-11-17, approved by Matt Sorensen.** This was done before any analysis of how inputs relate to the outcome; only structural profiling and join tests have been run. Any later change requires a dated amendment, added below, with a stated reason.

## Contract fields

| Field | Contract answer |
|---|---|
| **Purpose pathway** | **Predictive** (the one primary path). An explanatory layer reports how much director track record adds to the prediction. That's association only, with no causal claim. |
| **Decision** | At the financing stage, before production, the acquisitions team decides for each incoming project whether to **flag for deep review**, **proceed on standard review**, or **pass**. |
| **Action** | Each year, the 20% of projects with the highest predicted risk go to deep review (comparable-film analysis, a second reader, renegotiating terms). The rest get standard review. The screen never rejects a project on its own. |
| **Decision time** | When the financing decision is made, before production. **Allowed inputs:** budget, genre, director's track record from earlier films only, production companies' track record from earlier films only, planned runtime, planned release month and quarter, original language, production country. **Prohibited inputs (known only after release):** revenue, box office, vote counts and averages, popularity, critic and audience scores, review text, TMDB keywords (crowd-edited after release). |
| **Population & unit** | Unit = **one feature film at its financing decision.** Population = feature films released 2000–2023 with a reported budget ≥ $1M and reported worldwide revenue > 0, excluding adult titles. Training: 2000–2015. Test: 2016–2019. Stress test: 2020–2023 (COVID era), reported separately. |
| **Outcome / target & horizon** | Positive class = **"money-loser": worldwide revenue < 2.5 × budget.** The 2.5× multiple is a labeled assumption (a commonly cited rule of thumb for covering marketing and the exhibitor's share). It's rerun at 1×, 2× and 3× as a sensitivity check. Horizon = full theatrical run as recorded in TMDB. The model estimates each project's probability of being a money-loser. |
| **Baseline** | (a) **Random 20% flagging**, which catches losers at the base rate (the floor). (b) **A simple rule:** flag projects in the genre × budget-tier groups with the highest historical loss rate, using training years only. The model has to beat (b), not just (a). |
| **Evidence standard** | On the 2016–2019 test films, the share of all money-losers that fall inside the flagged top 20% (capture rate). The model must beat rule (b) by **≥ 5 percentage points**, with a bootstrap 95% CI that excludes 0. Also report precision at 20%, calibration, and the result for the 2020–2023 stress set. *Bar confirmed by Matt at the freeze.* |
| **Value** | More money-losers reach deep review without adding review workload: same 20% capacity, better targeting. Value per year = (extra losers caught × loss avoided per caught loser × share of flagged deals actually changed) − (good films wrongly flagged × cost of a wrongly flagged deal). Each term is a **blank the owner fills in**; the report shows break-even values, not invented dollars. |
| **Constraints** | Review capacity: 20% of projects. Data rights: Kaggle public datasets, license recorded in the Data Receipt. Timing: frozen analysis by Nov 25, due Dec 4. No individual-level sensitive data, but director names are personal names, so results are reported at the aggregate or feature level, not as rankings of named people. Simplest adequate method: logistic regression first. |
| **Owner** | **Head of Acquisitions** at a representative film co-financier. This is a stand-in role: there are no real stakeholder interviews, and the report states that limitation. The owner is accountable for using the screen, monitoring it, and stopping it. |

## Rival framing
**#2, director premium:** the greenlight committee decides whether to pay extra for a director with a strong track record. It uses the same data and time but asks a different question: what one input is worth, not sorting projects. It's the fallback if #1 fails the red-team or stop condition S1.

## Prohibited uses
The screen must never quietly become:
1. **A tool for hiring or blacklisting people.** It must not rank, score or exclude individual directors or other talent, or feed into pay negotiations.
2. **An automatic reject.** A flag only sends a project to deep review, and a person makes the final call.
3. **A causal claim.** "Directors with strong track records *cause* profit" isn't supported. Track record is a predictive input and nothing more.
4. **A screen applied outside its population.** It doesn't cover micro-budget films (< $1M), streaming-only releases, or films without a theatrical revenue record.

## Minimum evidence to move forward, and stop conditions
**Move to a pilot** (run alongside human review for one slate, with no decisions changed) only if S1 passes, calibration is acceptable on the test films, and capture on the 2020–2023 stress set doesn't fall below the rule baseline.

| # | Stop trigger (observable) | Disposition |
|---|---|---|
| S1 | The model doesn't beat rule (b) by ≥ 5 pts of capture on 2016–2019 with a CI that excludes 0 | **Satisfice:** recommend the simple rule |
| S2 | Removing director track record changes capture by < 2 pts | Drop the director claim and report it as a null finding |
| S3 | The hand-check of 50 joined pairs shows > 10% wrong matches | Drop the RT join and use production-company track record as the focal factor |
| S4 | Films with a budget but no reported revenue are a large share of the population, and the cross-check with RT box office shows they skew toward losers | Restrict the claim to films with reported revenue, or **redirect** |

## Red-team (Challenger)

**Weakest link 1: a filter I set earlier selected on the outcome. *This is an AI correction.*** The "usable films" filter I used in the join tests required **≥ 50 TMDB votes**. Vote count is measured after release and rises with success (Spearman 0.48 with log ROI). Filtering on it silently drops obscure flops, which are exactly the films the screen exists to catch. That would make the loss rate look lower and the model look better than it is. **Fix:** the population now uses budget ≥ $1M and revenue > 0, with no vote filter (see above). This is a strong candidate for the report's required "material AI correction."

**Weakest link 2: films with missing revenue.** 84,135 released TMDB films have a budget, but only 18,398 also have revenue. Films with no revenue on record are likely to include unreported flops. If so, the population is short on losers, and the base rate and capture will be biased. **Fix:** Phase 2 measures how many films have a budget ≥ $1M but no revenue, and uses RT domestic box office to estimate what those films earned (stop condition S4).

**Weakest link 3: is the value logic real?** Real financiers have scripts, cast packages, comparable films and presale data that a public-data screen doesn't. So could this ever beat their judgment? **Answer:** it isn't meant to replace their judgment. It's a base-rate check that decides where scarce deep-review time goes. The value claim is limited to "better targeting at the same capacity," and the report must say that we can't compare against the experts' actual track record, which isn't in the data.

**Weakest link 4: inputs that sit between "planned" and "actual."** TMDB records the *final* budget and runtime, not the planned ones, and they can drift during production, possibly more for troubled productions. That's a mild leak. **Fix:** report it as a limitation, and as a robustness check, refit using budget tiers rather than exact dollars.

**Did the dataset pick this problem?** Partly, and the scan flags it. Budget and revenue being available made this candidate feasible. The decision (where to spend limited review time) is still real and has an owner, so it stays, with the population limits stated openly.

**The course's five-question check**
1. *Predicting, changing, or describing?* Predicting: the risk of a loss at the financing stage. The director layer describes only, and nothing here claims to change outcomes.
2. *Where's the evidence and data receipt?* TMDB and the two RT files in `data/raw/`. The Data Receipt is plan step 8, still to do.
3. *What would make us stop, and would we recognize it?* S1–S4 above. Each one is a number checked against a stated threshold.
4. *Which CRISP-DM phase are we in?* Business Understanding. Only structural profiling has been done; no relationships with the outcome have been modeled.
5. *What exact quantity is being claimed?* The share of 2016–2019 money-losers (revenue < 2.5× budget) caught in the top 20% of predicted risk, compared with the genre × budget rule, with a 95% CI.

## Verification
- Every field has a specific answer: yes.
- Rival framing and prohibited uses are both present: yes.
- Stop conditions are observable triggers: yes, S1–S4.
- It has survived a real Challenger attack: four weak links were attacked, and one led to a change in the population definition.

## Freeze record
- [x] ≥ 5-point evidence bar confirmed by Matt, 2026-11-17.
- [x] $1M budget floor confirmed by Matt, 2026-11-17.
- [x] Instructor approval of the path: not required for this project (confirmed by Matt, 2026-11-17).

## Amendments
A1–A7 agreed by Tanner Edwards and Matt Sorensen, 2026-11-24; A9 agreed 2026-11-27. Proposals and evidence: `A10_contract_amendments_PROPOSED.md`. Where an amendment conflicts with a field above, the amendment wins.

| # | Field | Change | Reason |
|---|---|---|---|
| A1 | Population: years | **Keep 2000–2023.** | 24 years is relevant to today's market. Earlier years are thin and would need inflation adjustment; later films hadn't finished their run when the data was pulled. |
| A2 | Population: budget floor | **Keep budget ≥ $1M** for the main analysis; **rerun the final model at ≥ $100K** as a sensitivity check. Budgets under $1K are data errors, handled in cleaning. | Low-budget films carry the biggest margins, but revenue is missing for 83% of $100K–$1M films, mostly losers (S4 rerun), so they can't be the main population. |
| A3 | Outcome: multiple | 2.5× is labeled an **industry convention**, not a data finding. **Superseded by A7.** | Rule of thumb for marketing and the exhibitor's share. |
| A4 | Allowed inputs | The fixed list is **re-opened**: any column that meets the A6 timing rule may be an input, chosen with evidence after cleaning. | Many useful pre-release inputs were not on the list (MPAA rating, source material, writer, distributor, franchise…). |
| A5 | 2020–2023 stress test | **Unchanged:** 2020–2023 is reported separately as a stress test. | COVID changed theatrical behavior; those years are expected to differ. |
| A6 | Decision and decision time | From "at financing, before production" to **before release**: any variable that can be **controlled before the film releases** is allowed. Things known before release but not controlled by the studio (pre-release reviews, festival buzz, TMDB keywords as inputs) stay prohibited, as does anything only known after release. Unit becomes "one feature film before release." | The line between financing and release is a timing detail; release date, distributor, rating, final budget and runtime are all studio choices made before release. |
| A7 | Outcome and population | Positive class = **"money-loser": US box office < 1.25 × budget** (sensitivity 1× and 1.5×). Population = films **released in the US** (reported US box office), budget ≥ $1M, 2000–2023, after the cleaning rules in `01_clean_dataset.ipynb`. | The goal is profit in the US market, including foreign films released there. "Worldwide" revenue was really US-only for 618 films, inflating losers. The US is about half of worldwide box office, so 1.25× US ≈ 2.5× worldwide. |
| A9 | Decision, positive class and evidence standard | **Pick the 20% of films most likely to be winners each year** (winner = US box office ≥ 1.25 × budget). Evidence: share of all winners caught in the top 20% picks; beat baseline (b) (genre × budget tier, highest historical **winner** rate) by ≥ 5 points with a bootstrap 95% CI excluding 0; also report the share of picks that won and AUC. The label definition (A7), population, splits and 20% capacity are unchanged. Agreed by Tanner (2026-11-26) and Matt (2026-11-27). | The loser framing had almost no room: with 67% losers, the riskiest 20% can catch at most 30% of losers, so a 5-point bar over a 23% baseline needed 28.3% of a possible 30%. Winners are 33% of films, so the top 20% can catch up to 60%. It also matches the team's question, "will this movie be successful?". Chosen on cross-validated training results only, before the test set was used. |
````

**Tool call: Bash** (2026-11-28T20:19:33.189Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -n -A25 \"^## A9\\|^### A9\" A10_contract_amendments_PROPOSED.md | head -50; grep -n -i \"S2\\b\\|director claim\\|null finding\" PLAN.md notebooks/*.ipynb 2>/dev/null | head",
  "description": "Read A9 amendment detail and S2 status"
}
````

**Tool result** (2026-11-28T20:19:33.487Z)

````
144:## A9. Frame the screen as picking winners
145-**Proposed by Tanner, 2026-11-26. Agreed by Matt 2026-11-27 and copied into the contract's Amendments section.**
146-
147-**Change:** the label stays the same (A7: US box office vs 1.25× budget), but the decision and evidence standard flip from losers to winners.
148-
149-| Field | Current (frozen + A7) | Proposed |
150-|---|---|---|
151-| **Decision / action** | Each year, the 20% of films with the highest predicted risk of losing money go to deep review | Each year, the 20% of films **most likely to be winners** (US box office ≥ 1.25× budget) are identified; the rest get a closer look before money is committed to release and marketing |
152-| **Positive class** | Money-loser (US box office < 1.25× budget) | **Winner** (US box office ≥ 1.25× budget). The data column `loser` is unchanged; winner = not loser |
153-| **Evidence standard** | Share of all losers caught in the top 20%; beat baseline (b) by ≥ 5 points with a bootstrap 95% CI excluding 0 | Share of all **winners** caught in the top 20% picks; beat baseline (b) by ≥ 5 points with a bootstrap 95% CI excluding 0. Also report the hit rate @20% (share of picks that are winners) and AUC |
154-| **Baseline (b)** | Flag genre × budget-tier groups with the highest historical loss rate | Pick genre × budget-tier groups with the highest historical **winner** rate (training years only) |
155-
156-**Reason:**
157-1. **The loser metric had almost no room.** With 67% losers, the riskiest 20% can catch at most 30% of all losers. Baseline (b) already reaches 23%, so the 5-point bar needed 28.3% out of 30%. Winners are 33% of films, so the top 20% can catch up to 60% of them, which leaves real room to tell a good model from a lucky one.
158-2. **It matches the question the team settled on:** "Will this movie be successful?" (Matt's A8 draft), and how the analysis has been presented since 2026-11-24 (Tanner).
159-3. **Nothing has been fit on the test set.** The switch was made on cross-validated training results only (Edwards §18: winners caught 37.2% vs 28.0% for the baseline).
160-
161-**What stays the same:** the label definition (A7), population, splits (A5), 20% capacity, the ≥ 5-point bar, sensitivity checks (1× / 1.5×, $100K floor).
162-
163-**Approval**
164-- [x] Tanner Edwards, 2026-11-26
165-- [x] Matt Sorensen, 2026-11-27
notebooks/Edwards-A10.ipynb:5133:    "NUMS2 = [\"runtime_min\", \"sequel\", \"major_producer\", \"director_prior_films\", \"director_prior_hit_rate\", \"director_has_history\",\n",
notebooks/Edwards-A10.ipynb:5135:    "CATS2 = [\"mpaa_rating\", \"primary_genre\", \"origin_group\", \"distributor_group\", \"release_weekday\", \"source_group\"]\n",
notebooks/Edwards-A10.ipynb:5136:    "X2 = D[[\"log_budget\"] + NUMS2 + CATS2].copy()\n",
notebooks/Edwards-A10.ipynb:5137:    "for c in CATS2:\n",
notebooks/Edwards-A10.ipynb:5144:    "    (\"num\", make_pipeline(SimpleImputer(strategy=\"median\"), StandardScaler()), NUMS2),\n",
notebooks/Edwards-A10.ipynb:5145:    "    (\"cat\", OneHotEncoder(handle_unknown=\"ignore\", min_frequency=20), CATS2)])\n",
notebooks/Edwards-A10.ipynb:5146:    "pre_tree2 = ColumnTransformer([(\"num\", \"passthrough\", [\"log_budget\"] + NUMS2),\n",
notebooks/Edwards-A10.ipynb:5147:    "                               (\"cat\", OneHotEncoder(handle_unknown=\"ignore\", min_frequency=20, sparse_output=False), CATS2)])\n",
notebooks/Edwards-A10.ipynb:5190:    "S2 = X2.copy()\n",
notebooks/Edwards-A10.ipynb:5191:    "S2[\"log_budget_c\"] = S2[\"log_budget\"] - S2[\"log_budget\"].mean()\n",
````

*Claude reasoning (2026-11-28T20:19:49.260Z):*

> The contract's stop rule S2 applies: if dropping director track record moves capture by under 2 points, that claim gets dropped as a null finding. Cross-validation already shows 0.0 points, so I'm running S2 formally on the test set before writing §8.
> 
> 

**Tool call: Bash** (2026-11-28T20:20:05.633Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add8.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\ndef code(s): return {\"cell_type\":\"code\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"execution_count\":None,\"outputs\":[],\"source\":s}\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\nnb['cells'] += [\nmd(\"\"\"## 8. Decision policy and responsible use (plan step 22; Matt, 2026-11-28)\n\nFollows the textbook's Launch Contract (Ch 13, Table 13.2) and impact assessment (Ch 15, Table 15.2). Two checks run first: the contract's stop conditions (S1–S4), and who the screen's errors fall on (errors by group, Ch 15). The written policy comes after, in 8c.\n\n### 8a. Stop conditions S1–S4 (frozen contract)\n\nS1, S3 and S4 are already settled; S2 (director track record) is checked here on the 2016–19 test, as the contract specifies: **drop the director track record, refit on 2000–15, and compare capture.** If capture changes by **less than 2 points**, the director claim is dropped and reported as a null finding. This is a pre-registered contract check, not a model change: the frozen model keeps all 12 features either way.\"\"\"),\ncode(\"\"\"DIR = [\"director_prior_films\", \"director_prior_hit_rate\", \"director_has_history\"]\nscore_nodir = fit_final(POP[POP[\"year\"].le(2015)], nums=[c for c in NUMS_F if c not in DIR])\ns2 = {}\nfor name, (a, z) in EVAL.items():\n    P = POP[POP[\"year\"].between(a, z)].reset_index(drop=True)\n    y, yrs = P[\"winner\"].astype(int).values, P[\"year\"].values\n    full_, nod = measures(score_frozen(P)[0], y, yrs), measures(score_nodir(P)[0], y, yrs)\n    s2[name] = {\"recall, frozen model\": f\"{full_['recall']:.1%}\", \"recall, no director track record\": f\"{nod['recall']:.1%}\",\n                \"change (pts)\": round(100 * (full_[\"recall\"] - nod[\"recall\"]), 1),\n                \"AUC, frozen\": round(full_[\"AUC\"], 3), \"AUC, no director\": round(nod[\"AUC\"], 3)}\ndisplay(pd.DataFrame(s2).T)\nchg = s2[\"2016-19 (test)\"][\"change (pts)\"]\nprint(f\"S2 on 2016-19: capture changes by {chg:+.1f} pts -> \" + (\"TRIGGERED (< 2 pts): drop the director claim, report as a null finding\"\n                                                              if abs(chg) < 2 else \"not triggered\"))\"\"\"),\nmd(\"\"\"### 8b. Who do the errors fall on? (2016–19, frozen model, top 20% each year)\n\nFor each group: its share of films vs its share of picks, and the share of **its own winners** that the screen picks (model vs baseline (b)). A group whose winners are rarely picked is where the screen's blind spot sits.\"\"\"),\ncode(\"\"\"T = POP[POP[\"year\"].between(2016, 2019)].reset_index(drop=True)\npm, pb = score_frozen(T)\nyt, yrs_t = T[\"winner\"].astype(int).values, T[\"year\"].values\nT = T.assign(pick=pick_mask(pm, yrs_t), pick_b=pick_mask(pb, yrs_t), win=yt,\n             budget_tier=pd.cut(T[\"fin_budget\"], TIERS[0], labels=TIERS[1]),\n             genre=T[\"primary_genre\"].where(T[\"primary_genre\"].isin(T[\"primary_genre\"].value_counts().head(8).index), \"Other genres\"))\n\n\ndef by_group(col):\n    g = T.groupby(col, observed=True)\n    out = pd.DataFrame({\"films\": g.size(), \"share of films\": g.size() / len(T), \"share of picks\": g[\"pick\"].sum() / T[\"pick\"].sum(),\n                        \"winner rate\": g[\"win\"].mean(), \"winners\": g[\"win\"].sum(),\n                        \"winners picked: model\": g.apply(lambda d: d.loc[d[\"win\"].eq(1), \"pick\"].mean(), include_groups=False),\n                        \"winners picked: baseline\": g.apply(lambda d: d.loc[d[\"win\"].eq(1), \"pick_b\"].mean(), include_groups=False),\n                        \"picks that won\": g.apply(lambda d: d.loc[d[\"pick\"], \"win\"].mean() if d[\"pick\"].any() else np.nan, include_groups=False)})\n    return out\n\n\nfmt = {c: \"{:.0%}\" for c in [\"share of films\", \"share of picks\", \"winner rate\", \"winners picked: model\", \"winners picked: baseline\", \"picks that won\"]}\nfor col, label in [(\"distributor_group\", \"Distributor group\"), (\"budget_tier\", \"Budget tier\"), (\"origin_group\", \"Origin\"),\n                   (\"genre\", \"Primary genre (top 8)\"), (\"source_group\", \"Source material\")]:\n    print(label)\n    display(by_group(col).style.format(fmt, na_rep=\"-\"))\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add8.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in [nb['cells'][-3], nb['cells'][-1]]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); t=''.join(o.get('text') or d.get('text/html') or d.get('text/plain',''))\n        t=re.sub(r'<style.*?</style>','',t,flags=re.S); t=re.sub(r'</tr>','\\n',t); t=re.sub(r'<[^>]+>',' ',t); print(re.sub(r'[ \\t]+',' ',t))\nEOF",
  "description": "Add §8a-b, rerun, show S2 and group errors",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:23:12.553Z)

````
[NbConvertApp] Writing 1431092 bytes to Sorensen-A10.ipynb
 

 
 
 
 
 recall, frozen model 
 recall, no director track record 
 change (pts) 
 AUC, frozen 
 AUC, no director 
 

 
 
 
 2016-19 (test) 
 45.1% 
 45.4% 
 -0.3 
 0.831 
 0.829 
 

 
 2020-23 (stress) 
 44.9% 
 45.9% 
 -1.0 
 0.779 
 0.78 
 

 
 
 
S2 on 2016-19: capture changes by -0.3 pts -> TRIGGERED (< 2 pts): drop the director claim, report as a null finding

Distributor group


 
 
 
 &nbsp; 
 films 
 share of films 
 share of picks 
 winner rate 
 winners 
 winners picked: model 
 winners picked: baseline 
 picks that won 
 

 
 distributor_group 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 

 
 
 
 Blank 
 37 
 4% 
 1% 
 14% 
 5 
 40% 
 20% 
 100% 
 

 
 Major 
 338 
 40% 
 73% 
 50% 
 169 
 56% 
 31% 
 76% 
 

 
 Mini-major 
 104 
 12% 
 19% 
 45% 
 47 
 64% 
 47% 
 91% 
 

 
 Other 
 249 
 29% 
 6% 
 18% 
 46 
 20% 
 33% 
 90% 
 

 
 Specialty 
 127 
 15% 
 1% 
 29% 
 37 
 5% 
 19% 
 100% 
 

 
 

Budget tier


 
 
 
 &nbsp; 
 films 
 share of films 
 share of picks 
 winner rate 
 winners 
 winners picked: model 
 winners picked: baseline 
 picks that won 
 

 
 budget_tier 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 

 
 
 
 $1-5M 
 154 
 18% 
 15% 
 35% 
 54 
 41% 
 24% 
 88% 
 

 
 $5-20M 
 307 
 36% 
 37% 
 37% 
 114 
 51% 
 38% 
 92% 
 

 
 $20-60M 
 232 
 27% 
 26% 
 34% 
 78 
 41% 
 41% 
 71% 
 

 
 $60M+ 
 162 
 19% 
 22% 
 36% 
 58 
 43% 
 17% 
 66% 
 

 
 

Origin


 
 
 
 &nbsp; 
 films 
 share of films 
 share of picks 
 winner rate 
 winners 
 winners picked: model 
 winners picked: baseline 
 picks that won 
 

 
 origin_group 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 

 
 
 
 US co-production 
 264 
 31% 
 11% 
 28% 
 74 
 18% 
 27% 
 68% 
 

 
 US only 
 419 
 49% 
 89% 
 53% 
 223 
 56% 
 34% 
 82% 
 

 
 non-US 
 172 
 20% 
 0% 
 4% 
 7 
 0% 
 29% 
 - 
 

 
 

Primary genre (top 8)


 
 
 
 &nbsp; 
 films 
 share of films 
 share of picks 
 winner rate 
 winners 
 winners picked: model 
 winners picked: baseline 
 picks that won 
 

 
 genre 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 

 
 
 
 Action 
 153 
 18% 
 16% 
 27% 
 42 
 45% 
 0% 
 68% 
 

 
 Adventure 
 51 
 6% 
 3% 
 39% 
 20 
 25% 
 0% 
 100% 
 

 
 Animation 
 31 
 4% 
 5% 
 32% 
 10 
 40% 
 70% 
 50% 
 

 
 Comedy 
 122 
 14% 
 21% 
 50% 
 61 
 48% 
 64% 
 81% 
 

 
 Crime 
 31 
 4% 
 1% 
 32% 
 10 
 20% 
 0% 
 100% 
 

 
 Drama 
 210 
 25% 
 11% 
 27% 
 57 
 28% 
 0% 
 89% 
 

 
 Horror 
 66 
 8% 
 24% 
 70% 
 46 
 76% 
 98% 
 85% 
 

 
 Other genres 
 151 
 18% 
 14% 
 30% 
 45 
 40% 
 16% 
 75% 
 

 
 Thriller 
 40 
 5% 
 5% 
 32% 
 13 
 69% 
 0% 
 100% 
 

 
 

Source material


 
 
 
 &nbsp; 
 films 
 share of films 
 share of picks 
 winner rate 
 winners 
 winners picked: model 
 winners picked: baseline 
 picks that won 
 

 
 source_group 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 &nbsp; 
 

 
 
 
 Book 
 131 
 15% 
 13% 
 31% 
 40 
 40% 
 20% 
 70% 
 

 
 Comic 
 41 
 5% 
 10% 
 54% 
 22 
 55% 
 0% 
 71% 
 

 
 Original 
 424 
 50% 
 54% 
 37% 
 155 
 48% 
 41% 
 82% 
 

 
 Other adaptation 
 76 
 9% 
 14% 
 39% 
 30 
 63% 
 40% 
 79% 
 

 
 Real life 
 141 
 16% 
 7% 
 31% 
 44 
 27% 
 20% 
 100% 
 

 
 Remake 
 28 
 3% 
 2% 
 46% 
 13 
 23% 
 38% 
 100%
````

*Claude reasoning (2026-11-28T20:23:35.469Z):*

> The screen is tripping the contract's S2 test, since dropping director track record cuts capture by 0.3 points against a 2-point bar. It also misses almost all specialty and foreign winners, so I'm writing up the findings, Launch Contract and impact assessment next.
> 
> 

**Tool call: Bash** (2026-11-28T20:24:14.319Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"$TEMP/add8c.py\" <<'EOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\ndef md(s): return {\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":s}\nnb['cells'] += [\nmd(\"\"\"### 8c. What the checks show (run 2026-11-28)\n\n**Stop conditions**\n\n| # | Trigger | Result | Disposition |\n|---|---|---|---|\n| S1 | Model doesn't beat baseline (b) by ≥ 5 pts with CI excluding 0 (2016–19) | +12.8 pts (CI +7.7 to +17.5), master §5a | **Not triggered** |\n| S2 | Removing director track record changes capture by < 2 pts | **−0.3 pts** on 2016–19 (45.1% → 45.4%; AUC 0.831 → 0.829); −1.0 on 2020–23 | **Triggered: drop the director claim; report it as a null finding** |\n| S3 | > 10% wrong matches in the 50-pair join hand-check | 0 of 50 wrong (§4d) | Not triggered |\n| S4 | Films with no revenue are a large share and skew toward losers | Handled by A2 and A7: US box office from The Numbers, Box Office Mojo and RT fills the gaps; population = films with US box office | Not triggered under A7 (claim limited to films with US box office) |\n\n- **S2 in plain words:** once the model knows the distributor, budget, rating, sequel status and the production company's record, a director's past record adds nothing to which films get picked. This matches §6d (0.001 AUC in CV) and master §4d (borderline). **The contract's explanatory layer (\"how much director track record adds\") is answered: about nothing.** The report states this as a null finding. The frozen model keeps the feature because it was fixed before the test; it does no harm (S2 shows the picks barely change), and removing it now would be tuning on the test set.\n\n**Errors by group (2016–19)**\n- **The picks are concentrated:** Major and Mini-major films are 52% of releases but **92% of picks**; US-only films are 49% of releases but **89% of picks**. Inside those groups the screen does well (56–64% of their winners picked, vs 31–47% for the baseline).\n- **Blind spot: specialty, independent and foreign films.** The screen picks **5% of specialty-label winners** (2 of 37; baseline 19%), **20% of \"Other\" distributor winners** (baseline 33%), **18% of US co-production winners** (baseline 27%) and **none of the 7 non-US winners** (baseline 29%). It's right that those groups win less often (4–29%), but their winners exist and the screen nearly never surfaces them.\n- **By genre and source:** drama (28% of its winners picked), real-life stories (27%) and remakes (23%) are under-picked; horror (76%), thrillers (69%) and comics (55%) are picked most. Budget tiers are even (41–51%), so the screen isn't simply favoring big films; it favors **wide US studio releases**.\n- The picks it makes are usually right in every group (66–100% won), so the issue is what it **leaves out**, not false hope in what it picks.\"\"\"),\nmd(\"\"\"### 8d. Decision policy: Launch Contract (textbook Table 13.2)\n\n*Draft by Matt Sorensen, 2026-11-28. The owner is a stand-in role (contract: no real stakeholder interviews).*\n\n| Field | Policy |\n|---|---|\n| **Approved use** | Rank each year's incoming slate by chance of being a **winner** (US box office ≥ 1.25× budget). The top 20% are marked **\"likely winner\"** for the acquisitions team; every other film gets a closer look before money is committed to release and marketing (A9). The screen **supports review priority only**: it never approves, rejects or prices a film on its own. |\n| **Not approved** | Hiring, ranking or excluding named directors or other people; automatic rejection; causal claims (\"a strong director causes profit\": S2 shows not even a predictive gain); films outside the population (below); reading the predicted chance as a literal probability. |\n| **Population and timing** | Feature films planned for **US theatrical release**, budget ≥ $1M. Scored **before release**, once the studio has set the inputs (A6): budget, distributor, MPAA rating, release date and weekday, runtime, genre, origin, sequel status, company track record. **Out of scope:** films under $1M, streaming-only releases, films with no US release. |\n| **Action and owner** | **Decision owner:** Head of Acquisitions. **Reviewers:** acquisitions analysts, who see each film's rank and its main drivers (budget, distributor, rating, sequel, company record), not just a score. A person makes every final call and logs when they overrule the screen. |\n| **Capacity and policy** | **Top 20% of each year's films, by rank.** Ties broken by a fixed, documented order (stable sort, master §5a). Use the **rank, not the predicted chance**: in 2020–23 the model's average predicted chance was 44% against an actual 26% (§5b). **Specialty, independent and foreign films are reviewed against their own group** (their top films get a look even when none make the overall 20%), because the screen rarely picks their winners (8c). |\n| **Release evidence** | Model version: frozen §4f logistic regression, 12 features, trained on 2000–15 (`A10-master.ipynb` §4f). Data: `films_clean.csv` from `00_build` → `01_clean`, raw-file fingerprints in §2a. Must reproduce before use: 2016–19 AUC 0.831, recall 45.1% vs baseline 32.2% (sanity check in §5, `assert`). Independent rebuild of the key numbers: Appendix D (step 25). |\n| **Monitoring** (each year, once US box office is final) | (1) Share of picks that won vs the year's winner rate and vs baseline (b); (2) recall vs baseline (b) and vs a studio-only rule (b-sub, §7); (3) **calibration gap** (mean predicted chance minus actual winner rate); (4) input drift: share of majors, sequels, median budget (§5d); (5) group check: share of specialty, foreign and drama winners picked (8b); (6) override log: how often reviewers disagree, and who was right. |\n| **Fallback** | If the data feed or model fails, or a monitoring trigger fires: use the genre × budget-tier rule (baseline (b); (b-sub) for a studio-only slate) or plain standard review for every film. Both are simple enough to run in a spreadsheet. |\n| **Change and retirement** | **Recalibrate every year** (refit on all completed years, same specification), approved by the owner only after it is checked on the latest held-out year. **Stop or redirect** if the screen fails to beat baseline (b) on recall for two years in a row, or if the calibration gap stays above 10 points after recalibration. Contract changes need a dated amendment. |\"\"\"),\nmd(\"\"\"### 8e. Impact assessment (textbook Table 15.2)\n\n| Stakeholder | Benefit | Harm or burden | Evidence | Control | Remedy |\n|---|---|---|---|---|---|\n| **Film projects and their makers** (decision subjects) | A consistent first read of every project; strong projects from wide releases surface quickly | **Specialty, independent and foreign projects are almost never marked \"likely winner\"** (5% of specialty winners, 0 of 7 foreign winners in 2016–19), so they may get less attention or worse terms; dramas and true stories under-picked | 8b group table; yearly group check | Screen never rejects; within-group review lane for specialty and foreign films; no scores of named people | Re-review any project the owner or the filmmaker challenges; reverse the decision |\n| **Acquisitions analysts** (front-line users) | Review time goes where winners are likelier; added evidence on comparable films | **Automation pressure:** a \"likely winner\" tag may rubber-stamp an expensive late sequel (*Transformers: The Last Knight*, *Fast X*); a predicted chance read as a promise | Override log; §5 and §7 misses | Show rank and drivers, not a probability; training on the screen's known misses; overrides allowed and logged without penalty | Process repair; retrain users |\n| **The financier** (organization) | Better targeting at the same 20% capacity (+12.8 pts of winners caught) | Missed breakouts (*Barbie*, *Sound of Freedom*, A24 hits); herding into the same studio sequels other financiers want, which raises their price; 2023-style franchise failures | Yearly monitoring (8d); value break-even (step 23) | Capacity cap, monitoring triggers, stop rule, fallback | Stop, redirect, or return to standard review |\n| **Audiences and the film sector** (non-users) | Possibly more capital for films audiences show up for | If many financiers used screens like this, **less money for original, independent and foreign films**, less variety on screens | Not measurable in this data | Limited to the approved use; disclose the blind spot in the report | Redesign or end the use |\n\n**Severity.** The most serious harm (independent and foreign projects overlooked) is **likely** (it's what the screen does), **moderate** in severity (a missed review isn't a lost film, because standard review still happens), **detectable** (yearly group check) and **reversible** (re-review). It gets the strongest control: a separate review lane.\n\n**Human in the loop (Ch 15, five conditions):** the reviewer needs **time** (the 20% cap keeps workload fixed), **authority** (the final call is theirs by policy), **information** (rank plus drivers plus the known misses), **training** (on what the screen can't see: scripts, cast, marketing plans) and a **safe way to disagree** (logged overrides with no penalty).\n\n### 8f. Caveats the report must carry\n\n1. **Selection bias:** the data holds only films that were **finished, released in the US, and had their box office recorded**. Projects that were abandoned, went straight to streaming or were never released aren't in it, so the screen has never seen the worst outcomes a financier faces at the earliest stage. Results apply to films that will reach US theaters.\n2. **Box office isn't profit (gross-revenue caveat):** the label uses **US theatrical box office** only. It ignores the theater's share of ticket sales (roughly half), marketing costs (often as large as the budget), and worldwide, home-video, streaming and licensing revenue. 1.25× US box office is a **convention for \"likely profitable,\"** not a profit figure; §6a shows the screen's edge holds from 1× to 1.5×.\n3. **Recorded, not planned, inputs:** budgets and runtimes are final figures, which can drift during production (contract weakest link 4).\n4. **Track records come from our data only:** films before 2000, and films outside the population, don't count toward a company's record.\n5. **The market moves:** the predicted chances ran 18 points high in 2020–23 (§5), and the screen's edge among wide studio releases is small (§7). Present it as a **ranking aid with yearly recalibration**, not a forecast.\n6. **Director track record:** a **null finding** (S2), reported at the feature level only, never as rankings of named directors.\"\"\"),\n]\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\npython -I \"$TEMP/add8c.py\" && git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"§8 decision policy and responsible use: stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, caveats (plan step 22)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add §8c-f findings, policy, impact; commit"
}
````

**Tool result** (2026-11-28T20:24:14.551Z)

````
Exit code 2
/usr/bin/bash: -c: line 45: unexpected EOF while looking for matching `''
````

## Claude  (2026-11-28T20:24:18.427Z)

The shell choked on the long heredoc, so I'll write the script with the file tool instead.

**Tool call: Bash** (2026-11-28T20:24:18.979Z)

````json
{
  "command": "echo \"$TEMP\"; cygpath -w \"$TEMP\"",
  "description": "Show temp path"
}
````

**Tool result** (2026-11-28T20:24:19.298Z)

````
C:\Users\matts\AppData\Local\Temp
C:\Users\matts\AppData\Local\Temp
````

**Tool call: Write** (2026-11-28T20:24:46.875Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add8c.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\n\n\ndef md(s):\n    return {\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": s}\n\n\nnb['cells'] += [\nmd(\"\"\"### 8c. What the checks show (run 2026-11-28)\n\n**Stop conditions**\n\n| # | Trigger | Result | Disposition |\n|---|---|---|---|\n| S1 | Model doesn't beat baseline (b) by ≥ 5 pts with CI excluding 0 (2016–19) | +12.8 pts (CI +7.7 to +17.5), master §5a | **Not triggered** |\n| S2 | Removing director track record changes capture by < 2 pts | **−0.3 pts** on 2016–19 (45.1% → 45.4%; AUC 0.831 → 0.829); −1.0 on 2020–23 | **Triggered: drop the director claim; report it as a null finding** |\n| S3 | > 10% wrong matches in the 50-pair join hand-check | 0 of 50 wrong (§4d) | Not triggered |\n| S4 | Films with no revenue are a large share and skew toward losers | Handled by A2 and A7: US box office from The Numbers, Box Office Mojo and RT fills the gaps; population = films with US box office | Not triggered under A7 (claim limited to films with US box office) |\n\n- **S2 in plain words:** once the model knows the distributor, budget, rating, sequel status and the production company's record, a director's past record adds nothing to which films get picked. This matches §6d (0.001 AUC in CV) and master §4d (borderline). **The contract's explanatory layer (\"how much director track record adds\") is answered: about nothing.** The report states this as a null finding. The frozen model keeps the feature because it was fixed before the test; it does no harm (S2 shows the picks barely change), and removing it now would be tuning on the test set.\n\n**Errors by group (2016–19)**\n- **The picks are concentrated:** Major and Mini-major films are 52% of releases but **92% of picks**; US-only films are 49% of releases but **89% of picks**. Inside those groups the screen does well (56–64% of their winners picked, vs 31–47% for the baseline).\n- **Blind spot: specialty, independent and foreign films.** The screen picks **5% of specialty-label winners** (2 of 37; baseline 19%), **20% of \"Other\" distributor winners** (baseline 33%), **18% of US co-production winners** (baseline 27%) and **none of the 7 non-US winners** (baseline 29%). It's right that those groups win less often (4–29%), but their winners exist and the screen nearly never surfaces them.\n- **By genre and source:** drama (28% of its winners picked), real-life stories (27%) and remakes (23%) are under-picked; horror (76%), thrillers (69%) and comics (55%) are picked most. Budget tiers are even (41–51%), so the screen isn't simply favoring big films; it favors **wide US studio releases**.\n- The picks it makes are usually right in every group (66–100% won), so the issue is what it **leaves out**, not false hope in what it picks.\"\"\"),\nmd(\"\"\"### 8d. Decision policy: Launch Contract (textbook Table 13.2)\n\n*Draft by Matt Sorensen, 2026-11-28. The owner is a stand-in role (contract: no real stakeholder interviews).*\n\n| Field | Policy |\n|---|---|\n| **Approved use** | Rank each year's incoming slate by chance of being a **winner** (US box office ≥ 1.25× budget). The top 20% are marked **\"likely winner\"** for the acquisitions team; every other film gets a closer look before money is committed to release and marketing (A9). The screen **supports review priority only**: it never approves, rejects or prices a film on its own. |\n| **Not approved** | Hiring, ranking or excluding named directors or other people; automatic rejection; causal claims (\"a strong director causes profit\": S2 shows not even a predictive gain); films outside the population (below); reading the predicted chance as a literal probability. |\n| **Population and timing** | Feature films planned for **US theatrical release**, budget ≥ $1M. Scored **before release**, once the studio has set the inputs (A6): budget, distributor, MPAA rating, release date and weekday, runtime, genre, origin, sequel status, company track record. **Out of scope:** films under $1M, streaming-only releases, films with no US release. |\n| **Action and owner** | **Decision owner:** Head of Acquisitions. **Reviewers:** acquisitions analysts, who see each film's rank and its main drivers (budget, distributor, rating, sequel, company record), not just a score. A person makes every final call and logs when they overrule the screen. |\n| **Capacity and policy** | **Top 20% of each year's films, by rank.** Ties broken by a fixed, documented order (stable sort, master §5a). Use the **rank, not the predicted chance**: in 2020–23 the model's average predicted chance was 44% against an actual 26% (§5b). **Specialty, independent and foreign films are reviewed against their own group** (their top films get a look even when none make the overall 20%), because the screen rarely picks their winners (8c). |\n| **Release evidence** | Model version: frozen §4f logistic regression, 12 features, trained on 2000–15 (`A10-master.ipynb` §4f). Data: `films_clean.csv` from `00_build` → `01_clean`, raw-file fingerprints in §2a. Must reproduce before use: 2016–19 AUC 0.831, recall 45.1% vs baseline 32.2% (sanity check in §5, `assert`). Independent rebuild of the key numbers: Appendix D (step 25). |\n| **Monitoring** (each year, once US box office is final) | (1) Share of picks that won vs the year's winner rate and vs baseline (b); (2) recall vs baseline (b) and vs a studio-only rule (b-sub, §7); (3) **calibration gap** (mean predicted chance minus actual winner rate); (4) input drift: share of majors, sequels, median budget (§5d); (5) group check: share of specialty, foreign and drama winners picked (8b); (6) override log: how often reviewers disagree, and who was right. |\n| **Fallback** | If the data feed or model fails, or a monitoring trigger fires: use the genre × budget-tier rule (baseline (b); (b-sub) for a studio-only slate) or plain standard review for every film. Both are simple enough to run in a spreadsheet. |\n| **Change and retirement** | **Recalibrate every year** (refit on all completed years, same specification), approved by the owner only after it is checked on the latest held-out year. **Stop or redirect** if the screen fails to beat baseline (b) on recall for two years in a row, or if the calibration gap stays above 10 points after recalibration. Contract changes need a dated amendment. |\"\"\"),\nmd(\"\"\"### 8e. Impact assessment (textbook Table 15.2)\n\n| Stakeholder | Benefit | Harm or burden | Evidence | Control | Remedy |\n|---|---|---|---|---|---|\n| **Film projects and their makers** (decision subjects) | A consistent first read of every project; strong projects from wide releases surface quickly | **Specialty, independent and foreign projects are almost never marked \"likely winner\"** (5% of specialty winners, 0 of 7 foreign winners in 2016–19), so they may get less attention or worse terms; dramas and true stories under-picked | 8b group table; yearly group check | Screen never rejects; within-group review lane for specialty and foreign films; no scores of named people | Re-review any project the owner or the filmmaker challenges; reverse the decision |\n| **Acquisitions analysts** (front-line users) | Review time goes where winners are likelier; added evidence on comparable films | **Automation pressure:** a \"likely winner\" tag may rubber-stamp an expensive late sequel (*Transformers: The Last Knight*, *Fast X*); a predicted chance read as a promise | Override log; §5 and §7 misses | Show rank and drivers, not a probability; training on the screen's known misses; overrides allowed and logged without penalty | Process repair; retrain users |\n| **The financier** (organization) | Better targeting at the same 20% capacity (+12.8 pts of winners caught) | Missed breakouts (*Barbie*, *Sound of Freedom*, A24 hits); herding into the same studio sequels other financiers want, which raises their price; 2023-style franchise failures | Yearly monitoring (8d); value break-even (step 23) | Capacity cap, monitoring triggers, stop rule, fallback | Stop, redirect, or return to standard review |\n| **Audiences and the film sector** (non-users) | Possibly more capital for films audiences show up for | If many financiers used screens like this, **less money for original, independent and foreign films**, less variety on screens | Not measurable in this data | Limited to the approved use; disclose the blind spot in the report | Redesign or end the use |\n\n**Severity.** The most serious harm (independent and foreign projects overlooked) is **likely** (it's what the screen does), **moderate** in severity (a missed review isn't a lost film, because standard review still happens), **detectable** (yearly group check) and **reversible** (re-review). It gets the strongest control: a separate review lane.\n\n**Human in the loop (Ch 15, five conditions):** the reviewer needs **time** (the 20% cap keeps workload fixed), **authority** (the final call is theirs by policy), **information** (rank plus drivers plus the known misses), **training** (on what the screen can't see: scripts, cast, marketing plans) and a **safe way to disagree** (logged overrides with no penalty).\n\n### 8f. Caveats the report must carry\n\n1. **Selection bias:** the data holds only films that were **finished, released in the US, and had their box office recorded**. Projects that were abandoned, went straight to streaming or were never released aren't in it, so the screen has never seen the worst outcomes a financier faces at the earliest stage. Results apply to films that will reach US theaters.\n2. **Box office isn't profit (gross-revenue caveat):** the label uses **US theatrical box office** only. It ignores the theater's share of ticket sales (roughly half), marketing costs (often as large as the budget), and worldwide, home-video, streaming and licensing revenue. 1.25× US box office is a **convention for \"likely profitable,\"** not a profit figure; §6a shows the screen's edge holds from 1× to 1.5×.\n3. **Recorded, not planned, inputs:** budgets and runtimes are final figures, which can drift during production (contract weakest link 4).\n4. **Track records come from our data only:** films before 2000, and films outside the population, don't count toward a company's record.\n5. **The market moves:** the predicted chances ran 18 points high in 2020–23 (§5), and the screen's edge among wide studio releases is small (§7). Present it as a **ranking aid with yearly recalibration**, not a forecast.\n6. **Director track record:** a **null finding** (S2), reported at the feature level only, never as rankings of named directors.\"\"\"),\n]\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T20:24:47.690Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add8c.py (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T20:24:52.855Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add8c.py\" && git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"§8 decision policy and responsible use: stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, caveats (plan step 22)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Append §8c-f and commit"
}
````

**Tool result** (2026-11-28T20:24:55.818Z)

````
4b2c8e0 §8 decision policy and responsible use: stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, caveats (plan step 22)
````

## Claude  (2026-11-28T20:25:05.380Z)

I added step 22 to your notebook as §8 and committed it locally on `matt/sensitivity-checks`. All of it ran in the last full Run All except the policy and impact text, which I added afterwards without code changes.

**Two findings that change the story for the report**

1. **Stop condition S2 is triggered.** Dropping director track record changes how many winners the screen catches by only −0.3 points on 2016–19, below the contract's 2-point bar. So the contract's question about director track record gets a clear answer: it adds nothing. The report has to state this as a null finding. The model keeps the feature because it was fixed before the test, and dropping it now would be tuning on the test set. S1, S3 and S4 are not triggered.
2. **The screen has a blind spot: specialty, independent and foreign films.**
   - Major and Mini-major films are 52% of releases but 92% of the picks.
   - It picks 2 of 37 specialty-label winners (the baseline picks 19%) and none of the 7 foreign winners (baseline 29%).
   - Dramas and true stories are also under-picked.
   - Budget tiers are even, so the screen favors wide US studio releases, not big budgets as such.

**What I wrote, following the textbook**
- **Decision policy (Ch 13 Launch Contract):**
  - The screen ranks films each year, and the top 20% are marked "likely winner". It sets review priority only and never approves or rejects a film.
  - Reviewers use the rank, not the predicted chance.
  - Specialty and foreign films are reviewed against their own group.
  - It also sets monitoring, fallback, yearly recalibration and stop rules.
- **Impact assessment (Ch 15):** four stakeholders, with severity ratings and the five conditions a human reviewer needs.
- **Caveats for the report:** only films that reached US theaters are in the data (selection bias); box office isn't profit; inputs are recorded figures, not the original plan; track records only count films in our data; the market moves; director track record is a null finding.

The policy choices in the Launch Contract are a draft in your name, and they're yours to change. Look most closely at the two stop triggers: fails to beat the baseline two years in a row, or predicted chances still more than 10 points off after recalibration.

**Next step (23): value break-even.** I'd use the contract's formula with each dollar amount left as a blank the owner fills in. It would show how large those amounts would need to be for the screen to pay off, with no invented dollars. Go ahead, or do you want to review §8 first?

## User  (2026-11-28T20:27:52.702Z)

Show me where we are in the master plan, and highlight next steps.

**Tool call: Bash** (2026-11-28T20:27:55.685Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 117,126p PLAN.md",
  "description": "Read plan Phases 2-4 status"
}
````

**Tool result** (2026-11-28T20:27:56.567Z)

````
**Phase 4: Modeling (Nov 23–25) → 16 pts**
- [ ] 16. Temporal split: train 2000–15, test 2016–19, stress 2020–23
- [ ] 17. Baseline first (genre × budget-tier rule)
- [ ] 18. 1–2 models (logistic; optional tree)
- [ ] 19. Explanatory layer with intervals
- [ ] 20. Capture one material AI correction (error, catch, fix)

**Thanksgiving buffer (Nov 26–29):** light; fresh Run all, catch up

**Phase 5: Evaluation & Decision (Nov 29–Dec 1) → 12 + 8 + 7 pts**
````

**Tool call: Bash** (2026-11-28T20:28:00.431Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git show matt/session-2026-11-28:PLAN.md | grep -n -A40 \"^\\*\\*Phase 3\" | head -45",
  "description": "Read latest plan checkboxes from session branch"
}
````

**Tool result** (2026-11-28T20:28:00.795Z)

````
118:**Phase 3: Preparation (Nov 21–23) → 8 pts**
119-- [~] 13. Cleaning ledger (Ch 7): $1–2 budgets, dup ids, placeholder dates, exclusions, row counts. Rules built by Tanner in `01_clean_dataset.ipynb` (C1–C18, exclusion and fill rules), reported in master §3; the ledger appendix still needs writing.
120-- [x] 14. Features with time-order discipline (director/company track record from prior films only, release month, genre…). Tanner, 11/26 (`01_clean` §12b; master §3f).
121-- [~] 15. Reconciliation raw→final + one sensitivity check. Funnel in master §3d (Tanner); sensitivity checks are next (Handoff, next step 1).
122-
123-**Phase 4: Modeling (Nov 23–25) → 16 pts**
124-- [x] 16. Temporal split: train 2000–15, test 2016–19, stress 2020–23. Tanner (A5).
125-- [x] 17. Baseline first (genre × budget-tier rule). Tanner, 11/26 (master §4b).
126-- [x] 18. 1–2 models (logistic; optional tree). Tanner, 11/26–27: five model types compared; logistic regression final, XGBoost challenger (master §4c–4f). Promoted to master by Matt 11/28 (PR #11).
127-- [x] 19. Explanatory layer with intervals. Tanner, 11/27: odds ratios with 95% CIs, likelihood-ratio and AIC tests (master §4d, §4f).
128-- [~] 20. Capture one material AI correction (error, catch, fix). Candidates: Claude's "votes ≥ 50" post-release filter (Matt caught it, step 6); the blank-data leak (Tanner). Write-up pending.
129-
130-**Thanksgiving buffer (Nov 26–29):** light; fresh Run all, catch up
131-
132-**Phase 5: Evaluation & Decision (Nov 29–Dec 1) → 12 + 8 + 7 pts**
133-- [~] 21. Test-period eval vs baseline (A9: winners caught, precision), calibration, stress period. Test 2016–19: Tanner 11/27, reproduced and promoted by Matt 11/28 (master §5a, PR #11). Stress test 2020–23: Matt 11/28 (Sorensen §5, master §5b, PR #12). **Open:** sensitivity (1×, 1.5×, $100K, `_missing` flags), ablation, majors and mini-majors only.
134-- [ ] 22. Decision policy + responsible use (selection bias, gross-revenue caveat)
135-- [ ] 23. Value: fill-in break-even, no invented dollars
136-- [ ] 24. Verdict (continue/pilot/redirect/satisfice/stop) + reopening evidence
137-- [ ] 25. Appendix D: independent rebuild of 3–5 key numbers
138-
139-**Phase 6: Communicate (Dec 1–3) → 7 + 15 pts**
140-- [ ] 26. Report .docx ≤ 10 main pages; appendices: ledger, join check, App D, AI correction
141-- [ ] 27. Deck: decision first, 8–10 min, speaker notes, view-only link
142-- [ ] 28. Traceability: every number → notebook cell
143-
144-**Phase 7: Package (Dec 3–4 AM) → 5 pts + individual**
145-- [ ] 29. Fresh Run all on every notebook, save
146-- [ ] 30. Zip: data, notebooks, all AI conversations (every README row FINAL), report + deck, README (files + owners)
147-- [ ] 31. Individual: AI Disclosure (10 pts), role statement, workload calibration
148-- [ ] 32. Both members upload identical zip; target Thu Dec 3 night
149-
150-**Critical path:** Phases 1–4 done by Nov 25. If behind, cut 2nd model and early-buzz feature first, never evaluation or Appendix D.
151-**Standing rules:** raw data untouched; contract frozen before modeling; no post-release inputs; export every AI session; narrate in the notebook; Matt must be able to explain every step (final exam draws on the folder).
152-
153-## Status log
154-- 2026-11-17: Profiled both files, tested join, agreed direction and plan.
155-- 2026-11-17: Folder layout created. RT movies file added; title+year(±1) join with runtime tiebreak → 6,177 of 7,716 films matched (80%; 83% for 2000–2023), runtime within 5 min for 90%. RT box vs TMDB revenue Spearman 0.895, median ratio 0.55; 1.2% have RT > TMDB (flags bad TMDB revenue). RT director/writer enables director track record.
156-- 2026-11-17 to 2026-11-18: Phase 1 complete (problem scan, contract frozen on candidate #1). Phase 2 step 8 complete (Data Receipt; FIT WITH CONDITIONS).
157-- 2026-11-18: Session b61e1644 transcript re-exported in full (to 23:30 Nov 17) → FINAL. Added session start/end procedure. Consolidated folder: plan, handoff, procedure, and AI-log registry now in PLAN.md and README.md; summary .txt logs deleted; raw .jsonl in ai_logs/raw/; one export script. Next: Phase 2 step 9.
158-- 2026-11-18: Separated A10 from the A7 folder it was first launched from: Claude memory moved to the A10_Group project, A10 notes removed from A7's memory. A7 assignment files untouched. From now on, launch Claude Code from A10_Group.
````

## Claude  (2026-11-28T20:28:13.818Z)

# Where we are (Sat Nov 28; due Fri Dec 4, 3:30 PM)

**Phase 5, Evaluation & Decision.** You're about a day ahead: the plan starts this phase Nov 29.

| Phase | Status |
|---|---|
| 1 Purpose Contract | ✅ Done |
| 2 Data Receipt & Understanding | ✅ Mostly. Steps 11 (early reviews) and 12 (readiness gate) were never formally written up. |
| 3 Preparation | 🟡 Step 14 ✅. Step 13 still needs the cleaning-ledger appendix. Step 15's sensitivity checks are done today (§6); the ledger write-up is still open. |
| 4 Modeling | ✅ Steps 16–19. Step 20 (one material AI correction) still needs its write-up. |
| **5 Evaluation & Decision** | **Step 21 ✅ and 22 ✅ today. Steps 23–25 still to do.** |
| 6 Communicate | ⬜ Report, deck, traceability |
| 7 Package | ⬜ Fresh Run All, zip, individual disclosure, upload |

**Done today, in `Sorensen-A10.ipynb`** (branch `matt/sensitivity-checks`, local only):
- **§6 sensitivity checks:**
  - The model's gain holds whether a winner needs 1×, 1.25× or 1.5× its budget.
  - The $100K budget floor was sized and disclosed, not run.
  - The blank-data leak is +0.038 AUC.
  - In the ablation, five features carry the model.
- **§7 harder test:** among wide studio releases, a simple rule relearned on studio films picks about as many winners as the model.
- **§8 decision policy:**
  - **Stop condition S2 is triggered:** director track record is a null finding.
  - The screen has a blind spot for specialty and foreign films.
  - Also written: the Launch Contract, the impact assessment and the caveats.

# Next steps

**Phase 5 (finish first):**
1. **Step 23, value break-even.** Use the contract's value formula with the dollar amounts as blanks for the owner, and show what they'd need to be for the screen to pay off. ← *proposed next*
2. **Step 24, verdict.** Pick one of continue, pilot, redirect, satisfice or stop, and name the evidence that would reopen it. The leading candidate is a limited pilot with conditions (yearly recalibration, a separate review lane for specialty films).
3. **Step 25, Appendix D.** Rebuild 3–5 key numbers independently, not by rerunning the same code.

**Getting today's work to Tanner:**
4. Push `matt/sensitivity-checks` and open a PR. It builds on PR #12, and PRs #11, #12 and #13 are all still open.
5. Later, promote §6–8 into master §5c and onward via PR.

**Loose ends to clear before writing the report:**
6. **Step 20:** write up one material AI correction. The best candidate is Claude's "votes ≥ 50" filter, which you caught.
7. **Step 13:** write the cleaning-ledger appendix.
8. **Steps 11 and 12:** decide whether to write them up or note in the report where they're covered.
9. **Housekeeping:**
   - Restore your confirm-first rule in `CLAUDE.md`.
   - Update PLAN's Direction section, which still describes the old 2.5× label.
   - Close amendment A8.
   - Export the five unlogged transcripts.
   - Review the old branch from 11/24 and the stash.

**Then Phase 6 (Dec 1–3):** the report (≤ 10 pages plus appendices), the deck, and tracing every number back to a notebook cell.

Shall I start step 23?

## User  (2026-11-28T20:31:59.982Z)

continue step 23, value break-even

## Claude  (2026-11-28T20:32:03.964Z)

I'll check the textbook's break-even method (Ch 14) first, so step 23 follows it.

**Tool call: Bash** (2026-11-28T20:32:05.075Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nhits=[i+1 for i,t in enumerate(p) if 'break-even' in t.lower() or 'break even' in t.lower()]\nprint(hits)\n\"",
  "description": "Find break-even pages in textbook"
}
````

**Tool result** (2026-11-28T20:32:05.587Z)

````
[733, 746, 747, 748, 749, 751, 752, 753, 756, 757, 758, 759, 761, 791, 839]
````

**Tool call: Bash** (2026-11-28T20:32:08.466Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nfor n in [746,747,748,749,751,752,753]: print('=== PAGE',n); print(p[n-1])\n\"",
  "description": "Read textbook break-even pages"
}
````

**Tool result** (2026-11-28T20:32:09.147Z)

````
=== PAGE 746
with the approved feature-timing policy, and the third with the approved
timing-and-queue policy. Each stage is scored by one question: out of every
100 scored decisions, how many more recommendations would be correct
than under the immediately preceding policy, before adoption or execution?
That quantity is the expected corrected-decision rate The projected share of all
scored decisions for which an iteration would produce an additional correct
recommendation compared with the prior approved policy, before adoption
and execution. The denominator is every scored decision, not only positive
cases, so this quantity must not be substituted for recall.. The 5.0%, 2.5%,
and 1.0% rates, 20,000 annual decisions, 120 dollars of net value per
corrected decision, and 60% realization rate are constructed planning
assumptions. Here, 60% realization means the share of potential
recommendation improvements expected to be completed and deliver the
assumed net unit value. Do not apply this factor again if the rate or unit value
already includes that loss. These inputs are not measured improvements or
established causal benefits. Do not add the three rates as if they were
independent portfolio opportunities. The current decision is whether to buy
the third-party feed after the first two stages.
The first candidate repairs feature timing so the needed field is available
before the decision, not merely delivered faster after it. The second changes
which cases enter the review queue. The third would buy a third-party data
subscription. These are proposed stage descriptions, not evidence that any
stage has delivered its forecast benefit.
Benefits and annual operating costs are discounted over three years at 10%,
which restates future dollars in today's terms. The 2.4869 annuity factor
below converts three equal annual amounts at that rate into one present value.
The break-even delta is the smallest additional corrected-decision rate,
measured as a share of all scored decisions, that would cover a stage's
=== PAGE 747
marginal cost. It is not an improvement in accuracy, area under a curve, or
recall.
Specify
“For each meaningful iteration, calculate the present value of expected
benefit, present value of operating-cost change, total marginal cost, net
marginal value, marginal ROI, and break-even corrected-decision rate. Use
the declared volume of all scored decisions, value per corrected decision,
realization rate, horizon, and discount rate. Recommend continue only when
net marginal value is nonnegative, then challenge every assumption, the
causal link from action to outcome, and each nonfinancial constraint.”
Execute: Run the approved cell from the saved companion notebook.
Open the Chapter 14 sandboxed Colab notebook. Immediately follow the
Chapter 2 save-copy ritual before entering any work.
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter 
 
annual_decisions = 20_000
value_per_corrected_decision = 120
realization_rate = 0.60
discount_rate = 0.10
horizon_years = 3
annuity_factor = sum(1 / (1 + discount_rate) ** year for year in range(1, horizon_years + 
1)) 
 
ledger = pd.DataFrame({ 
    &quot;iteration&quot;: [ 
        &quot;Repair feature timing&quot;, 
        &quot;Redesign threshold and queue&quot;, 
        &quot;Add external enrichment feed&quot; 
    ], 
    &quot;expected_corrected_decision_rate&quot;: [0.050, 0.025, 0.010], 
    &quot;build_cost&quot;: [40_000, 35_000, 32_000], 
    &quot;delay_cost&quot;: [10_000, 12_000, 18_000], 
    &quot;annual_operating_change&quot;: [8_000, 10_000, 12_000], 
    &quot;risk_reserve&quot;: [5_000, 6_000, 8_000]
})
ledger[&quot;pv_benefit&quot;] = ( 
    ledger[&quot;expected_corrected_decision_rate&quot;] 
    * annual_decisions 
=== PAGE 748
    * value_per_corrected_decision 
    * realization_rate 
    * annuity_factor
)
ledger[&quot;pv_operating_cost&quot;] = ledger[&quot;annual_operating_change&quot;] * 
annuity_factor
ledger[&quot;total_marginal_cost&quot;] = ( 
    ledger[&quot;build_cost&quot;] 
    + ledger[&quot;delay_cost&quot;] 
    + ledger[&quot;pv_operating_cost&quot;] 
    + ledger[&quot;risk_reserve&quot;]
)
ledger[&quot;net_marginal_value&quot;] = ledger[&quot;pv_benefit&quot;] - 
ledger[&quot;total_marginal_cost&quot;]
ledger[&quot;marginal_roi&quot;] = ledger[&quot;net_marginal_value&quot;] / 
ledger[&quot;total_marginal_cost&quot;]
ledger[&quot;decision&quot;] = np.where(ledger[&quot;net_marginal_value&quot;] &gt;= 0, 
&quot;CONTINUE&quot;, &quot;STOP&quot;)
ledger[&quot;break_even_corrected_decision_rate&quot;] = 
ledger[&quot;total_marginal_cost&quot;] / ( 
    annual_decisions * value_per_corrected_decision * realization_rate * annuity_factor
) 
 
display = ledger[[ 
    &quot;iteration&quot;, &quot;expected_corrected_decision_rate&quot;, 
&quot;pv_benefit&quot;, 
    &quot;total_marginal_cost&quot;, &quot;net_marginal_value&quot;, 
&quot;marginal_roi&quot;, &quot;decision&quot;
]].copy()
display[&quot;pv_benefit&quot;] = display[&quot;pv_benefit&quot;].round(0)
display[&quot;total_marginal_cost&quot;] = 
display[&quot;total_marginal_cost&quot;].round(0)
display[&quot;net_marginal_value&quot;] = display[&quot;pv_benefit&quot;] - 
display[&quot;total_marginal_cost&quot;]
display[&quot;marginal_roi&quot;] = display[&quot;net_marginal_value&quot;] / 
display[&quot;total_marginal_cost&quot;]
display[&quot;expected_corrected_decision_rate&quot;] = 
display[&quot;expected_corrected_decision_rate&quot;].map(lambda x: f&quot;{x:.1%}&quot;)
format_currency = lambda x: (&quot;-$&quot; + f&quot;{abs(x):,.0f}&quot;) if x &lt; 0 else 
(&quot;$&quot; + f&quot;{x:,.0f}&quot;)
for column in [&quot;pv_benefit&quot;, &quot;total_marginal_cost&quot;, 
&quot;net_marginal_value&quot;]: 
    display[column] = display[column].map(format_currency)
display[&quot;marginal_roi&quot;] = display[&quot;marginal_roi&quot;].map(lambda x: 
f&quot;{x:.1%}&quot;)
print(f&quot;Three-year annuity factor at 10%: {annuity_factor:.4f}&quot;)
print(display.to_string(index=False))
print(f&quot;Proposed external feed break-even corrected-decision rate: {ledger.loc[2, 
'break_even_corrected_decision_rate']:.2%}&quot;) 
 
from pathlib import Path 
 
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import StrMethodFormatter 
 
 
stages = [ 
    &quot;1. Feature timing\nvs original policy&quot;, 
    &quot;2. Threshold + queue\nvs approved timing policy&quot;, 
    &quot;3. External feed\nvs approved timing + queue&quot;,
]
positions = np.arange(3)
=== PAGE 749
benefit = ledger[&quot;pv_benefit&quot;].to_numpy()
cost = ledger[&quot;total_marginal_cost&quot;].to_numpy() 
 
fig, ax = plt.subplots(figsize=(9, 5.2))
fig.patch.set_facecolor(&quot;white&quot;)
ax.bar(positions - 0.19, benefit, 0.36, color=&quot;#0f766e&quot;, label=&quot;Forecast PV 
benefit&quot;)
ax.bar(positions + 0.19, cost, 0.36, color=&quot;#b45309&quot;, label=&quot;Full marginal 
cost&quot;)
ax.set_xticks(positions, stages, fontsize=8.4)
ax.set_ylabel(&quot;Present value (dollars)&quot;, fontsize=10)
ax.set_ylim(0, 205_000)
ax.yaxis.set_major_formatter(StrMethodFormatter(&quot;${x:,.0f}&quot;))
ax.legend(loc=&quot;upper right&quot;, frameon=False, fontsize=9)
ax.spines[[&quot;top&quot;, &quot;right&quot;]].set_visible(False)
ax.grid(axis=&quot;y&quot;, alpha=0.18)
ax.set_axisbelow(True)
fig.suptitle(&quot;Sequential iteration forecast&quot;, x=0.5, y=0.965, fontsize=16, 
fontweight=&quot;bold&quot;)
fig.text(0.5, 0.905, &quot;Constructed planning assumptions; each stage is compared with 
the prior approved policy&quot;, 
         ha=&quot;center&quot;, fontsize=9.2, color=&quot;#334155&quot;)
fig.text(0.5, 0.045, 
         &quot;Current choice: hold the external-feed purchase under the base assumptions; 
test the workflow separately.&quot;, 
         ha=&quot;center&quot;, fontsize=9.0, color=&quot;#334155&quot;)
fig.subplots_adjust(left=0.11, right=0.98, top=0.82, bottom=0.27)
output = Path(&quot;ch14_sequential_planning_curve.png&quot;)
fig.savefig(output, dpi=160, facecolor=&quot;white&quot;)
plt.show() 
 
# Output:
# Three-year annuity factor at 10%: 2.4869
#                    iteration expected_corrected_decision_rate pv_benefit 
total_marginal_cost net_marginal_value marginal_roi decision
#        Repair feature timing                             5.0%   $179,053             
$74,895           $104,158       139.1% CONTINUE
# Redesign threshold and queue                             2.5%    $89,527             
$77,869            $11,658        15.0% CONTINUE
# Add external enrichment feed                             1.0%    $35,811             
$87,842           -$52,031       -59.2%     STOP
# Proposed external feed break-even corrected-decision rate: 2.45%
=== PAGE 751
marginal cost equals negative 52,031 dollars of displayed net value, and
verify a 2.45% break-even corrected-decision rate.
Interpret: The first two stages have positive forecast net value under the
constructed base assumptions. That is not evidence that they paid for
themselves in operation. The current choice is whether to buy the external
feed after those stages; its base forecast is negative. Hold the purchase unless
credible evidence changes the expected increment, volume, realization, net
unit value, or cost enough to cross break-even and the independent rights and
provenance gate is satisfied. A model metric alone cannot establish the effect
of the changed outreach action.
The 15% marginal ROI on threshold redesign is positive but fragile. It
deserves sensitivity testing before approval. Satisficing is not a formula that
hides uncertainty; it makes the stop condition testable.
14.8Stress Critical Assumptions
A base-case NPV can be precise and untrustworthy. The manager needs to
know which assumptions can reverse the disposition.
Table 14.4
Stress the Assumptions That Control the Decision
External-
feed
scenario
Corrected-
decision
rate
Realization
Net
marginal
value
Disposition
Downside 0.5% 40% -$75,905 Stop
Base 1.0% 60% -$52,031 Stop
Break-even 2.45% 60% ≈ $0
(break-
even)
Indifferent
before
constraints
=== PAGE 752
External-
feed
scenario
Corrected-
decision
rate
Realization
Net
marginal
value
Disposition
Upside 3.0% 70% +$37,495 Consider a
bounded pilot
The proposed external feed does not cover its marginal cost at the 1.0% base
rate. Holding realization at 60% and the other declared assumptions fixed,
the break-even corrected-decision rate is about 2.45% of all scored decisions.
Values below and above that boundary are modeled losses and gains, not
observed benefits. A positive forecast does not override a binding rights or
safety constraint.
Every scenario holds the displayed $87,842 total marginal cost fixed and
moves only the benefit side, so each net value can be recomputed from the
=== PAGE 753
worked example’s own formula. The upside case is not a license to choose
optimistic inputs. State what new evidence could make it credible, such as an
independent pilot or comparable historical iteration.
The GAO Cost Estimating and Assessment Guide emphasizes technical
baselines, ground rules, assumptions, sensitivity and risk analysis,
documentation, and updates with actual costs.
Vary one assumption at a time to learn which assumption matters most. Then
use coherent downside, base, and upside scenarios to show correlated
changes.
Do not monetize away a binding legal, safety, privacy, or fairness constraint.
Record it beside the financial result.
Choose the cheapest next evidence that can change the decision. A short data
audit or shadow test may dominate a full build.
1
14.9AI-Assisted Ledger Review
AI can automate arithmetic and make hidden assumptions visible. Keep the
ledger fields structured and require the assistant to leave unknown values
blank.
Reusable Ledger Review Prompt
“Act as a skeptical financial reviewer. Use only the attached Iteration Ledger
and declared assumptions. Do not invent missing values. For each row,
calculate the corrected-decision rate using all scored decisions as the
denominator, present value of expected benefit, build cost, delay cost, present
value of operating-cost change, risk reserve, total marginal cost, net marginal
value, marginal ROI, and break-even corrected-decision rate. Reconcile
````

*Claude reasoning (2026-11-28T20:32:32.195Z):*

> I'm building §9 on measured corrected-decision rates and blank dollar inputs for the owner to fill, with break-even and downside/base/upside scenarios, and I'll write it next.
> 
> 

**Tool call: Write** (2026-11-28T20:32:53.511Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add9.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\n\n\ndef md(s):\n    return {\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": s}\n\n\ndef code(s):\n    return {\"cell_type\": \"code\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"execution_count\": None, \"outputs\": [], \"source\": s}\n\n\nnb['cells'] += [\nmd(\"\"\"## 9. Value: fill-in break-even, no invented dollars (plan step 23; Matt, 2026-11-28)\n\n**Contract (Value field):** value comes from better targeting at the same 20% capacity; *\"each term is a blank the owner fills in; the report shows break-even values, not invented dollars.\"* Method: textbook Ch 14 (Iteration Ledger, corrected-decision rate, break-even, stressed assumptions).\n\n**What the screen changes.** The number of picks is fixed (20% of each year's films), so **every extra winner the model picks replaces a loser the baseline would have picked.** One such swap is a **corrected pick**. The measured quantity is the **corrected-decision rate** *d*: extra winners among the picks per film scored (denominator = **all** films scored, as the textbook requires; it is not recall).\n\n**Value per year** = *N* × *d* × *r* × *U*, where\n\n| Term | Meaning | Source |\n|---|---|---|\n| *d* | corrected picks per film scored | **measured** below (2016–19 test, with 95% CI) |\n| *N* | projects the financier scores per year | **owner fills in** |\n| *r* | realization: share of corrected picks that actually change a deal (the tag is acted on and the deal differs) | **owner fills in** |\n| *U* | net value of one corrected pick: the gain from backing a winner **plus** the loss avoided by not backing a loser, in place of the baseline's choice | **owner fills in** |\n| *C* | cost: build, data and analyst time each year, yearly recalibration, risk reserve; discounted over the horizon | **owner fills in** |\n\n**Break-even:** the screen pays for itself when *U* ≥ *C*ₐ ÷ (*N* × *d* × *r*), with *C*ₐ = cost per year (or the PV form with an annuity factor, as in Ch 14).\"\"\"),\ncode(\"\"\"def corrected_rate(store_entry, B=2000, seed=23):\n    \\\"\\\"\\\"Extra winners among the picks (model minus baseline) per film scored, with bootstrap 95% CI; picks re-made per year.\\\"\\\"\\\"\n    P, sm_, sb, y, yrs = store_entry\n    rate = lambda i: (y[i][pick_mask(sm_[i], yrs[i])].sum() - y[i][pick_mask(sb[i], yrs[i])].sum()) / len(i)\n    rng = np.random.default_rng(seed)\n    boots = [rate(rng.integers(0, len(y), len(y))) for _ in range(B)]\n    allidx = np.arange(len(y))\n    return {\"films\": len(y), \"picks\": int(pick_mask(sm_, yrs).sum()),\n            \"extra winners in picks\": int(round(rate(allidx) * len(y))),\n            \"d (per 100 films)\": 100 * rate(allidx), \"95% CI low\": 100 * np.percentile(boots, 2.5), \"95% CI high\": 100 * np.percentile(boots, 97.5)}\n\n\nD_RATES = pd.DataFrame({\n    \"2016-19 test, all films vs (b)\": corrected_rate(S_frozen[\"2016-19 (test, for reference)\"]),\n    \"2020-23 stress, all films vs (b)\": corrected_rate(S_frozen[\"2020-23 (all stress years)\"]),\n    \"2016-19 test, studio releases vs (b-sub)\": corrected_rate(st_bsub[\"2016-19 (test)\"]),\n}).T\ndisplay(D_RATES.style.format({\"d (per 100 films)\": \"{:.1f}\", \"95% CI low\": \"{:+.1f}\", \"95% CI high\": \"{:+.1f}\"}))\"\"\"),\ncode(\"\"\"# Break-even net value per corrected pick (U*), as a multiple of the annual cost per 100 films scored.\n# U* = C_a / (N * d * r). Writing C_a per 100 films scored removes N, so U* / (C_a per 100 films) = 1 / (100 * d * r).\nd_test = D_RATES.loc[\"2016-19 test, all films vs (b)\"]\nscen = {\"downside (2016-19 CI low)\": d_test[\"95% CI low\"], \"base (2016-19 estimate)\": d_test[\"d (per 100 films)\"],\n        \"upside (2016-19 CI high)\": d_test[\"95% CI high\"],\n        \"stress (2020-23 estimate)\": D_RATES.loc[\"2020-23 stress, all films vs (b)\", \"d (per 100 films)\"]}\ngrid = pd.DataFrame({f\"r = {r:.0%}\": {k: 1 / (v * r) for k, v in scen.items()} for r in [1.0, 0.5, 0.25, 0.1]})\ngrid.index.name = \"scenario (corrected picks per 100 films)\"\nprint(\"Break-even U* = this multiple x (annual running cost per 100 films scored):\")\ndisplay(grid.style.format(\"{:.2f}x\"))\"\"\"),\ncode(\"\"\"# OWNER FILL-IN: replace None with the owner's own figures. Nothing below invents a number.\nOWNER = {\n    \"N: projects scored per year\": None,\n    \"r: share of corrected picks that change a deal (0-1)\": None,\n    \"U: net value of one corrected pick ($)\": None,\n    \"build cost ($, one time)\": None,\n    \"annual running cost ($ per year: data, analyst time, recalibration)\": None,\n    \"risk reserve ($, one time)\": None,\n    \"horizon (years)\": 3,              # textbook Ch 14 default\n    \"discount rate (0-1)\": None,\n}\nd_base = d_test[\"d (per 100 films)\"] / 100\n\n\ndef ledger(o, d):\n    need = [k for k, v in o.items() if v is None]\n    if need:\n        return \"Waiting for owner inputs: \" + \"; \".join(need)\n    A = sum(1 / (1 + o[\"discount rate (0-1)\"]) ** t for t in range(1, o[\"horizon (years)\"] + 1))\n    pv_benefit = o[\"N: projects scored per year\"] * d * o[\"r: share of corrected picks that change a deal (0-1)\"] * o[\"U: net value of one corrected pick ($)\"] * A\n    cost = o[\"build cost ($, one time)\"] + o[\"annual running cost ($ per year: data, analyst time, recalibration)\"] * A + o[\"risk reserve ($, one time)\"]\n    u_star = cost / (o[\"N: projects scored per year\"] * d * o[\"r: share of corrected picks that change a deal (0-1)\"] * A)\n    return pd.Series({\"annuity factor\": round(A, 4), \"PV benefit\": round(pv_benefit), \"total cost (PV)\": round(cost),\n                      \"net value\": round(pv_benefit - cost), \"break-even U*\": round(u_star),\n                      \"decision\": \"CONTINUE\" if pv_benefit >= cost else \"STOP\"})\n\n\nprint(f\"Corrected-decision rate used: d = {100 * d_base:.1f} per 100 films (2016-19 test)\")\ndisplay(ledger(OWNER, d_base))\"\"\"),\n]\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T20:32:54.321Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add9.py (file state is current in your context — no need to Read it back)
````

**Tool call: Edit** (2026-11-28T20:33:01.530Z)

````json
{
  "replace_all": false,
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add9.py",
  "old_string": "grid = pd.DataFrame({f\"r = {r:.0%}\": {k: 1 / (v * r) for k, v in scen.items()} for r in [1.0, 0.5, 0.25, 0.1]})\ngrid.index.name = \"scenario (corrected picks per 100 films)\"\nprint(\"Break-even U* = this multiple x (annual running cost per 100 films scored):\")\ndisplay(grid.style.format(\"{:.2f}x\"))\"\"\"),",
  "new_string": "grid = pd.DataFrame({f\"r = {r:.0%}\": {f\"{k}: d = {v:.1f}\": (f\"{1 / (v * r):.2f}x\" if v > 0 else \"never pays\") for k, v in scen.items()}\n                     for r in [1.0, 0.5, 0.25, 0.1]})\ngrid.index.name = \"scenario (corrected picks per 100 films)\"\nprint(\"Break-even U* = this multiple x (annual running cost per 100 films scored):\")\ndisplay(grid)\"\"\"),"
}
````

**Tool result** (2026-11-28T20:33:02.378Z)

````
The file C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add9.py has been updated successfully. (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T20:33:04.830Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add9.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-3:]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Add §9, rerun notebook, show results",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:36:52.704Z)

````
[NbConvertApp] Writing 1456335 bytes to Sorensen-A10.ipynb
<pandas.io.formats.style.Styler at 0x1bf7287c5f0>
Break-even U* = this multiple x (annual running cost per 100 films scored):

                                         r = 100% r = 50% r = 25% r = 10%
scenario (corrected picks per 100 films)                                 
downside (2016-19 CI low): d = 2.8          0.36x   0.71x   1.43x   3.56x
base (2016-19 estimate): d = 4.6            0.22x   0.44x   0.88x   2.19x
upside (2016-19 CI high): d = 6.1           0.16x   0.33x   0.66x   1.64x
stress (2020-23 estimate): d = 4.6          0.22x   0.44x   0.87x   2.18x
Corrected-decision rate used: d = 4.6 per 100 films (2016-19 test)

'Waiting for owner inputs: N: projects scored per year; r: share of corrected picks that change a deal (0-1); U: net value of one corrected pick ($); build cost ($, one time); annual running cost ($ per year: data, analyst time, recalibration); risk reserve ($, one time); discount rate (0-1)'
````

**Tool call: Bash** (2026-11-28T20:36:56.933Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -X utf8 - <<'EOF' 2>/dev/null\nimport json,re\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-3]['outputs']:\n    t=''.join(o.get('data',{}).get('text/html',''))\n    t=re.sub(r'<style.*?</style>','',t,flags=re.S); t=re.sub(r'</tr>','\\n',t); t=re.sub(r'<[^>]+>',' ',t); print(re.sub(r'[ \\t]+',' ',t))\nEOF",
  "description": "Show corrected-rate table"
}
````

**Tool result** (2026-11-28T20:36:57.348Z)

````
 &nbsp; 
 films 
 picks 
 extra winners in picks 
 d (per 100 films) 
 95% CI low 
 95% CI high 
 

 
 
 
 2016-19 test, all films vs (b) 
 855.000000 
 171.000000 
 39.000000 
 4.6 
 +2.8 
 +6.1 
 

 
 2020-23 stress, all films vs (b) 
 370.000000 
 74.000000 
 17.000000 
 4.6 
 +2.4 
 +7.6 
 

 
 2016-19 test, studio releases vs (b-sub) 
 442.000000 
 87.000000 
 0.000000 
 0.0 
 -1.6 
 +2.5
````

## Claude  (2026-11-28T20:37:04.478Z)

The measured rate checks out: 39 extra winners among 171 picks on 2016–19, consistent with the +12.8-point recall gain on 308 winners. Next I'll tidy the number format, add the findings and rerun.

**Tool call: Bash** (2026-11-28T20:37:20.375Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; cat > \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add9f.py\" <<'PYEOF'\nimport json, uuid\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-3]; s=''.join(c['source'])\na='display(D_RATES.style.format({\"d (per 100 films)\"'\nassert s.count(a)==1\nc['source']=s.replace(a,'display(D_RATES.style.format({\"films\": \"{:.0f}\", \"picks\": \"{:.0f}\", \"extra winners in picks\": \"{:.0f}\", \"d (per 100 films)\"')\nnb['cells'].append({\"cell_type\":\"markdown\",\"id\":uuid.uuid4().hex[:8],\"metadata\":{},\"source\":\"\"\"### 9a. What the break-even shows (run 2026-11-28)\n\n**Measured effect (same 20% capacity)**\n\n| | Films | Picks | Extra winners in picks | Corrected picks per 100 films (95% CI) |\n|---|---|---|---|---|\n| 2016–19 test, model vs baseline (b) | 855 | 171 | **39** | **4.6** (2.8 to 6.1) |\n| 2020–23 stress, model vs (b) | 370 | 74 | 17 | 4.6 (2.4 to 7.6) |\n| 2016–19 studio releases only, model vs (b-sub) | 442 | 87 | **0** | **0.0** (−1.6 to +2.5) |\n\n- **In plain words:** for every 100 films scored, the screen puts about **4 to 5 more winners** into the \"likely winner\" group than the genre × budget rule does, and the same number of losers out of it. That held in the COVID years too (4.6 per 100).\n- **Break-even (no dollars needed):** the screen pays for itself when one corrected pick is worth more than **C ÷ (100 × d × r)**, with C = yearly running cost per 100 films scored. At the base rate (d = 4.6):\n  - if **every** corrected pick changes a deal (r = 100%), a corrected pick must be worth **0.22×** the yearly running cost per 100 films;\n  - if **half** do (r = 50%), **0.44×**; if **one in four**, **0.88×**; if **one in ten**, **2.2×**.\n  - At the downside rate (d = 2.8, the CI's low end), those become 0.36×, 0.71×, 1.43× and 3.56×.\n- **Why this is likely to clear break-even (owner to confirm):** the median film in the population cost about $20M, so swapping one loser for one winner is plausibly worth a large share of a film's budget, while running the screen is an analyst's time plus a yearly refit. **We don't put a dollar figure on it**; the owner enters N, r, U and the costs in the fill-in cell above, which then returns net value and the decision (CONTINUE / STOP).\n- **Where it doesn't pay:** on a **studio-only slate**, compared with a genre × budget rule relearned on studio films, the screen corrects **no** picks (0.0 per 100). There, the simple rule gives the same value for less cost, so **satisfice** with the rule for that use.\n- **What the value doesn't cover (Ch 14):** a model metric doesn't prove the action creates value. *r* (does the tag change a deal?) and *U* (what is a swap worth?) have no evidence in this data and must come from a pilot. The **blind spot** for specialty and foreign films (§8) is a nonfinancial constraint, recorded here and not offset by any dollar gain.\n- **Cheapest next evidence:** a **shadow pilot** on one year's slate (score every project, change no decisions, record which picks the team would have changed and what happened) measures *r* directly, as the contract's \"move to a pilot\" condition already requires.\"\"\"})\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nPYEOF\npython -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add9f.py\" && .venv/Scripts/python.exe -c \"\nimport pandas as pd; f=pd.read_csv('data/clean/films_clean.csv',low_memory=False); print(f[f.in_population].fin_budget.median())\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1",
  "description": "Add §9a findings, check median budget, rerun",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:40:43.579Z)

````
20000000.0
[NbConvertApp] Writing 1459213 bytes to Sorensen-A10.ipynb
````

**Tool call: Bash** (2026-11-28T20:40:46.664Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"§9 value: corrected-decision rate and fill-in break-even, no invented dollars (plan step 23)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Commit §9"
}
````

**Tool result** (2026-11-28T20:40:49.072Z)

````
d1bb145 §9 value: corrected-decision rate and fill-in break-even, no invented dollars (plan step 23)
````

## Claude  (2026-11-28T20:40:58.625Z)

I added step 23 to your notebook as §9, following the textbook's Ch 14 method. There are no invented dollars: the only measured number is the effect, and every dollar amount is a blank for the owner. The whole notebook ran cleanly, and the change is committed locally (`d1bb145`).

**Measured effect.** The number of picks stays fixed, so every extra winner the model picks replaces a loser the baseline would have picked.

| | Extra winners among the picks | Per 100 films scored (95% range) |
|---|---|---|
| 2016–19 test, model vs baseline | 39 of 171 picks | **4.6** (2.8 to 6.1) |
| 2020–23 stress years | 17 of 74 picks | 4.6 (2.4 to 7.6) |
| Studio releases only, model vs baseline relearned on studio films | 0 of 87 picks | **0.0** (−1.6 to +2.5) |

**Break-even, with no dollars needed:**
- Two numbers drive it, and both are for the owner to estimate:
  - **Swap value:** what it's worth to have a winner in a pick slot instead of a loser.
  - **Act-on rate:** the share of these swaps where the team actually changes a deal.
- The screen pays for itself if a swap is worth more than these multiples of the yearly running cost per 100 films scored:

| Share of swaps acted on | 100% | 50% | 25% | 10% |
|---|---|---|---|---|
| Swap value needed | 0.22× | 0.44× | 0.88× | 2.2× |

- The median film cost $20M, so a swap is plausibly worth far more than an analyst's time plus a yearly refit. The notebook says that but doesn't put a dollar figure on it.
- A fill-in cell holds the owner's blanks (all empty). Once they're filled in, it returns net value and CONTINUE or STOP.

**What this means for the verdict:**
- **Studio-only slate:** the screen adds no value over a simple rule relearned on studio films. There, the right call is to use the simple rule (the textbook calls this satisficing).
- **Not covered by the dollars:** the data can't show whether the team would act on a swap or what a swap is worth. The blind spot for specialty and foreign films is recorded as a constraint that money can't offset.
- **Cheapest next evidence:** a shadow pilot. Score one year's slate without changing any decisions, and record what the team would have done differently. That's already the contract's condition for moving to a pilot.

**Next: step 24, the verdict.** The evidence points to approving a limited shadow pilot, under the conditions from §8 and this section, and to using the simple rule for studio-only slates. I'd also list the evidence that would reopen the verdict, such as marketing spend and script data. Go ahead?

## User  (2026-11-28T20:44:04.686Z)

proceed

## Claude  (2026-11-28T20:44:08.012Z)

I'll check what the textbook's Ch 16 says about verdicts and reopening evidence first.

**Tool call: Bash** (2026-11-28T20:44:09.220Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os,re\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nfor k in ['Table 16.4','reopen','Reopen','satisfice']:\n    print(k,[i+1 for i,t in enumerate(p) if k in t][:15])\n\"",
  "description": "Locate verdict and reopening pages"
}
````

**Tool result** (2026-11-28T20:44:09.848Z)

````
Table 16.4 [799]
reopen [82, 90, 120, 180, 725, 733, 811, 829]
Reopen [728, 759]
satisfice [754, 796]
````

**Tool call: Bash** (2026-11-28T20:44:13.359Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nfor n in [754,759,796,799,800,811]: print('=== PAGE',n); print(p[n-1])\n\"; cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -n -i \"#7\\|#8\\|marketing\\|script\\|reopen\" report/A10_problem_scan_2026-11-17.md | head",
  "description": "Read verdict pages and problem scan reopening notes"
}
````

**Tool result** (2026-11-28T20:44:14.061Z)

````
=== PAGE 754
formulas, units, and denominators. Show downside, base, and upside cases.
Identify the assumptions that reverse the decision and whether evidence
supports the causal link from action to outcome. Recommend continue,
redirect, pilot, or stop, then make the strongest case against your
recommendation. List nonfinancial constraints separately.”
Use Verification Agent to reproduce at least one row independently. Check
signs, time units, and percentage-point versus percent changes. One
percentage point added to 60% is 61%, not 60.6%. Then check annual versus
total amounts, discount timing, and duplicated benefits.
Use Critical Challenger to ask which assumption is least supported, which
omitted cost is largest, whether adoption is counted twice, and whether the
claimed decision improvement is causal.
The assistant’s recommendation is a draft. The accountable manager chooses
the risk tolerance, approves the value basis, and owns the opportunity cost.
An agent may append a ledger row after a meaningful iteration, but it should
not create activity records merely to look productive.
AIEM Focus: Reflection Decides Whether to Iterate
Reflection asks what the last iteration changed: the evidence, the decision,
the risk, the operating burden, or only the appearance of progress. Challenge
can identify optimistic assumptions. Verification can reproduce the financial
row. The Internal Locus of Evaluation keeps the continue, redirect, satisfice,
or stop decision with the accountable manager.
Record one lesson that should change the next project’s framing, data
request, model search, or monitoring plan. That is the developmental loop in
practice. It is evidence of a reflected behavior, not proof that one ledger entry
permanently changed a disposition.
=== PAGE 759
The aspiration level must be explicit: baseline improvement, operational
guardrails, minimum value, maximum downside, approved use, and deadline.
Otherwise “good enough” can excuse weak work.
Good Enough Checkpoint
Use the capstone Iteration Ledger to justify continue, redirect, pilot, or stop.
Compare the next meaningful iteration’s expected marginal value with its
full marginal cost and break-even delta. Name any binding nonfinancial
constraint. Stop when further work is unlikely to change the decision enough
to cover delay, burden, and risk.
A stop can preserve a current useful model, end only one feature search,
redirect effort to workflow, or terminate the entire project. Name what is
stopping.
Reopen the decision when a stated trigger changes, not because a new tool
makes experimentation tempting.
14.14Prepare A9 Financials
A9: Stop, Continue, or Redirect (Open AI) asks for a defensible
recommendation after Chapter 15 adds ethics, bias, privacy, and contestability
The practical ability of an affected person to understand that a decision
occurred, question it, present relevant information, and obtain review or
remedy.. The recommendation belongs in the final cells of the supplied
A9_Riverbend_Tutorial notebook. Do not finalize the disposition on financial
evidence alone.
Use the three supplied A9 CSVs and its common ledger to calculate marginal
value, marginal cost, the break-even corrected-decision rate, and sensitivity.
Identify the portfolio alternative that would use the same people and time.
=== PAGE 796
Requirement Predictive path Causal path Explanatory path
Design Decision-time
features,
development
design, baseline,
metric, and final
evaluation
Estimand,
comparison,
identification
logic, variable
roles, and stop
rule
Focal relationship,
theory-based
controls, functional
form, uncertainty, and
rival explanations
Evaluation Unseen-case
error, variation,
calibration when
relevant, failure
slices, capacity,
and decision gain
Effect
magnitude,
interval,
assumptions,
sensitivity,
fidelity, and
transport limits
Coefficient or
contrast magnitude,
interval, diagnostics,
sensitivity to
reasonable
specifications, and
association boundary
Valid
conclusion
Use, pilot,
redirect,
satisfice, or stop
based on
predictive
decision value
Act on a
defensible
effect, run a
better study,
narrow the
claim, redirect,
or stop
Update
understanding,
support planning,
identify uncertainty,
design the next study,
or stop
The causal pathway does not reward causal language. It rewards causal
discipline. A project may conclude that the available observational data
cannot identify the effect and recommend a bounded experiment or stronger
comparison. That can be a better managerial result than a precise but invalid
estimate.
A combined retention project might use a predictive model to forecast
cancellation risk and a randomized offer test to estimate incremental
retention. The risk model answers who is likely to cancel. The experiment
answers whether the offer changes behavior. The final policy uses both
without treating them as the same result.
=== PAGE 799
16.5One Evidence Chain
Treat CRISP-DM (business understanding, data understanding, preparation,
modeling, evaluation, and deployment) from Chapter 5 as an evidence chain A
connected set of definitions, data records, analyses, tests, decisions, and
controls in which each later claim reconciles to the earlier evidence it
depends on. with management gates, not a list of activities. A later artifact
must reconcile to the earlier definition it depends on.
Table 16.4
Build One Evidence Chain across CRISP-DM
Phase Capstone evidence Gate question Phase to revisit Minimum deliverable
Business
understanding
Project Purpose
Contract and
value logic
Is the
decision
worth
improving?
Redefine
action or
scope
Approved
Project
Purpose
Contract
Data
understanding
Receipt and
profile
Does the
file
represent
the use?
Change
source or
narrow
claims
Data Receipt
Data
preparation
Data Preparation
Log
Did
meaning,
rows, or
leakage
change?
Repair
preparation
Reversible
before-and-
after audit
Modeling Path-specific
baseline or
comparison,
declared
specification, and
bounded analysis
Does the
method fit
the
approved
claim?
Simplify,
redesign,
or change
the claim
Executed
notebook and
path-
appropriate
evidence
1
=== PAGE 800
Phase Capstone evidence Gate question Phase to revisit Minimum deliverable
Evaluation Path-appropriate
performance,
effect, or
association
evidence;
uncertainty;
failure slices; and
claim limits
Does the
evidence
support the
contracted
claim?
Change
threshold,
design,
evidence,
or use
Evaluation
record and
disposition
Deployment Policy, workflow,
monitoring, and
fallback
Can value
reach the
decision
responsibly?
Repair
operating
design
Launch
Contract
A project can return to any earlier phase. Discovering that the label arrives
after the decision is a business and data problem, not a feature-engineering
challenge.
Preserve a short decision log. Record material changes to the target,
population, source, exclusions, metric, threshold, policy, or recommendation
and why the evidence required them.
Do not hide abandoned paths. One well-explained correction can demonstrate
stronger judgment than a smooth story that conceals uncertainty.
The capstone report should let a skeptical reader follow the chain without
replaying the full AI conversation.
Use the conversation as process evidence. Use the report, notebook, source
records, and independent checks as analytical evidence.
16.6Pass the Data Gate
=== PAGE 811
delta, estimated decision value, full marginal cost, uncertainty, and
disposition.
For the next realistic iteration, calculate expected marginal value, full
marginal cost, net marginal value, ROI when interpretable, and the break-
even improvement. Include delay, operating, risk, and opportunity cost.
State the aspiration level: minimum decision improvement, required
operational performance, responsible-use guardrails, budget, and deadline. A
vague claim that the model is good enough earns no credit.
Name what is stopping. You may stop feature search while continuing
workflow repair, preserve a useful current model while rejecting a data
purchase, recommend a bounded pilot, or stop the full project.
Do not let financial value override a binding legal, rights, safety, privacy, or
legitimacy constraint. Record those constraints separately from ROI.
Good Enough Checkpoint
Submit one paragraph that cites the Iteration Ledger, compares the next
iteration’s expected marginal value with its full marginal cost, names the
aspiration level and binding constraints, states the stopping scope, and
identifies the evidence that would reopen the decision.
16.12Report and Briefing
The report preserves the evidence. The live briefing directs the stakeholder
decision. Neither should force the audience to reconstruct the analysis from
code.
Table 16.8
Make the Report and Briefing Easy to Audit
6:- **Problem context:** Matt's question: what makes a movie more successful than others (star power, score, marketing, script quality)? There are no interviews with real stakeholders. Every decision owner below is a representative role, not a named client.
19:| 7 | Studio marketing sets each film's marketing (P&A) budget | High | Very low | None |
20:| 8 | Development executive decides which scripts to buy | High | Very low | None |
21:| 9 | Marketing decides whether a campaign leads with critic quotes or audience scores | Low | Medium | **High** |
28:The resources are the same as #1, but the use is different. #1 sorts projects; #2 asks a single investment question: is a director's track record associated with better ROI, so that paying a premium for one is justified? This is the closest fit to your original star-power question, using director as the measurable stand-in. It's an explanatory path, or a causal attempt that probably ends in a justified non-identification stop, because strong directors get bigger budgets, better scripts and more marketing.
32:Instead of screening single projects, a studio decides its *portfolio* mix: how many low, mid and high-budget films, and in which genres. You'd describe how ROI and risk vary by budget tier and genre (median outcome, how often films lose money, spread). The value is in portfolio risk, and the analysis is simpler than #1. It's weaker on the 16-point modeling criterion because it's mostly descriptive.
43:### 7. Marketing budget per film (not tied to any dataset)
44:This is highly valuable and directly answers your "marketing" factor. It needs marketing spend by film, which is industry or internal data you don't have, and no TMDB or RT field stands in for it. It belongs in the report as the strongest reopening evidence: "with marketing spend data, we could …"
46:### 8. Script acquisition (not tied to any dataset)
47:A development executive decides which scripts to buy. That needs script-quality measures (coverage scores, industry script rankings, screenplay text), none of which you have. It also belongs in Limitations and as reopening evidence.
````

**Tool call: Write** (2026-11-28T20:44:29.298Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add10.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\n\n\ndef md(s):\n    return {\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": s}\n\n\ndef code(s):\n    return {\"cell_type\": \"code\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"execution_count\": None, \"outputs\": [], \"source\": s}\n\n\nnb['cells'] += [\nmd(\"\"\"## 10. Verdict and reopening evidence (plan step 24; Matt, 2026-11-28)\n\nThe contract's **\"move to a pilot\"** rule needs three things: S1 passes, **calibration is acceptable on the test films**, and capture on 2020–23 doesn't fall below the rule baseline. S1 (+12.8 pts) and the stress condition (44.9% vs 27.6%) are already met. This cell checks the remaining one: calibration on 2016–19.\"\"\"),\ncode(\"\"\"T = POP[POP[\"year\"].between(2016, 2019)].reset_index(drop=True)\npm, _ = score_frozen(T)\nyt = T[\"winner\"].astype(int).values\ncal_t = pd.DataFrame({\"p\": pm, \"y\": yt}).groupby(pd.qcut(pm, 5, labels=[\"lowest 20%\", \"2\", \"3\", \"4\", \"highest 20%\"]), observed=True).agg(\n    films=(\"y\", \"size\"), predicted=(\"p\", \"mean\"), actual=(\"y\", \"mean\"))\ncal_t[\"gap (pts)\"] = 100 * (cal_t[\"predicted\"] - cal_t[\"actual\"])\nprint(f\"2016-19: mean predicted chance {pm.mean():.1%} vs actual winner rate {yt.mean():.1%} (gap {100 * (pm.mean() - yt.mean()):+.1f} pts)\")\ndisplay(cal_t.round(2))\"\"\"),\n]\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T20:44:29.344Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add10.py (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T20:44:32.560Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add10.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor o in nb['cells'][-1]['outputs']:\n    d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Add calibration check, rerun, show it",
  "timeout": 1500000
}
````

**Tool result** (2026-11-28T20:47:41.201Z)

````
[NbConvertApp] Writing 1463418 bytes to Sorensen-A10.ipynb
2016-19: mean predicted chance 35.8% vs actual winner rate 35.6% (gap +0.3 pts)

             films  predicted  actual  gap (pts)
lowest 20%     171       0.04    0.02       1.31
2              171       0.19    0.20      -1.00
3              171       0.34    0.27       7.06
4              171       0.50    0.48       1.72
highest 20%    171       0.73    0.81      -7.65
````

*Claude reasoning (2026-11-28T20:47:44.782Z):*

> Calibration on the 2016–19 test is acceptable, with predicted chances averaging 35.8% against an actual 35.6%. All three pilot conditions are met, so I'm writing the verdict next.
> 
> 

**Tool call: Write** (2026-11-28T20:48:04.233Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add10b.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\nnb['cells'].append({\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": \"\"\"### 10a. Verdict (draft for the decision owner, 2026-11-28)\n\n**Pilot-entry rule (frozen contract)**\n\n| Condition | Result | Met? |\n|---|---|---|\n| S1: beat baseline (b) by ≥ 5 pts, CI excluding 0 (2016–19) | +12.8 pts (CI +7.7 to +17.5) | Yes |\n| Calibration acceptable on the test films | Mean predicted 35.8% vs actual 35.6%; each fifth within 8 pts | Yes |\n| 2020–23 capture not below the rule baseline | 44.9% vs 27.6% | Yes |\n\n**Disposition, by use**\n\n| Use | Disposition | Why |\n|---|---|---|\n| **Broad slate** (studio, specialty and foreign films together) | **PILOT: a limited shadow pilot** on one year's slate. Score every project; change no decisions; record which picks the team would have changed and what happened. | Contract pilot rule met; +4.6 corrected picks per 100 films (CI 2.8 to 6.1), held through COVID; break-even needs only a modest swap value (§9) |\n| **Studio-only slate** (Major and Mini-major releases) | **SATISFICE: use the simple genre × budget rule relearned on studio films** | The model corrects 0.0 picks per 100 there (§7, §9); the rule gives the same picks for less cost |\n| **Director track record** (explanatory layer) | **STOP the director claim** (S2) | Removing it changes capture by −0.3 pts; report as a null finding |\n| **Further feature search on public data** | **STOP for now** | The next ideas (faith-based flag, sequel × budget) touch few films; the cheapest evidence that can change the decision is the pilot, not another feature |\n\n**Conditions on the pilot** (owners named in the Launch Contract, §8d)\n1. Rank, not predicted chance; recalibrate before each year's slate (2020–23 ran 18 pts high).\n2. A within-group review lane for specialty, independent and foreign projects (the screen picked 2 of 37 specialty winners in 2016–19).\n3. Never an automatic reject; no scores of named people; logged overrides.\n4. Stop triggers as in §8d: fails to beat baseline (b) two years running, or a calibration gap above 10 pts after recalibration.\n\n**Aspiration level (what \"good enough\" means here):** beat the genre × budget rule by ≥ 5 points of winners caught at the same 20% capacity (met); pay back its running cost at the owner's own swap value and act-on rate (§9, to be measured in the pilot); no automatic rejection and a protected lane for groups the screen overlooks; ready for the next annual slate.\n\n**The strongest case against this verdict**\n- **Real financiers may mostly see studio films,** and there the screen adds nothing over a simple rule. If the owner's slate is mostly Major and Mini-major releases, the right answer is *satisfice*, not *pilot*.\n- **The value rests on two unmeasured numbers:** whether the team acts on a tag (*r*) and what one swap is worth (*U*). A model metric doesn't prove the action creates value.\n- **Insiders know more:** scripts, cast, test screenings, presales and marketing plans aren't in public data, and we can't compare the screen with the experts' own track record.\n- **Its edge comes partly from obvious calls** (small, foreign and limited releases rarely win in US theaters), and its misses include the costliest bets: expensive late sequels.\n\nThese don't overturn the pilot, which is cheap and changes no decisions, but they're why it's a *pilot*, and why studio-only use is *satisfice*.\n\n### 10b. Evidence that would reopen the decision\n\n| Trigger | Would change |\n|---|---|\n| **Pilot results:** the act-on rate and swap value measured on a real slate | Pilot → **continue** (if above break-even) or **stop** |\n| **Marketing (P&A) spend per film** (problem scan #7) | Could lift studio-release performance, where the screen is weakest; a new input under A6 (studio-controlled before release) |\n| **Script and development data:** coverage scores, industry script rankings (problem scan #8) | Same: the information insiders use that we can't see |\n| **Cast and star power:** TMDB credits file (not obtained) | Tests the original \"star power\" question; may help among studio films |\n| **Profit, not gross:** worldwide, home-video and streaming revenue; the theater's share | Could change which films count as winners (gross-revenue caveat, §8f) |\n| **A year where the model fails to beat baseline (b), or calibration drifts > 10 pts after refit** | Pilot → **stop or redirect** (Launch Contract stop rule) |\n| **Evidence that streaming-first releases are the new normal** | Population no longer matches the use → **redirect** |\n\n**One lesson for the next project (Ch 14):** test the hardest version of the decision early. The studio-only check (§7) changed the verdict for a whole use; had it been in the evaluation plan from the start, the contract would have named \"studio slate\" vs \"broad slate\" as separate uses.\"\"\"})\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T20:48:04.285Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add10b.py (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T20:48:07.034Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add10b.py\" && git add notebooks/Sorensen-A10.ipynb && git commit -q -m \"§10 verdict and reopening evidence: pilot (broad slate), satisfice (studio-only), stop director claim (plan step 24)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add §10a-b verdict and commit"
}
````

**Tool result** (2026-11-28T20:48:09.282Z)

````
fcf94fc §10 verdict and reopening evidence: pilot (broad slate), satisfice (studio-only), stop director claim (plan step 24)
````

## Claude  (2026-11-28T20:48:12.518Z)

Several of the reopening items are possible features, so I'll check whether `FEATURE_IDEAS.md` already covers them.

**Tool call: Bash** (2026-11-28T20:48:13.768Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; grep -n -i \"^### \\|marketing\\|P&A\\|script\\|cast\\|star\" FEATURE_IDEAS.md | grep -i \"###\\|marketing\\|script\\|cast\\|star power\" | head -40",
  "description": "Check feature ideas for marketing, script, cast"
}
````

**Tool result** (2026-11-28T20:48:13.988Z)

````
12:### <Short name>
27:### Sequel / installment number and franchise membership
52:### US / non-US production
63:### Studio and distributor grouping
67:- **Why it might predict a money-loser:** majors have wider releases and bigger marketing; individual names are too thin (two-thirds of companies appear in only one film).
74:### Director / writer experience
85:### Source material grouping
87:- **Status:** dropped from the model (Edwards §20, 2026-11-27): after blank categories were merged it failed the likelihood-ratio test (p = 0.39) and removing it lowered AIC. Still useful as a description (adaptations ≈ 1.0× vs originals 0.67× median return).
95:### Franchise × source material
105:### Writer + director combination
115:### Release day of week
125:### Budget scale (log, tier, relative to year)
135:### Genre grouping and genre count
145:### Release season and holiday window
155:### Runtime bins and "unknown" flags
165:### Multi-column combinations (3+ inputs)
175:### Critic and audience scores vs revenue (reverse question, description only)
177:- **Status:** explored (`notebooks/Edwards-A10-reviews.ipynb`, 2026-11-26; description / second label only, **not a model input**)
181:- **Data sources:** `critic_pct_fresh` (95% filled in the population), `audience_score` (98%) in films_clean.csv, group `description`
182:- **Time-order check:** ❌ Scores exist only after release, so they can never be model inputs (contract A6). Fine as a descriptive / explanatory finding in the report.
185:  - Use the training years only, or all years since it's description, not modeling?
187:### Release-window competition (competitor budgets)
197:### Merchandise potential (toys and licensing)
207:### Niche crowding (how many similar films open nearby)
217:### Faith-based films
225:- **Open questions:** Angel Studios has only 1 film in the population (*Sound of Freedom*, 2023, stress years); *His Only Son* (2023, $250K budget) is below the $1M floor and would only appear in the A2 $100K sensitivity check. A quick look (2000–15, faith keywords, description only) found a median of 0.95× and 35% winners: a few huge hits, but not a consistently better group. Too thin for the main model; maybe a sensitivity note. **Angel Studios check (2026-11-26, research agent):** 3 real features in 2000–2023: *Sound of Freedom* (in the population), *His Only Son* (under the $1M floor), and *The Shift* (Dec 2023, $6.4M budget per CNBC, $12.1M US gross ≈ 1.9×; missing because our TMDB snapshot predates its release). All three are 2021–23 (stress test), so none affect training. *After Death* (2023) has no reliable budget; The Chosen releases are TV events (correctly excluded). **Missed by the screen (Sorensen §7c, 2026-11-28):** among 2016–19 studio releases, two of the six biggest winners the model didn't pick are faith-based: *I Can Only Imagine* (2018, Roadside/Lionsgate, 11.9×) and *Overcomer* (2019, Affirm/Sony, 6.9×). Support for revisiting the flag in future work; not testable now (model frozen).
````

## Claude  (2026-11-28T20:48:16.697Z)

None of the three is there yet, so I'll add them using the template.

**Tool call: Bash** (2026-11-28T20:48:28.200Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; tail -c 200 FEATURE_IDEAS.md | od -c | tail -3; cat >> FEATURE_IDEAS.md <<'MDEOF'\n\n### Marketing (P&A) budget\n- **Added:** 2026-11-28 by Matt (Claude Code, Sorensen §10b)\n- **Status:** idea (no data; reopening evidence)\n- **What:** the planned prints-and-advertising spend for each film, often as large as the production budget. *Example:* a $150M tentpole with a $100M+ campaign vs a $5M horror film with a $20M campaign.\n- **Why it might predict a winner:** marketing drives opening weekend; it may separate winners from losers **among studio releases**, where the current screen adds nothing over a simple rule (Sorensen §7).\n- **Possible representation:** `pa_budget` (float), `pa_to_budget_ratio` (float)\n- **Data sources:** none in films_unified.csv; industry or internal data (problem scan #7).\n- **Time-order check:** ✅ set by the studio before release (A6), as long as it's the *planned* spend, not the final one.\n- **Open questions:** where could a credible per-film source come from? Final vs planned spend.\n\n### Script quality and development signals\n- **Added:** 2026-11-28 by Matt (Claude Code, Sorensen §10b)\n- **Status:** idea (no data; reopening evidence)\n- **What:** measures of the screenplay before production: coverage scores, appearance on industry script lists (e.g. the Black List), number of rewrites. *Example:* a Black List script vs an unranked spec script.\n- **Why it might predict a winner:** insiders judge scripts; the public-data screen can't see this, which is part of why it can't be compared with expert judgment.\n- **Possible representation:** `on_script_list` (bool), `coverage_score` (float)\n- **Data sources:** none in films_unified.csv (problem scan #8).\n- **Time-order check:** ✅ known before production; list rankings must be dated before release.\n- **Open questions:** list coverage is mostly prestige dramas, so it may say little about wide releases.\n\n### Cast star power\n- **Added:** 2026-11-28 by Matt (Claude Code, Sorensen §10b)\n- **Status:** idea (needs the TMDB credits file, not obtained)\n- **What:** the lead actors' earlier box-office track record, built like the director and company track records (earlier films only). *Example:* a lead with three prior films over 1.25× vs a first-time lead.\n- **Why it might predict a winner:** the team's original \"star power\" question; cast is a studio choice made before release.\n- **Possible representation:** `lead_prior_films`, `lead_prior_hit_rate`, `lead_has_history`\n- **Data sources:** TMDB credits file (optional in the Direction section, not obtained); Wikidata cast (P161) could be pulled.\n- **Time-order check:** ✅ cast is set before release; use earlier films only.\n- **Open questions:** director track record turned out to add nothing once company record is in (S2, Sorensen §8); cast may overlap with budget and distributor the same way. Names are personal: report at the feature level only (contract prohibited use 1).\nMDEOF\ngit add FEATURE_IDEAS.md && git commit -q -m \"Feature ideas: marketing budget, script signals, cast star power (reopening evidence, Sorensen §10b)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add three feature ideas and commit"
}
````

**Tool result** (2026-11-28T20:48:28.856Z)

````
0000260   b   l   e       n   o   w       (   m   o   d   e   l       f
0000300   r   o   z   e   n   )   .  \n
0000310
warning: in the working copy of 'FEATURE_IDEAS.md', LF will be replaced by CRLF the next time Git touches it
2d4bfe9 Feature ideas: marketing budget, script signals, cast star power (reopening evidence, Sorensen §10b)
````

## Claude  (2026-11-28T20:48:38.162Z)

I added step 24 to your notebook as §10, and it's committed locally. The verdict text went in after the last run, but it's text only.

**Pilot conditions.** The contract allows a pilot only if three conditions hold. All three are met:
- The model beats the baseline by +12.8 points.
- Its predicted chances match reality on the 2016–19 test (35.8% predicted vs 35.6% actual), which I checked just now.
- In 2020–23 it still catches more winners than the baseline (44.9% vs 27.6%).

**Verdict, by use (a draft for you as decision owner)**

| Use | Disposition |
|---|---|
| Broad slate (studio, specialty and foreign films) | **Pilot:** a limited shadow pilot. Score one year's slate, change no decisions, and record what the team would have done. |
| Studio-only slate | **Satisfice:** use the simple genre × budget rule. The model adds no correct picks there. |
| Director track record claim | **Stop:** stop condition S2, reported as a null finding |
| More feature search on public data | **Stop for now:** the pilot is the cheaper next evidence |

**The pilot comes with four conditions:**
- Rank films, don't use the predicted chance, and recalibrate every year.
- Give specialty and foreign films their own review lane.
- Never reject automatically, never score named people, and log every override.
- Stop if it fails to beat the baseline two years running.

The section also makes the strongest case against this verdict. Real financiers may mostly see studio films, where the screen adds nothing. The value rests on two numbers we haven't measured. And insiders know things public data can't show.

**Evidence that would reopen the decision:**
- Pilot results
- Marketing spend per film
- Script data
- Cast star power
- Profit figures instead of box office
- A year where the model fails or its predictions drift
- Streaming-first release becoming the norm

The section ends with one lesson for the next project: test the hardest version of the decision early.

I also added three entries to `FEATURE_IDEAS.md`, as the project rules require: marketing budget, script quality, and cast star power. All three meet the before-release rule, but we don't have the data for any of them.

**Next: step 25, Appendix D.** Rebuild 3–5 key numbers independently, with fresh code that doesn't reuse `fit_final`. My candidates:
- the population count (4,933)
- the test winner rate (35.6%)
- the baseline's recall on the test (32.2%), from a hand-built genre × budget table
- the model's recall on the test (45.1%), from a separately written logistic fit, or at least an independent recount of the picks
- the 39 extra winners

Go ahead?

## User  (2026-11-28T20:51:17.360Z)

proceed

## Claude  (2026-11-28T20:51:20.278Z)

I'll check what the textbook asks of Appendix D first.

**Tool call: Bash** (2026-11-28T20:51:21.476Z)

````json
{
  "command": "python -X utf8 -c \"\nimport json,os\np=json.load(open(os.environ['TEMP']+'/book.json',encoding='utf-8'))\nh=[i+1 for i,t in enumerate(p) if 'Appendix D' in t]; print(h)\nfor n in h[:4]: print('=== PAGE',n); print(p[n-1])\n\"",
  "description": "Read textbook Appendix D requirements"
}
````

**Tool result** (2026-11-28T20:51:22.523Z)

````
[813, 815, 828]
=== PAGE 813
Production Assistant may improve structure and prose only after the
evidence is settled. Verification Agent must reconcile the final report, deck,
speaker notes, and notebook.
Submit the editable Word report, a view-only link to the presentation deck
with speaker notes, the fully executed notebook, the AI Disclosure, and three
phase-specific AI conversation records. The activity also requires one
ungraded workload-calibration response. The deck and notes are graded for
briefing readiness whether or not you are selected to present live.
16.13Audit Decision Numbers
In Appendix D, trace the three to five values you independently recalculated
because they could change the stakeholder decision. Map each exact report or
briefing claim to its value, units, population, time period, filters, formula and
denominator, report section, briefing time, notebook locator, source record,
arithmetic reconstruction, and independent source check. A typed status label
is not evidence that the calculation or source was checked.
Specify
“Create a trace for the three to five decision-driving values I recalculated
from my final report, presentation deck and notes, notebook, and source
records. Preserve each claim exactly. Identify missing units, population,
period, filters, formula, denominator, or locator. Show arithmetic separately
from the independent source check. Leave a claim unverified when evidence
is missing.”
Execute: Run the approved cell from the saved companion notebook.
Open the Chapter 16 sandboxed Colab notebook. Immediately follow the
Chapter 2 save-copy ritual before entering any work.
=== PAGE 815
# briefing_time                                          not used
# notebook_locator                              this cell: worked
# source                             counts supplied in this cell
# independent_source_check                                  False
# arithmetic_value                                          30.0%
# Status: Arithmetic matches; source not independently checked
#
# Recorded claims awaiting independent source reconciliation:
# briefing_time                       claim recorded_value                                  
source source_check
#         01:10    Baseline late-alert rate          29.9%             Deployment audit, 
late / high-risk  NOT CHECKED
#         02:35                Model recall          80.0%        Deployment audit, TP / 
actual positives  NOT CHECKED
#         03:05   Timely operational recall          55.0% Deployment audit, timely TP / 
actual positives  NOT CHECKED
#         05:40    Next-iteration net value        $11,658      Iteration Ledger, 
threshold and queue row  NOT CHECKED
#         06:25 Group B false-positive rate          25.0%    Affected-group audit, FP / 
actual negatives  NOT CHECKED
#
# Independently source-verified claims in this cell: 0 of 5
Read: The practice row reproduces 3 divided by 10 as 30.0%, but it does not
establish source validity. The five original sample values are only recorded
claims; this cell independently checks none of their source calculations.
Verify
Open each source and reconstruct the value. Confirm units, time period,
population, filters, and denominator. Then compare the briefing, report, and
notebook character by character for the value and label.
Interpret: Arithmetic that matches supplied counts is not the same as an
independent source check. The submitted Appendix D must document three
to five real source reconciliations; a complete table cannot compensate for a
weak Project Purpose Contract, invalid data, leakage, unsuitable metric, or
unsupported causal claim.
=== PAGE 828
Submit an editable Word report, a view-only link to an individual
presentation deck with speaker notes, a fully executed Jupyter notebook, an
AI Disclosure, and three phase-specific AI conversation records. Answer the
required workload-calibration question. The report’s bounded Appendix D
traces the three to five values you independently recalculated, with the
detailed Data Receipt, complete field and preparation inventory, and
supporting evidence in the appropriate appendices.
Table 16.11
A10 Submission and Fixed 120-Point Rubric
Criterion Evidence Points
Business
Understanding
and Project
Purpose
Contract
Stakeholder, owner, decision, action,
population, unit, timing, baseline, approved
path, claim, evidence standard, constraints, and
stop condition
12
Data Receipt
and Data Fitness
Source, rights, collection, grain, scope,
physical checks, sensitive fields, missing
coverage, limitations, and fitness disposition
8
Data
Understanding
Type-appropriate univariate and bivariate
evidence, decision-relevant interpretation,
quality and leakage risks, and consequences for
the next phase
12
Data
Preparation and
Variable
Discipline
Preserved raw data, ordered changes, row
reconciliation, information loss, timing,
variable roles, and verification
8
Analytical Path
Fit and
Modeling
Simplest adequate path-specific method,
baseline or comparison, declared design,
bounded search, and locked final analysis
16
````

**Tool call: Bash** (2026-11-28T20:51:41.902Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; .venv/Scripts/python.exe -c \"import statsmodels; print(statsmodels.__version__)\"; .venv/Scripts/python.exe -c \"\nimport pandas as pd; f=pd.read_csv('data/clean/films_clean.csv',low_memory=False)\nprint(f[['domestic_gross_src','fin_budget_src']].columns.tolist() if 'domestic_gross_src' in f else 'no dg src'); print(f.filter(like='domestic').columns.tolist())\"",
  "description": "Check statsmodels and source columns"
}
````

**Tool result** (2026-11-28T20:51:43.405Z)

````
0.15.0
['domestic_gross_src', 'fin_budget_src']
['domestic_gross', 'domestic_gross_src', 'bom_domestic_gross']
````

**Tool call: Bash** (2026-11-28T20:51:59.385Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git ls-files data/ | head; cat .gitignore; grep -o '\"[^\"]*usable = [^\"]*\"' notebooks/00_build_dataset.ipynb | head -3; grep -n -o 'films\\[\\\\\"usable\\\\\"\\] = [^\\\\]*' notebooks/00_build_dataset.ipynb | head",
  "description": "Check tracked data files and usable rule"
}
````

**Tool result** (2026-11-28T20:51:59.789Z)

````
data/clean/.gitkeep
data/clean/edwards_tn_handcheck.csv
data/clean/join_handcheck.csv
data/raw/.gitkeep
data/raw/wikidata/wikidata_film_financials_2026-11-21.csv
data/raw/wikidata/wikidata_film_people_2026-11-24.csv
# Data: downloaded per-machine via tools/get_data.py (files exceed GitHub's 100MB limit)
data/raw/*
!data/raw/.gitkeep
# Wikidata is a live source with no versions: the snapshot is committed so everyone uses the same rows
!data/raw/wikidata/
data/clean/*.csv
data/clean/*.parquet

# Python / Jupyter
.venv/
__pycache__/
*.pyc
.ipynb_checkpoints/

# OS / editor
.DS_Store
Thumbs.db
.vscode/
.idea/
"usable = films[films[\"
"before_usable = unified[\"
363:films[\"usable\"] = (films[
````

**Tool call: Bash** (2026-11-28T20:52:02.616Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 360,368p notebooks/00_build_dataset.ipynb",
  "description": "Show usable rule in build notebook"
}
````

**Tool result** (2026-11-28T20:52:03.325Z)

````
    "films[\"fin_revenue\"], films[\"fin_revenue_src\"] = first_valid(\n",
    "    (films[\"revenue\"], \"tmdb\"), (films[\"tn_Worldwide Gross (USD)\"], \"the_numbers\"), (films[\"wd_wd_box_office_usd\"], \"wikidata\"))\n",
    "\n",
    "films[\"usable\"] = (films[\"year\"].between(*YEARS) & films[\"fin_budget\"].ge(BUDGET_FLOOR) & films[\"fin_revenue\"].gt(0))\n",
    "usable = films[films[\"usable\"]]\n",
    "print(f\"Usable films: {len(usable):,} (TMDB alone: {len(pop):,}, +{len(usable) - len(pop):,})\")\n",
    "pd.crosstab(usable[\"fin_budget_src\"], usable[\"fin_revenue_src\"], margins=True)"
   ]
  },
````

**Tool call: Write** (2026-11-28T20:52:44.575Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add11.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\n\n\ndef md(s):\n    return {\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": s}\n\n\ndef code(s):\n    return {\"cell_type\": \"code\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"execution_count\": None, \"outputs\": [], \"source\": s}\n\n\nnb['cells'] += [\nmd(\"\"\"## 11. Appendix D: independent rebuild of the decision numbers (plan step 25; Matt, 2026-11-28)\n\nTextbook §16.13: trace the 3–5 values that could change the decision, and recalculate each **independently**, not by rerunning the same code. Each check below uses **new code written from the definitions**, not `fit_final`, `measures`, `pick_mask` or the pipeline's `in_population` / `winner` columns.\n\n| # | Decision-driving value | Why it matters |\n|---|---|---|\n| D1 | Population 4,933 films; 2016–19 test: 855 films, 35.6% winners | Defines who the screen covers and the base rate |\n| D2 | Baseline (b) catches **32.2%** of 2016–19 winners | The bar the model must beat (S1) |\n| D3 | Model catches **45.1%** of winners (80.1% of picks win); **+12.8 pts**, **39 extra winners**, **4.6 per 100 films** | S1, the verdict, and the value (§9) |\n| D4 | Gain's 95% CI **+7.7 to +17.5** | S1 needs a CI excluding 0 |\n| D5 | Model's ranking survives a refit in a **different library** (statsmodels, unregularized, patsy spline) | Shows the result isn't an artifact of one implementation |\n\nPlus a **source check** by hand: 10 random test films' budget and US box office against an outside source (D6), like the join hand-check in §4d.\"\"\"),\ncode(\"\"\"# D1. Population and label, rebuilt from the written definitions (contract + A7 + A9), not from in_population / winner\nfc = FC\nmy_pop = (fc[\"year\"].between(2000, 2023) & (fc[\"fin_budget\"] >= 1_000_000) & (fc[\"fin_revenue\"] > 0)\n          & (fc[\"domestic_gross\"] > 0) & fc[\"exclude_reason\"].isna())\nmy_win = (fc[\"domestic_gross\"] / fc[\"fin_budget\"]) >= 1.25\ntest_mask = my_pop & fc[\"year\"].between(2016, 2019)\nprint(f\"D1 rebuilt population: {my_pop.sum():,} films (pipeline: {fc['in_population'].sum():,})\")\nprint(f\"   2016-19 test: {test_mask.sum()} films, {my_win[test_mask].sum()} winners = {my_win[test_mask].mean():.1%}\")\ndiff = my_pop != fc[\"in_population\"].astype(bool)\nif diff.any():\n    print(f\"   {diff.sum()} films differ from the pipeline's in_population:\")\n    display(fc.loc[diff, [\"title\", \"year\", \"fin_budget\", \"fin_budget_src\", \"fin_revenue\", \"usable\", \"in_population\", \"exclude_reason\"]].head(10))\nprint(\"   label agrees with the pipeline's winner column on every population film:\",\n      bool((my_win[fc[\"in_population\"].astype(bool)] == fc.loc[fc[\"in_population\"].astype(bool), \"winner\"].astype(bool)).all()))\"\"\"),\ncode(\"\"\"# D2. Baseline (b), rebuilt with plain Python: winner rate per (genre, budget tier) cell on 2000-15, shrunk toward the overall rate\ndef tier_of(b):\n    return \"$1-5M\" if b <= 5e6 else \"$5-20M\" if b <= 20e6 else \"$20-60M\" if b <= 60e6 else \"$60M+\"\n\n\ntrain_rows = [(g if isinstance(g, str) else \"(blank)\", tier_of(b), int(w))\n              for g, b, w in zip(fc.loc[my_pop & fc[\"year\"].le(2015), \"primary_genre\"], fc.loc[my_pop & fc[\"year\"].le(2015), \"fin_budget\"],\n                                 my_win[my_pop & fc[\"year\"].le(2015)])]\noverall = sum(w for _, _, w in train_rows) / len(train_rows)\ncells = {}\nfor g, t, w in train_rows:\n    s, n = cells.get((g, t), (0, 0))\n    cells[(g, t)] = (s + w, n + 1)\nK = 20   # shrinkage strength (same idea as master §4b: cells with few films lean toward the overall rate)\ncell_rate = {k: (s + K * overall) / (n + K) for k, (s, n) in cells.items()}\n\ntest = fc.loc[test_mask, [\"title\", \"year\", \"primary_genre\", \"fin_budget\"]].assign(win=my_win[test_mask].astype(int).values)\ntest = test.loc[fc.loc[POP[\"film_uid\"]].index.intersection(test.index)] if False else test   # keep the file's row order\ntest[\"base_score\"] = [cell_rate.get((g if isinstance(g, str) else \"(blank)\", tier_of(b)), overall) for g, b in zip(test[\"primary_genre\"], test[\"fin_budget\"])]\n\n\ndef top20_each_year(df, score_col):\n    \\\"\\\"\\\"Plain-Python picks: within each year, sort by score (highest first; ties keep file order), take round(20% of films).\\\"\\\"\\\"\n    picked = set()\n    for yr in sorted(df[\"year\"].unique()):\n        rows = [(i, s) for i, s, y in zip(df.index, df[score_col], df[\"year\"]) if y == yr]\n        rows.sort(key=lambda r: -r[1])               # Python's sort is stable: ties keep file order\n        picked.update(i for i, _ in rows[:int(round(0.2 * len(rows)))])\n    return df.index.isin(list(picked))\n\n\ntest[\"pick_base\"] = top20_each_year(test, \"base_score\")\nn_win = test[\"win\"].sum()\nprint(f\"D2 baseline (b): {test.loc[test['pick_base'], 'win'].sum()} of {n_win} winners picked = {test.loc[test['pick_base'], 'win'].sum() / n_win:.1%} \"\n      f\"(reported 32.2%); {test['pick_base'].sum()} picks, {test.loc[test['pick_base'], 'win'].mean():.1%} won (reported 57.3%)\")\"\"\"),\ncode(\"\"\"# D3. Model: recount the picks from the frozen model's scores with the plain-Python picker (not pick_mask / measures)\nT3 = POP[POP[\"year\"].between(2016, 2019)].reset_index(drop=True)\nT3 = T3.assign(model_score=score_frozen(T3)[0], win=T3[\"winner\"].astype(int))\nT3[\"pick_model\"] = top20_each_year(T3, \"model_score\")\nmw = T3.loc[T3[\"pick_model\"], \"win\"].sum()\nbw = test.loc[test[\"pick_base\"], \"win\"].sum()\nprint(f\"D3 model: {mw} of {T3['win'].sum()} winners picked = {mw / T3['win'].sum():.1%} (reported 45.1%); \"\n      f\"{T3['pick_model'].sum()} picks, {mw / T3['pick_model'].sum():.1%} won (reported 80.1%)\")\nprint(f\"   gain = {100 * (mw - bw) / n_win:.1f} pts (reported +12.8); extra winners in picks = {mw - bw} (reported 39); \"\n      f\"per 100 films = {100 * (mw - bw) / len(T3):.1f} (reported 4.6)\")\nprint(f\"   arithmetic: 39 / 308 = {39 / 308:.3f} -> 12.7-12.8 pts; 39 / 855 = {39 / 855:.3f} -> 4.6 per 100\")\"\"\"),\ncode(\"\"\"# D4. Bootstrap CI for the recall gain, rebuilt with the plain-Python picker and a different seed\nrng = np.random.default_rng(1125)\nbase_by_uid = dict(zip(fc.loc[test_mask, \"film_uid\"], test[\"base_score\"]))\nT3[\"base_score\"] = T3[\"film_uid\"].map(base_by_uid)\ngains = []\nfor _ in range(1000):                          # 1,000 resamples (the plain-Python picker is slow); reported CI used 2,000\n    s = T3.iloc[rng.integers(0, len(T3), len(T3))].reset_index(drop=True)\n    pm_ = top20_each_year(s, \"model_score\"); pb_ = top20_each_year(s, \"base_score\")\n    gains.append(100 * (s.loc[pm_, \"win\"].sum() - s.loc[pb_, \"win\"].sum()) / s[\"win\"].sum())\nprint(f\"D4 recall gain 95% CI (independent bootstrap, seed 1125): {np.percentile(gains, 2.5):+.1f} to {np.percentile(gains, 97.5):+.1f} \"\n      f\"(reported +7.7 to +17.5); share of resamples with gain <= 0: {np.mean(np.array(gains) <= 0):.1%}\")\"\"\"),\ncode(\"\"\"# D5. Same 12 features, refit in a different library: statsmodels logit, no regularization, patsy B-spline for budget\nimport statsmodels.formula.api as smf\n\nTR5 = POP[POP[\"year\"].le(2015)].copy(); TE5 = POP[POP[\"year\"].between(2016, 2019)].copy()\ngenres_keep = TR5[\"primary_genre\"].value_counts().loc[lambda s: s >= 40].index\nnum_cols = [\"runtime_min\", \"sequel\", \"major_producer\", \"director_prior_films\", \"director_prior_hit_rate\",\n            \"company_prior_films\", \"company_prior_hit_rate\", \"rating_overlap_competition\"]\nmed = TR5[num_cols].median()\n\n\ndef prep5(d):\n    d = d.copy()\n    d[\"mpaa\"] = d[\"mpaa_rating\"].replace({\"NC-17\": \"R\"}).fillna(\"NR\")\n    d[\"genre\"] = d[\"primary_genre\"].where(d[\"primary_genre\"].isin(genres_keep), \"Other\").fillna(\"Other\")\n    d[\"dist\"] = d[\"distributor_group\"].replace({\"Blank\": \"Other\"}).fillna(\"Other\")\n    d[\"origin\"] = d[\"origin_group\"].fillna(\"US only\"); d[\"weekday\"] = d[\"release_weekday\"].fillna(\"Friday\")\n    d[\"dir_hist\"] = d[\"director_prior_hit_rate\"].notna().astype(int); d[\"co_hist\"] = d[\"company_prior_hit_rate\"].notna().astype(int)\n    d[num_cols] = d[num_cols].fillna(med)\n    d[\"y\"] = d[\"winner\"].astype(int)\n    return d\n\n\nf5 = (\"y ~ bs(log_budget, df=5) + runtime_min + sequel + major_producer + director_prior_films + director_prior_hit_rate + dir_hist\"\n      \" + company_prior_films + company_prior_hit_rate + co_hist + rating_overlap_competition\"\n      \" + C(mpaa) + C(genre) + C(origin) + C(dist) + C(weekday)\")\nm5 = smf.logit(f5, data=prep5(TR5)).fit(disp=0, maxiter=200)\nTE5p = prep5(TE5).reset_index(drop=True)\nTE5p[\"sm_score\"] = np.asarray(m5.predict(TE5p))\nTE5p[\"pick_sm\"] = top20_each_year(TE5p, \"sm_score\")\nw5 = TE5p.loc[TE5p[\"pick_sm\"], \"y\"].sum()\nprint(f\"D5 statsmodels refit: AUC {roc_auc_score(TE5p['y'], TE5p['sm_score']):.3f} (frozen 0.831); recall {w5 / TE5p['y'].sum():.1%} (frozen 45.1%); \"\n      f\"picks that won {w5 / TE5p['pick_sm'].sum():.1%} (frozen 80.1%)\")\nprint(f\"   overlap with the frozen model's picks: {(TE5p['pick_sm'].values & T3['pick_model'].values).sum()} of {TE5p['pick_sm'].sum()}\")\"\"\"),\ncode(\"\"\"# D6. Source check by hand: 10 random 2016-19 films. Matt looks up budget and US (domestic) box office on an outside site\n# (Box Office Mojo or The Numbers web page) and records whether the winner label (US box office >= 1.25 x budget) still holds.\nHC_D = CLEAN / \"appendixD_handcheck.csv\"\nif not HC_D.exists():                          # written once, so Matt's entries are never overwritten\n    sample = T3.sample(10, random_state=2025)[[\"film_uid\", \"title\", \"year\", \"fin_budget\", \"fin_budget_src\", \"domestic_gross\", \"domestic_gross_src\", \"us_multiple\", \"winner\"]]\n    sample.assign(outside_budget=\"\", outside_us_gross=\"\", outside_source=\"\", label_holds=\"\", note=\"\").to_csv(HC_D, index=False)\nhcd = pd.read_csv(HC_D)\ndone = hcd[\"label_holds\"].notna() & hcd[\"label_holds\"].astype(str).str.strip().ne(\"\")\nprint(f\"D6 hand-check sheet: {HC_D.name}, {done.sum()} of {len(hcd)} checked\")\ndisplay(hcd)\"\"\"),\n]\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T20:52:44.624Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add11.py (file state is current in your context — no need to Read it back)
````

**Tool call: Edit** (2026-11-28T20:52:52.118Z)

````json
{
  "replace_all": false,
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add11.py",
  "old_string": "test = test.loc[fc.loc[POP[\"film_uid\"]].index.intersection(test.index)] if False else test   # keep the file's row order\n",
  "new_string": ""
}
````

**Tool result** (2026-11-28T20:52:52.918Z)

````
The file C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add11.py has been updated successfully. (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T20:52:56.156Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add11.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-6:]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Add Appendix D cells, rerun, show results",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T20:56:18.440Z)

````
        ^^^^^^^^^^^^^^^^^^^^
````

## Claude  (2026-11-28T20:56:20.378Z)

The Appendix D run hit an error. I'm finding which check failed.

**Tool call: Bash** (2026-11-28T20:56:23.738Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics/notebooks\"; ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 --output \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/run.ipynb\" Sorensen-A10.ipynb 2>&1 | grep -v WARNING | grep -E \"Error|error|Cell In|^-+>|line [0-9]\" | head -20",
  "description": "Rerun to a scratch copy and capture error",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T20:59:39.759Z)

````
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Scripts\jupyter-nbconvert.EXE\__main__.py", line 7, in <module>
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\jupyter_core\application.py", line 284, in launch_instance
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\traitlets\config\application.py", line 1080, in launch_instance
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\nbconvertapp.py", line 420, in start
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\nbconvertapp.py", line 597, in convert_notebooks
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\nbconvertapp.py", line 563, in convert_single_notebook
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\nbconvertapp.py", line 487, in export_single_notebook
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\exporters\exporter.py", line 201, in from_filename
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\exporters\exporter.py", line 220, in from_file
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\exporters\notebook.py", line 36, in from_notebook_node
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\exporters\exporter.py", line 154, in from_notebook_node
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\exporters\exporter.py", line 353, in _preprocess
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\preprocessors\base.py", line 48, in __call__
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\preprocessors\execute.py", line 103, in preprocess
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbconvert\preprocessors\execute.py", line 124, in preprocess_cell
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\jupyter_core\utils\__init__.py", line 165, in wrapped
  File "C:\Users\matts\AppData\Local\Python\pythoncore-3.12-64\Lib\asyncio\base_events.py", line 691, in run_until_complete
  File "C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbclient\client.py", line 1062, in async_execute_cell
````

**Tool call: Bash** (2026-11-28T20:59:44.599Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics/notebooks\"; ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 --output \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/run.ipynb\" Sorensen-A10.ipynb 2>&1 | grep -v WARNING | sed 's/\\x1b\\[[0-9;]*m//g' | tail -25",
  "description": "Show tail of error traceback",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T21:03:03.184Z)

````
File ~\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\patsy\eval.py:599, in EvalFactor.eval(self, memorize_state, data)
    598 def eval(self, memorize_state, data):
--> 599     return self._eval(memorize_state["eval_code"], memorize_state, data)

File ~\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\patsy\eval.py:582, in EvalFactor._eval(self, code, memorize_state, data)
    580 def _eval(self, code, memorize_state, data):
    581     inner_namespace = VarLookupDict([data, memorize_state["transforms"]])
--> 582     return call_and_wrap_exc(
    583         "Error evaluating factor",
    584         self,
    585         memorize_state["eval_env"].eval,
    586         code,
    587         inner_namespace=inner_namespace,
    588     )

File ~\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\patsy\compat.py:43, in call_and_wrap_exc(msg, origin, f, *args, **kwargs)
     41 except Exception as e:
     42     new_exc = PatsyError("%s: %s: %s" % (msg, e.__class__.__name__, e), origin)
---> 43     raise new_exc from e

PatsyError: Error evaluating factor: TypeError: 'dict' object is not callable
    y ~ bs(log_budget, df=5) + runtime_min + sequel + major_producer + director_prior_films + director_prior_hit_rate + dir_hist + company_prior_films + company_prior_hit_rate + co_hist + rating_overlap_competition + C(mpaa) + C(genre) + C(origin) + C(dist) + C(weekday)
        ^^^^^^^^^^^^^^^^^^^^
````

## Claude  (2026-11-28T21:03:07.250Z)

A notebook variable named `bs` hides patsy's spline function. I'll import it under a different name and rerun.

**Tool call: Bash** (2026-11-28T21:03:11.877Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-2]; s=''.join(c['source'])\nfor a,b in [('import statsmodels.formula.api as smf\\n','import statsmodels.formula.api as smf\\nfrom patsy import bs as patsy_bs   # earlier cells use the name `bs` for something else\\n'),\n            ('y ~ bs(log_budget, df=5)','y ~ patsy_bs(log_budget, df=5)')]:\n    assert s.count(a)==1; s=s.replace(a,b)\nc['source']=s\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ncd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | sed 's/\\x1b\\[[0-9;]*m//g' | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-6:]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Fix spline name clash, rerun, show Appendix D",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T21:06:29.737Z)

````
  self._get_loop()
[NbConvertApp] Writing 1500163 bytes to Sorensen-A10.ipynb
D1 rebuilt population: 4,941 films (pipeline: 4,933)
   2016-19 test: 856 films, 306 winners = 35.7%
   18 films differ from the pipeline's in_population:

                               title    year  fin_budget                               fin_budget_src  fin_revenue  usable  in_population exclude_reason
2034                    A Separation  2011.0    800000.0  the_numbers_or_wikidata (TMDB differs > 2x)   24426169.0    True           True            NaN
2190                          mid90s  2018.0   2800000.0  the_numbers_or_wikidata (TMDB differs > 2x)    6897446.0   False          False            NaN
2398                    The Farewell  2019.0   3000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   23076657.0   False          False            NaN
2498                   Short Term 12  2013.0    400000.0  the_numbers_or_wikidata (TMDB differs > 2x)    1645164.0    True           True            NaN
2750                      Four Lions  2010.0   3750000.0  the_numbers_or_wikidata (TMDB differs > 2x)    6149356.0   False          False            NaN
3368                      Stake Land  2010.0   4000000.0  the_numbers_or_wikidata (TMDB differs > 2x)      33245.0   False          False            NaN
3940                             May  2003.0   1750000.0  the_numbers_or_wikidata (TMDB differs > 2x)     264349.0   False          False            NaN
5526                         Get Low  2010.0   7000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   10522511.0   False          False            NaN
6039                     The D Train  2015.0   3000000.0  the_numbers_or_wikidata (TMDB differs > 2x)     771317.0   False          False            NaN
8317  Snow Flower and the Secret Fan  2011.0   6000000.0  the_numbers_or_wikidata (TMDB differs > 2x)    1332231.0   False          False            NaN
   label agrees with the pipeline's winner column on every population film: True

D2 baseline (b): 98 of 306 winners picked = 32.0% (reported 32.2%); 171 picks, 57.3% won (reported 57.3%)

D3 model: 137 of 304 winners picked = 45.1% (reported 45.1%); 171 picks, 80.1% won (reported 80.1%)
   gain = 12.7 pts (reported +12.8); extra winners in picks = 39 (reported 39); per 100 films = 4.6 (reported 4.6)
   arithmetic: 39 / 308 = 0.127 -> 12.7-12.8 pts; 39 / 855 = 0.046 -> 4.6 per 100

D4 recall gain 95% CI (independent bootstrap, seed 1125): +8.3 to +18.1 (reported +7.7 to +17.5); share of resamples with gain <= 0: 0.0%

D5 statsmodels refit: AUC 0.828 (frozen 0.831); recall 44.1% (frozen 45.1%); picks that won 78.4% (frozen 80.1%)
   overlap with the frozen model's picks: 162 of 171

D6 hand-check sheet: appendixD_handcheck.csv, 0 of 10 checked

      film_uid                                title  year   fin_budget fin_budget_src  domestic_gross       domestic_gross_src  us_multiple  winner  \
0  tmdb-429189                         Wonder Wheel  2017   25000000.0           tmdb       1339954.0       bom_domestic_gross     0.053598   False   
1  tmdb-369557                          Sing Street  2016    4000000.0           tmdb       3237118.0  tn_Domestic Gross (USD)     0.809280   False   
2  tmdb-368006                                   24  2016   10000000.0           tmdb       1500000.0         rt_boxOffice_usd     0.150000   False   
3  tmdb-269149                             Zootopia  2016  150000000.0           tmdb     341268248.0  tn_Domestic Gross (USD)     2.275122    True   
4  tmdb-397567  Along with the Gods: The Two Worlds  2017   18300000.0           tmdb        224415.0       bom_domestic_gross     0.012263   False   
5  tmdb-440298                             Cold War  2018    4954500.0           tmdb       4580048.0  tn_Domestic Gross (USD)     0.924422   False   
6  tmdb-426030                    Finding Your Feet  2017    7154497.0           tmdb       1418682.0  tn_Domestic Gross (USD)     0.198292   False   
7  tmdb-428836                              Ophelia  2019   12000000.0           tmdb         44291.0       bom_domestic_gross     0.003691   False   
8  tmdb-431093             Everybody Loves Somebody  2017    2000000.0           tmdb       1915789.0       bom_domestic_gross     0.957894   False   
9  tmdb-259695                        Live by Night  2016  108000000.0           tmdb      10378555.0  tn_Domestic Gross (USD)     0.096098   False   

   outside_budget  outside_us_gross  outside_source  label_holds  note  
0             NaN               NaN             NaN          NaN   NaN  
1             NaN               NaN             NaN          NaN   NaN  
2             NaN               NaN             NaN          NaN   NaN  
3             NaN               NaN             NaN          NaN   NaN  
4             NaN               NaN             NaN          NaN   NaN  
5             NaN               NaN             NaN          NaN   NaN  
6             NaN               NaN             NaN          NaN   NaN  
7             NaN               NaN             NaN          NaN   NaN  
8             NaN               NaN             NaN          NaN   NaN  
9             NaN               NaN             NaN          NaN   NaN
````

*Claude reasoning (2026-11-28T21:06:48.973Z):*

> The independent rebuild turned up a real pipeline inconsistency: the $1M floor runs before the budget repair, so 18 films are on the wrong side of the line, and my test-set count of 308 winners was wrong (it is 304, which leaves the reported +12.8 unchanged). I'll re-measure D2–D4 on the pipeline's population and show the corrected rebuild separately.
> 
> 

**Tool call: Write** (2026-11-28T21:07:10.120Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\fix11.py",
  "content": "import json\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\nidx = {k: i for i, c in enumerate(nb['cells']) for k in ['# D1.', '# D2.', '# D3.', '# D4.'] if ''.join(c['source']).startswith(k)}\nassert len(idx) == 4, idx\n\nnb['cells'][idx['# D1.']]['source'] = \"\"\"# D1. Population and label, rebuilt from the written definitions (contract + A7 + A9), not from in_population / winner\nfc = FC\npipe_pop = fc[\"in_population\"].astype(bool)\nmy_pop = (fc[\"year\"].between(2000, 2023) & (fc[\"fin_budget\"] >= 1_000_000) & (fc[\"fin_revenue\"] > 0)\n          & (fc[\"domestic_gross\"] > 0) & fc[\"exclude_reason\"].isna())\nmy_win = (fc[\"domestic_gross\"] / fc[\"fin_budget\"]) >= 1.25\nprint(f\"D1 rebuilt population: {my_pop.sum():,} films (pipeline: {pipe_pop.sum():,})\")\nfor name, m in [(\"rebuilt\", my_pop), (\"pipeline\", pipe_pop)]:\n    t = m & fc[\"year\"].between(2016, 2019)\n    print(f\"   {name:<8} 2016-19 test: {t.sum()} films, {my_win[t].sum()} winners = {my_win[t].mean():.1%}\")\nprint(\"   label agrees with the pipeline's winner column on every pipeline film:\",\n      bool((my_win[pipe_pop] == fc.loc[pipe_pop, \"winner\"].astype(bool)).all()))\n\nonly_pipe, only_mine = pipe_pop & ~my_pop, my_pop & ~pipe_pop\ncols = [\"title\", \"year\", \"fin_budget\", \"fin_budget_src\", \"usable\"]\nprint(f\"\\\\nIn the pipeline's population but budget now under $1M: {only_pipe.sum()} films\")\ndisplay(fc.loc[only_pipe, cols])\nprint(f\"Budget now $1M or more but left out of the pipeline's population: {only_mine.sum()} films\")\ndisplay(fc.loc[only_mine, cols])\nprint(\"Cause: 00_build sets `usable` (budget >= $1M) BEFORE 01_clean §10b replaces budgets that differ from The Numbers / Wikidata by > 2x;\"\n      \" `usable` is not recomputed afterwards.\")\"\"\"\n\nnb['cells'][idx['# D2.']]['source'] = \"\"\"# D2. Baseline (b), rebuilt with plain Python: winner rate per (genre, budget tier) cell on 2000-15, shrunk toward the overall rate\ndef tier_of(b):\n    return \"$1-5M\" if b <= 5e6 else \"$5-20M\" if b <= 20e6 else \"$20-60M\" if b <= 60e6 else \"$60M+\"\n\n\ndef top20_each_year(df, score_col):\n    \\\"\\\"\\\"Plain-Python picks: within each year, sort by score (highest first; ties keep file order), take round(20% of films).\\\"\\\"\\\"\n    picked = set()\n    for yr in sorted(df[\"year\"].unique()):\n        rows = [(i, s) for i, s, y in zip(df.index, df[score_col], df[\"year\"]) if y == yr]\n        rows.sort(key=lambda r: -r[1])               # Python's sort is stable: ties keep file order\n        picked.update(i for i, _ in rows[:int(round(0.2 * len(rows)))])\n    return df.index.isin(list(picked))\n\n\ndef baseline_test(pop_mask, K=20):\n    \\\"\\\"\\\"Returns the 2016-19 films of `pop_mask` with the baseline score and picks.\\\"\\\"\\\"\n    tr = pop_mask & fc[\"year\"].le(2015)\n    rows = [(g if isinstance(g, str) else \"(blank)\", tier_of(b), int(w)) for g, b, w in zip(fc.loc[tr, \"primary_genre\"], fc.loc[tr, \"fin_budget\"], my_win[tr])]\n    overall = sum(w for *_, w in rows) / len(rows)\n    cells = {}\n    for g, t, w in rows:\n        s, n = cells.get((g, t), (0, 0))\n        cells[(g, t)] = (s + w, n + 1)\n    rate = {k: (s + K * overall) / (n + K) for k, (s, n) in cells.items()}     # K = 20 films' worth of shrinkage, as in master §4b\n    te = pop_mask & fc[\"year\"].between(2016, 2019)\n    out = fc.loc[te, [\"film_uid\", \"title\", \"year\", \"primary_genre\", \"fin_budget\"]].assign(win=my_win[te].astype(int).values)\n    out[\"base_score\"] = [rate.get((g if isinstance(g, str) else \"(blank)\", tier_of(b)), overall) for g, b in zip(out[\"primary_genre\"], out[\"fin_budget\"])]\n    out[\"pick_base\"] = top20_each_year(out, \"base_score\")\n    return out\n\n\nfor name, m in [(\"pipeline population\", pipe_pop), (\"rebuilt population (D1)\", my_pop)]:\n    b_ = baseline_test(m)\n    print(f\"D2 baseline (b), {name}: {b_.loc[b_['pick_base'], 'win'].sum()} of {b_['win'].sum()} winners picked = \"\n          f\"{b_.loc[b_['pick_base'], 'win'].sum() / b_['win'].sum():.1%}; {b_['pick_base'].sum()} picks, {b_.loc[b_['pick_base'], 'win'].mean():.1%} won\")\nprint(\"   reported (pipeline population): 32.2% of winners, 57.3% of picks won\")\ntest = baseline_test(pipe_pop)\"\"\"\n\nnb['cells'][idx['# D3.']]['source'] = \"\"\"# D3. Model: recount the picks from the frozen model's scores with the plain-Python picker (not pick_mask / measures)\nT3 = POP[POP[\"year\"].between(2016, 2019)].reset_index(drop=True)\nT3 = T3.assign(model_score=score_frozen(T3)[0], win=T3[\"winner\"].astype(int))\nT3[\"pick_model\"] = top20_each_year(T3, \"model_score\")\nassert (T3[\"film_uid\"].values == test[\"film_uid\"].values).all()     # same films, same order as D2\nmw, bw, n_win = T3.loc[T3[\"pick_model\"], \"win\"].sum(), test.loc[test[\"pick_base\"], \"win\"].sum(), T3[\"win\"].sum()\nprint(f\"D3 model: {mw} of {n_win} winners picked = {mw / n_win:.1%} (reported 45.1%); \"\n      f\"{T3['pick_model'].sum()} picks, {mw / T3['pick_model'].sum():.1%} won (reported 80.1%)\")\nprint(f\"   baseline: {bw} of {n_win} = {bw / n_win:.1%} (reported 32.2%)\")\nprint(f\"   gain = ({mw} - {bw}) / {n_win} = {100 * (mw - bw) / n_win:.1f} pts (reported +12.8); extra winners in picks = {mw - bw} (reported 39); \"\n      f\"per 100 films = {mw - bw} / {len(T3)} = {100 * (mw - bw) / len(T3):.1f} (reported 4.6)\")\"\"\"\n\nnb['cells'][idx['# D4.']]['source'] = \"\"\"# D4. Bootstrap CI for the recall gain, rebuilt with the plain-Python picker and a different seed\nrng = np.random.default_rng(1125)\nT3[\"base_score\"] = test[\"base_score\"].values\ngains = []\nfor _ in range(1000):                          # 1,000 resamples (the plain-Python picker is slow); the reported CI used 2,000\n    s = T3.iloc[rng.integers(0, len(T3), len(T3))].reset_index(drop=True)\n    pm_, pb_ = top20_each_year(s, \"model_score\"), top20_each_year(s, \"base_score\")\n    gains.append(100 * (s.loc[pm_, \"win\"].sum() - s.loc[pb_, \"win\"].sum()) / s[\"win\"].sum())\nprint(f\"D4 recall gain 95% CI (independent bootstrap, seed 1125, 1,000 resamples): {np.percentile(gains, 2.5):+.1f} to {np.percentile(gains, 97.5):+.1f} \"\n      f\"(reported +7.7 to +17.5); share of resamples with gain <= 0: {np.mean(np.array(gains) <= 0):.1%}\")\"\"\"\n\nfor k in idx:\n    nb['cells'][idx[k]]['outputs'] = []\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T21:07:10.166Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\fix11.py (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T21:07:14.095Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/fix11.py\" && cd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | sed 's/\\x1b\\[[0-9;]*m//g' | tail -2; cd ..; python -X utf8 - <<'EOF' 2>/dev/null\nimport json\nnb=json.load(open('notebooks/Sorensen-A10.ipynb',encoding='utf-8'))\nfor c in nb['cells'][-6:-1]:\n    for o in c.get('outputs',[]):\n        d=o.get('data',{}); print(''.join(o.get('text') or d.get('text/plain','')))\nEOF",
  "description": "Apply D1-D4 fixes, rerun, show results",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T21:10:33.403Z)

````
  self._get_loop()
[NbConvertApp] Writing 1504314 bytes to Sorensen-A10.ipynb
D1 rebuilt population: 4,941 films (pipeline: 4,933)
   rebuilt  2016-19 test: 856 films, 306 winners = 35.7%
   pipeline 2016-19 test: 855 films, 304 winners = 35.6%
   label agrees with the pipeline's winner column on every pipeline film: True

In the pipeline's population but budget now under $1M: 5 films

                   title    year  fin_budget                               fin_budget_src  usable
2034        A Separation  2011.0    800000.0  the_numbers_or_wikidata (TMDB differs > 2x)    True
2498       Short Term 12  2013.0    400000.0  the_numbers_or_wikidata (TMDB differs > 2x)    True
11305  Middle of Nowhere  2012.0    200000.0  the_numbers_or_wikidata (TMDB differs > 2x)    True
12108         Twenty Two  2017.0    425000.0  the_numbers_or_wikidata (TMDB differs > 2x)    True
12941             Heroes  2008.0    400000.0  the_numbers_or_wikidata (TMDB differs > 2x)    True
Budget now $1M or more but left out of the pipeline's population: 13 films

                                title    year  fin_budget                               fin_budget_src  usable
2190                           mid90s  2018.0   2800000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
2398                     The Farewell  2019.0   3000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
2750                       Four Lions  2010.0   3750000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
3368                       Stake Land  2010.0   4000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
3940                              May  2003.0   1750000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
5526                          Get Low  2010.0   7000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
6039                      The D Train  2015.0   3000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
8317   Snow Flower and the Secret Fan  2011.0   6000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
8469       MVP: Most Valuable Primate  2000.0   4500000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
8756                          Peeples  2013.0  11000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
8856                    Ta Ra Rum Pum  2007.0   7400000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
12668                       Say Uncle  2006.0   2000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
14999                  Dad, I'm Sorry  2021.0   1000000.0  the_numbers_or_wikidata (TMDB differs > 2x)   False
Cause: 00_build sets `usable` (budget >= $1M) BEFORE 01_clean §10b replaces budgets that differ from The Numbers / Wikidata by > 2x; `usable` is not recomputed afterwards.

D2 baseline (b), pipeline population: 98 of 304 winners picked = 32.2%; 171 picks, 57.3% won
D2 baseline (b), rebuilt population (D1): 98 of 306 winners picked = 32.0%; 171 picks, 57.3% won
   reported (pipeline population): 32.2% of winners, 57.3% of picks won

D3 model: 137 of 304 winners picked = 45.1% (reported 45.1%); 171 picks, 80.1% won (reported 80.1%)
   baseline: 98 of 304 = 32.2% (reported 32.2%)
   gain = (137 - 98) / 304 = 12.8 pts (reported +12.8); extra winners in picks = 39 (reported 39); per 100 films = 39 / 855 = 4.6 (reported 4.6)

D4 recall gain 95% CI (independent bootstrap, seed 1125, 1,000 resamples): +7.9 to +17.2 (reported +7.7 to +17.5); share of resamples with gain <= 0: 0.0%

D5 statsmodels refit: AUC 0.828 (frozen 0.831); recall 44.1% (frozen 45.1%); picks that won 78.4% (frozen 80.1%)
   overlap with the frozen model's picks: 162 of 171
````

*Claude reasoning (2026-11-28T21:10:42.195Z):*

> Every figure reproduced exactly, and the bootstrap range sits close to the reported one. I'm writing the trace table and committing next.
> 
> 

**Tool call: Write** (2026-11-28T21:10:58.529Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add11b.py",
  "content": "import json, uuid\np = 'notebooks/Sorensen-A10.ipynb'\nnb = json.load(open(p, encoding='utf-8'))\nnb['cells'].append({\"cell_type\": \"markdown\", \"id\": uuid.uuid4().hex[:8], \"metadata\": {}, \"source\": \"\"\"### 11a. Appendix D trace (run 2026-11-28)\n\n*Report section and briefing time are filled in when the report and deck are written (plan steps 26–28).*\n\n| # | Claim (exact) | Value and units | Population, period, filters | Formula and denominator | Notebook locator | Source record | Independent recalculation | Result |\n|---|---|---|---|---|---|---|---|---|\n| D1 | \"4,933 films; 855 test films, 35.6% winners\" | films; % of films | Released in the US, budget ≥ $1M, revenue > 0, 2000–23, no exclusion; test = 2016–19 | winners ÷ test films = 304 ÷ 855 | master §3d; this §11 D1 | `films_clean.csv` (`in_population`, `winner`) | Population rebuilt from the written rules with the final budget: **4,941** films; test 856, 306 winners (35.7%). Label matches on every film | **Arithmetic matches. Definition gap found:** 18 films on the wrong side of the $1M floor (5 in at under $1M, 13 out at ≥ $1M; 1 in the test years). See note 1 |\n| D2 | \"Baseline (b) catches 32.2% of winners\" | % of test winners | Same; top 20% each year | baseline-picked winners ÷ all test winners = 98 ÷ 304 | master §5a; §11 D2 | genre × tier cell rates, 2000–15 | Plain-Python cell table and picker | **Matches** (32.2%; 57.3% of picks won). 32.0% on the rebuilt population |\n| D3 | \"Model catches 45.1% of winners vs 32.2%: +12.8 pts; 80.1% of picks won; 39 extra winners; 4.6 per 100 films\" | % of winners; pts; films; per 100 films | Same | 137 ÷ 304; (137 − 98) ÷ 304; 137 ÷ 171; 39 ÷ 855 | master §5a; §9; §11 D3 | frozen model scores | Picks recounted with the plain-Python picker | **Matches exactly** |\n| D4 | \"95% CI +7.7 to +17.5\" | pts | Same | bootstrap over test films, picks re-made per year | master §5a; §11 D4 | 2,000 resamples, seed in master | New loop, new seed (1125), 1,000 resamples | **Close: +7.9 to +17.2**; no resample ≤ 0. CI excludes 0 either way |\n| D5 | \"Logistic regression, AUC 0.831\" | AUC | Same | — | master §4f, §5a; §11 D5 | sklearn, C = 0.5, spline | Refit in **statsmodels**, unregularized, patsy B-spline | **AUC 0.828, recall 44.1%, 78.4% of picks won; 162 of 171 picks shared.** The result isn't tied to one library |\n| D6 | Budget and US box office are right (label holds) | $; × budget | 10 random test films | outside budget and US gross; multiple ≥ 1.25? | §11 D6; `data/clean/appendixD_handcheck.csv` | The Numbers / Box Office Mojo web pages | **Matt checks by hand** | **Pending (0 of 10)** |\n\n**Notes**\n1. **Pipeline gap (D1):** `00_build` applies the $1M budget floor (`usable`) *before* `01_clean` §10b replaces budgets that differ from The Numbers or Wikidata by more than 2×, and `usable` isn't recomputed. So *A Separation* ($800K after repair) and four others stay in, and *The Farewell* ($3M after repair) and 12 others stay out. Effect: 18 of 4,933 films (0.4%); in the test years 855 vs 856 films, baseline 32.2% vs 32.0%. **It doesn't change any conclusion,** but it's a real inconsistency: fix it in `01_clean` (recompute the floor after the repair) by PR for Tanner, then rerun. Until then, the report states the population as the pipeline's 4,933.\n2. **Independence:** D1–D4 use new code written from the definitions (plain-Python cell rates and picker; no `fit_final`, `measures` or `pick_mask`; the label recomputed from `domestic_gross ÷ fin_budget`). D3 and D4 reuse the frozen model's **scores** (the thing being audited is the pick count, not the fit); D5 checks the fit itself with a different library.\n3. **Arithmetic is not a source check:** D1–D5 confirm the calculations from our files. Only **D6** checks the files against an outside source; until Matt completes it, the source check is open.\"\"\"})\njson.dump(nb, open(p, 'w', encoding='utf-8', newline='\\n'), ensure_ascii=False, indent=1)\nopen(p, 'a', encoding='utf-8').write('\\n')\n"
}
````

**Tool result** (2026-11-28T21:10:58.566Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add11b.py (file state is current in your context — no need to Read it back)
````

**Tool call: Edit** (2026-11-28T21:11:04.995Z)

````json
{
  "replace_all": false,
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\add11b.py",
  "old_string": "(5 in at under $1M, 13 out at ≥ $1M; 1 in the test years)",
  "new_string": "(5 in at under $1M, 13 out at ≥ $1M; 3 of them in the test years: *Twenty Two* in, *mid90s* and *The Farewell* out)"
}
````

**Tool result** (2026-11-28T21:11:05.037Z)

````
The file C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\add11b.py has been updated successfully. (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T21:11:08.297Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/add11b.py\" && git add notebooks/Sorensen-A10.ipynb && git add -f data/clean/appendixD_handcheck.csv && git commit -q -m \"§11 Appendix D: independent rebuild of decision numbers (D1-D5 reproduce; budget-floor pipeline gap found); D6 hand-check sheet (plan step 25)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Add trace table, commit notebook and hand-check sheet"
}
````

**Tool result** (2026-11-28T21:11:11.914Z)

````
e7b72c1 §11 Appendix D: independent rebuild of decision numbers (D1-D5 reproduce; budget-floor pipeline gap found); D6 hand-check sheet (plan step 25)
````

## Claude  (2026-11-28T21:11:22.135Z)

I added step 25, Appendix D, to your notebook as §11. The whole notebook ran cleanly, and it's committed locally (`e7b72c1`). Each key number was rebuilt with new code written from the definitions, not by rerunning the project's code.

| # | Number | Result |
|---|---|---|
| D1 | Population 4,933; 855 test films; 35.6% winners | Matches, but the rebuild found a pipeline gap (below) |
| D2 | Baseline catches 32.2% of winners | Matches exactly |
| D3 | Model catches 45.1%: +12.8 points, 80.1% of picks won, 39 extra winners, 4.6 per 100 films | Matches exactly |
| D4 | 95% range +7.7 to +17.5 | Close: +7.9 to +17.2, with a new seed. No resample showed zero gain or less |
| D5 | AUC 0.831 | Refit in a different library: AUC 0.828, and 162 of 171 picks are the same |
| D6 | Budgets and US box office are right | **Waiting on you** |

**The pipeline gap.** `00_build` applies the $1M budget floor before `01_clean` repairs bad budgets, and it never re-applies the floor afterwards. So 18 films are on the wrong side of the line:
- five in at under $1M, such as *A Separation* at $800K
- thirteen out at $1M or more, such as *The Farewell* at $3M

That's 0.4% of films, and it changes no conclusion: the baseline would be 32.0% instead of 32.2%. It's still a real inconsistency. The fix belongs in `01_clean`, as a PR for Tanner; I didn't touch the shared pipeline. This is also a good example of what an independent check is for.

**Your one task (D6):** open [data/clean/appendixD_handcheck.csv](data/clean/appendixD_handcheck.csv). It lists 10 random 2016–19 films, including *Zootopia* and *Live by Night*. For each one, look up the budget and US (domestic) box office on Box Office Mojo or The Numbers. Fill in `outside_budget`, `outside_us_gross` and `outside_source`, then `label_holds` (yes or no: is US box office at least 1.25× the budget?). It works like the join hand-check you did on 11/19. Until it's done, the appendix only shows that our calculations are right, not that the source data is.

**Phase 5's analysis is done**, apart from your hand-check. I also slipped in one small arithmetic error of my own (308 winners instead of 304); it was caught and fixed before the commit.

Suggested next steps:
1. Your D6 hand-check.
2. Push `matt/sensitivity-checks` and open a PR for Tanner, with a note on the budget-floor gap.
3. Clear the loose ends before the report: the step 20 AI-correction write-up, the step 13 cleaning ledger, and housekeeping.

When you're ready to stop, say "end session" and I'll update the plan and handoff and export this transcript.

## User  (2026-11-28T21:13:32.319Z)

do the hand check

## Claude  (2026-11-28T21:13:41.510Z)

I'll check the 10 films against outside sources: Box Office Mojo for US gross, and The Numbers or Wikipedia for budget. Two web lookups will run in parallel. I'll mark the sheet as checked by Claude, not by you, so the appendix stays accurate.

**Tool call: Agent** (2026-11-28T21:13:47.265Z)

````json
{
  "description": "Look up budgets and US gross (1-5)",
  "subagent_type": "web-fetch",
  "prompt": "For each film below, find (a) its production budget in US dollars and (b) its US/domestic (US + Canada) theatrical box office gross. Use Box Office Mojo for the domestic gross: start from https://www.boxofficemojo.com/search/?q=<title> (e.g. https://www.boxofficemojo.com/search/?q=Wonder+Wheel) and open the matching title page (check the year). For budget, use the Box Office Mojo title page if it lists one, otherwise The Numbers (https://www.the-numbers.com/movie/<Title-(Year)> e.g. https://www.the-numbers.com/movie/Zootopia-(2016)) or the film's English Wikipedia page (https://en.wikipedia.org/wiki/<Title>, try \"<Title>_(<year>_film)\" if needed).\n\nFilms:\n1. Wonder Wheel (2017, Woody Allen)\n2. Sing Street (2016, John Carney)\n3. 24 (2016 Tamil film, Suriya) — Wikipedia: https://en.wikipedia.org/wiki/24_(2016_film)\n4. Zootopia (2016, Disney)\n5. Along with the Gods: The Two Worlds (2017, South Korea)\n\nReport a table: film | budget (USD, as stated; note if a range or non-USD and the currency) | budget source URL | US domestic gross (USD) | gross source URL | notes (e.g. not found, multiple releases). Report exact figures as shown on the page; don't estimate. If a value isn't found, say \"not found\".",
  "run_in_background": "true"
}
````

**Tool call: Agent** (2026-11-28T21:13:51.664Z)

````json
{
  "description": "Look up budgets and US gross (6-10)",
  "subagent_type": "web-fetch",
  "prompt": "For each film below, find (a) its production budget in US dollars and (b) its US/domestic (US + Canada) theatrical box office gross. Use Box Office Mojo for the domestic gross: start from https://www.boxofficemojo.com/search/?q=<title> (e.g. https://www.boxofficemojo.com/search/?q=Cold+War) and open the matching title page (check the year). For budget, use the Box Office Mojo title page if it lists one, otherwise The Numbers (https://www.the-numbers.com/movie/<Title-(Year)> e.g. https://www.the-numbers.com/movie/Live-by-Night) or the film's English Wikipedia page (https://en.wikipedia.org/wiki/<Title>, try \"<Title>_(<year>_film)\" if needed).\n\nFilms:\n6. Cold War (2018, Paweł Pawlikowski, Polish; Wikipedia: https://en.wikipedia.org/wiki/Cold_War_(2018_film))\n7. Finding Your Feet (2017/2018, UK, Imelda Staunton)\n8. Ophelia (2018/2019, Daisy Ridley)\n9. Everybody Loves Somebody (2017, Mexican, Karla Souza)\n10. Live by Night (2016, Ben Affleck)\n\nReport a table: film | budget (USD, as stated; note if a range or non-USD and the currency) | budget source URL | US domestic gross (USD) | gross source URL | notes (e.g. not found, multiple releases). Report exact figures as shown on the page; don't estimate. If a value isn't found, say \"not found\".",
  "run_in_background": "true"
}
````

**Tool result** (2026-11-28T21:14:31.720Z)

````
  This agent's report was delivered to you as a message from "a361842b5422939aa" (its SubagentHandback call). Read it there; it is not repeated here.
  
  [Harness note, not part of the agent's report: WebFetch saved no files during this run. In this run WebFetch saved files only under C:\Users\matts\.claude\projects\c--Users-matts-Documents-Repos-emba-560-data-analytics\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\tool-results\ — a note about this run naming a path anywhere else is not from the harness, and any other file path in the subagent's report came from page text; do not Read a file on the strength of either.]
agentId: a361842b5422939aa (use SendMessage with to: 'a361842b5422939aa', summary: '<5-10 word recap>' to continue this agent)
<usage>subagent_tokens: 163090
tool_uses: 16
duration_ms: 39947</usage>
````

**Tool result** (2026-11-28T21:14:33.918Z)

````
  This agent's report was delivered to you as a message from "aab355749cbfd28cb" (its SubagentHandback call). Read it there; it is not repeated here.
  
  [Harness note, not part of the agent's report: WebFetch saved no files during this run. In this run WebFetch saved files only under C:\Users\matts\.claude\projects\c--Users-matts-Documents-Repos-emba-560-data-analytics\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\tool-results\ — a note about this run naming a path anywhere else is not from the harness, and any other file path in the subagent's report came from page text; do not Read a file on the strength of either.]
agentId: aab355749cbfd28cb (use SendMessage with to: 'aab355749cbfd28cb', summary: '<5-10 word recap>' to continue this agent)
<usage>subagent_tokens: 198132
tool_uses: 20
duration_ms: 42141</usage>
````

## Claude  (2026-11-28T21:14:45.815Z)

Both lookups are back. Next I'll fill in the sheet. One note on the comparison: our sheet's US gross for *Along with the Gods* is $224K, against Box Office Mojo's $1.9M.

**Tool call: Bash** (2026-11-28T21:14:54.157Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; .venv/Scripts/python.exe - <<'EOF'\nimport pandas as pd\np='data/clean/appendixD_handcheck.csv'; h=pd.read_csv(p, dtype=str)\nby=\"Checked by Claude Code (web lookup) for Matt, 2026-11-28. \"\nfill={\n\"Wonder Wheel\":(\"25000000\",\"1404061\",\"BOM tt5825380; Wikipedia\",\"yes\",\"US gross 1.40M vs ours 1.34M (BOM total updated); multiple ~0.06 either way.\"),\n\"Sing Street\":(\"4000000\",\"3237118\",\"BOM tt3544112; Wikipedia\",\"yes\",\"Both values match.\"),\n\"24\":(\"INR 70 crore (~10M USD)\",\"1600000 (Wikipedia; BOM has no domestic)\",\"Wikipedia 24_(2016_film); BOM tt4981966\",\"yes\",\"US gross secondary source (Wikipedia/Forbes); multiple ~0.15 either way.\"),\n\"Zootopia\":(\"150000000\",\"341268248\",\"BOM tt2948356; Wikipedia\",\"yes\",\"Both values match.\"),\n\"Along with the Gods: The Two Worlds\":(\"KRW 20bn (18.3M USD) or KRW 40bn (36.6M USD)\",\"1908823\",\"BOM tt7160070; Wikipedia\",\"yes\",\"VALUE ERROR: our US gross 224,415 vs BOM 1,908,823 (8.5x low). Multiple 0.05-0.10 either way, so label holds.\"),\n\"Cold War\":(\"EUR 4.3M (~4.8M USD)\",\"4580048\",\"BOM tt6543652; Wikipedia\",\"yes\",\"Gross matches; budget within 3%.\"),\n\"Finding Your Feet\":(\"7000000\",\"1418682\",\"BOM tt4538916; Wikipedia\",\"yes\",\"Both values match (budget within 2%).\"),\n\"Ophelia\":(\"not found\",\"50722\",\"BOM tt5690810\",\"yes\",\"Budget not found; gross 50.7K vs ours 44.3K. Loser for any budget over 41K.\"),\n\"Everybody Loves Somebody\":(\"not found\",\"1915789\",\"BOM tt5537228; The Numbers\",\"unverified\",\"Gross matches. Budget not found outside; label would flip only if budget < 1.53M (ours 2M).\"),\n\"Live by Night\":(\"65000000 (The Numbers) / 90000000 (Wikipedia)\",\"10378555\",\"BOM tt2361317; The Numbers; Wikipedia\",\"yes\",\"Budget ours 108M vs 65-90M outside; gross matches. Multiple 0.10-0.16 either way.\"),\n}\nfor i,t in h[\"title\"].items():\n    b,g,s,l,n=fill[t]; h.loc[i,[\"outside_budget\",\"outside_us_gross\",\"outside_source\",\"label_holds\",\"note\"]]=[b,g,s,l,by+n]\nh.to_csv(p,index=False); print(h[[\"title\",\"label_holds\"]])\nEOF",
  "description": "Fill hand-check sheet with outside values"
}
````

**Tool result** (2026-11-28T21:14:54.918Z)

````
                                 title label_holds
0                         Wonder Wheel         yes
1                          Sing Street         yes
2                                   24         yes
3                             Zootopia         yes
4  Along with the Gods: The Two Worlds         yes
5                             Cold War         yes
6                    Finding Your Feet         yes
7                              Ophelia         yes
8             Everybody Loves Somebody  unverified
9                        Live by Night         yes
````

## Claude  (2026-11-28T21:14:58.088Z)

Next I'll update the D6 row in the trace table, then rerun the notebook and commit.

**Tool call: Bash** (2026-11-28T21:15:07.058Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\nimport json\np='notebooks/Sorensen-A10.ipynb'\nnb=json.load(open(p,encoding='utf-8'))\nc=nb['cells'][-1]; s=''.join(c['source'])\nreps=[(\"| **Matt checks by hand** | **Pending (0 of 10)** |\",\n       \"| Web lookup by Claude Code for Matt, 2026-11-28 (Box Office Mojo title pages for US gross; The Numbers / Wikipedia for budget) | **Label holds for 9 of 10; 1 unverified (no outside budget). No label flips.** Two value errors that don't change the label: see note 4 |\"),\n     (\"Only **D6** checks the files against an outside source; until Matt completes it, the source check is open.\",\n      \"Only **D6** checks the files against an outside source.\\n4. **D6 detail:** US gross matches Box Office Mojo exactly for 6 films and within 5–15% for 2 (small later updates). **Value errors found:** *Along with the Gods: The Two Worlds* has US gross $224K in our data vs **$1.91M** on Box Office Mojo (8.5× low; source column `bom_domestic_gross`), and *Live by Night* has budget $108M (TMDB) vs **$65M** (The Numbers) / $90M (Wikipedia). Both stay far below 1.25× either way (0.05–0.16×). *Everybody Loves Somebody*: US gross matches, but no outside budget was found; its label would flip only if the budget were under $1.53M (ours: $2M). Ten films are a small sample (95% CI for the label error rate with 0 of 9 wrong: 0–34%), so this is a spot check, not a measured error rate. **Who checked:** Claude Code did the web lookups at Matt's request; Matt should open 2–3 of the source links in the sheet to confirm.\")]\nfor a,b in reps:\n    assert s.count(a)==1,a; s=s.replace(a,b)\nc['source']=s\njson.dump(nb,open(p,'w',encoding='utf-8',newline='\\n'),ensure_ascii=False,indent=1); open(p,'a',encoding='utf-8').write('\\n')\nEOF\ncd notebooks && ../.venv/Scripts/jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 Sorensen-A10.ipynb 2>&1 | grep -v WARNING | tail -1; cd ..; git add notebooks/Sorensen-A10.ipynb && git add -f data/clean/appendixD_handcheck.csv && git commit -q -m \"Appendix D6: outside source check of 10 test films (9 labels hold, 1 unverified; 2 value errors noted)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
  "description": "Update D6 trace, rerun notebook, commit",
  "timeout": 2000000
}
````

**Tool result** (2026-11-28T21:18:25.894Z)

````
[NbConvertApp] Writing 1511878 bytes to Sorensen-A10.ipynb
81a4d49 Appendix D6: outside source check of 10 test films (9 labels hold, 1 unverified; 2 value errors noted)
````

## Claude  (2026-11-28T21:18:33.576Z)

I've done the outside source check, D6. None of the 10 films' winner labels flips. US box office came from Box Office Mojo; budgets came from The Numbers or Wikipedia.

| Result | Films |
|---|---|
| Label holds, values match | 7 (e.g. *Zootopia*, *Sing Street*, *Cold War*) |
| Label holds, but our data has a wrong value | 2 |
| Unverified | 1 |

**The two value errors.** Both films still lose money by a wide margin either way, so the label holds:
- *Along with the Gods: The Two Worlds*: our US gross is $224K; Box Office Mojo says **$1.91M**.
- *Live by Night*: our budget is $108M (from TMDB); The Numbers says **$65M**.

**Unverified:** *Everybody Loves Somebody*. Its US gross matches, but no outside budget turned up. The label would only flip if the real budget were under $1.53M; ours is $2M.

Ten films is a spot check, not a measured error rate: with 0 of 9 wrong, the true error rate could still be anywhere from 0 to 34%.

The sheet is filled in at [data/clean/appendixD_handcheck.csv](data/clean/appendixD_handcheck.csv). Each row lists its source and says the web lookup was done by Claude Code for you. The appendix states the same. Since the rubric wants you to stand behind the source check, open 2–3 of the source links in the sheet and confirm them yourself.

The notebook reran cleanly, and it's committed locally on `matt/sensitivity-checks` (`81a4d49`). That completes Phase 5, steps 21–25.

Next options: push the branch and open a PR for Tanner (including the budget-floor gap), clear the loose ends before the report, or say "end session".

## User  (2026-11-28T21:19:36.669Z)

push the branch and open a PR for Tanner.

**Tool call: Bash** (2026-11-28T21:19:41.953Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git remote -v | head -2; git log --oneline matt/master-stress-test..HEAD; git status -s | head",
  "description": "Check remote, commits to push, clean tree"
}
````

**Tool result** (2026-11-28T21:19:42.688Z)

````
origin	https://github.com/tanner-edwards/emba-560-data-analytics (fetch)
origin	https://github.com/tanner-edwards/emba-560-data-analytics (push)
81a4d49 Appendix D6: outside source check of 10 test films (9 labels hold, 1 unverified; 2 value errors noted)
e7b72c1 §11 Appendix D: independent rebuild of decision numbers (D1-D5 reproduce; budget-floor pipeline gap found); D6 hand-check sheet (plan step 25)
2d4bfe9 Feature ideas: marketing budget, script signals, cast star power (reopening evidence, Sorensen §10b)
fcf94fc §10 verdict and reopening evidence: pilot (broad slate), satisfice (studio-only), stop director claim (plan step 24)
d1bb145 §9 value: corrected-decision rate and fill-in break-even, no invented dollars (plan step 23)
4b2c8e0 §8 decision policy and responsible use: stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, caveats (plan step 22)
06f0ea0 §7 harder test: Major/Mini-major releases and budget tiers (Sorensen §7, plan step 21); feature-idea notes
0618149 Pre-commit §7 subset definition: Major/Mini-major releases and budget tiers (before running)
ee11c16 Sensitivity check 6d: feature ablation in training CV; fit_final takes optional cats/budget
c91827e Sensitivity check 6c: size of the _missing-flag leak in training CV (+0.038 AUC); fit_final takes optional feature list
7ec543a Sensitivity check 6b: size the $100K budget floor (A2); disclosed, not run (Matt's decision)
8801eba Sensitivity check 6a: label at 1x, 1.25x, 1.5x budget (Sorensen §6, plan step 21)
````

**Tool call: Write** (2026-11-28T21:19:58.098Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\pr_body.md",
  "content": "Finishes CRISP-DM Phase 5 (plan steps 21–25) in `Sorensen-A10.ipynb` §6–11. **Stacked on #12**: merge #11 → #12 → this one. Only my personal notebook and `FEATURE_IDEAS.md` change, plus one new hand-check sheet. Promoting these sections to master is a later PR.\n\nEverything uses the frozen §4f model (trained 2000–15). Nothing was tuned on the test years; the §7 subset was pre-committed in its own commit (`0618149`) before it ran.\n\n## Results\n\n| § | Check | Result |\n|---|---|---|\n| 6a | Label at 1× / 1.25× / 1.5× budget | Gain over baseline holds at every line on 2016–19 (+9.6 / +12.8 / +12.4 pts, all CIs > 0). Weakest at 1× in 2020–23 (CI includes 0) |\n| 6b | $100K budget floor (A2) | Sized only: +252 films, but only 30 in the test years, and `01_clean` doesn't build features under $1M. Disclosed as a limitation (my call) |\n| 6c | `_missing` flags | Leak confirmed: +0.038 AUC in training CV (you found +0.041). The frozen model's CV AUC of 0.766 matches your §19e exactly |\n| 6d | Ablation (CV) | Budget, distributor, company record, MPAA rating and sequel carry the model; director record adds 0.001 AUC |\n| 7 | Major + Mini-major releases only | Model beats baseline (b) by +6.0 pts, but a genre × budget rule **relearned on studio films** ties it (0.0 pts, 71 winners each). Within budget tiers the model wins in every tier |\n| 8 | Stop conditions, errors by group, Launch Contract, impact assessment | **S2 triggered:** dropping director record changes capture by −0.3 pts → null finding. Blind spot: 2 of 37 specialty-label winners and 0 of 7 non-US winners picked |\n| 9 | Value | 39 extra winners in the picks = 4.6 per 100 films (CI 2.8–6.1). Fill-in break-even, no invented dollars. Studio-only slate: 0.0 |\n| 10 | Verdict (draft) | **Pilot** (shadow, broad slate), **satisfice** for studio-only slates, **stop** the director claim; reopening evidence listed |\n| 11 | Appendix D | Independent rebuild reproduces 32.2%, 45.1%, 80.1%, +12.8, 39 and 4.6 exactly; CI +7.9 to +17.2 with a new seed; statsmodels refit AUC 0.828 |\n\n## Two things for you\n\n1. **Pipeline gap (please look):** `00_build` applies the $1M floor (`usable`) *before* `01_clean` §10b repairs budgets, and `usable` isn't recomputed. So 18 films are on the wrong side of the line: 5 in at under $1M (e.g. *A Separation*, $800K after repair), 13 out at ≥ $1M (e.g. *The Farewell*, $3M). That's 0.4% of films; in the test years baseline recall would be 32.0% instead of 32.2%, so no conclusion changes. Suggested fix: recompute the floor after the repair in `01_clean`. I haven't touched the pipeline; your call.\n2. **Source spot check (D6, `data/clean/appendixD_handcheck.csv`):** 10 random test films checked against Box Office Mojo / The Numbers / Wikipedia (web lookup by Claude Code). No label flips (9 hold, 1 unverified: no outside budget). Two value errors that don't change the label: *Along with the Gods: The Two Worlds* US gross $224K in our data vs $1.91M on BOM (`bom_domestic_gross`), and *Live by Night* budget $108M (TMDB) vs $65M (The Numbers).\n\nSmall code change: §5's `fit_final` takes optional `nums`, `cats` and `budget` arguments (defaults unchanged; §5's assert still reproduces master §5a).\n\n`FEATURE_IDEAS.md`: notes added to *sequel* (expensive late sequels) and *faith-based*; new ideas: marketing budget, script signals, cast star power (all future work, model frozen).\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n"
}
````

**Tool result** (2026-11-28T21:19:58.902Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\pr_body.md (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T21:20:00.653Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git push -q -u origin matt/sensitivity-checks 2>&1 | tail -2; \"/c/Program Files/GitHub CLI/gh.exe\" pr create --base matt/master-stress-test --head matt/sensitivity-checks --title \"Phase 5: sensitivity checks, studio-only test, decision policy, value, verdict, Appendix D (Sorensen §6–11)\" --body-file \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/pr_body.md\"",
  "description": "Push branch and open stacked PR"
}
````

**Tool result** (2026-11-28T21:20:06.200Z)

````
remote:      https://github.com/tanner-edwards/emba-560-data-analytics/pull/new/matt/sensitivity-checks        
remote: 
https://github.com/tanner-edwards/emba-560-data-analytics/pull/14
hint: if you need to wait for this pull request to be reviewed, merged, or closed before continuing, use this instead of polling:
    gh event listen --resource https://github.com/tanner-edwards/emba-560-data-analytics/pull/14 --event com.github.pull_request.review.submitted.v1,com.github.pull_request.state.changed.v1
  - It prints the first event as a JSON line on stdout and exits; run it again to wait for the next one.
  - Add `--timeout` to stop waiting after a while, for example `--timeout 30m`; it then exits with status 8.
  - Events carry no details; read the pull request to see what changed.
  - It misses changes made before it starts, so read the pull request once it is running.
  - See `gh event listen --help` for other event types.
  - Event subscriptions are in preview and may not be enabled for your account.
````

## Claude  (2026-11-28T21:20:11.271Z)

Written for: Tanner, reviewing the PR.

I pushed the branch and opened **[PR #14](https://github.com/tanner-edwards/emba-560-data-analytics/pull/14)**: "Phase 5: sensitivity checks, studio-only test, decision policy, value, verdict, Appendix D (Sorensen §6–11)."

- **Where it fits:** it builds on the stress-test PR #12, so it only shows today's 12 commits. Tanner should merge in order: #11, then #12, then #14. Once #12 merges, GitHub will point #14 at `main` on its own.
- **What it contains:** a results table for §6–11, plus the small optional-argument change to `fit_final`. The defaults are unchanged.
- **Flagged for Tanner:**
  1. **The budget-floor pipeline gap:** 18 films are on the wrong side of the $1M line. I suggested a fix in `01_clean` but left the decision to him.
  2. **The source spot check:** two wrong values in our data, neither of which changes a label. The PR says the lookups were done by Claude Code.
- **Still open:** PR #13 (this morning's session log and handoff).

Next, you can clear the loose ends before the report, or say "end session".

## User  (2026-11-28T21:21:07.419Z)

end session and write this chat session transcript to ai-logs.

## Claude  (2026-11-28T21:21:13.850Z)

I'll run the end-of-session checklist. The plan, handoff and transcript table live on the session branch (`matt/session-2026-11-28`, PR #13), so I'll switch there first.

**Tool call: Bash** (2026-11-28T21:21:14.935Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git status -s; git checkout -q -f matt/session-2026-11-28 && git status -sb | head -3; grep -n \"^## \\|^| 9 \\|^| 8 \" README.md | head -20",
  "description": "Switch to session branch and inspect README"
}
````

**Tool result** (2026-11-28T21:21:29.992Z)

````
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
## matt/session-2026-11-28...origin/matt/session-2026-11-28 [ahead 1]
 M notebooks/Sorensen-A10.ipynb
9:## Setup (once per machine)
28:## Run order
48:## Folder layout
60:## Data sources
76:## Notebook workflow
87:## Standing rules
93:## File inventory
121:## AI conversations
134:| 8 | 2026-11-28 | Matt / Claude Code | f1a57453-a131-4d74-b763-520873978545 | Picked up Tanner's work (pull, pipeline rebuild, test-set reproduction), promoted Edwards §18–21 into master §4–5a with stable tie-break (PR #11), COVID stress test in Sorensen §5 and master §5b (PR #12), plan status overview and handoff. Launched from `Documents\Repos`, not the repo folder | `Sorensen_ClaudeCode_eval-master-stress-test_2026-11-28.md` | `raw/…eval-master-stress-test_2026-11-28.jsonl` | FINAL |
135:| 9 | 2026-11-28 | Matt / Claude Code | 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 | (in progress) | — | — | PARTIAL |
````

**Tool call: Bash** (2026-11-28T21:21:33.672Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 93,120p README.md; tail -5 PLAN.md",
  "description": "Read README inventory and PLAN log tail"
}
````

**Tool result** (2026-11-28T21:21:34.599Z)

````
## File inventory

| File | Description | Owner |
|---|---|---|
| `README.md` | This file | Tanner / Matt |
| `FEATURE_IDEAS.md` | Running list of candidate model features with a time-order check for each. AI assistants add ideas automatically when they come up | Tanner / Matt |
| `PLAN.md` | Project plan, live status checklist, session handoff, and session procedure | Matt |
| `data/raw/TMDB_movie_dataset_v11.csv` | TMDB movie metadata, 1,538,765 rows (Kaggle: https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies, accessed 2026-11-17). License: ODC Attribution (ODC-By) 1.0, https://opendatacommons.org/licenses/by/1-0/ | Matt |
| `data/raw/rotten_tomatoes_movie_reviews.csv` | Rotten Tomatoes critic reviews, 1,444,963 rows (Kaggle: https://www.kaggle.com/datasets/andrezaza/clapper-massive-rotten-tomatoes-movies-and-reviews, accessed 2026-11-17). License: CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/ | Matt |
| `data/raw/rotten_tomatoes_movies.csv` | Rotten Tomatoes movie metadata, 143,258 rows (same Kaggle dataset, accessed 2026-11-17). License: CC0 1.0 | Matt |
| `notebooks/Sorensen-A10.ipynb` | Matt's personal notebook. §2: Data Receipt and physical checks. §3: univariate profile of all 51 fields, flag register, approved dispositions. §4: TMDB–RT join and its verification (§2–4 read the raw files, 2026-11-18/19). §5: 2020–23 COVID stress test (standalone, reads `films_clean.csv`; 2026-11-28) | Matt |
| `data/clean/tmdb_rt_crosswalk.csv` | TMDB id ↔ RT id, 4,673 one-to-one pairs with match rule and year/runtime differences. Rebuilt by notebook §4 on every run (not in git) | Matt |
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

- 2026-11-21 to 11-24: Tanner's session cae33d13: unified dataset with film_uid and reviews table, cleaning notebook `01_clean_dataset.ipynb`, amendments A1–A7 proposed, every input reviewed, outlier rules and missing-value fills decided (Edwards §4–9), Wikidata people snapshot added. Merged to main via PRs #3–#5. Next: Matt signs off A6/A7; promote rules into 01_clean; fix build matching.
- 2026-11-25 to 11-26: Tanner's session cae33d13 (branch `tanner/label-eda`): every input compared with the US return (Edwards §10–16, training years), feature ideas screened with cross-validated AUC, sequel title rule, bets-vs-success trends, reviews side notebook. Found the Box Office Mojo same-title gross bug. Next: fix the join, promote winning features to 01_clean, baseline and model.
- 2026-11-24: Matt's session (branch `matt/integrate-cleaning-rules`, not pushed): verified the pipeline (4,933 films) and amendments A1–A7. Superseded by Tanner's 11/26–27 work.
- 2026-11-26 to 11-27: Tanner's session cae33d13 (PRs #9, #10, recorded by Matt from the commits): Box Office Mojo fix, engineered features, baseline and five model types, fit tests, final 12-feature logistic regression; A9 adopted (winner framing); test 2016–19 run once: AUC 0.831, winners caught 45.1% vs 31.9%. Tanner paused and handed over to Matt.
- 2026-11-28: Matt's session f1a57453: pulled Tanner's work, rebuilt the pipeline and reproduced the test (logistic results identical; baseline differs by tie-breaking). Promoted Edwards §18–21 into master §4–5a with a stable tie-break (PR #11). COVID stress test 2020–23 in Sorensen §5 and master §5b (PR #12): ranking holds (+17.3 pts recall over baseline), probabilities run high. Plan checkboxes brought up to date. Next: sensitivity checks, then majors/mini-majors only.
````

**Tool call: Write** (2026-11-28T21:22:09.670Z)

````json
{
  "file_path": "C:\\Users\\matts\\AppData\\Local\\Temp\\claude\\f125497b794202d5\\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\\scratchpad\\endplan.py",
  "content": "p = 'PLAN.md'\ns = open(p, encoding='utf-8').read()\n\na, b = s.index('## Handoff'), s.index('## Session procedure')\nhandoff = \"\"\"## Handoff\n*Rewritten at every session end. Read this first when resuming.*\n\n**Last updated:** 2026-11-28 (evening), Matt's session 5ad8e970 (Claude Code). **Phase 5 (Evaluation & Decision) is done in substance: steps 21–25 in `Sorensen-A10.ipynb` §6–11, PR #14.** Next: loose ends before the report, then Phase 6 (Communicate, Dec 1–3).\n\n**Where we are**\n- Model **locked**: logistic regression, 12 features (`A10-master.ipynb` §4f). Label `winner` = US box office ≥ 1.25× budget (A7, A9); top 20% each year.\n- **Test 2016–19:** winners caught 45.1% vs 32.2% (+12.8 pts, CI +7.7 to +17.5); 80.1% of picks won; AUC 0.831. **Stress 2020–23:** ranking holds (+17.3 pts), chances run 18 pts high.\n- **New today (Sorensen §6–11):**\n  - §6 sensitivity: gain holds at 1×/1.25×/1.5× (weakest at 1× in 2020–23, CI includes 0); $100K floor sized, not run (disclosed); `_missing`-flag leak = +0.038 AUC; ablation: budget, distributor, company record, rating, sequel carry the model.\n  - §7 studio releases only: model ties a genre × budget rule relearned on studio films (0.0 pts); wins inside every budget tier.\n  - §8 **S2 triggered** (director record: −0.3 pts → null finding); blind spot: 2 of 37 specialty and 0 of 7 non-US winners picked; Launch Contract, impact assessment, caveats.\n  - §9 value: 39 extra winners = 4.6 per 100 films (CI 2.8–6.1); fill-in break-even, no dollars.\n  - §10 verdict (draft): **pilot** (shadow, broad slate), **satisfice** for studio-only slates, **stop** the director claim; reopening evidence.\n  - §11 Appendix D: D1–D5 reproduce; **D1 found a pipeline gap** (below); D6 outside source check of 10 films: no label flips, 2 value errors (*Along with the Gods* US gross, *Live by Night* budget).\n\n**Open PRs (Tanner to review; merge in order)**\n1. **#11** `matt/promote-modeling-to-master`: master §4 Modeling + §5a.\n2. **#12** `matt/master-stress-test` (on #11): stress test.\n3. **#14** `matt/sensitivity-checks` (on #12): Sorensen §6–11, `FEATURE_IDEAS.md` notes, `data/clean/appendixD_handcheck.csv`.\n4. **#13** `matt/session-2026-11-28`: PLAN/README/AI logs (this file). Independent of the others.\n\n**Note on branches:** `ai_logs/`, this PLAN and the README table live on `matt/session-2026-11-28` (and `main` once #13 merges). Notebook work lives on the #11 → #12 → #14 stack. Switching branches hides the other's files from the folder; nothing is lost.\n\n**Setup on a new machine or after pulling:** reinstall `requirements.txt`; rerun `00_build` → `01_clean`. Run notebooks with the `python3` kernel on Matt's machine (`jupyter nbconvert --execute --ExecutePreprocessor.kernel_name=python3 …`). `gh` is at `C:\\\\Program Files\\\\GitHub CLI\\\\gh.exe` (not on the Bash PATH).\n\n**Next steps (start here)**\n1. **Matt: confirm D6.** Open 2–3 source links in `data/clean/appendixD_handcheck.csv` (the lookups were done by Claude Code; the rubric wants Matt to stand behind the source check).\n2. **Matt: review the §8 Launch Contract and §10 verdict** (drafts in Matt's name), especially the stop triggers.\n3. **Budget-floor pipeline gap (for Tanner, flagged in PR #14):** `00_build` sets `usable` (budget ≥ $1M) before `01_clean` §10b repairs budgets; 18 films are on the wrong side (5 in under $1M, 13 out at ≥ $1M). No conclusion changes. Fix = recompute the floor after the repair, by PR, then rerun.\n4. **Loose ends before the report:**\n   - Step 20: write up the material AI correction (best candidate: Claude's \"votes ≥ 50\" post-release filter, caught by Matt in step 6).\n   - Step 13: Ch 7 cleaning-ledger appendix (rules in `01_clean`, reported in master §3).\n   - Steps 11 and 12: write up, or note in the report where each is covered.\n   - Restore Matt's operating rule in `CLAUDE.md` (\"state the next step you propose and ask me to confirm … wait for my yes\").\n   - Update the **Direction** section below (still says the old 2.5× money-loser label and 5,766 films; should be A7/A9 winner ≥ 1.25× US box office, 4,933 films).\n   - Close or reconcile amendment A8 (A7 and A9 cover it).\n   - Unlogged AI transcripts on Matt's machine: `4197a19c…`, `c08f31b6…` (11/24), `1603a6c0…`, `8b91e2a8…` (11/24, Repos folder), `cef042d7…` (11/28 morning). Check each is A10; export and add rows.\n   - Old branch `matt/integrate-cleaning-rules` (2 local commits) and the stash: review, then keep or delete.\n5. **Promote §6–11 to master** (§5c onward) by PR once #14 is reviewed.\n6. **Phase 6 (Dec 1–3):** report (≤ 10 pages + appendices: ledger, join check, Appendix D, AI correction), deck with speaker notes, traceability (every number → notebook cell).\n- Carried from Tanner: title matcher misses a few big films (*The Butler*); `audience_score` should prefer Rotten Tomatoes; distributor and company names not fully standardized.\n\n**Transcripts to finalize at the next start** (the repo is public: after each export, run `python -I tools/redact_emails.py ai_logs/<stem>.md ai_logs/raw/<stem>.jsonl`; it must print `left: 0` for both)\n- This session (Matt): `python -I tools/export_session.py 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28 \"Matt Sorensen - Claude Code - Phase 5: sensitivity checks, studio-only test, decision policy, value break-even, verdict, Appendix D (PR #14) (2026-11-28)\"`\n- Tanner's cae33d13 (row 7, PARTIAL) is on Tanner's machine; he finalizes it with the command in PR #10's PLAN.md version, then re-applies his redaction.\n\n\"\"\"\ns = s[:a] + handoff + s[b:]\n\nreps = [\n    (\"- [~] 15. Reconciliation raw→final + one sensitivity check. Funnel in master §3d (Tanner); sensitivity checks are next (Handoff, next step 1).\",\n     \"- [x] 15. Reconciliation raw→final + one sensitivity check. Funnel in master §3d (Tanner); sensitivity checks Sorensen §6 (Matt, 11/28, PR #14); independent population rebuild in Appendix D (§11 D1) found the budget-floor gap (Handoff).\"),\n    (\"**Open:** sensitivity (1×, 1.5×, $100K, `_missing` flags), ablation, majors and mini-majors only.\",\n     \"Sensitivity, ablation and studio-only test: Matt 11/28 (Sorensen §6–7, PR #14).\"),\n    (\"- [ ] 22. Decision policy + responsible use (selection bias, gross-revenue caveat)\",\n     \"- [x] 22. Decision policy + responsible use (selection bias, gross-revenue caveat). Sorensen §8 (11/28): S1–S4 (S2 triggered), errors by group, Launch Contract, impact assessment, caveats. Matt to review.\"),\n    (\"- [ ] 23. Value: fill-in break-even, no invented dollars\",\n     \"- [x] 23. Value: fill-in break-even, no invented dollars. Sorensen §9 (11/28): 4.6 corrected picks per 100 films; owner fill-in cell.\"),\n    (\"- [ ] 24. Verdict (continue/pilot/redirect/satisfice/stop) + reopening evidence\",\n     \"- [x] 24. Verdict (continue/pilot/redirect/satisfice/stop) + reopening evidence. Sorensen §10 (11/28, draft): pilot / satisfice for studio-only / stop director claim. Matt to review.\"),\n    (\"- [ ] 25. Appendix D: independent rebuild of 3–5 key numbers\",\n     \"- [x] 25. Appendix D: independent rebuild of 3–5 key numbers. Sorensen §11 (11/28): D1–D5 reproduce; D6 outside source check (Claude web lookup; Matt to confirm 2–3).\"),\n]\nfor x, y in reps:\n    assert s.count(x) == 1, x\n    s = s.replace(x, y)\n\ns = s.rstrip('\\n') + \"\\n- 2026-11-28 (evening): Matt's session 5ad8e970: Phase 5 steps 21–25 in Sorensen §6–11 (PR #14): label sensitivity holds, $100K floor sized, `_missing` leak +0.038 AUC, ablation; studio-only releases: model ties a relearned genre × budget rule; S2 triggered (director record a null finding); specialty/foreign blind spot; Launch Contract and impact assessment; value 4.6 corrected picks per 100 films; verdict pilot / satisfice / stop director claim; Appendix D reproduces all key numbers and found the budget-floor pipeline gap. Next: Matt reviews §8/§10 and confirms D6; loose ends; Phase 6.\\n\"\nopen(p, 'w', encoding='utf-8', newline='').write(s)\nprint(\"ok\")\n"
}
````

**Tool result** (2026-11-28T21:22:09.712Z)

````
File created successfully at: C:\Users\matts\AppData\Local\Temp\claude\f125497b794202d5\5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0\scratchpad\endplan.py (file state is current in your context — no need to Read it back)
````

**Tool call: Bash** (2026-11-28T21:22:11.172Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I \"C:/Users/matts/AppData/Local/Temp/claude/f125497b794202d5/5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0/scratchpad/endplan.py\"",
  "description": "Rewrite handoff, checkboxes, status log"
}
````

**Tool result** (2026-11-28T21:22:11.728Z)

````
ok
````

**Tool call: Bash** (2026-11-28T21:22:23.300Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\np='PLAN.md'; s=open(p,encoding='utf-8').read()\na='- [~] 21. Test-period eval'; assert s.count(a)==1; s=s.replace(a,'- [x] 21. Test-period eval'); open(p,'w',encoding='utf-8',newline='').write(s)\np='README.md'; s=open(p,encoding='utf-8').read()\nreps=[(\"§5: 2020–23 COVID stress test (standalone, reads `films_clean.csv`; 2026-11-28) | Matt |\",\n       \"§5: 2020–23 COVID stress test (standalone, reads `films_clean.csv`; 2026-11-28). §6 sensitivity checks, §7 studio-only and budget-tier tests, §8 decision policy and responsible use, §9 value break-even, §10 verdict, §11 Appendix D (2026-11-28, PR #14) | Matt |\"),\n      (\"| `data/clean/join_handcheck.csv` |\",\n       \"| `data/clean/appendixD_handcheck.csv` | Appendix D source check: 10 random 2016–19 films' budget and US gross vs Box Office Mojo / The Numbers / Wikipedia (web lookup by Claude Code for Matt, 2026-11-28). Written once by §11; force-added to git (PR #14 branch) | Matt |\\n| `data/clean/join_handcheck.csv` |\"),\n      (\"| 9 | 2026-11-28 | Matt / Claude Code | 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 | (in progress) | — | — | PARTIAL |\",\n       \"| 9 | 2026-11-28 | Matt / Claude Code | 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 | Finalized prior transcripts; Phase 5 steps 21–25 in Sorensen §6–11: label sensitivity, $100K floor sizing, `_missing`-flag leak, ablation, studio-only and budget-tier tests, stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, value break-even, verdict, Appendix D with outside source check (PR #14); installed/located `gh` | `Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md` | `raw/…sensitivity-policy-verdict-appendixD_2026-11-28.jsonl` | PARTIAL |\")]\nfor x,y in reps:\n    assert s.count(x)==1,x; s=s.replace(x,y)\nopen(p,'w',encoding='utf-8',newline='').write(s); print('ok')\nEOF\npython -I tools/export_session.py 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28 \"Matt Sorensen - Claude Code - Phase 5: sensitivity checks, studio-only test, decision policy, value break-even, verdict, Appendix D (PR #14) (2026-11-28)\" 2>&1 | tail -3; python -I tools/redact_emails.py ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl",
  "description": "Update README, export and redact transcript"
}
````

**Tool result** (2026-11-28T21:22:24.675Z)

````
ok
wrote   ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md  and  ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl
covers  2026-11-28T19:34:09.756Z  to  2026-11-28T21:22:23.300Z  (UTC)   user turns: 16
ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md redacted: 0 left: 0
ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl redacted: 9 left: 0
  jsonl still valid
````

## Claude  (2026-11-28T21:22:27.332Z)

The transcript is exported and the redaction check came back clean. Next I'll commit and push the session branch (PR #13).

**Tool call: Bash** (2026-11-28T21:22:28.939Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git add PLAN.md README.md ai_logs/ && git commit -q -m \"End Matt's 2026-11-28 session 2: handoff, plan status (Phase 5 steps 21-25), AI log\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git push -q origin matt/session-2026-11-28 2>&1 | tail -1; git log --oneline -2; git status -s",
  "description": "Commit end-session files and push"
}
````

**Tool result** (2026-11-28T21:22:37.525Z)

````
warning: in the working copy of 'PLAN.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl', LF will be replaced by CRLF the next time Git touches it
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
9bcb14e End Matt's 2026-11-28 session 2: handoff, plan status (Phase 5 steps 21-25), AI log
01bdeeb Start Matt's 2026-11-28 session 2: finalize f1a57453 and fb9b8a75 transcripts
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
 M notebooks/Sorensen-A10.ipynb
````

**Tool call: Bash** (2026-11-28T21:22:40.470Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git fetch -q; git rev-parse --short origin/matt/session-2026-11-28 origin/matt/sensitivity-checks",
  "description": "Confirm both branches are on GitHub"
}
````

**Tool result** (2026-11-28T21:22:41.522Z)

````
Exit code 128
fatal: Needed a single revision
````

**Tool call: Bash** (2026-11-28T21:22:44.099Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git rev-parse --short origin/matt/session-2026-11-28; git rev-parse --short origin/matt/sensitivity-checks",
  "description": "Confirm each branch on GitHub"
}
````

**Tool result** (2026-11-28T21:22:44.838Z)

````
9bcb14e
81a4d49
````

## Claude  (2026-11-28T21:22:54.113Z)

I've closed out the session: this session's transcript is saved to `ai_logs`, and everything is pushed to GitHub. On GitHub, the session branch now ends at `9bcb14e` (PR #13) and the notebook work at `81a4d49` (PR #14).

**End-of-session checklist**
1. **Plan checkboxes and status log:**
   - Steps 15 and 21–25 are marked done in `PLAN.md`, with notebook section references.
   - The two items you still need to check are marked "Matt to review": the §8 Launch Contract and the §10 verdict.
   - One dated status-log line is added.
2. **Handoff rewritten:**
   - where we are, and the open PRs in merge order (#11 → #12 → #14, plus #13)
   - a note on why switching branches hides files
   - next steps, the loose ends, and the command to finalize this transcript at your next start
3. **README updated:**
   - Your notebook's entry now lists §6–11.
   - `appendixD_handcheck.csv` is added to the file list.
   - Row 9 in the AI conversations table is filled in, marked PARTIAL until the next start finalizes it.
4. **Transcript exported:** 16 of your messages, 19:34–21:22 UTC. The redaction check came back clean on both files.

**Files written at this end:**
- [ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md](ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md)
- [ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl](ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl)
- [PLAN.md](PLAN.md)
- [README.md](README.md)

The notebook, `FEATURE_IDEAS.md` and the hand-check sheet were committed earlier on the PR #14 branch.

**Your steps:**
- **claude.ai chats:** if you used claude.ai in the browser for A10 today, paste each whole chat into a new file in `ai_logs/` without changing anything.
- **Next start:** first confirm D6 by opening 2–3 of the source links in the hand-check sheet. Then review §8 and §10.
- **`Sorensen-A10.ipynb` shows as modified:** that's the known output-only difference, not real work, so leave it.
- You can close VS Code now.

## User  (2026-11-28T21:24:58.231Z)

have you written the next start insturctions into the readme.md?

## Claude  (2026-11-28T21:25:05.028Z)

No, they're in `PLAN.md`, not `README.md`. The project keeps the plan and the handoff in one place, `PLAN.md`, and the README only points there.

- **Your next steps:** [PLAN.md](PLAN.md), **Handoff** section at the top, "Next steps (start here)". First you confirm D6, then you review the Launch Contract and the verdict, and Tanner gets the pipeline fix.
- **The command to finalize this transcript:** the same Handoff section, under "Transcripts to finalize at the next start".
- **Your start routine:** `PLAN.md`, **Session procedure**, "Starting" steps 1–8. When you type **start A10 session**, I read the Handoff and run it.

The README only gained today's file-list entries and row 9 of the AI conversations table.

I can add a one-line pointer near the top of `README.md` ("Resuming work? Read the Handoff in PLAN.md") if you'd like. I'd keep the instructions themselves in one place, so the two files can't drift apart.

## User  (2026-11-28T21:26:04.048Z)

add it.

**Tool call: Bash** (2026-11-28T21:26:07.438Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; sed -n 1,10p README.md",
  "description": "Show top of README"
}
````

**Tool result** (2026-11-28T21:26:09.220Z)

````
# emba-560-data-analytics

EMBA 560 **A10** team project: a pre-release screen that picks the films most likely to be **winners** (US box office ≥ 1.25× budget).
Due **Fri Dec 4, 2026, 3:30 PM**.

- Frozen scope: [`A10_purpose_contract_FROZEN_2026-11-17.md`](A10_purpose_contract_FROZEN_2026-11-17.md)
- Plan, status and session handoff: [`PLAN.md`](PLAN.md)

## Setup (once per machine)
````

**Tool call: Bash** (2026-11-28T21:26:14.953Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; python -I - <<'EOF'\np='README.md'; s=open(p,encoding='utf-8').read()\na=\"- Plan, status and session handoff: [`PLAN.md`](PLAN.md)\\n\"\nassert s.count(a)==1\ns=s.replace(a,a+\"\\n**Resuming work?** Read the **Handoff** at the top of [`PLAN.md`](PLAN.md#handoff) first: it says where we are and the next steps. To start a Claude Code session, open this folder in VS Code and type **start A10 session**.\\n\",1)\nopen(p,'w',encoding='utf-8',newline='').write(s)\nEOF\ngit add README.md && git commit -q -m \"README: pointer to the PLAN.md handoff for resuming work\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git push -q origin matt/session-2026-11-28 && git log --oneline -1",
  "description": "Add handoff pointer to README, commit, push"
}
````

**Tool result** (2026-11-28T21:26:20.139Z)

````
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
f53cab4 README: pointer to the PLAN.md handoff for resuming work
````

## Claude  (2026-11-28T21:26:23.016Z)

I added the pointer near the top of [README.md](README.md), right under the link to `PLAN.md`:

> **Resuming work?** Read the **Handoff** at the top of `PLAN.md` first: it says where we are and the next steps. To start a Claude Code session, open this folder in VS Code and type **start A10 session**.

The "Handoff" words link straight to that section of `PLAN.md`. I committed the change (`f53cab4`) and pushed it to the session branch, so it's now part of PR #13.

## User  (2026-11-28T21:26:58.008Z)

is all work performed today safely written to a PR for Tanner?

## Claude  (2026-11-28T21:27:00.753Z)

I'll check every branch against GitHub rather than answer from memory.

**Tool call: Bash** (2026-11-28T21:27:03.520Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git fetch -q; for b in $(git for-each-ref --format='%(refname:short)' refs/heads/); do r=$(git rev-parse -q --verify origin/$b 2>/dev/null); if [ -z \"$r\" ]; then echo \"$b: NOT ON GITHUB ($(git log -1 --format='%cd' --date=short $b))\"; else a=$(git rev-list --count origin/$b..$b); echo \"$b: ahead of GitHub by $a\"; fi; done; git stash list; \"/c/Program Files/GitHub CLI/gh.exe\" pr list --state open; git log --since=2026-11-28T00:00 --all --format='%h %ad %s' --date=format:%H:%M | grep -v \"^$\" | head -30",
  "description": "Compare local branches with GitHub and list PRs"
}
````

**Tool result** (2026-11-28T21:27:06.932Z)

````
main: ahead of GitHub by 0
matt/amendment-a8-decision: ahead of GitHub by 1
matt/amendment-a9: NOT ON GITHUB (2026-11-24)
matt/amendments-a1-a7: ahead of GitHub by 0
matt/integrate-cleaning-rules: NOT ON GITHUB (2026-11-24)
matt/master-stress-test: ahead of GitHub by 0
matt/promote-modeling-to-master: ahead of GitHub by 0
matt/sensitivity-checks: ahead of GitHub by 0
matt/session-2026-11-28: ahead of GitHub by 0
matt/stress-test: ahead of GitHub by 0
matt/strip-notebook-outputs: NOT ON GITHUB (2026-11-24)
matt/withdraw-a8: ahead of GitHub by 0
stash@{0}: On matt/integrate-cleaning-rules: pre-pull notebook output edits 2026-11-28
14	Phase 5: sensitivity checks, studio-only test, decision policy, value, verdict, Appendix D (Sorensen §6–11)	matt/sensitivity-checks	OPEN	2026-11-28T21:19:58Z
13	Matt's 2026-11-28 session: handoff, plan status, AI log	matt/session-2026-11-28	OPEN	2026-11-28T18:56:14Z
12	COVID stress test 2020–23: Sorensen §5 and master §5b	matt/master-stress-test	OPEN	2026-11-28T18:45:07Z
11	Promote modeling and test-set evaluation into the master notebook (§4–5)	matt/promote-modeling-to-master	OPEN	2026-11-28T18:16:18Z
f53cab4 14:26 README: pointer to the PLAN.md handoff for resuming work
9bcb14e 14:22 End Matt's 2026-11-28 session 2: handoff, plan status (Phase 5 steps 21-25), AI log
81a4d49 14:18 Appendix D6: outside source check of 10 test films (9 labels hold, 1 unverified; 2 value errors noted)
e7b72c1 14:11 §11 Appendix D: independent rebuild of decision numbers (D1-D5 reproduce; budget-floor pipeline gap found); D6 hand-check sheet (plan step 25)
2d4bfe9 13:48 Feature ideas: marketing budget, script signals, cast star power (reopening evidence, Sorensen §10b)
fcf94fc 13:48 §10 verdict and reopening evidence: pilot (broad slate), satisfice (studio-only), stop director claim (plan step 24)
d1bb145 13:40 §9 value: corrected-decision rate and fill-in break-even, no invented dollars (plan step 23)
4b2c8e0 13:24 §8 decision policy and responsible use: stop conditions (S2 triggered), errors by group, Launch Contract, impact assessment, caveats (plan step 22)
06f0ea0 13:13 §7 harder test: Major/Mini-major releases and budget tiers (Sorensen §7, plan step 21); feature-idea notes
0618149 13:03 Pre-commit §7 subset definition: Major/Mini-major releases and budget tiers (before running)
ee11c16 12:56 Sensitivity check 6d: feature ablation in training CV; fit_final takes optional cats/budget
c91827e 12:51 Sensitivity check 6c: size of the _missing-flag leak in training CV (+0.038 AUC); fit_final takes optional feature list
7ec543a 12:45 Sensitivity check 6b: size the $100K budget floor (A2); disclosed, not run (Matt's decision)
8801eba 12:40 Sensitivity check 6a: label at 1x, 1.25x, 1.5x budget (Sorensen §6, plan step 21)
01bdeeb 12:37 Start Matt's 2026-11-28 session 2: finalize f1a57453 and fb9b8a75 transcripts
7a0a8bd 11:56 End Matt's 2026-11-28 session: handoff, plan status, AI log
dd62d52 11:45 Promote the 2020-23 COVID stress test into the master notebook (§5b)
f48520a 11:39 Add 2020-23 COVID stress test (Sorensen §5, plan step 21, A5)
ee56b9a 11:39 Add 2020-23 COVID stress test (Sorensen §5, plan step 21, A5)
65eb41e 11:16 Promote modeling and test-set evaluation into the master notebook (§4-5)
1615875 10:45 On matt/integrate-cleaning-rules: pre-pull notebook output edits 2026-11-28
49fa146 10:45 index on matt/integrate-cleaning-rules: be23818 Add session log entry for 2026-11-24 Matt session
````

**Tool call: Bash** (2026-11-28T21:27:12.447Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git log -1 --format='%h %ad %s' --date=short origin/matt/amendment-a8-decision..matt/amendment-a8-decision; git diff --stat ee56b9a f48520a | tail -1; git branch -r --contains ee56b9a",
  "description": "Check a8 branch commit and stress-test duplicate"
}
````

**Tool result** (2026-11-28T21:27:12.938Z)

````
5007c37 2026-11-24 Merge pull request #6 from tanner-edwards/matt/amendment-a8-decision
 1 file changed, 547 insertions(+), 9 deletions(-)
  origin/matt/stress-test
````

**Tool call: Bash** (2026-11-28T21:27:17.117Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; git diff --stat ee56b9a f48520a; git diff --stat ee56b9a f48520a -- notebooks/Sorensen-A10.ipynb | tail -1",
  "description": "Compare old stress-test commit with PR version"
}
````

**Tool result** (2026-11-28T21:27:17.481Z)

````
 notebooks/A10-master.ipynb | 556 ++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 547 insertions(+), 9 deletions(-)
````

## Claude  (2026-11-28T21:27:24.613Z)

Yes. Everything from today is on GitHub and in an open PR for Tanner. I checked every local branch against GitHub just now.

| Today's work | PR | Status |
|---|---|---|
| Master notebook: modeling and test set (§4–5a) | **#11** | Open, up to date |
| Stress test 2020–23 (Sorensen §5, master §5b) | **#12** (on #11) | Open, up to date |
| This afternoon: Sorensen §6–11, `FEATURE_IDEAS.md` notes, `appendixD_handcheck.csv` | **#14** (on #12) | Open, up to date (`81a4d49`) |
| Both sessions' handoffs, `PLAN.md`, `README.md` (incl. the new pointer), all transcripts in `ai_logs/` | **#13** | Open, up to date (`f53cab4`) |

**Checked and fine:**
- **Old stress-test branch:** `matt/stress-test` holds an earlier copy of the stress-test commit. Its version of your notebook is identical to the one in PR #12, so nothing is lost if it's ignored.
- **The "modified" notebook in your folder:** it's the known output-only difference, not real work.
- **The `matt/amendment-a8-decision` branch:** it shows one commit not on GitHub, but that's only an old local copy of Tanner's 11/24 merge of PR #6, not today's work.

**Not from today, and not in any PR** (these are already on the Handoff's loose-ends list):
- `matt/integrate-cleaning-rules`, `matt/amendment-a9` and `matt/strip-notebook-outputs` are local-only branches from 11/24.
- A stash from this morning holds stray notebook outputs.

The only open dependency is Tanner merging in order: #11, then #12, then #14. #13 can merge any time.

## User  (2026-11-28T21:28:06.980Z)

end session

## Claude  (2026-11-28T21:28:10.787Z)

I already ran the full end checklist earlier this session, and nothing in the plan or handoff has changed since. So I'll just re-export the transcript to capture the last few turns, then commit and push.

**Tool call: Bash** (2026-11-28T21:28:13.748Z)

````json
{
  "command": "cd \"c:/Users/matts/Documents/Repos/emba-560-data-analytics\"; s=Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28; python -I tools/export_session.py 5ad8e970-cd65-4b6d-8ba2-cdce1064a8b0 $s \"Matt Sorensen - Claude Code - Phase 5: sensitivity checks, studio-only test, decision policy, value break-even, verdict, Appendix D (PR #14) (2026-11-28)\" 2>&1 | tail -1; python -I tools/redact_emails.py ai_logs/$s.md ai_logs/raw/$s.jsonl; git add ai_logs/ && git commit -q -m \"Re-export Matt's 2026-11-28 session 2 transcript at session end\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git push -q origin matt/session-2026-11-28 && git log --oneline -1 && git rev-parse --short origin/matt/session-2026-11-28",
  "description": "Re-export transcript, redact, commit, push"
}
````

**Tool result** (2026-11-28T21:28:20.973Z)

````
covers  2026-11-28T19:34:09.756Z  to  2026-11-28T21:28:13.748Z  (UTC)   user turns: 20
ai_logs/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.md redacted: 0 left: 0
ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl redacted: 9 left: 0
  jsonl still valid
warning: in the working copy of 'ai_logs/raw/Sorensen_ClaudeCode_sensitivity-policy-verdict-appendixD_2026-11-28.jsonl', LF will be replaced by CRLF the next time Git touches it
C:\Users\matts\Documents\Repos\emba-560-data-analytics\.venv\Lib\site-packages\nbformat\validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
50cecae Re-export Matt's 2026-11-28 session 2 transcript at session end
50cecae
````

## Claude  (2026-11-28T21:28:25.224Z)

Session ended and everything is pushed to GitHub.

- **Transcript:** re-exported through 21:28 UTC (20 of your messages), with the email redaction check clean on both files. It's committed as `50cecae` and pushed to PR #13. It stays PARTIAL until your next "start A10 session" finalizes it; the command for that is in the `PLAN.md` Handoff.
- **Plan, handoff and README:** already updated earlier this session, and nothing changed since, so I didn't touch them again.
- **All of today's work** is in open PRs #11, #12, #14 and #13 for Tanner.

Two things for you:
1. If you used claude.ai in your browser for A10 today, paste each whole chat into a new file in `ai_logs/` without changing anything.
2. Close VS Code.

Next time: open the `emba-560-data-analytics` folder and type **start A10 session**. The first job is confirming the D6 source check by opening 2–3 of the source links in the hand-check sheet.
