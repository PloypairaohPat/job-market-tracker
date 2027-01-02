# Phase 2 log (`claude/portfolio-next`)

One entry per run, newest first. The backlog is `docs/dev-log/next-backlog.md`.

## 2027-01-02: sixty-seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 432de6a. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 89 commits were not in main at the start, so Tier 1 only.
- **Finished: N63, a Report 3 narrative could name an employer as "cap-exempt",** or as hiring
  "international students", or beside E-Verify.
- **Finished: N64, "travel to remote work sites" was flagged remote,** and so were "remote first aid" and a
  "Remote Patient Monitoring" title. Main has the same gap. No posting in the USAJobs fixture changes.
- **Seen, not changed:** a `lookback_days` of 900000 in the shortlist profile gives a traceback
  (`OverflowError`) instead of a message. Titles such as "Remote Desktop Support Analyst" and "Remote Site
  Analyst" still count as remote, because they can also be remote jobs.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the metro rule, doctor check 11, the sort-order option, `src/utils/db.py`, the four new views,
  `docs/reports.md`, `docs/shortlist.md`, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build on this machine (CI builds and verifies it), and each
  acceptance criterion one by one.
- **Commits:** the N63 commit, which carries this entry.
- **pytest:** 1249 passed, 1 skipped before; 1266 passed, 1 skipped after.

### Next run

Commits not in main after this run: 90. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-02: sixty-sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 46e18b1. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 88 commits were not in main at the start, so Tier 1 only.
- **Finished: N61, a Report 3 narrative could name an employer beside sponsorship by spelling the subject
  another way:** "H1-B", "labor condition applications", "green-card", "work permits", "PERM" and others.
  "H1B hires" also passed the wording rule that refuses "H-1B hires".
- **Finished: N62, the same check missed an employer whose accent was left off,** or added.
- **Seen, not changed:** the check doesn't know "E-3", "TN" or "O-1" (TN is also Tennessee), nor a name
  spaced differently, nor one printed with a bracket ("Acme (US)") and written without it.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks (`YOUR_USERNAME`, spaCy, Prefect) and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the remote and metro rules, doctor check 11, the sort-order option, `src/utils/db.py`, the four
  new views, the README, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build on this machine (CI builds and verifies it), and each
  acceptance criterion one by one.
- **Commits:** the N61 commit, which carries this entry.
- **pytest:** 1226 passed, 1 skipped before; 1249 passed, 1 skipped after.

### Next run

Commits not in main after this run: 89. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-02: sixty-fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 34cabcb. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 87 commits were not in main at the start, so Tier 1 only.
- **Finished: N59, a Report 3 narrative could name an employer beside sponsorship by leaving off "& Co."**
  "Acme" passed when the tables print "Acme & Co." or "Acme and Company".
- **Finished: N60, "partially remote" was flagged remote,** in a title and in a description. Main has the
  same gap. No posting in the USAJobs or Adzuna fixtures changes.
- **Seen, not changed:** a title that says "Hybrid Remote" still counts as remote, because a title's
  "remote" wins over "hybrid" (the policy on main). In the naming check, an accent left off an employer's
  name isn't caught. The stale-number warning still misreads "$1.2 million".
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be), doctor, and the seven
  checks in `docs/time-series-readiness.md`. Acceptance criterion 3's text checks and criterion 9's
  checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, doctor check 11, the sort-order option, `src/utils/db.py`, the four new views, the README,
  `docs/shortlist.md`, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build on this machine (Docker wasn't running; CI builds and
  verifies it), and each acceptance criterion one by one.
- **Commits:** the N59 commit, which carries this entry.
- **pytest:** 1213 passed, 1 skipped before; 1226 passed, 1 skipped after.

### Next run

Commits not in main after this run: 88. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-01: sixty-fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 97ec85b. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 86 commits were not in main at the start, so Tier 1 only.
- **Finished: N58, a Report 3 narrative could name an employer beside sponsorship by changing its hyphen.**
  "Acme Zeta" passed when the tables print "Acme-Zeta", and the other way round.
- **Seen, not changed:** a name spaced differently ("AcmeZeta" for "Acme Zeta") still isn't caught.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the remote and metro rules, doctor check 11, the sort-order option, `src/utils/db.py`, the four
  new views, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build on this machine (Docker wasn't running; CI builds and
  verifies it), and each acceptance criterion one by one.
- **Commits:** the N58 commit, which carries this entry.
- **pytest:** 1209 passed, 1 skipped before; 1213 passed, 1 skipped after.

### Next run

Commits not in main after this run: 87. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-01: sixty-third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** ca7321d. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 85 commits were not in main at the start, so Tier 1 only.
- **Finished: N57, the shortlist's `min_salary` could drop an hourly job that met it.** Pay is stored in
  whole dollars, and the comparison took the rounded figure as exact. Postings paid by the year are
  unaffected. Hourly pay also reads "an hour" now, not "a hour".
- **Parked: Q17,** whether the salary columns should keep cents, which needs a migration.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, the remote and metro rules, doctor check 11, the sort-order
  option, `src/utils/db.py`, the three snapshot views.
- **Not re-checked this run:** the image build on this machine (CI builds and verifies it), and each
  acceptance criterion one by one.
- **Running the tests in parallel:** compare the number of test files run with the number that exist. A
  faulty lock on the shared queue skipped three files here and still looked green; the run was repeated.
- **Commits:** the N57 commit, which carries this entry.
- **pytest:** 1208 passed, 1 skipped before; 1209 passed, 1 skipped after.

### Next run

Commits not in main after this run: 86. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-01: sixty-second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 4ce2b22. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 84 commits were not in main at the start, so Tier 1 only.
- **Finished: N56, "New York City" was not in the NYC metro.** Main has the same gap. No row in the
  fixtures uses the long form, so the effect on real data is not known. To see it, before the next
  cleaning run: `SELECT city, state, COUNT(*) FROM locations WHERE city ILIKE 'new york city' GROUP BY 1, 2;`
  If it returns rows, metro figures computed before and after this change are not comparable.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, doctor check 11, the sort-order option, `src/utils/db.py`,
  the three snapshot views, the README.
- **Not re-checked this run:** the image build on this machine (CI built and verified it on 4ce2b22),
  and each acceptance criterion one by one.
- **Commits:** the N56 commit, which carries this entry.
- **pytest:** 1206 passed, 1 skipped before; 1208 passed, 1 skipped after.

### Next run

Commits not in main after this run: 85. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2027-01-01: sixty-first Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** e9aa0ba. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 83 commits were not in main at the start, so Tier 1 only.
- **Finished: N55, a picture in a narrative's Headline took the place of the report's chart in the README.**
  One given by web address left a broken image there. A narrative that repeats the report's own chart
  still shows that chart.
- **Acceptance criteria, re-checked on e9aa0ba:**

| # | Result |
|---|---|
| 1, 4, 5 | Pass: their tests are in the full suite. The timings were not measured again |
| 2 | Pass: the tests, and `--publish` refused on the demo database; no narrative or published report is tracked |
| 3 | Pass: no `YOUR_USERNAME`; spaCy and Prefect only on lines that say planned, deferred or not used; `docs/overnight-` only in this folder's logs, which quote the check; the README's figures are in `docs/phase_3_findings.md`; the image builds, passes `scripts/verify_image.sh` and has no Jupyter |
| 6 | Pass: the example profile runs on the demo database, and a tracked directory is refused |
| 7 | Pass: all 22 views main has return the same columns, types and rows from main's SQL and from this branch's, on one demo database. G2 stays parked |
| 8 | Pass: one head, no new migration, 26 views applied twice |
| 9 | Pass: no data, log, `.env`, `uv.lock`, aliases, narrative or published report in the diff |

- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, `src/cleaning/remote.py`, the three snapshot views, the
  README, `docs/time-series-readiness.md`.
- **Commits:** the N55 commit, which carries this entry.
- **pytest:** 1203 passed, 1 skipped before; 1206 passed, 1 skipped after.

### Next run

Commits not in main after this run: 84. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-31: sixtieth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 3d1e349. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 82 commits were not in main at the start, so Tier 1 only.
- **Finished: N54, publishing deleted an image the owner had taken out of the narrative.** N23 protected
  the images a narrative still uses. One it used last time looked like an old chart, and was deleted.
- **Checked: the year change.** The suite was run with the clock of the tests and of Postgres 7 hours
  ahead, on 2027-01-01. No date failure. Six tests that start `git` or `sh` failed in that run because
  libfaketime made Python's own `time.sleep` raise `EINVAL`; run by themselves at that date, they pass.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's file check pass.
- **Image:** builds, passes `scripts/verify_image.sh`, and has no Jupyter.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, `v_job_observation_spans`, `v_daily_market_flow`,
  `src/utils/db.py`.
- **Not re-checked this run:** each acceptance criterion one by one.
- **Running the tests in parallel:** four UTF-8 clusters with `fsync = off`, and a shared queue of test
  files, largest first: about 50 s instead of 150 s, with the same counts.
- **Commits:** the N54 commit, which carries this entry.
- **pytest:** 1202 passed, 1 skipped before; 1203 passed, 1 skipped after.

### Next run

Commits not in main after this run: 83. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-31: fifty-ninth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** ca1304b. The pre-commit checks were green on it, and so was CI.
- **Review-load brake:** 81 commits were not in main at the start, so Tier 1 only.
- **Finished: N53, publishing "What commercial data-analyst postings pay" left a broken link.** The report
  links to `docs/findings_skill_premium_deferred.md` relative to `reports/<slug>/`, and a published report
  is one folder deeper. The docs-consistency test would then have failed on the owner's commit.
- **How it was found:** a throwaway clone with all four reports published from the demo database (through
  the test-only override, invented text), `shortlist.toml`, `.env` with `ADZUNA_SORT_BY` set and `uv.lock`
  committed. The full suite there had that one failure; after the fix the docs-consistency test passes there.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's checks pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the snapshot views, `src/utils/db.py`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N53 commit, which carries this entry.
- **pytest:** 1198 passed, 1 skipped before; 1202 passed, 1 skipped after.

### Next run

Commits not in main after this run: 82. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-31: fifty-eighth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** a1cab32. The pre-commit checks were green on it, and so was CI.
- **Review-load brake:** 80 commits were not in main at the start, so Tier 1 only.
- **Finished: N52, two more remote wordings read the wrong way round.** "Fully remote, not a hybrid role" was
  not remote, because any "hybrid" cancelled the offer. "Telecommuting up to two days per pay period",
  "work from home every Friday" and "work from home up to 40% of the time" were remote. Main has the same
  gaps. No posting in the USAJobs fixture changes.
- **Checked:** the remote patterns take under 0.1 s on repetitive text of up to 100,000 characters.
- **Seen, not changed:** the stale-number warning reads "$1.2 million" and "$80 thousand" as $1.2 and $80,
  so they get a false warning. No report prints a figure that way.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's file check pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, the four new views, the sort option, doctor check 11,
  `src/utils/db.py`, the README, `docs/reports.md`, `docs/shortlist.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N52 commit, which carries this entry.
- **pytest:** 1170 passed, 1 skipped before; 1198 passed, 1 skipped after.

### Next run

Commits not in main after this run: 81. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-30: fifty-seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 86c9d87. The pre-commit checks were green on it, and so was CI.
- **Review-load brake:** 79 commits were not in main at the start, so Tier 1 only.
- **Finished: N51, "Remote role with 2 days in the office each week" was flagged fully remote.** N37 and
  N50 read days at home; the same hybrid week written as days in the office still counted as remote. Main
  has the same gap. Only one to four days per week count: a few office days a month or a quarter leave
  the job remote. No posting in the USAJobs fixture changes.
- **Left alone:** "Work from home, 3 days in office", with no "per week", is still flagged remote, because
  the same words describe an onboarding visit.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Acceptance
  criterion 3's text checks and criterion 9's file check pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, `v_job_observation_spans`, `v_daily_market_flow`, `src/utils/db.py`, the README,
  `docs/shortlist.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N51 commit, which carries this entry.
- **pytest:** 1156 passed, 1 skipped before; 1170 passed, 1 skipped after.

### Next run

Commits not in main after this run: 80. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-30: fifty-sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 9f5edbd. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 78 commits were not in main at the start, so Tier 1 only.
- **Finished: N50, "Remote work: 2 days per week" was flagged fully remote.** N37 made part of the week at
  home hybrid, but only when a space came before the number of days. A colon or a dash now works too. Main
  has the same gap. No posting in the USAJobs fixture changes.
- **Parked: Q16,** whether "This role is remote." in a description should count as remote.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. The text checks
  in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, the metro rule, the four new views, the sort option, doctor
  check 11, `src/utils/db.py`, `docs/shortlist.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N50 commit, which carries this entry.
- **pytest:** 1143 passed, 1 skipped before; 1156 passed, 1 skipped after.

### Next run

Commits not in main after this run: 79. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-28: fifty-fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 4c1d264. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 77 commits were not in main at the start, so Tier 1 only.
- **Finished: N48, real postings could land in the demo database.** The README's demo path exports
  `DATABASE_URL`, and an exported variable beats `.env`. Going on to "With real data" in the same terminal
  would have ingested into `jobmarket_demo`. The README now unsets it first, and a test keeps it so.
- **Finished: N49, an old percentage-point gap got no stale-number warning.** "31.4%" was checked and
  "31.4 pp" wasn't, although gaps are Report 1's main comparison. Gaps are now checked when the report
  prints some. In the other reports they are still not checked, because a gap the owner subtracts from two
  rates would always get a false warning.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. The text checks
  in acceptance criteria 3 and 9 pass, and the README's figures are in `docs/phase_3_findings.md`.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the three snapshot views, the sort option, doctor check 11, `src/utils/db.py`, the README.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Running the tests in parallel:** new Postgres clusters must be created as UTF-8
  (`pg_createcluster ... --locale C.UTF-8 -e UTF8`). The default here is SQL_ASCII, which fails about 150
  tests for no fault of the code.
- **Commits:** the N48 commit, which carries N49 and this entry.
- **pytest:** 1134 passed, 1 skipped before; 1143 passed, 1 skipped after.

### Next run

Commits not in main after this run: 78. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-28: fifty-fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 5374607. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 76 commits were not in main at the start, so Tier 1 only.
- **Finished: N47, the README never created the integration tests' database.** It says to set
  `TEST_DATABASE_URL` to `jobmarket_test`, but Compose creates only `jobmarket`, so on a fresh clone every
  integration test errored. The README now gives the `createdb` command, and a test checks that every
  database its URLs name is created. main's README has the same gap.
- **Views against main, on the demo database:** main's 22 views and this branch's versions of them have the
  same columns and return the same rows. The branch adds four views.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be) and doctor. Running cleaning
  and skills again changed nothing. The text checks in acceptance criteria 3 and 9 pass, and the README's
  figures are in `docs/phase_3_findings.md`.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, remote and metro rules, the four new views, the sort option, doctor check 11, the Report 3
  naming check, the README, `docs/shortlist.md`, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N47 commit, which carries this entry.
- **pytest:** 1132 passed, 1 skipped before; 1134 passed, 1 skipped after.

### Next run

Commits not in main after this run: 77. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-28: fifty-third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** eb19873. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 75 commits were not in main at the start, so Tier 1 only.
- **Finished: N46, the documented setup left out pytest and ruff.** They are in the optional `dev` extra,
  and a plain `uv sync` doesn't install extras. Following the README on a clean clone, `uv run ruff`
  failed and pytest was missing from `.venv`. The README, the runbook and owner step 1 now say
  `uv sync --extra dev`, and a test keeps it so. main's README and runbook have the same gap.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be), cleaning, skills and
  doctor. The text checks in acceptance criteria 3 and 9 pass, and the README's figures are in
  `docs/phase_3_findings.md`.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the snapshot, coverage and population views, doctor check 11, `src/utils/db.py`, the README,
  and the changes to `docs/daily-operation.md`, `docs/deploy.md` and `docs/reports.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N46 commit, which carries this entry.
