"""The SQL checks in docs/time-series-readiness.md, run as written.

The owner pastes these queries into psql before trusting a trend, so each
must run on the current views, and the ones that look for a problem must
find it. Hand-built rows, invented data only: query "a" runs on Oct 1-3 and
changes to sort_by=date on Oct 3; query "b" stores nothing on Oct 2 (the
call budget ran out before it), so the snapshot of Oct 2 is partial.
"""

import json
import os
import re
from datetime import date
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text

from scripts.apply_views import apply_views
from tests.conftest import reset_schema

TEST_DB_URL = os.environ.get("TEST_DATABASE_URL", "")
DOC = Path(__file__).resolve().parents[1] / "docs" / "time-series-readiness.md"

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not TEST_DB_URL, reason="TEST_DATABASE_URL not set"),
]

PAGES = [  # (October day, query, sort_by)
    (1, "a", None),
    (1, "b", None),
    (2, "a", None),
    (3, "a", "date"),
    (3, "b", "date"),
]
SEEN = {"job_a": [1, 2, 3], "job_b": [1, 3]}  # job_b is found by query b only


def checks() -> dict[int, str]:
    """{check number: its SQL}."""
    found = re.findall(
        r"^\*\*(\d+)\. .*?^```sql\n(.*?)^```", DOC.read_text(encoding="utf-8"), re.M | re.S
    )
    return {int(number): sql for number, sql in found}


@pytest.fixture(scope="module")
def engine():
    eng = create_engine(TEST_DB_URL)
    reset_schema(eng)
    apply_views(TEST_DB_URL)
    with eng.begin() as conn:
        for day, query, sort_by in PAGES:
            params = {"what": query, "page": 1, **({"sort_by": sort_by} if sort_by else {})}
            conn.execute(
                text(
                    "insert into raw_responses (source, fetched_at, endpoint, params, response) "
                    "values ('adzuna', :at, '/jobs/us/search/1', cast(:p as jsonb), "
                    """'{"count": 1, "results": [{"id": "1"}]}')"""
                ),
                {"at": f"2026-10-{day:02d} 12:00+00", "p": json.dumps(params)},
            )
        for name, days in SEEN.items():
            job_id = conn.execute(
                text(
                    "insert into jobs (external_id, source, title, is_remote, first_seen_at, "
                    "last_seen_at) values (:e, 'adzuna', 'Analyst', false, now(), now()) "
                    "returning id"
                ),
                {"e": name},
            ).scalar_one()
            for d in days:
                conn.execute(
                    text(
                        "insert into job_snapshots (job_id, snapshot_date, is_active) "
                        "values (:j, :d, true)"
                    ),
                    {"j": job_id, "d": date(2026, 10, d)},
                )
    yield eng
    eng.dispose()


def rows(engine, number: int) -> list[dict]:
    with engine.connect() as conn:
        return [dict(r) for r in conn.execute(text(checks()[number])).mappings()]


def test_every_check_is_numbered_and_runs(engine):
    assert list(checks()) == list(range(1, 8))
    for number in checks():
        assert rows(engine, number) or number == 3, f"check {number} returned nothing"


def test_a_query_that_stored_nothing_on_a_snapshot_day_is_listed(engine):
    # check 3 can't see it: v_search_window_coverage has no row for it
    assert rows(engine, 3) == []
    assert rows(engine, 4) == [{"source": "adzuna", "fetch_date": date(2026, 10, 2), "query": "b"}]


def test_turning_the_sort_order_on_is_seen_as_a_change(engine):
    assert [(r["sort_by"], r["first_fetch"].day, r["last_fetch"].day) for r in rows(engine, 7)] == [
        ("(API default)", 1, 2),
        ("date", 3, 3),
    ]


def test_a_run_that_crosses_midnight_utc_is_listed_on_both_days(engine):
    # query "a" stores pages 1-3 before midnight and 4-5 after it, then "b" runs
    pages = [("2026-11-01 23:59+00", "a", n) for n in (1, 2, 3)]
    pages += [("2026-11-02 00:01+00", "a", n) for n in (4, 5)]
    pages += [("2026-11-02 00:02+00", "b", n) for n in range(1, 6)]
    with engine.connect() as conn:  # never committed: the other tests don't see these rows
        for at, query, page in pages:
            conn.execute(
                text(
                    "insert into raw_responses (source, fetched_at, endpoint, params, response) "
                    "values ('adzuna', :at, '/jobs/us/search/1', cast(:p as jsonb), "
                    """'{"count": 900, "results": [{"id": "1"}]}')"""
                ),
                {"at": at, "p": json.dumps({"what": query, "page": page})},
            )
        listed = {
            number: [
                (r["fetch_date"], r["query"])
                for r in conn.execute(text(checks()[number])).mappings()
                if r["fetch_date"].month == 11
            ]
            for number in (3, 4)
        }
    first, second = date(2026, 11, 1), date(2026, 11, 2)
    assert listed == {3: [(first, "a"), (second, "a")], 4: [(first, "b")]}
