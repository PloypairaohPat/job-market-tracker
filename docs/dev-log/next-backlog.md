# Phase 2 backlog (`claude/portfolio-next`)

A ranked list of follow-up work after the portfolio-readiness brief
(`docs/dev-log/portfolio-readiness.md`). Tiers follow the Phase 2 rules: verify what shipped, then
Part G, then tests and CI, then the owner's own steps, then deliberately unbuilt features, then
code health. Each run takes the highest-ranked open item. The run-by-run record is
`docs/dev-log/next-log.md`.

Status values: open, in progress, done (commit), parked (reason).

| Id | Tier | Item | Why, and for whom | Evidence | Size | Status |
|---|---|---|---|---|---|---|
| N1 | 1 | Re-check the brief's acceptance criteria on the head, and review the Phase 1 diffs as an outside reviewer | Correctness: Phase 1 shipped 5,000+ lines in one pass | `git diff main`; the review results are in next-log.md | M | done (6ea466c) |
| N2 | 2 | G1: `v_analysis_population`, read by every view that compared the two markets with an inline filter | Correctness and maintainability: 11 views repeated the population filter | `grep -l usajobs sql/views/*.sql` | M | done (N2 commit) |
| N3 | 2 | G2: wake-to-run in `scripts/windows/register_daily_task.ps1` | Owner: the laptop clock has missed days | The brief allows it only once 63ea064 (`claude/battery-fix`) is in main | S | parked: 63ea064 is not in main; the file is untouched until the owner merges that branch |
| N4 | 2 | G3: one honest demo-dashboard screenshot at `docs/img/dashboard-demo.png` | Recruiter: the repo tracks no image of a dashboard | `git ls-files` lists no .png | M | done (N4 commit): `docs/img/dashboard-demo.png`, embedded in README.md with a synthetic-data caption |
| N5 | 3 | A docs-consistency test: every `sql/views/` file described in `docs/data_dictionary.md`, every make target the README names exists, every relative link in README.md and docs/ resolves | Correctness of docs; recruiter trust | `v_skill_top_by_source` has no entry in `docs/data_dictionary.md` (true on main too) | S | done (N5 commit): `tests/test_docs_consistency.py`; four views given entries |
| N6 | 3 | CI runs `scripts/apply_views.py` twice on the alembic-built database, as the pre-commit script does | Correctness: a view that fails on re-apply would pass CI today | `.github/workflows/ci.yml` has the round trip but never applies the views | S | done (N6 commit): a "Views apply twice" step after the round trip |
| N7 | 3 | Measure coverage locally (not added to pyproject) and test untested behaviour in cleaning, visa, reports and shortlist | Correctness | to be measured | M | open |
| N8 | 4 | One command that builds a demo database, applies the views and renders every report; README quick start | Recruiter and owner: today it takes five commands | README "Run it yourself" | M | open |
| N9 | 4 | Read-only pre-flight for publishing a report (narrative present and complete, database not demo, README block present) before the owner starts | Owner | `src/reports/publish.py` reports problems only at publish time | S | open |
| N10 | 1 | Re-review the B publish path (not covered by the N1 review); fix what is wrong | Owner and correctness: a published report's provenance stamp is what a reader trusts | `src/reports/publish.py`, `src/reports/provenance.py`; the owner steps in `docs/dev-log/portfolio-readiness.md` | S | done (N10 commit): a second publish no longer stamps "-dirty"; owner step 1 names the view count with Phase 2 merged |
| N11 | 1 | A narrative written under the `--init-narrative` comments can be published; a README without its markers is refused before anything is written | Owner: publishing Report 3 is the next step, and following docs/reports.md was refused for all four reports | `src/reports/publish.py`: `read_narrative` looked for `TO WRITE` before dropping comments, and the init comments contain it | S | done (N11 commit): the check runs on the text without comments |
| N12 | 1 | The reports render on Windows, and every text file in `src/` and `scripts/` is opened as UTF-8 | Owner: rendering a report is the first step to publishing one, and all four stopped with `UnicodeEncodeError` under Windows' default encoding | the four report modules called `path.write_text(...)` with no encoding; the reports print "≥" and "−", which cp1252 lacks | S | done (N12 commit): `tests/test_text_encoding.py` |
| N13 | 3 | The test suite passes under a cp1252 locale | Owner: `uv run pytest` on the laptop; the tests' own `read_text()` calls use the locale's encoding | `git grep -n "read_text()" tests` | S | open |
| N14 | 1 | `claude/portfolio-next` merges cleanly after `claude/battery-fix` | Owner: merging those two, in that order, is owner step 1 | `git merge-tree --write-tree origin/claude/battery-fix HEAD` reported a conflict in `src/doctor.py`: both branches added constants at the same line | S | done (N14 commit): check 11's threshold now sits beside check 11 |
| N15 | 1 | `shortlist.toml` saved with a byte-order mark is read, and one saved in another encoding gives a message instead of a traceback | Owner: Windows PowerShell 5.1's `-Encoding UTF8` writes a byte-order mark | `load_profile` in `src/shortlist.py`: a mark gives "Invalid statement (at line 1, column 1)"; cp1252 text gives `UnicodeDecodeError` | S | done (N15 commit): moved to Tier 1, a defect in shipped Phase 1 code; `narrative.md` is read the same way |
| N16 | 1 | The shortlist's CSV opens correctly in Excel on Windows | Owner: Excel reads a CSV without a byte-order mark as cp1252, so the dash in every salary range is garbled | `write_csv` in `src/shortlist.py` wrote plain UTF-8; `salary_text` joins ranges with "–" | S | done (N15 commit, with N15) |
| N17 | 4 | Running the shortlist while today's CSV is open in Excel gives a message instead of a traceback | Owner: Excel locks an open file, and a second run on the same day overwrites it | `main` in `src/shortlist.py` catches only `UnsafeOutputError`; read from the code, not reproduced on Windows | S | open |
| N18 | 1 | The snapshot checks the owner is told to run find what they claim to: a sort order turned on partway, and a query that stored nothing on a day | Owner and correctness: owner step 4 runs them before trusting a trend, and `ADZUNA_SORT_BY` is about to be decided | `docs/time-series-readiness.md`: `COUNT(DISTINCT params->>'sort_by')` ignores unset, so unset then `date` read as one order; check 3 reads a view with no row for a query that stored no page | S | done (N18 commit): `tests/test_time_series_checks.py` runs the doc's SQL; partial days documented for both snapshot views |
| N19 | 1 | No test sends a real HTTP request | Correctness: five daily-runner tests sent a ping to the placeholder host `hc.example.com` on every run, CI included | `run` in `tests/test_daily_once_per_day.py` passed no `ping_session` | S | done (N18 commit, with N18): a guard in `tests/conftest.py` fails any test that does |
| N20 | 1 | A posting that rules remote work out is not flagged remote | Owner: with metros set, the shortlist keeps "remote" postings anywhere, so a federal posting saying "not eligible for remote work" was listed for the wrong city | `detect_remote("Analyst", None, "Remote work: No")` returned True; A3 made federal postings' full text, where this wording lives, count | S | done (N20 commit): only the denied phrase is ignored, `tests/test_remote_full_text.py` |
| N21 | 1 | The shortlist's docs warn that title keywords match inside words | Owner: the example's `title_exclude = ["intern", ...]` also drops "Internal Audit Analyst" and "International ..." without saying so | `keep` in `src/shortlist.py` tests `k.lower() in title` | S | done (N20 commit, with N20): a note in the example and docs/shortlist.md; whether to match whole words is Q14 |