- **pytest:** 1115 passed, 1 skipped before; 1132 passed, 1 skipped after.

### Next run

Commits not in main after this run: 76. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-25: fifty-second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 906e374. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 74 commits were not in main at the start, so Tier 1 only.
- **Finished: N45, a narrative's opening paragraph was silently lost.** Text between the file's title and
  its first `##` section has no place in the report, so publishing left it out and still reported success.
  It is now refused with a message that says to move it into a section. docs/reports.md lists the rule.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile (and
  its refusal of a tracked directory), `--publish` (refused, as it should be), cleaning, skills and
  doctor. The text checks in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, the metro rule, the four new views, the sort option, doctor
  check 11, `src/utils/db.py`, the README, `docs/shortlist.md`, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N45 commit, which carries this entry.
- **pytest:** 1114 passed, 1 skipped before; 1115 passed, 1 skipped after.

### Next run

Commits not in main after this run: 75. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-25: fifty-first Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** bc5e1ab. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 73 commits were not in main at the start, so Tier 1 only.
- **Finished: N44, a false stale-number warning.** "$64.1k" was reported as not in the run although the
  tables print $64,100: the multiplication lands just under 64,100, and the values were compared exactly.
  Only the warning changed; it never blocked publishing.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning step, the three snapshot views, the sort option, doctor check 11,
  `src/utils/db.py`, the README, `docs/PROJECT_GUIDE.md`, `docs/time-series-readiness.md`.
- **Not re-checked this run:** the image build (CI builds and verifies it), and each acceptance criterion
  one by one.
- **Commits:** the N44 commit, which carries this entry.
- **pytest:** 1111 passed, 1 skipped before; 1114 passed, 1 skipped after.

### Next run

Commits not in main after this run: 74. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. If a Tier 1 review finds nothing, commit nothing: a log-only commit adds to the review load.

## 2026-12-24: fiftieth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 8cff4f6. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 72 commits were not in main at the start, so Tier 1 only.
- **Finished: N43, the shortlist's truncation note vanished when it mattered most.** The note says a skill
  filter can drop commercial postings whose text was cut off. It appeared only if a commercial posting was
  left, so a filter that dropped them all gave no hint why. It now appears whenever a skill filter is set.
  Which postings are listed is unchanged.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile,
  `--publish` (refused, as it should be) and doctor. The text checks in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the three snapshot views, the sort option, doctor check 11, `src/utils/db.py`.
- **Running the tests in parallel:** four Postgres clusters, with 16 chunks of test files handed to
  whichever is free, took 54 seconds for the whole pre-commit script; four fixed groups took 72.
- **Commits:** the N43 commit, which carries this entry.
- **pytest:** 1109 passed, 1 skipped before; 1111 passed, 1 skipped after.

### Next run

Commits not in main after this run: 73. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open.

## 2026-12-24: forty-ninth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 180b1ba. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 71 commits were not in main at the start, so Tier 1 only.
- **Finished: N42, the time-series note left out one cause of partial days.** A run that crosses midnight
  UTC splits its queries over two dates. The note named only runs that stop early. Its checks 3 and 4
  already list such days, which a new test confirms, so only the text changed. No code changed.
- **Checked at about a year of synthetic history** (38,674 jobs, 414,251 snapshots over 328 days; raw
  pages not multiplied): every view returned in 2.1 s or less, each report rendered in about 2 s, the
  shortlist took 0.2 s and all the cleaning steps together 21 s. Nothing needs changing.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile,
  `--publish` (refused, as it should be) and doctor. The `YOUR_USERNAME`, stale-link, spaCy/Prefect and
  forbidden-file checks in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning and skills
  passes, the snapshot views, the sort option, `src/utils/db.py`, the README,
  `docs/time-series-readiness.md`.
- **Commits:** the N42 commit, which carries this entry.
- **pytest:** 1108 passed, 1 skipped before; 1109 passed, 1 skipped after.

### Next run

Commits not in main after this run: 72. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. This run found only a gap in the text, so expect little more from Tier 1 until the merge.

## 2026-12-24: forty-eighth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** d44a8a9. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 70 commits were not in main at the start, so Tier 1 only.
- **Finished: N40, the visa step's memory grew with history.** This was introduced by E2 in Phase 1; main
  doesn't have it. To avoid one query per job, E2 loaded every raw USAJobs page a batch refers to at once,
  at about 1.5 MB a page. Jobs that have left the search keep pointing at old pages, so the number rises
  with every day collected. Postgres now picks out the key requirements and returns only those. Reading
  300 copies of the fixture page peaked at 59 MB instead of 518 MB, and took 0.8 s instead of 1.9 s.
- **Effect on data:** none. The reference-equality test passes, and the query count is unchanged.
- **Added: N41 (open), doctor check 11 slows down with history.** Slow, not wrong, so not built under the
  brake.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile,
  `--publish` (refused, as it should be) and doctor. The text checks in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the skills and job-level
  cleaning passes, the three snapshot views, doctor check 11.
- **Commits:** the N40 commit, which carries this entry.
- **pytest:** 1106 passed, 1 skipped before; 1108 passed, 1 skipped after.

### Next run

Commits not in main after this run: 71. The brake holds until the owner merges. N7, N8, N9, N13, N17 and
N41 stay open. Don't add more remote wordings without evidence from real postings. Looking at how each
step behaves after months of history found a real defect; more invented sentences had stopped doing so.

## 2026-12-24: forty-seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 90111f1. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 69 commits were not in main at the start, so Tier 1 only.
- **Finished: N39, more wordings of "not remote" that were flagged remote.** A label with a word before
  the colon ("Remote work eligible: No", "Telecommuting allowed: No"), "we don't have remote work", named
  days ("work from home on Fridays"), "on occasion", "3 days weekly", and "remote work available 2 days
  a week" without "is". "Work from home on Mondays through Fridays" stays remote.
- **Effect on data:** no text in the USAJobs fixture changes its result. The next cleaning run can turn
  some real postings not remote; how many is unknown here. The published findings were not touched.
