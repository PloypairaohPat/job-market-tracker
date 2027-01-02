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


@pytest.mark.parametrize(
    "text",
    [
        "Work from home 2 days a week.",
        "Work from home up to two days per week.",
        "WFH (3 days/week).",
        "Telecommuting 1-2 days each week after training.",
        "Remote work is available up to 2 days a week.",
        "You can work from home once a week.",
        "Three days in the office, two days work from home.",
        "2 days a week WFH.",
        "Occasional work from home.",
        "Occasional remote work with approval.",
        "Telecommuting may be available occasionally.",
        # the same answers written as "label: value"
        "Remote work: 2 days per week",
        "Remote work available: up to 3 days a week.",
        "Work from home - 2 days a week.",
        "WFH: 1-2 days/week",
        "Telecommuting: twice a week",
        "Remote work: on Fridays",
        "Remote work: occasionally",
        "Telecommuting: Occasional.",
    ],
)
def test_part_of_the_week_at_home_is_hybrid_not_remote(text):
    assert detect_remote("Data Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Work from home 5 days a week.",
        "Work from home. 2 days a week of paid training for the first month.",
        "Fully remote, part-time: 3 days a week.",
        "Remote position, 4 days per week.",
        "Fully remote. You will travel 2 days a month.",
        "Work from home. Occasionally you will visit a client.",
        "Remote work: 5 days a week",
        "Remote work: yes. Travel 2 days a week.",
        "Work from home: Monday to Friday",
        "Work from home: occasional travel to clients.",
        "Work from home - occasionally you will visit a client.",
    ],
)
def test_days_that_do_not_limit_the_remote_offer_leave_it_remote(text):
    assert detect_remote("Data Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "We are unable to offer remote work.",
        "We are not able to support remote work.",
        "There is no option to work from home.",
        "There is no option for remote work.",
        "This is an onsite role; remote work will not be considered.",
        "We are unable to offer a remote position for this team.",
    ],
)
def test_more_ways_of_refusing_remote_work(text):
    assert detect_remote("Data Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Fully remote. We are unable to sponsor visas.",
        "This remote position will not be considered for visa sponsorship.",
        "There is no option to relocate; you work from home.",
    ],
)
def test_other_refusals_in_the_same_words_leave_the_offer(text):
    assert detect_remote("Data Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "Remote work eligible: No",
        "Remote work eligibility: No.",
        "Telecommuting allowed: No",
        "Remote work options: None",
        "We don't have remote work.",
        "We do not have work from home options.",
    ],
)
def test_a_labelled_or_plain_no_is_a_denial(text):
    assert detect_remote("Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Remote work eligible: Yes",
        "Remote work options: Nonstop flexibility",
        "You do not have to live nearby. Remote work is available.",
        "You do not have to come in: work from home. We have offices.",
        "You do not have to relocate; this is a remote position.",
        "Don't have remote work experience? Apply anyway: this is a remote position.",
    ],
)
def test_words_near_a_labelled_no_do_not_hide_an_offer(text):
    assert detect_remote("Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "Work from home on Fridays.",
        "Work from home on Mondays and Fridays.",
        "Remote work available 2 days a week.",
        "Remote work options available 3 days weekly.",
        "WFH two days weekly.",
        "Work from home on occasion.",
    ],
)
def test_named_or_weekly_days_at_home_are_hybrid(text):
    assert detect_remote("Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Work from home on Mondays through Fridays.",
        "Work from home Monday to Friday.",
        "Work from home. Team meeting on Fridays.",
        "Work from home 5 days weekly.",
        "Remote work options available.",
    ],
)
def test_a_whole_week_at_home_stays_remote(text):
    assert detect_remote("Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "Remote role with 2 days in the office each week.",
        "Remote work available, 2 days in the office per week.",
        "Work from home; in office 3 days a week.",
        "Remote role, onsite 2 days a week.",
        "Remote role with two days on-site weekly.",
        "This remote position requires 3 days per week in the office.",
        "Remote position. In-office: 2-3 days per week.",
        "Remote position; you come in once a week in person.",
    ],
)
def test_weekly_days_in_the_office_are_hybrid(text):
    assert detect_remote("Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Remote position with 2 days in the office per quarter.",
        "Fully remote. Onsite 2 days per month.",
        "Fully remote, with 3 days on-site for onboarding.",
        "Fully remote: you don't need to be in the office 2 days a week.",
        "Remote position, 3 days a week. Our office is in Denver.",
        "Fully remote. Support our in-office staff 2 days a week.",
    ],
)
def test_other_office_days_leave_a_remote_offer(text):
    assert detect_remote("Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "This is a remote position, not hybrid.",
        "Fully remote, not a hybrid role.",
        "This is a remote-first company with no hybrid requirement.",
        "This remote position isn't hybrid.",
        "Fully remote (non-hybrid).",
    ],
)
def test_ruling_out_hybrid_leaves_the_remote_offer(text):
    assert detect_remote("Analyst", None, text) is True