## Notes from the N1 review

- Shortlist visa bucket before cleaning: `v_job_visa_outlook` holds in-scope jobs only, so a
  commercial posting whose `in_scope` is still NULL (ingested but not yet cleaned) shows the
  bucket `unknown` in the shortlist. The daily runner cleans before anyone runs the shortlist,
  and cleaning marks every Adzuna row in scope, so this needs an out-of-order manual run.
  No change made; recorded here in case the owner wants the shortlist to refuse uncleaned rows.

## Parked questions

Questions Q1 to Q11 from Phase 1 are in `docs/dev-log/portfolio-readiness.md` and still stand.

| Q | Question | Options | Recommendation |
|---|---|---|---|
| Q12 | Should the single-market views (`v_commercial_salary_clean`, `v_salary_population`, `v_federal_skill_by_admission`, `v_field_completeness`, `v_field_completeness_counts`) also read `v_analysis_population`? | (a) leave their one-market filters [built]; (b) join the population view and filter on `market` | (a): they add one-market conditions of their own, and the brief's G1 targets the shared two-market definition |
| Q13 | Should `entry_is_exact` and `exit_state` treat a partial day (a run that stopped before every query finished) as a gap? | (a) leave the flags as the brief defines them and document the limit [built]; (b) count only days when every query stored a page; (c) add a separate flag column | (a) until checks 3 and 4 show how often partial days happen on real data, then (c), which changes no existing column |
| Q14 | Should `title_exclude` match whole words? | (a) substrings, as the brief built it, with the trap documented [built]; (b) whole words for exclude only; (c) whole words for both | (b): an exclusion that is too broad hides postings silently, while "analyst" matching "analysts" is wanted for include |
| Q15 | Should USAJobs' own `RemoteIndicator` count as remote? The parser stores it in `jobs.is_remote`, then the daily cleaning step overwrites it with the text-based result, so a posting USAJobs marks remote becomes false unless its text says so | (a) leave it [built]; (b) treat a true indicator as a strong signal, read from the raw response | (b), after a look at real postings where it is true: all 25 fixture postings have it false, so nothing here can show how agencies use it |