- **Diminishing returns:** N20, N22, N26, N31, N36, N37, N38 and N39 all adjust the wording rules of one
  function, on invented sentences. A hand-checked sample of real postings would show which wordings
  matter; more invented ones will not.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile,
  `--publish` (refused, as it should be) and doctor. The text checks in acceptance criteria 3 and 9 pass.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning and skills passes, the snapshot and population views, `src/utils/db.py`.
- **Commits:** the N39 commit, which carries this entry.
- **pytest:** 1083 passed, 1 skipped before; 1106 passed, 1 skipped after.

### Next run

Commits not in main after this run: 70. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open. Don't add more remote wordings without evidence from real postings.

## 2026-12-23: forty-sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** b386a3b. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 68 commits were not in main at the start, so Tier 1 only.
- **Finished: N37, part of the week at home was flagged remote.** The policy is that hybrid is not
  remote, but "work from home 2 days a week" counted as remote unless the posting also said "hybrid".
  One to four days a week, "once a week" and "occasional" now count as hybrid. "Work from home 5 days a
  week" and "Remote position, 3 days a week" (a part-time job) stay remote.
- **Finished: N38, three more ways of refusing remote work.** "Unable to offer remote work", "no option
  to work from home" and "remote work will not be considered" were flagged remote.
- **Effect on data:** the next cleaning run can turn some postings not remote, commercial ones included.
  How many on real data is unknown here. The published findings were not touched.
- **Left alone:** "Fully remote. No on-site required" is still read as not remote, because "on-site
  required" cancels the offer whatever comes before it. That is the documented cautious direction.
- **Run on the demo database:** the seed, all four reports, the shortlist with the example profile,
  `--publish` (refused, as it should be) and doctor.
- **Reviewed, nothing else found (read only):** the publish path, the Report 3 naming check, the
  shortlist, the cleaning, metro and skills passes, the snapshot views, the sort option, doctor
  check 11, `src/utils/db.py`, the README, `docs/time-series-readiness.md`.
- **Commits:** the N37 commit, which carries this entry.
- **pytest:** 1057 passed, 1 skipped before; 1083 passed, 1 skipped after.

### Next run

Commits not in main after this run: 69. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-23: forty-fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 8930d72. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 67 commits were not in main at the start, so Tier 1 only.
- **Finished: N35, "Acme and Zeta" is the employer the tables print as "Acme & Zeta".** The Report 3
  check compared the two as different names, so a sponsorship sentence could name the employer by
  writing "and". The same went for "&amp;".
- **Finished: N36, four more ways of refusing remote work.** "Telecommuting is prohibited", "remote work
  is unavailable", "no telecommuting" and "not a virtual or remote position" were flagged remote.
- **Effect on data:** the next cleaning run can turn some postings not remote. How many on real data is
  unknown here. The published findings were not touched.
- **Left alone:** "Fully remote; not a hybrid role" is still read as not remote, because any "hybrid"
  about the work cancels the offer. That is the documented cautious direction.
- **Running the tests in parallel:** give each group of test files its own Postgres cluster (UTF-8) with a
  database named exactly `jobmarket_test`. Three tests check that name, and roles are shared inside a
  cluster. The full pre-commit script took about 70 seconds this way.
- **Reviewed, nothing else found (read only):** the publish path, the shortlist, the cleaning, metro and
  skills passes, the four new views, the sort option, doctor check 11, `src/utils/db.py`.
- **Commits:** the N35 commit, which carries this entry.
- **pytest:** 1040 passed, 1 skipped before; 1057 passed, 1 skipped after.

### Next run

Commits not in main after this run: 68. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-23: forty-fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 2a86e8e. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 66 commits were not in main at the start, so Tier 1 only.
- **Finished: N33, a list of employers could still be published under a sponsorship sentence.** The
  Report 3 check read one paragraph at a time, so "Employers with a record of LCA filings:", a blank
  line and a list of names passed. A list or table is now read with the paragraph above it, text after
  a colon with the line that introduces it, and everything under a subheading with that subheading.
  "The largest filer is ...", "on F-1 OPT, start with ..." and "had two H-1Bs" also passed, because
  those words weren't on the list. They are now.
- **Limit:** a name in one paragraph and "They have filed LCAs too" in the next still passes.
  `docs/reports.md` says so.
- **Finished: N34, an HTML comment that is never closed is refused.** GitHub would have hidden the rest
  of the published report.
- **Reviewed, nothing else found (read only):** the rest of the publish path, the shortlist, the cleaning
  and skills passes, remote and metro detection, the three snapshot views, the sort option, doctor
  check 11, `src/utils/db.py`.
- **Commits:** the N33 commit, which carries this entry.
- **pytest:** 1021 passed, 1 skipped before; 1040 passed, 1 skipped after.

### Next run

Commits not in main after this run: 67. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-23: forty-third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** dd666a1. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 65 commits were not in main at the start, so Tier 1 only.
- **Finished: N32, a Report 3 narrative could name an employer beside sponsorship.** `--publish` refuses
  that, but it looked for the exact name the tables print. "Acme has filed LCAs" passed when the tables
  say "Acme, Inc.", and so did a name split over two lines, in `_italics_`, or typed with a curly
  apostrophe. All are refused now. The name without its suffix must start with a capital, so the word
  "target" isn't Target Corporation. "Most employers don’t sponsor" with a curly apostrophe also
  passed the wording rule, and no longer does.
- **Limit:** an abbreviation or nickname the tables don't show is still not recognised.
- **Reviewed, nothing else found (read only):** the rest of the publish path, the shortlist, the cleaning
  and skills passes, the snapshot and population views, the sort option, doctor check 11,
  `src/utils/db.py`, `docs/time-series-readiness.md`.
- **Commits:** the N32 commit, which carries this entry.
- **pytest:** 1010 passed, 1 skipped before; 1021 passed, 1 skipped after.

### Next run

Commits not in main after this run: 66. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-23: forty-second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 62dedbf. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 64 commits were not in main at the start, so Tier 1 only.
- **Finished: N30, the stale-number warning skipped the high end of a dollar range.** "$80,000–99,000"
  was checked for $80,000 only, and "$80–95k" was read as $80, a false warning. This is the dollar half
  of N29. "$95,000 – 1,483 postings" is still read as one figure.
- **Finished: N31, "hybrid cloud" made a fully remote posting not remote.** Any "hybrid" in the text
  cancelled a remote offer. "Hybrid cloud" and "hybrid infrastructure" no longer do, unless a job title
  follows ("a hybrid Cloud Engineer role"). The rule is older than Phase 1. When in doubt the answer is
  still not remote.
- **Effect on data:** the next cleaning run can turn some postings remote, commercial ones included. No
  text in the fixtures contains these phrases, so how many on real data is unknown here. The published
  findings were not touched.
- **Reviewed, nothing else found (read only):** the shortlist, the publish path, the cleaning, metro and
  skills passes, the snapshot and population views, the sort option, doctor check 11,
  `src/utils/db.py`, the README.
- **Commits:** the N30 commit, which carries this entry.
- **pytest:** 989 passed, 1 skipped before; 1010 passed, 1 skipped after.

### Next run

Commits not in main after this run: 65. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-23: forty-first Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 5ccdbef. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 63 commits were not in main at the start, so Tier 1 only.
- **Finished: N28, posting text could run as a formula in the shortlist's CSV.** Titles, employers and
  places come from the APIs and were written as they came. Excel executes a cell that starts with `=`,
  and shows an error for an employer called "@name". Such a cell now starts with an apostrophe. Not
  reproduced in Excel itself, which this VM does not have. The Markdown file is unchanged.
