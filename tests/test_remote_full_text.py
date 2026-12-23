"""A3: remote detection reads the fullest text available."""

import json
import os
from pathlib import Path

import pytest
from sqlalchemy import create_engine, select

from src.cleaning.apply_cleaning import apply_remote
from src.cleaning.remote import detect_remote
from src.ingestion.usajobs_parser import parse_job
from src.models import Job
from src.utils.db import session_scope
from tests.conftest import reset_schema

FIXTURES = Path(__file__).parent / "fixtures"
TEST_DB_URL = os.environ.get("TEST_DATABASE_URL", "")
needs_db = [
    pytest.mark.integration,
    pytest.mark.skipif(not TEST_DB_URL, reason="TEST_DATABASE_URL not set"),
]


# --- federal telework phrasing: situational / ad-hoc telework is not remote ---


@pytest.mark.parametrize(
    "text",
    [
        "Telework eligible: Yes, as determined by agency policy.",
        "Telework: Ad hoc",
        "Telework: Ad hoc per agency policy",
        "This position is eligible for ad-hoc telework.",
        "This position may be authorized for telework.",
        "Telework eligibility will be discussed during the interview process.",
        "Situational telework may be approved by the supervisor.",
        "Eligible for situational telecommuting.",
        "Ad hoc telecommuting is available.",
        "Occasional telework is permitted.",
        "Episodic telecommuting per agency policy.",
    ],
)
def test_federal_telework_boilerplate_is_not_remote(text):
    assert detect_remote("Program Analyst", None, text) is False


# --- a posting that rules remote work out says "remote work" too -------------


@pytest.mark.parametrize(
    "text",
    [
        "This position is not eligible for remote work.",
        "This position is ineligible for remote work.",
        "Remote work is not authorized for this position.",
        "Remote work is not available.",
        "Remote work will not be offered.",
        "Remote work isn't permitted.",
        "Remote work cannot be approved.",
        "Remote work can't be offered.",
        "Remote work isn\u2019t permitted.",
        "Telework eligible. Remote work: No",
        "Remote work: Not authorized",
        "This position is not a fully remote position.",
        "This is not considered a remote position.",
        "This position does not offer remote work.",
        "We do not offer fully remote or work-from-home arrangements.",
        "This position is not authorized for full-time telecommuting.",
        "Telecommuting is not available.",
        "Work from home is not an option.",
        "This remote position is not available.",
        "Remote opportunities are not available for this role.",
        "Remote positions are not offered at this time.",
        "Telecommuting is prohibited.",
        "Remote work is unavailable for this position.",
        "Remote positions are unavailable for this role.",
        "No telecommuting.",
        "No hybrid or work-from-home options.",
        "On-site role without remote work.",
        "No, this is not a virtual or remote position.",
        "This is not a hybrid or a fully remote role.",
    ],
)
def test_a_denial_of_remote_work_is_not_remote(text):
    assert detect_remote("Program Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "This is a fully remote position. Not eligible for sponsorship.",
        "If you do not live near an office, remote work is available.",
        "Work from home: no experience needed.",
        "Remote work is not limited to one state.",
        # a denial cancels its own phrase, not an offer made elsewhere
        "This is a fully remote position. Remote work is not permitted from abroad.",
        # the job is remote; what is refused is something else
        "This remote position is not eligible for visa sponsorship.",
        "This remote role is not eligible for relocation assistance.",
        "This fully remote role is not available to residents of Colorado.",
        "Remote opportunity: not available in New York.",
        "This remote position is not approved for overtime.",
    ],
)
def test_an_offer_near_a_negative_word_is_still_remote(text):
    assert detect_remote("Data Analyst", None, text) is True


# --- the title: "remote" there is a strong signal, unless it says otherwise ---


@pytest.mark.parametrize(
    "title",
    [
        "Data Analyst (Not Remote)",
        "Data Analyst - NO REMOTE",
        "Data Analyst, Non-Remote",
        "Data Analyst (not a remote role)",
        "Data Analyst (not fully remote)",
        "Remote Sensing Analyst",
        "Physical Scientist (Remote Sensing)",
        "Remote Sensor Data Analyst",
    ],
)
def test_a_title_that_denies_remote_or_names_a_field_is_not_remote(title):
    assert detect_remote(title) is False


@pytest.mark.parametrize(
    "title",
    [
        "Remote Data Analyst",
        "Data Analyst (Hybrid/Remote)",
        "Data Analyst - Remote, No Sponsorship",
        "Remote Sensing Analyst (Remote)",
        "Remote Data Analyst (not remote in CA)",
    ],
)
def test_a_title_that_offers_remote_is_remote(title):
    assert detect_remote(title) is True


