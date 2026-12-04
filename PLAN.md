# A10 Plan, Status, and Handoff

A10 team project (Matt + one colleague, worked as individual until Phase 7), due **Fri Dec 4, 2026, 3:30 PM**, 120 pts. Plan agreed 2026-11-17. This file is the single source of truth for plan, status, and session handoff.

Contents: [Handoff](#handoff) · [Session procedure](#session-procedure) · [Direction](#direction) · [Plan and status](#plan-and-status) · [Status log](#status-log)

## Handoff
*Rewritten at every session end. Read this first when resuming.*

**Last updated:** 2026-12-03 (evening), Matt's session 8f6bfb06 (Claude Code, continued from 2026-11-28). **Phases 5 and 6 are done: report, deck, notebooks and individual documents are final on `main`.** Only Phase 7 (package and submit) remains. **Due Fri Dec 4, 3:30 PM.**

**Where we are**
- **Model (locked):** logistic regression, 12 features; 3,714 training films, 1,226 winners (≈ 33 winners per estimated term). **Test 2016–19:** 44.4% of winners caught vs 32.0% for the genre × budget rule (+12.4 pts, 95% CI +8.1 to +16.9), 79.5% of picks won, AUC 0.828. **Stress 2020–23:** +17.3 pts; chances 17 pts high. **Verdict:** pilot (broad slate) / satisfice (studio-only) / stop the director claim (S2: capture 0.7 pt higher without it).
- **Merged today:** #21 (Tanner's `major_producer` fix), #22 (Sorensen §5–14 numbers on 4,941 films), #23/#25/#26/#30 (report and deck), #24 (Sorensen §15 regression model, notes), #27 (Tanner: franchise names; 2 sequel flags changed, AUC 0.829 → 0.828), #28 (Tanner's app), #29 (deck notes wording).
- **Report** `report/A10_Report_Sorensen_Edwards.docx`: main body 9 pages; appendices A–K (contract, Data Receipt, Preparation Log, Appendix D, Launch Contract, AI correction, readiness gate, **predictor profile**, **feature-engineering record**, Iteration Ledger, traceability). Built by `tools/build_report.py`; figures in `report/figures/`.
- **Deck** `deck/A10_Briefing_Sorensen_Edwards.pptx`: 10 slides, notes ≈ 9 min, full team on the title slide. Built by `tools/build_deck.py`.
- **Sorensen notebook:** §15 regression model (log US multiple; test R² 0.38 vs 0.04; top 20% by predicted return catches 40.5% vs 44.4%), §16 predictor profile (all 12 inputs, training years). 59 code cells, 0 errors (.venv kernel).
- **Team (per Matt, 2026-12-03):** Matt Sorensen, Project Lead; Tanner Edwards, Data Scientist; Executive Sponsors Tyler Allison, Collett Carter, Cameron Jefferies, Marcus Lucena (no AI use for A10).
- **Matt's individual documents** (local only, not in git): `report/A10_AI_Disclosure_Sorensen.docx`, `report/A10_Role_and_Contribution_Sorensen.docx`, `report/A10_Workload_Response_Sorensen.docx`.

**Next steps (start here): submission is TONIGHT, Dec 3, 8:30 PM** (all six members submit individually)
- **Messages sent (Matt's Documents folder, not in git):** `A10_Tanner_tonight_2026-12-03.md` (Tanner's solo prep by 7:30 PM, what Matt does, what everyone submits) and `A10_Executive_Sponsors_tonight_2026-12-03.md` (the four sponsors' three individual items).
- **By 7:30 PM, Tanner (solo, one PR):** finalize `cae33d13` and export his Nov 29 – Dec 3 sessions (redacted, README rows FINAL); his three notebooks run with 0 errors on the `.venv` kernel; report §3/§4.1/App. H–I checked; MyEducator size limit sent to Matt.
- **7:30–8:15 PM, Matt (with Claude: say "start session"):** merge Tanner's PR; check his transcripts; rerun every notebook top to bottom (outputs aren't in git, so the zip's saved notebooks come from this run); final export of this transcript and every README row FINAL; build the zip (data per the size limit; notebooks; all of `ai_logs/`; report; deck; README); upload the deck and make the view-only link; send zip, report and link to all six members by 8:15.
- **8:30 PM, each of the six (Matt, Tanner, Tyler Allison, Collett Carter, Cameron Jefferies, Marcus Lucena):** upload the identical zip, report (`A10_Report_Sorensen_Edwards.docx`) and deck link, plus their own AI Disclosure, role statement and workload response. Matt's three are in `report/` (local only).
- If any Executive Sponsor used AI for A10, their conversations must go into `ai_logs/` and report §7 must be corrected before the zip.
- Optional after submission: Greenlight's `export_app_data.py` `major_producer` pattern; old local `matt/…` branches.

**Transcripts to finalize** (the repo is public: after each export, run `python -I tools/redact_emails.py ai_logs/<stem>.md ai_logs/raw/<stem>.jsonl`; it must print `left: 0`, or only bare domain text)
- This session (Matt): `python -I tools/export_session.py 8f6bfb06-f2fe-4b0b-b391-5720684e6420 Sorensen_ClaudeCode_review-fixes-ledger-ai-correction_2026-11-28 "Matt Sorensen - Claude Code - Review fixes, AI correction, Preparation Log, readiness gate (Nov 28); budget-floor and major_producer reruns, regression model, predictor profile, final report and deck, individual documents (Dec 3) (2026-11-28 to 2026-12-03)"`
- Tanner's cae33d13 (row 7, PARTIAL) and his later sessions are on Tanner's machine.

## Session procedure
Matt says **"start A10 session"** or **"end A10 session"** (plain "start session" / "end session" also count); Claude runs the matching checklist and confirms each item.

**Matt's steps (simple version)**

*Ending*
1. In the Claude chat, type: **end A10 session**
2. Wait. Claude updates the plan, saves the transcript, and lists the files it wrote.
3. Did you use claude.ai in your web browser for A10 today? If yes, copy that whole chat into a new file in `ai_logs`. Don't change anything in it.
3a. Share your work with Tanner: ask Claude to "commit and push today's work", or in **Source Control** type a short message, click **Commit**, then **Sync Changes**.
4. Close VS Code.

*Starting*
1. Open VS Code.
2. Click **File → Open Folder…**
3. Go to **Documents → Repos → emba-560-data-analytics**. Click the folder once, then click **Select Folder**.
4. **Check:** the top of the Explorer panel on the left says **EMBA-560-DATA-ANALYTICS**. If it says anything else (like A10_GROUP, A7 or NOTEBOOKS), go back to step 2.
4a. Get Tanner's latest work: click the **Source Control** icon on the left (the branch symbol), then click **Sync Changes** (or the ⟳ arrows at the bottom-left of the window).
5. Open a **new** Claude chat.
6. Type: **start A10 session**
7. **Check Claude's answer.** It should name the phase and step you're on, in about 5 short lines. If it mentions **A7**, says it has **no memory**, or asks which project you mean, stop. Close the chat and go back to step 2.
8. Open the notebook and start working.

Don't use **File → Open Recent** or double-click workspace files. Always use **Open Folder**.

**Workspace rule:** always open the `emba-560-data-analytics` repo folder itself as the VS Code workspace before starting Claude Code. Claude's memory for this project is tied to that folder (since 2026-11-21; before that it was `A10_Group`, which is now an old backup, so don't work there). Launching from any other folder starts Claude without it. Before typing "start session," check that the VS Code Explorer title reads **EMBA-560-DATA-ANALYTICS**. On 2026-11-18 a stray `A10.code-workspace` file that pointed at A7 sent a session there (session fde2d022). Matt deleted that file, and A7's memory now has a guard that tells you to switch folders.

**Start session**
1. Read the Handoff above.
2. Finalize the previous session's transcript with the command in the Handoff. Confirm the printed end time is after that session's last prompt, then mark it FINAL in the README's AI conversations table.
3. Add this session to the README table as PARTIAL (session id = folder name in Claude's scratchpad path).
4. Check the folder, not the checkboxes: files the Handoff names exist; notebook saved after its last Run All.
5. Report in 5 lines or fewer: where we are, schedule, first action, open issues. Then wait for Matt.

**End session**
1. Update checkboxes and add one dated Status log line below.
2. Rewrite the Handoff section above (including the finalize command for this session).
3. Update the README file inventory and AI conversations table.
4. Export this session: `python -I tools/export_session.py <session-id> <stem> "<title>"` (stem: `Sorensen_ClaudeCode_<topic>_<date>`). It stays PARTIAL until the next start finalizes it.
5. Remind Matt to save any claude.ai chats about A10 into `ai_logs/` verbatim.
6. List the files written. A Claude-written summary never replaces a transcript.

## Direction
*Contract frozen 2026-11-17 (`A10_purpose_contract_FROZEN_2026-11-17.md`); amendments A1–A7 agreed 2026-11-24 and A9 2026-11-27 (Tanner and Matt). Where an amendment conflicts with the frozen text, the amendment wins. A8 (Matt's 2026-11-24 draft: studio release review, worldwide 2.5×) was never adopted; A6, A7 and A9 cover the same ground. Updated 2026-11-28.*
- **Decision:** before release (A6), rank each year's films and give the **20% most likely to be winners** priority review (A9); every film still gets standard review. Owner: a co-financier's Head of Acquisitions (stand-in role, no stakeholder interviews). Path: predictive, with an explanatory layer (odds ratios).
- **Label:** `winner` = **US box office ≥ 1.25 × budget** (A7, A9; sensitivity 1× and 1.5×). Replaces the frozen money-loser = worldwide revenue < 2.5× budget.
- **Inputs:** anything the studio controls before release (A4, A6). Prohibited: box office, scores, votes, popularity, all reviews (including pre-release), keywords as inputs.
- **Population (A7):** released in the US (has US box office), budget ≥ $1M, revenue > 0, 2000–2023, after the `01_clean` rules → **4,941 films** (4,933 before the 2026-11-29 budget-floor fix): train 2000–15: 3,714 / test 2016–19: 856 / stress 2020–23: 371 (A5); 33.0% winners.
- **Evidence standard (A9):** beat baseline (b) (genre × budget tier) by ≥ 5 points of winners caught in the top 20%, bootstrap 95% CI excluding 0.
- **Focal factor:** director track record (earlier films only). Result: **S2 triggered, null finding** (Sorensen §8).
- **Model (locked):** logistic regression, 12 features (master §4f). Test 2016–19: 44.4% of winners caught vs 32.0% (+12.4 pts, CI +8.1 to +16.9), AUC 0.828 (after the budget-floor, major-producer and franchise-name fixes). Stress 2020–23: +17.3 pts; predicted chances 17 pts high. Second model: regression for the log US multiple (Sorensen §15).
- **Verdict (final, Sorensen §10; report §1):** pilot (shadow, broad slate) / satisfice (studio-only slate) / stop the director claim.
- **Data:** TMDB (Kaggle, 1.54M titles), Rotten Tomatoes movies and reviews (two Kaggle sets: andrezaza and stefanoleone992), The Numbers, Box Office Mojo, Wikidata snapshots (financials 2026-11-21, people 2026-11-24). Assembled by `00_build` and cleaned by `01_clean` (Tanner) into `films_clean.csv`; licenses and access dates in the README file inventory and Data Receipt.
- Optional, not obtained: TMDB credits file (actor star power).

## Plan and status
**Phase 0: Setup (Nov 17–18)**
- [x] 1. Folder layout. Consolidated 2026-11-18 (see README).
- [x] 2. Companion files: rotten_tomatoes_movies.csv added 2026-11-17 (1,206 dup ids).
- [x] 3. AI log started; export procedure in place (`tools/export_session.py`).
- [~] 4. Ownership split DEFERRED: treat A10 as Matt's individual work until Phase 7. Don't raise team coordination unprompted.

**Phase 1: Purpose Contract (Nov 18–19) → 12 pts. COMPLETE**
- [x] 5. Problem scan: `report/A10_problem_scan_2026-11-17.md` (9 candidates; #1 chosen, #2 director premium as rival; #7 marketing and #8 script = reopening evidence).
- [x] 6. Decision statement + red-team. **AI correction logged:** Claude's earlier "usable" filter (votes ≥ 50) selected on a post-release outcome (Spearman 0.48 with log ROI) → dropped. Candidate for the report's required material AI correction.
- [x] 7. Contract FROZEN 2026-11-17 (≥5-pt evidence bar, $1M floor confirmed). Instructor approval not required (Matt confirmed); don't raise again. Changes need a dated amendment in the contract file.

**Phase 2: Data Receipt & Understanding (Nov 19–21) → 8 + 12 pts**
- [x] 8. Data Receipt COMPLETE 2026-11-18 (notebook §2, Run All saved): receipt table, SHA-256 fingerprints, grain check (TMDB 1,019 conflicting dup ids), zero-as-missing budget/revenue, date coverage, population funnel. 43.6% of budget ≥ $1M films lack revenue → S4 triggered. Disposition: FIT WITH CONDITIONS. Rights: academic use only; don't reproduce review text beyond short excerpts; credit TMDB (ODC-By).
- [x] 9. All-field univariate profile COMPLETE 2026-11-18 (notebook §3, Run All saved): all 51 fields plus derived measures, profiled on the 5,766-film population (label by period), RT files whole. 66 flags in register §3i; 12 dispositions approved by Matt (§3k); gate CONTINUE. Key findings: 64.6% losers at 2.5× (capture ceiling ≈ 31% at 20% capacity); revenue entry errors (24 films < $1K, 244 < $100K); 6 possible double-id pairs; 66% of companies have one film (sparse track record).
- [x] 10. Join COMPLETE 2026-11-19 (notebook §4, Run All saved): title + year ±1 + runtime, 1:1, plus rule 2b (streaming-only RT date later than release, runtime within 5 min; added after first pass, documented). 4,673 / 5,766 matched (81.0%). Hand-check by Matt: 0 / 50 random wrong (95% CI 0–7%) → **S3 not triggered**; rule 2b 0 / 11 wrong. Match rate 58% for $1–5M vs 91% for $60M+ → "director unknown" indicator needed. **New label risk:** 396 matched films (10.3%) have TMDB revenue = RT domestic (87% labelled losers vs 57%) → step 12.
- [x] 11. Early-review hypothesis: Sorensen §14a (PR #14, 2026-11-28, training years). 25.4% of critic reviews predate the US release, median 2 days early; AUC 0.59; rejected as an input (A6: not studio-controlled; arrives days before opening). FEATURE_IDEAS entry added.
- [x] 12. Readiness gate: Sorensen §14b (PR #14, 2026-11-28, written after the fact). GO, narrowed. S4 skew confirmed (922 films with no US box office: 0.49× worldwide vs 1.68×); remedy = restrict the claim (A7).

**Phase 3: Preparation (Nov 21–23) → 8 pts**
- [x] 13. Cleaning ledger (Ch 7): Sorensen §13 (PR #14, 2026-11-28): 15 rules in the textbook's Data Preparation Log columns, counts computed from `films_clean.csv`, saved to `report/appendix_preparation_log.csv`; reconciliation 6,839 → 4,933. Rules built by Tanner in `00_build` / `01_clean`.
- [x] 14. Features with time-order discipline (director/company track record from prior films only, release month, genre…). Tanner, 11/26 (`01_clean` §12b; master §3f).
- [x] 15. Reconciliation raw→final + one sensitivity check. Funnel in master §3d (Tanner); sensitivity checks Sorensen §6 (Matt, 11/28, PR #14); independent population rebuild in Appendix D (§11 D1) found the budget-floor gap (Handoff).

**Phase 4: Modeling (Nov 23–25) → 16 pts**
- [x] 16. Temporal split: train 2000–15, test 2016–19, stress 2020–23. Tanner (A5).
- [x] 17. Baseline first (genre × budget-tier rule). Tanner, 11/26 (master §4b).
- [x] 18. 1–2 models (logistic; optional tree). Tanner, 11/26–27: five model types compared; logistic regression final, XGBoost challenger (master §4c–4f). Promoted to master by Matt 11/28 (PR #11).
- [x] 19. Explanatory layer with intervals. Tanner, 11/27: odds ratios with 95% CIs, likelihood-ratio and AIC tests (master §4d, §4f).
- [x] 20. Capture one material AI correction (error, catch, fix): Sorensen §12 (PR #14). Claude's "votes ≥ 50" post-release population filter, self-caught in the step 6 red-team; impact measured (379 films, winner rate 10.8% vs 34.9%). Near miss in §12b.

**Thanksgiving buffer (Nov 26–29):** light; fresh Run all, catch up

**Phase 5: Evaluation & Decision (Nov 29–Dec 1) → 12 + 8 + 7 pts**
- [x] 21. Test-period eval vs baseline (A9: winners caught, precision), calibration, stress period. Test 2016–19: Tanner 11/27, reproduced and promoted by Matt 11/28 (master §5a, PR #11). Stress test 2020–23: Matt 11/28 (Sorensen §5, master §5b, PR #12). Sensitivity, ablation and studio-only test: Matt 11/28 (Sorensen §6–7, PR #14).
- [x] 22. Decision policy + responsible use (selection bias, gross-revenue caveat). Sorensen §8 (11/28): S1–S4 (S2 triggered), errors by group, Launch Contract, impact assessment, caveats. Matt to review.
- [x] 23. Value: fill-in break-even, no invented dollars. Sorensen §9 (11/28): 4.6 corrected picks per 100 films; owner fill-in cell.
- [x] 24. Verdict (continue/pilot/redirect/satisfice/stop) + reopening evidence. Sorensen §10 (11/28, draft): pilot / satisfice for studio-only / stop director claim. Matt to review.
- [x] 25. Appendix D: independent rebuild of 3–5 key numbers. Sorensen §11 (11/28): D1–D5 reproduce; D6 outside source check (Claude web lookup; Matt to confirm 2–3).

**Phase 6: Communicate (Dec 1–3) → 7 + 15 pts**
- [x] 26. Report .docx ≤ 10 main pages: `report/A10_Report_Sorensen_Edwards.docx`, main body 9 pages, appendices A–K (2026-12-03)
- [~] 27. Deck: `deck/A10_Briefing_Sorensen_Edwards.pptx`, 10 slides, notes ≈ 9 min (2026-12-03). View-only link still to make (Matt)
- [x] 28. Traceability: report Appendix K maps every key number to a notebook cell (2026-12-03)

**Phase 7: Package (Dec 3–4 AM) → 5 pts + individual**
- [~] 29. Fresh Run All: pipeline, master and Sorensen rerun 2026-12-03 (0 errors, .venv kernel); Tanner's three notebooks to do
- [ ] 30. Zip: data, notebooks, all AI conversations (every README row FINAL), report + deck, README (files + owners)
- [~] 31. Individual: Matt's three documents done in `report/` (local only); Tanner's to do
- [ ] 32. Both members upload identical zip; target Thu Dec 3 night

**Critical path:** Phases 1–4 done by Nov 25. If behind, cut 2nd model and early-buzz feature first, never evaluation or Appendix D.
**Standing rules:** raw data untouched; contract frozen before modeling; no post-release inputs; export every AI session; narrate in the notebook; Matt must be able to explain every step (final exam draws on the folder).

## Status log
- 2026-11-17: Profiled both files, tested join, agreed direction and plan.
- 2026-11-17: Folder layout created. RT movies file added; title+year(±1) join with runtime tiebreak → 6,177 of 7,716 films matched (80%; 83% for 2000–2023), runtime within 5 min for 90%. RT box vs TMDB revenue Spearman 0.895, median ratio 0.55; 1.2% have RT > TMDB (flags bad TMDB revenue). RT director/writer enables director track record.
- 2026-11-17 to 2026-11-18: Phase 1 complete (problem scan, contract frozen on candidate #1). Phase 2 step 8 complete (Data Receipt; FIT WITH CONDITIONS).
- 2026-11-18: Session b61e1644 transcript re-exported in full (to 23:30 Nov 17) → FINAL. Added session start/end procedure. Consolidated folder: plan, handoff, procedure, and AI-log registry now in PLAN.md and README.md; summary .txt logs deleted; raw .jsonl in ai_logs/raw/; one export script. Next: Phase 2 step 9.
- 2026-11-18: Separated A10 from the A7 folder it was first launched from: Claude memory moved to the A10_Group project, A10 notes removed from A7's memory. A7 assignment files untouched. From now on, launch Claude Code from A10_Group.
- 2026-11-18: Session 6c37400e ended with the new End checklist (handoff rewritten, transcript exported as PARTIAL). Next session doubles as the procedure test.
- 2026-11-18: Session fb9b8a75: procedure test passed. A wrong-folder start (fde2d022, launched in A7 via a stray workspace file) was diagnosed and logged; guard added to A7 memory; simple start/end steps added to Session procedure. Phase 2 step 9 complete (notebook §3; dispositions §3k approved; gate CONTINUE). Step 10 complete 2026-11-19 (join 81.0%, hand-check 0/50 wrong, S3 not triggered). Executive summary for teammates published as a private artifact. Next: step 11 (early-review test).
- 2026-11-21 to 11-24: Tanner's session cae33d13: unified dataset with film_uid and reviews table, cleaning notebook `01_clean_dataset.ipynb`, amendments A1–A7 proposed, every input reviewed, outlier rules and missing-value fills decided (Edwards §4–9), Wikidata people snapshot added. Merged to main via PRs #3–#5. Next: Matt signs off A6/A7; promote rules into 01_clean; fix build matching.
- 2026-11-25 to 11-26: Tanner's session cae33d13 (branch `tanner/label-eda`): every input compared with the US return (Edwards §10–16, training years), feature ideas screened with cross-validated AUC, sequel title rule, bets-vs-success trends, reviews side notebook. Found the Box Office Mojo same-title gross bug. Next: fix the join, promote winning features to 01_clean, baseline and model.
- 2026-11-24: Matt's session (branch `matt/integrate-cleaning-rules`, not pushed): verified the pipeline (4,933 films) and amendments A1–A7. Superseded by Tanner's 11/26–27 work.
- 2026-11-26 to 11-27: Tanner's session cae33d13 (PRs #9, #10, recorded by Matt from the commits): Box Office Mojo fix, engineered features, baseline and five model types, fit tests, final 12-feature logistic regression; A9 adopted (winner framing); test 2016–19 run once: AUC 0.831, winners caught 45.1% vs 31.9%. Tanner paused and handed over to Matt.
- 2026-11-28: Matt's session f1a57453: pulled Tanner's work, rebuilt the pipeline and reproduced the test (logistic results identical; baseline differs by tie-breaking). Promoted Edwards §18–21 into master §4–5a with a stable tie-break (PR #11). COVID stress test 2020–23 in Sorensen §5 and master §5b (PR #12): ranking holds (+17.3 pts recall over baseline), probabilities run high. Plan checkboxes brought up to date. Next: sensitivity checks, then majors/mini-majors only.
- 2026-11-28 (evening): Matt's session 5ad8e970: Phase 5 steps 21–25 in Sorensen §6–11 (PR #14): label sensitivity holds, $100K floor sized, `_missing` leak +0.038 AUC, ablation; studio-only releases: model ties a relearned genre × budget rule; S2 triggered (director record a null finding); specialty/foreign blind spot; Launch Contract and impact assessment; value 4.6 corrected picks per 100 films; verdict pilot / satisfice / stop director claim; Appendix D reproduces all key numbers and found the budget-floor pipeline gap. Next: Matt reviews §8/§10 and confirms D6; loose ends; Phase 6.
- 2026-11-28 (late evening): Matt's session 8f6bfb06: Matt confirmed D6 (3 values); review fixes to the §8 Launch Contract and §10 verdict (stop-rule margin and lag, calibration limit, S2 sign, workload, group lane sized at ~21 films a year, kept at 20%); §12 material AI correction (votes filter, self-caught by the red-team); §13 Data Preparation Log; §14 early reviews (rejected, A6) and readiness gate (GO narrowed, S4 skew confirmed); Direction rewritten; A8 closed (not adopted); 5 unlogged transcripts exported; email redacted in 3 old raw logs (history kept, Matt's call); old branch and stash deleted. All on PR #14 / #13. Next: Tanner's review, promote §6–14, Phase 6.
- 2026-12-03: Matt's session 8f6bfb06 (continued): pulled Tanner's merges; merged his major_producer (#21) and franchise-name (#27) fixes and reran the pipeline, master and Sorensen each time; updated Sorensen §5–14 to 4,941 films; added §15 regression model and §16 predictor profile; wrote and checked the report (9 pages + appendices A–K) and deck (10 slides) against the rubric; team roles recorded (Project Lead, Data Scientist, four Executive Sponsors); Matt's role statement, AI Disclosure and workload response drafted (local). PRs #21–#30 merged. Next: deck link, Tanner's transcripts and reruns, zip, submit by Dec 4 3:30 PM.
- 2026-12-03 (late): Matt's session 8f6bfb06: submission moved to tonight 8:30 PM; wrote Tanner's instructions (solo prep / Matt's build / each member's submission, separated) and the Executive Sponsors' message; confirmed six submitting members and that Matt builds the zip and deck link.