- **Finished: N29, the stale-number warning skipped the low end of a percentage range.** "40–45%" was
  checked for 45 only. "1,200%" was read as 200%, a false warning. Both are fixed.
- **Reviewed, nothing else found (read only):** the rest of the shortlist and the publish path, the
  cleaning and skills passes, the three snapshot views, the sort option, doctor check 11,
  `src/utils/db.py`. The four reports were rendered on the demo database.
- **Commits:** the N28 commit, which carries this entry.
- **pytest:** 982 passed, 1 skipped before; 989 passed, 1 skipped after.

### Next run

Commits not in main after this run: 64. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: fortieth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked. This branch still merges cleanly with
  `claude/battery-fix`.
- **Starting head:** 690f9d4. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 62 commits were not in main at the start, so Tier 1 only.
- **Finished: N27, the server cut-over dropped the Adzuna sort order.** D2 added `ADZUNA_SORT_BY` to the
  laptop's `.env.example` only. The cut-over step in `docs/deploy.md` names the variables to copy to the
  server and left it out, so an owner who had turned it on would have gone back to the API's default
  order on the cut-over day. The guide and `deploy/.env.example` now name it, and the rollback step says
  to check it. No code changed, and the setting stays off by default.
- **Also fixed:** the guide's last cut-over step pointed at a README line that C1 removed. It now points
  at the "Dashboards" section.
- **Reviewed, nothing else found (read only):** the shortlist, the publish path, the cleaning and skills
  passes, the three snapshot views, doctor check 11, `src/utils/db.py`, `docs/time-series-readiness.md`,
  the README.
- **Commits:** the N27 commit, which carries this entry.
- **pytest:** 979 passed, 1 skipped before; 982 passed, 1 skipped after.

### Next run

Commits not in main after this run: 63. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-ninth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 9bf44c3. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 61 commits were not in main at the start, so Tier 1 only.
- **Finished: N25, cities were put in the wrong metro.** The lookup used the city name and ignored the
  state, except for Washington and Springfield. Arlington, Texas counted as DC, Glendale, Arizona as LA,
  and Burlington, Vermont (in the USAJobs fixture) as Boston. A city now counts only in its metro's own
  states. A row with no state is still matched on the name alone. The rule is older than Phase 1.
- **Finished: N26, titles that say "Not Remote" or "Remote Sensing" were flagged remote.** N20 fixed
  denials in the description only. "Non-remote" in the description is now read as a denial too.
- **Effect on data:** the next cleaning run can move `locations.metro_area`, `jobs.is_remote` and every
  figure built on them. The metro and remote figures in `docs/phase_3_findings.md` and
  `docs/findings_*.md` were measured under the old rules and were not touched. How far they would move
  on real data is unknown here.
- **Not changed:** the parser's own remote flag at ingestion, which the cleaning step overwrites.
- **Reviewed, nothing else found (read only):** the shortlist, the publish path, the cleaning and skills
  passes, the snapshot views, `src/utils/db.py`, `docs/time-series-readiness.md`.
- **Commits:** the N25 commit, which carries this entry.
- **pytest:** 954 passed, 1 skipped before; 979 passed, 1 skipped after.

### Next run

Commits not in main after this run: 62. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-eighth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 64955c4. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 60 commits were not in main at the start, so Tier 1 only.
- **Finished: N22, a mistake in the previous run's N20.** N20 ignores a remote phrase the posting rules
  out, and it read "This remote position is not eligible for visa sponsorship" as ruling out remote
  work. Such a job came out not remote. A phrase that names the job (remote position, role or
  opportunity) now stays an offer when the refusal goes on to something else ("for visa sponsorship",
  "to residents of ..."). "Remote opportunities are not available for this role" is still a denial.
- **Finished: N23, `--publish` deleted the owner's own images.** It removed every PNG in
  `docs/reports/<slug>/` before copying the new charts. Now it removes only charts the previously
  published report shows and the narrative doesn't use. A file with a chart's name is still replaced.
- **Finished: N24, "12 percent" was not checked** by the stale-number warning, only "12%".
- **Test changed:** `test_republishing_replaces_old_charts` now also writes the earlier `report.md` that
  shows the old chart, because an image no report has shown is kept. What it expects is the same.
- **Reviewed, nothing else found (read only):** the shortlist, the cleaning and skills passes, the three
  snapshot views, the sort option, doctor check 11, `src/utils/db.py`.
- **Commits:** the N22 commit, which carries this entry.
- **pytest:** 944 passed, 1 skipped before; 954 passed, 1 skipped after.

### Next run

Commits not in main after this run: 61. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** f5d8965. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 59 commits were not in main at the start, so Tier 1 only.
- **Finished: N20, postings that rule remote work out were flagged remote.** "Not eligible for remote
  work", "Remote work: No" and similar contain the phrase "remote work", and only a few fixed denials
  were recognised. The patterns are older than Phase 1, but A3 made them read the full federal text,
  where this wording belongs. The shortlist keeps remote postings whatever their city, so such a posting
  could be listed for the wrong city. Now the denied phrase is ignored; an offer elsewhere still counts.
- **Effect on data:** no text in the USAJobs fixture changes its result. A commercial posting with an
  explicit denial also becomes not remote, so `jobs.is_remote` and the commercial remote share can move
  slightly on the next cleaning run. How much on real data is unknown here.
- **Finished: N21, a note that title keywords match inside words** ("intern" drops "Internal ...").
  Documentation only; whether to change the matching is Q14.