def test_a_title_denial_beats_the_description_but_a_field_name_does_not():
    offer = "This is a fully remote position."
    assert detect_remote("Data Analyst (Not Remote)", None, offer) is False
    assert detect_remote("Remote Sensing Analyst", None, offer) is True


def test_non_remote_in_the_description():
    assert detect_remote("Analyst", None, "This is a non-remote position.") is False
    text = "This is a fully remote position supporting non-remote teams."
    assert detect_remote("Analyst", None, text) is True


def test_plain_telecommuting_still_counts_as_remote():
    # unchanged rule: telecommuting without a situational qualifier is a
    # positive signal
    assert detect_remote("Analyst", None, "This is a telecommuting position.") is True


def test_fixture_postings_none_flip_to_remote():
    """The USAJobs sample: reading description_full flips no posting."""
    items = json.loads((FIXTURES / "usajobs_sample_response.json").read_text())["SearchResult"][
        "SearchResultItems"
    ]
    flips = []
    for item in items:
        j = parse_job(item)
        before = detect_remote(j["title"], None, j["description"])
        after = detect_remote(j["title"], None, j["description_full"] or j["description"])
        if before != after:
            flips.append(j["external_id"])
    assert len(items) == 25
    assert flips == []


# --- apply_remote: full text for USAJobs, commercial unchanged -------------


@pytest.fixture()
def engine():
    eng = create_engine(TEST_DB_URL)
    reset_schema(eng)
    yield eng
    eng.dispose()


COMMERCIAL = [
    ("c1", "Data Analyst", "Fully remote team, work from home."),
    ("c2", "Remote Data Analyst", "Hybrid schedule in NYC."),
    ("c3", "Data Analyst", "Hybrid, but remote-friendly culture."),
    ("c4", "Data Analyst", "This is not a remote position."),
    ("c5", "Data Analyst", None),
    ("c6", "Data Analyst", "SQL and Excel."),
]


@pytest.mark.parametrize("_", [None], ids=["db"])
@pytest.mark.integration
@pytest.mark.skipif(not TEST_DB_URL, reason="TEST_DATABASE_URL not set")
def test_apply_remote_full_text_and_commercial_unchanged(engine, _):
    with session_scope(TEST_DB_URL) as s:
        for ext, title, desc in COMMERCIAL:
            s.add(Job(external_id=ext, source="adzuna", title=title, description=desc))
        s.add(
            Job(
                external_id="f-full",
                source="usajobs",
                title="Program Analyst",
                description="Summary with no telework text.",
                description_full="Summary.\n\nThis is a fully remote position.",
            )
        )
        s.add(
            Job(
                external_id="f-adhoc",
                source="usajobs",
                title="Program Analyst",
                description="Summary.",
                description_full="Summary.\n\nTelework: Ad hoc. Work from home on occasion.",
            )
        )
    with session_scope(TEST_DB_URL) as s:
        apply_remote(s)
    with session_scope(TEST_DB_URL) as s:
        got = dict(s.execute(select(Job.external_id, Job.is_remote)).all())
    # commercial rows: exactly what the pre-A3 call (title, None, description) gives
    for ext, title, desc in COMMERCIAL:
        assert got[ext] is detect_remote(title, None, desc), ext
    assert got["f-full"] is True  # was False when only `description` was read
    assert got["f-adhoc"] is False


def test_ad_hoc_label_beats_a_positive_phrase():
    text = "Telework: Ad hoc. Work from home on occasion."
    assert detect_remote("Program Analyst", None, text) is False


# "hybrid cloud" is technology, not a work arrangement
@pytest.mark.parametrize(
    "text",
    [
        "This is a fully remote role. Experience with hybrid cloud environments.",
        "100% remote. You will report on our hybrid-cloud platform.",
        "Work from home. We run a hybrid multi-cloud architecture.",
        "Fully remote. Knowledge of hybrid infrastructure is a plus.",
    ],
)
def test_hybrid_technology_does_not_cancel_a_remote_offer(text):
    assert detect_remote("Data Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "Work from home two days a week. This is a hybrid position.",
        "Hybrid cloud experience needed. Hybrid schedule with work from home on Fridays.",
        "This is a hybrid Cloud Data Engineer role with work from home on Fridays.",
        "Hybrid infrastructure analyst position, some work from home.",
        "Experience with hybrid cloud environments.",
    ],
)
def test_hybrid_work_still_is_not_remote(text):
    assert detect_remote("Data Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "This remote position is unavailable to applicants outside the US.",
        "Fully remote. No telecommuting equipment is provided.",
        "Fully remote. Relocation assistance is unavailable.",
        "No office, work from home.",
    ],
)
def test_an_offer_beside_another_refusal_stays_remote(text):
    assert detect_remote("Data Analyst", None, text) is True