@pytest.mark.parametrize(
    "text",
    [
        "This is not a hybrid or remote position.",
        "This position is hybrid, not remote.",
        "Remote position, not hybrid. Must be on-site.",
        "This remote role is not fully remote; it is hybrid.",
        "Not a hybrid cloud job. The remote role is hybrid.",
        "Not just hybrid but flexible: remote work and office time.",
    ],
)
def test_ruling_out_hybrid_offers_nothing_by_itself(text):
    assert detect_remote("Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Telecommuting up to two days per pay period.",
        "Telecommuting is permitted up to 6 days per bi-weekly pay period.",
        "Two days per pay period of telecommuting.",
        "Work from home 4 days a month.",
        "You may work from home every Friday.",
        "Work from home up to 40% of the time.",
        "Remote work: 50%",
        "Remote work available: up to 80 percent of the week.",
    ],
)
def test_other_shares_of_the_time_at_home_are_hybrid(text):
    assert detect_remote("Analyst", None, text) is False


@pytest.mark.parametrize(
    "text",
    [
        "Remote work: 100%",
        "Work from home 100% of the time.",
        "Work from home every day.",
        "Work from home - 25% travel.",
        "Work from home - 2 days a month on site.",
        "Work from home - 2 days per month of travel.",
        "Work from home. 80 hours per pay period.",
        "Remote work: 10 days per pay period",
        "Work from home every Monday through Friday.",
    ],
)
def test_travel_and_the_whole_time_at_home_leave_it_remote(text):
    assert detect_remote("Analyst", None, text) is True


# N60: part of the time at home is hybrid, when the posting says so in one word


@pytest.mark.parametrize(
    "title, description",
    [
        ("Analyst", "This is a partially remote position."),
        ("Analyst", "Partial work from home available."),
        ("Analyst", "A partly-remote role in our Boston office."),
        ("Analyst", "Semi-remote role."),
        ("Data Analyst (Partially Remote)", None),
        ("Data Analyst - Partial Remote", "Work from home some of the week."),
    ],
)
def test_partially_remote_is_not_remote(title, description):
    assert detect_remote(title, None, description) is False


@pytest.mark.parametrize(
    "title, description",
    [
        ("Analyst", "Fully remote, not partially remote."),
        ("Analyst", "Fully remote. Partial reimbursement of remote work equipment."),
        ("Remote Data Analyst", "Partially remote teams welcome."),
    ],
)
def test_partial_elsewhere_keeps_a_remote_job_remote(title, description):
    assert detect_remote(title, None, description) is True


# N64: a place that is far away is not a work arrangement


@pytest.mark.parametrize(
    "title, description",
    [
        ("Analyst", "Travel to remote work sites is required."),
        ("Analyst", "Must be able to work at remote work locations in Alaska."),
        ("Analyst", "Remote work camps may lack plumbing."),
        ("Analyst", "Remote first aid certification required."),
        ("Analyst", "Trained as a remote first responder."),
        ("Remote Patient Monitoring Data Analyst", None),
    ],
)
def test_a_remote_place_or_field_is_not_remote_work(title, description):
    assert detect_remote(title, None, description) is False


@pytest.mark.parametrize(
    "title, description",
    [
        ("Analyst", "Remote work locations: anywhere in the US."),
        ("Analyst", "You may work from remote work locations."),
        ("Analyst", "Remote first, async team."),
        ("Analyst", "Fully remote. Yearly travel to remote work sites."),
        ("Remote Patient Monitoring Data Analyst (Remote)", None),
    ],
)
def test_a_remote_job_that_mentions_a_remote_place_stays_remote(title, description):
    assert detect_remote(title, None, description) is True