- **Parked:** Q14, and Q15 (cleaning overwrites USAJobs' own `RemoteIndicator`).
- **Reviewed, nothing else found (read only):** the shortlist, the publish path, the cleaning and skills
  passes, `src/utils/db.py`, the three snapshot views.
- **Commits:** the N20 commit, which carries this entry.
- **pytest:** 921 passed, 1 skipped before; 944 passed, 1 skipped after.
- **For the next run:** the pre-commit script takes about 55 s when every part has its own fresh
  database and all run at once: pytest in six processes, the round trip, the views and ruff. Balance the
  test files by `--durations=0` from an earlier run. Only the files that assert
  "| Database | `jobmarket_test` |" must use `jobmarket_test`.

### Next run

Commits not in main after this run: 60. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** a752710. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 58 commits were not in main at the start, so Tier 1 only.
- **Finished: N18, two of the D5 checks could miss the problem they look for.** The sort-order check
  counted distinct values and so ignored "unset": turning `ADZUNA_SORT_BY` on partway looked like one
  order throughout. And a query that stored nothing on a day (call budget, API error) has no row in
  `v_search_window_coverage`, so check 3 could not list it. The first now shows each order with its
  dates; the second is a new check 4, and the later checks are renumbered.
- **Also in N18:** the docs and view comments said an "exact" edge means the job really arrived or left
  that day. That is wrong next to a partial day, which counts as a snapshot day. The text now says so;
  only comments changed in the two view files, not their output. Whether to change the flags is Q13.
- **Finished: N19, five tests sent a real HTTP request** to the placeholder host `hc.example.com`. They
  now use the fake ping session, and a guard in `tests/conftest.py` fails any test that does this.
- **Reviewed, nothing found (read only):** the cleaning and skills passes, the publish path, the
  shortlist, `src/utils/db.py`.
- **Commits:** the N18 commit, which carries this entry.
- **pytest:** 917 passed, 1 skipped before; 921 passed, 1 skipped after.

### Next run

Commits not in main after this run: 59. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** f381001. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 57 commits were not in main at the start, so Tier 1 only.
- **Finished: N15 and N16, two defects in how Phase 1's files meet Windows programs.** A
  `shortlist.toml` saved with a byte-order mark was refused as invalid TOML, and one in another encoding
  gave a traceback. The shortlist's CSV had no mark, so Excel on Windows reads it as cp1252 and garbles
  the dash in every salary range. `narrative.md` had the same encoding traceback, and a mark before a
  first-line `##` heading hid that section. All are fixed, each with a test that failed first. None was
  reproduced in Excel or PowerShell themselves, which this VM does not have.
- **N15 moved from Tier 4 to Tier 1:** it is a defect in shipped code, not a new convenience.
- **Test expectation changed:** the two shortlist tests that read the CSV back now read it as
  `utf-8-sig`, because the file starts with the mark.
- **Reviewed, nothing found (read only):** doctor check 11, the Adzuna sort option, the owner steps.
- **Added to the backlog:** N17 (the CSV open in Excel during a second run). Not fixed: Tier 4.
- **Commits:** the N15 commit, which carries this entry.
- **pytest:** 910 passed, 1 skipped before; 917 passed, 1 skipped after.

### Next run

Commits not in main after this run: 58. The brake holds until the owner merges. N7, N8, N9, N13 and
N17 stay open.

## 2026-12-22: thirty-fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 94fb982. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 56 commits were not in main at the start, so Tier 1 only.
- **Finished: N14, the owner's first step ended in a merge conflict.** Step 1 says to merge
  `claude/battery-fix`, then this work. Both add constants at the same line of `src/doctor.py`, so
  the second merge conflicted. `WINDOW_WARN_PCT` moved down beside check 11; its value and behaviour
  are unchanged. No test was added: the proof is `git merge-tree`, which needs the other branch.
- **Trial merge** of `claude/battery-fix` and this work, in a temporary worktree, not pushed: no
  conflict in either order, and the full pre-commit script passed on the result (922 passed, 1 skipped).
- **Owner step 1 corrected** in `portfolio-readiness.md`: open one PR, for `claude/portfolio-next`. It
  contains all of `claude/portfolio-readiness`, which on its own still has the conflict.
- **Also run, nothing found:** every query in `docs/time-series-readiness.md` and the shortlist with
  the example profile, on the demo database.
- **Added to the backlog:** N15 (a profile saved with a byte-order mark). Not fixed: Tier 4.
- **Commits:** the N14 commit, which carries this entry.
- **pytest:** 910 passed, 1 skipped before and after.
- **For the next run:** pytest takes about 70 s instead of 210 s when the test files are split over
  four processes, each on its own fresh database (`jobmarket_test`, `jobmarket_test_2`, ...). The files
  that assert "| Database | `jobmarket_test` |" must run in the process that uses `jobmarket_test`.

### Next run

Commits not in main after this run: 57. The brake holds until the owner merges. N7, N8, N9, N13 and
N15 stay open.

## 2026-12-22: thirty-third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 7f2e333. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 55 commits were not in main at the start, so Tier 1 only.
- **Finished: N12, the reports could not be rendered under Windows' default encoding.** The report
  modules wrote `report.md` in the locale's encoding. That is UTF-8 in CI and cp1252 on a Windows
  console, which has no "≥" or "−", so all four reports stopped with `UnicodeEncodeError`, on a plain
  render and on `--publish`. Reproduced by running the commands under a cp1252 locale on this VM, not
  on Windows itself. The four write calls are on main too, so this predates Phase 1. A machine with
  `PYTHONUTF8=1` set is not affected; `run_daily.ps1` sets it, so the daily runner was not.
- **Also changed:** every other text file opened in `src/` and `scripts/` now names UTF-8. The
  merge-candidate CSVs were written in the locale's encoding and read back as UTF-8.
- **Checked under the cp1252 locale after the fix:** the demo seed, `apply_views.py`, all four renders,
  `--index`, the demo refusal of `--publish`, cleaning, skills, the visa scan, the sponsor match, the
  shortlist, doctor and the health check. Publishing itself is covered by the new test.
- **Why it was missed:** every earlier run tested on Linux with a UTF-8 locale.
- **Commits:** the N12 commit, which carries this entry.
- **pytest:** 903 passed, 1 skipped before; 910 passed, 1 skipped after.

### Next run

Commits not in main after this run: 56. The brake holds until the owner merges. N7, N8, N9 and N13
stay open.

## 2026-12-21: thirty-second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 648d2a0. The pre-commit script was green on it, and so was CI.
- **Review-load brake:** 54 commits were not in main at the start, so Tier 1 only.
- **Finished: N11, a bug in Phase 1's publish path (B1, B2).** The comments `--init-narrative` writes
  mention the `[TO WRITE: ...]` block in the render. `read_narrative` looked for that mark before it
  dropped comments, so a narrative written below them, as docs/reports.md describes, was refused for
  all four reports. The mark is now looked for in the text without comments.
- **Why it was missed:** the publish tests, the end-to-end one included, replaced the template with
  a file that had no comments. The earlier runs' statements that there was no defect, and that
  acceptance criterion 2 passed, were wrong on this point. The end-to-end test now fills in the real
  template and keeps its comments.
- **Also fixed:** `--publish` with a README that lacks its markers wrote the report and then refused;
  it now refuses first. `--index` in the same case gave a traceback; it now prints the reason.
- **Test expectation changed:** `test_a_fresh_template_cannot_be_published` expected "placeholder
  mark" and now expects "holds only the init comment", the more accurate reason. It is still refused.
- **Reviewed, nothing found:** the cleaning, visa and skills passes, the snapshot views, the search
  sort option, doctor check 11 and the shortlist (read, not re-tested by mutation).
- **Commits:** the N11 commit, which carries this entry.
- **pytest:** 897 passed, 1 skipped before; 903 passed, 1 skipped after.

### Next run

Commits not in main after this run: 55. The brake holds until the owner merges. N7, N8 and N9 stay open.

## 2026-12-21: thirty-first Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 42f96ae. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 53 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 54. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-21: thirtieth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 2c8c950. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 52 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 53. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-19: twenty-ninth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 6df30e4. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 51 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 52. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-19: twenty-eighth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 97780e4. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 50 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 51. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-17: twenty-seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** accfdfa. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 49 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 50. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-17: twenty-sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 5f7b073. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 48 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 49. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-16: twenty-fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 9a91e17. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 47 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 48. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-15: twenty-fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** f919fdc. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 46 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 47. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-15: twenty-third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 88ff425. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 45 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 46. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-15: twenty-second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 8cde251. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 44 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 45. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-14: twenty-first Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 51ec3e7. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 43 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 44. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-13: twentieth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** bf35125. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 42 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 43. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-13: nineteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 1afdff4. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 41 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 42. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-13: eighteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 3442f08. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 40 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 41. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-12: seventeenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 8ed0837. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 39 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 40. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-12: sixteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 504f86f. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 38 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 39. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-11: fifteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 01e914b. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 37 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 38. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-09: fourteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** b0f13c8. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 36 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 37. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-08: thirteenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 045054c. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 35 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 36. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-07: twelfth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 0bf976d. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 34 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 35. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-07: eleventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 1c8310d. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 33 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (`git diff main --stat` lists only `.env.example`, which is allowed). No
  defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 34. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-07: tenth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** ae27c60. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 32 commits were not in main at the start, so Tier 1 checks only. No defect
  found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 33. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-01: ninth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** d2e7827. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 31 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes. No defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 32. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-12-01: eighth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** d292d72. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 30 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes (its only `git grep` hits are the dev logs describing the check). No defect
  found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 31. Nothing changes until the owner merges; the scheduled task
should be paused until then.

## 2026-11-22: seventh Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 is still not in main, so
  there was nothing to merge and N3 stays parked.
- **Starting head:** 6fb8823. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 29 commits were not in main at the start, so Tier 1 checks only. Acceptance
  criterion 9 still passes. No defect found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### Next run

Commits not in main after this run: 30. Nothing changes until the owner merges; pausing the scheduled
task until then avoids further log-only commits.

## 2026-11-21: sixth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85 and 63ea064 (`claude/battery-fix`) is
  still not in main, so there was nothing to merge and N3 stays parked.
- **Starting head:** 1a87018. The pre-commit script was green on it (897 passed, 1 skipped; ruff
  clean; alembic round trip clean with one head, a02471448340; 26 views applied twice). CI was green on
  its last three pushes.
- **Review-load brake:** 28 commits were not in main at the start, so this run did Tier 1 checks only.
  Acceptance criterion 9 (no data, log, .env, uv.lock, aliases, narrative or published report in the
  diff; no `@gmail` or `C:\Users\<name>`; no `docs/overnight-` path) still passes. No defect found, so
  no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.
- **Owner notified:** review and merge requested; until then further runs add nothing.

### Next run

Commits not in main after this run: 29. Until main moves, there is no Tier 1 work left and nothing
else may be added; the scheduled task can be paused until the owner merges.

## 2026-11-13: fifth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85, so there was nothing to merge.
- **Starting head:** 50bdb10. The pre-commit script was green on it; CI was green on its last three
  pushes (`gh run list`).
- **Review-load brake:** 27 commits were not in main at the start, so this run did Tier 1 work only.
- **Finished:** a review of the Phase 1 parts that neither N1 nor N10 had covered, and a fresh walk of
  the README's demo quick start. No defect was found, so no code changed.
- **Commits:** the one that carries this entry (log only).
- **pytest:** 897 passed, 1 skipped before and after.

### What was checked

| Area | Files | Result |
|---|---|---|
| A1 engine cache | `src/utils/db.py` | One engine per URL; `None` resolves to settings; nothing outside the module reads the legacy `_engine` / `_SessionFactory` globals, so test teardown that resets them stays harmless |
| B1 `--init-narrative` and narrative parsing | `src/reports/publish.py`, `src/reports/__main__.py` | Each report's `SECTIONS` keys match its `doc.placeholder(...)` calls; a placeholder and its "numbers from this run" list are one block, so the merge drops both |
| D1 coverage view | `sql/views/v_search_window_coverage.sql` | `fetched_at` is `timestamptz`, so the UTC fetch date is right; a re-fetched page counts once |
| D2 sort order | `src/ingestion/ingest_adzuna.py`, `adzuna_client.py`, `scripts/smoke_adzuna.py`, `src/utils/config.py` | Unset sends no `sort_by`; set, it reaches the request, every stored page and the run params, on the guarded, dry-run and skip paths |
| N10 provenance | `src/reports/provenance.py` | The pathspec excludes run with `cwd` at the repo root, so `.` is the whole checkout |
| Reader role and doctor view list | `src/dashboard/reader_role.py`, `src/doctor.py` | Both enumerate views (from `pg_views` and `sql/views/`), so the four new views need no list edits |
| README demo quick start | README.md "Run it yourself" | On a fresh `jobmarket_demo`: migrate, `seed_demo_data.py --full` (26 views), all four reports rendered (to the scratchpad), doctor exit 0 with 4 expected WARNs on demo data, shortlist with the example profile: 67 entries (outside the repo) |

### Next run

Commits not in main after this run: 28. The brake still applies: Tier 1 fixes only until the owner
merges. Open items N7, N8 and N9 wait for the merge. Every Phase 1 part has now had a second review;
unless main moves, the next run has no Tier 1 work left and should only re-run the checks.

## 2026-11-13: fourth Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85, so there was nothing to merge.
- **Starting head:** 5362ff6. The pre-commit script was green on it; CI was green on its last three
  pushes.
- **Review-load brake:** 26 commits were not in main at the start, so this run did Tier 1 work only.
- **Finished:** N10, a re-review of the Part B publish path (`src/reports/publish.py`,
  `src/reports/__main__.py`, `src/reports/provenance.py`), which the N1 review had not covered.
- **Commits:** the N10 commit that carries this entry.
- **pytest:** 895 passed, 1 skipped before; 897 passed, 1 skipped after.

### N10: findings and fixes

1. **A second publish was stamped "-dirty".** The provenance commit is marked "-dirty" when any tracked
   file has uncommitted changes. The first `--publish` rewrites the tracked README.md (and, once a
   report is committed, its `docs/reports/<slug>/` files), so the owner's documented loop, "read every
   stale-number warning, fix the narrative, publish again", produced a published report whose stamp
   said the code differed from its commit when it did not. `git_commit` now takes paths to leave out,
   and `--publish` leaves out `docs/reports` and `README.md`, the files it writes itself. A plain render
   behaves as before. Two new tests fail before the fix: one on a throwaway git repository, one that
   publish passes those paths.
2. **Owner step 1 named the wrong view count once this branch is merged.** It said "25 views applied";
   with `v_analysis_population` from N2 the count is 26. The step now names both.

Checked and left as they are: the merge of narrative into placeholder blocks, the refusal paths, the
stale-number regexes against the renderers' formats (`<0.1%`, `$85,000`, `$85k`, ranges with an en
dash), the README block for 0, 1 and 2 reports, and that the CLI catches a guardrail failure during
publish.

### Next run

Commits not in main after this run: 27. The brake still applies: Tier 1 fixes only until the owner
merges. Open items N7, N8 and N9 wait for the merge.

## 2026-11-13: third Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85, so there was nothing to merge.
- **Starting head:** 0d02430. The pre-commit script was green on it; CI was green on its last three
  pushes (`gh run list`).
- **Finished:** N6. CI now runs `python scripts/apply_views.py` twice on the alembic-built database,
  after the migration round trip and before the tests, as the local pre-commit script does
  (`make views` twice). README's status table and `docs/PROJECT_GUIDE.md` now list the step.
- **Commits:** the N6 commit that carries this entry.
- **pytest:** 895 passed, 1 skipped before and after (no tests added; the change is CI only).

### Next run

Commits not in main after this run: 26, above the review-load brake of 25. The owner has been
asked to review and merge. Until main catches up, runs do Tier 1 work only (fixes to what exists).
Open items N7, N8 and N9 wait for the merge.

## 2026-11-13: second Phase 2 run

- **Branch:** `claude/portfolio-next`; main is still at 2f80d85, so there was nothing to merge.
- **Starting head:** 10ebf19. The pre-commit script was green on it before any change.
- **Finished:** N4 (G3, the demo-dashboard screenshot) and N5 (docs-consistency test).
- **Commits:** 37ac0f7 (N4), then the N5 commit that carries this update.
- **pytest:** 862 passed, 1 skipped before; 862 passed, 1 skipped after N4 (no tests added);
  895 passed, 1 skipped after N5.

### N4: G3, one honest screenshot

- Local Docker ran the pinned `metabase/metabase:v0.64.3.4`. The demo dataset was built in
  `jobmarket_demo` with `scripts/seed_demo_data.py --full`, the 26 views applied, the reader role
  granted, and `python -m src.dashboard.provision` built all six dashboards (Metabase's application
  database lived inside the throwaway container; nothing from it is committed).
- The Market overview dashboard was captured with the pre-installed headless Chromium to
  `docs/img/dashboard-demo.png` (2128 x 1536, 2x scale). The image shows the dashboard's own banner,
  "DEMO DATA: synthetic, not market findings", and the README adds a caption line saying it is
  synthetic demo data.
- The capture stops above the seniority and top-employers tables. The demo seed reuses employer names
  from the Adzuna fixtures, so that table pairs real employer names with invented counts; the crop keeps
  them out of the image. `docs/dashboard.md` says how the image was made and that it should be replaced
  by a capture of the real dashboards after the server cut-over.
- The image was looked at before committing.

### N5: docs-consistency test

- `tests/test_docs_consistency.py` (no database): every `sql/views/` file has its own heading or
  table row in `docs/data_dictionary.md`; every `make <target>` shown as a command in README.md or
  docs/ (outside the work logs in docs/dev-log/, which stay as written) is a Makefile target; every
  relative link and image in README.md and docs/ resolves. Three small tests cover the parsing helpers.
- The view check failed before this commit for four views that were only mentioned in passing:
  `v_commercial_salary_clean`, `v_field_completeness`, `v_skill_category_composition` and
  `v_skill_top_by_source`. Each now has an entry under a new "Phase 3 analysis views" section of
  `docs/data_dictionary.md`, built from the view's SQL and header (columns from
  `information_schema` on the demo database). No view changed.
- The make check, run over the work logs too, flagged `make isn` and `make prod-` in two old logs:
  prose fragments, not commands. That is why the logs are left out of that check.

### Next run

Commits not in main after this run: 25. The review-load brake applies above 25, so the next run may
add at most one more commit; after that only Tier 1 fixes until the owner merges. Recommended next
item: N6 (CI applies the views twice), which is a one-commit change.

## 2026-11-13: first Phase 2 run

- **Branch:** `claude/portfolio-next`, created from the head of `claude/portfolio-readiness`
  (3c8fad7). main is still at 2f80d85, so there was nothing to merge.
- **pytest before:** 835 passed, 1 skipped (the Metabase end-to-end test, which needs METABASE_URL).
  The pre-commit script was green on the starting head; CI on `claude/portfolio-readiness` was
  green through its last commit.
- **Finished:** N1 (verification and review, with three fixes) and N2 (G1).
- **Commits:** 6ea466c (N1 fixes), then the N2 commit that carries this log.
- **pytest after:** 837 passed, 1 skipped after N1; 862 passed, 1 skipped after N2.

### N1: acceptance criteria re-checked on the head, from scratch

| # | Criterion | Result |
|---|---|---|
| 1 | A: engine reuse, skills convergence, remote full text | Pass: `tests/test_db_engines.py`, `tests/test_extract_skills_converge.py`, `tests/test_remote_full_text.py` all green; the reviewer read `extract_skills.py` and `apply_cleaning.py` and found them correct |
| 2 | B: init and publish through the test-only override; refusals and stale-number warning tested; README block for 0/1/2 reports; nothing published committed | Pass: `tests/test_report_publish.py` green; `git diff main --name-only` has no `docs/reports/` file and no `narrative.md` |
| 3 | C: README order, no `YOUR_USERNAME`, spaCy/Prefect lines, no `docs/overnight-` path, LICENSE | Pass: `git grep` checks as in the brief; spaCy/Prefect match only three lines that say planned, deferred or not used |
| 4 | D: three views apply in order and are tested; sort-by unset sends the old parameters; methods note; doctor check | Pass. Fix made: see "doctor check 11" below |
| 5 | E: reference equality and statement counts | Pass: both tests green |
| 6 | F: shortlist on the demo database with the example profile; refuses a tracked directory | Pass: 69 entries on the demo seed; `--out docs` refused with exit 2; missing profile exits 2 with the copy command. Two fixes made, below |
| 8 | Every commit green; one alembic head; views apply twice | Pass: 25 views before N2, 26 after |
| 9 | Nothing real, nothing in the owner's voice | Pass: no data, log, .env, uv.lock, aliases, narrative or published report in `git diff main --name-only`; no `@gmail` or `C:\Users\<name>` added |

Comments-only check: the Phase 1 edits to the existing views `v_employer_sponsorship`,
`v_job_visa_outlook` and `v_field_completeness` change comment lines only.

All relative links in README.md and docs/ resolve, and every make target the docs name exists.
One gap, carried to N5: `v_skill_top_by_source` has no entry in `docs/data_dictionary.md` (it had none on main either).

### N1: review findings and fixes

An independent review read the Phase 1 diffs of the shortlist, cleaning, snapshot views, doctor
check and sort-by change. The four findings were checked against the code. Three were real and are fixed:

1. **Doctor check 11 got slower as history grew.** It found the latest day per source with a correlated
   subquery over `v_search_window_coverage`, which re-ran the view for every row. On 100 synthetic days
   (4,000 stored pages) the old query took 4.1 s and the new one 13 ms, with the same 8 rows. Now
   the latest day is computed once and joined. The existing database test covers the result; a wall-clock
   test was not added (the brief forbids them).
2. **`include_no_seniority_signal = false` did nothing unless `seniority` listed levels.** The example
   profile and `docs/shortlist.md` say no-signal postings are kept "unless include_no_seniority_signal =
   false", with no condition. The code now matches the docs. New test
   `test_no_signal_rule_applies_without_a_seniority_list` fails before the fix.
3. **Postings with no employer were merged with each other** when their titles matched, which lost every
   link but the newest. Now each one stays separate. New test
   `test_postings_without_an_employer_are_never_merged` fails before the fix.

The fourth finding (visa bucket for uncleaned rows) only shows up if the shortlist runs before
cleaning has. It is recorded in the backlog notes; no code was changed for it.

### N2: G1, one definition of the analysis population

- New view `v_analysis_population` (`job_id`, `market`), sorting before its readers.
- 11 views now read it instead of repeating the filter. Verbatim copies of their earlier files are
  in `tests/fixtures/analysis_population_reference/`. `tests/test_analysis_population.py` runs each
  reference query and the current view on the full demo seed and on hand-built edge rows. Each pair
  must have the same column names, the same column types and the same rows. The edge rows cover
  in_scope true, false and NULL on both sources, a source outside the population, a job with no
  company, links either side of the 0.8 floor, and snapshot gaps.
- Mutation check: changing the population filter makes 9 of the edge-row comparisons fail.
- Single-market views keep their own filters (Q12).
- Documented in `docs/data_dictionary.md`.

### Not done

- G2 (N3) parked: 63ea064 is still not in main, so `register_daily_task.ps1` is untouched.

### Next run

Commits not in main after this run: 23. The review-load brake applies above 25, so the next run can
add two commits before it must stop and ask the owner to review. Recommended order: N5 (docs-consistency
test, which also adds the missing `v_skill_top_by_source` entry), then N6 (CI applies the views twice).
