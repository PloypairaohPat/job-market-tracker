"""Remote-work detection (Phase 2 upgrade over the Phase 1 title/location floor).

Signals, in precedence order (documented policy — see tests):
1. STRONG: the word "remote" in the title or location display name.
   Employers put it there deliberately; it wins over hybrid language in
   the description ("Remote" title + "hybrid options available" = remote).
   Two exceptions: "remote sensing" and "remote patient monitoring" are
   fields of work, not a work arrangement, so they are no signal; and a title that only denies it ("Not
   Remote", "Non-Remote") or halves it ("Partially Remote") settles the
   answer as not remote.
2. Description POSITIVE patterns ("fully remote", "work from home", ...)
   count only if no NEGATION/HYBRID pattern also appears — boilerplate
   like "this is not a remote position" and hybrid arrangements must not
   inflate the remote rate. A phrase the posting itself rules out ("not
   eligible for remote work", "Remote work: No", "telecommuting is
   prohibited") is not a positive signal;
   only that phrase is ignored, so a separate offer still counts. "This
   remote position is not eligible for visa sponsorship" refuses something
   else and stays a positive signal. "Hybrid cloud" and "hybrid
   infrastructure" are technology, not a work arrangement, so they are
   not a HYBRID signal, unless a job title follows ("a hybrid Cloud
   Engineer role"). Nor is a hybrid the posting rules out ("fully remote,
   not a hybrid role"). "Travel to remote work sites" and "remote first aid"
   are about far-off places, so they are not a positive signal either.

Policy: **hybrid is not remote.** This metric tracks fully-remote
eligibility; hybrid gets its own treatment if/when a hybrid flag is
added. is_remote=False therefore means "not fully remote OR no signal",
which is why Phase 1 called this number a floor. The same goes for
federal situational / ad-hoc telework ("Telework: Ad hoc", "situational
telecommuting"): occasional telework is not fully remote, so those
phrases count as NEGATION. Part of the week at home is hybrid whatever the
posting calls it, so "work from home 2 days a week", "work from home on
Fridays", "telecommuting up to two days per pay period", "work from home 40% of
the time", "partially remote" and "occasional work from home" count as NEGATION
too. So does the other half of that sentence, "remote role, 2 days a week in the office". It has
to say per week: a few office days a month or a quarter leave the job remote.

`description` here is the fullest text available: `apply_remote` passes
`description_full` when present (USAJobs, where telework text lives in
the duties and requirements) and `description` otherwise (Adzuna).
"""

from __future__ import annotations

import re

_STRONG = re.compile(r"\bremote\b", re.IGNORECASE)
_FIELD_OF_WORK = re.compile(
    r"\bremote[-\s]+(?:sens(?:ing|ors?)|patient[-\s]+monitoring)\b", re.IGNORECASE
)
# A place far from anywhere, or training for one: "travel to remote work sites",
# "remote first aid". "From remote work sites" and "Remote work locations: anywhere"
# are offers, so the plural "locations" needs "to", "at" or "in" before it.
_FAR_AWAY = re.compile(
    r"(?<!\bfrom\s)\bremote\s+work\s+(?:sites?|camps?)\b(?!\s*:)"
    r"|\b(?:to|at|in)\s+remote\s+work\s+locations\b"
    r"|\bremote[-\s]+first[-\s]+(?:aid|responders?)\b",
    re.IGNORECASE,
)
_NON_REMOTE = r"\bnon[-\s]?remote(?:[-\s](?:first|friendly|based|positions?|roles?|work))?\b"
# "Partially remote" is hybrid by another name
_PARTLY = r"(?:partial(?:ly)?|partly|semi)[-\s]+"
_STRONG_DENIED = re.compile(
    rf"\b(?:not|no)\s+(?:(?:an?|fully|100%)\s+)*remote\b|{_NON_REMOTE}|\b{_PARTLY}remote\b",
    re.IGNORECASE,
)
_POSITIVE = re.compile(
    r"\b(fully[- ]remote|100%\s*remote|remote[- ](?:first|friendly|based|position|role|work|opportunity)"
    r"|work[- ]from[- ]home|wfh|telecommut\w+)\b",
    re.IGNORECASE,
)
_NEGATION = re.compile(
    r"\b(not?\s+(?:a\s+)?remote|no\s+remote\s+work|on[- ]?site\s+(?:only|required)"
    rf"|{_PARTLY}(?:remote|telecommut\w+|work[-\s]from[-\s]home|wfh)"
    r"|hybrid|in[- ]office\s+required|must\s+be\s+on[- ]?site"
    r"|(?:situational|ad[- ]?hoc|episodic|occasional)\s+tele(?:work|commut)\w*"
    r"|telework\w*\s*:\s*(?:ad[- ]?hoc|situational))\b",
    re.IGNORECASE,
)

# "hybrid cloud" as technology. Not when a job title follows within a few words:
# "a hybrid Cloud Data Engineer role" says the role is hybrid.
_HYBRID_TECH = re.compile(
    r"\bhybrid[-\s]+(?:multi[-\s]?cloud|cloud|infrastructure)\b"
    r"(?!(?:[-\s]+\w+){0,3}?[-\s]+(?:engineer|architect|analyst|developer|administrator"
    r"|scientist|specialist|consultant|manager|positions?|roles?|jobs?)\b)",
    re.IGNORECASE,
)

# "Fully remote, not a hybrid role" rules hybrid out, so it isn't a HYBRID signal;
# "not partially remote" is the same.
# "Not just hybrid" doesn't.
_NOT_HYBRID = re.compile(
    rf"(?:\b(?:not|no|non)|n['\u2019]t)[-\s]+(?:(?:an?|any)\s+)?(?:hybrid|{_PARTLY}remote)\b",
    re.IGNORECASE,
)

# "Work from home 2 days a week", "two days WFH", "telecommuting may be available
# occasionally": some of the week, so hybrid. Five days is the whole week, and
# "remote position, 3 days a week" is a part-time job, so neither is listed.
_AT_HOME = r"(?:remote\s+work|telecommut\w+|work[-\s]from[-\s]home|wfh)"
_SOME_DAYS = r"(?:(?:[1-4]|one|two|three|four)[-\s]+days?)"
_A_WEEK = r"(?:(?:\s*/\s*|\s+(?:a|per|each|every)\s+)week|\s+weekly)"
_AVAILABLE = (
    r"(?:\s+options?)?(?:\s+(?:(?:is|are|may\s+be)\s+)?"
    r"(?:available|offered|permitted|allowed|possible))?"
)
# Days in a two-week pay period (ten of them are the whole time) or in a month.
# "2 days a month on site" and "of travel" are about something else.
_DAYS_A_PERIOD = (
    r"(?:(?:[1-9]|one|two|three|four|five|six|seven|eight|nine)[-\s]+days?"
    r"(?:\s*/\s*|\s+(?:a|per|each|every)\s+)(?:(?:bi-?weekly\s+)?pay\s+period|month)\b"
    r"(?!\s+(?:of\s+)?(?:travel|on[-\s]?site|in|at)\b))"
)
# "40% of the time", or "Remote work: 50%" and nothing more. Never 100%.
_SHARE_OF_TIME = (
    r"(?:[1-9]\d?\s?(?:%|per\s?cent\b)"
    r"(?:\s+of\s+(?:the|your)\s+(?:time|week)\b|(?=\s*(?:[.;,)\n]|$))))"
)
# "on Fridays", but not "on Mondays through Fridays", which is the whole week
_ON_FRIDAYS = (
    r"(?:on|every)\s+(?:mon|tues|wednes|thurs|fri)days?\b(?!\s*(?:-|\u2013|to\b|through\b|thru\b))"
)
# "Remote work: 2 days per week" and "WFH - 2 days a week" as well as a space
_THEN = r"(?:\s*:\s*|\s+[-\u2013]\s+|\s+)"
# After a colon or dash the word must be the whole answer: "Telecommuting:
# Occasional", but not "Work from home: occasional travel"
_ANSWER_OCCASIONAL = (
    r"(?:\s*:|\s+[-\u2013])\s*(?:occasional(?:ly)?|on\s+occasion)(?=\s*(?:[.;,)\n]|$))"
)
_PART_TIME_AT_HOME = re.compile(
    rf"\b{_AT_HOME}{_AVAILABLE}{_THEN}\(?(?:(?:up\s+to|for|at\s+least|about)\s+)?"
    r"(?:(?:[1-4]|one|two|three)\s*(?:-|\u2013|to|or)\s*)?"
    rf"(?:(?:{_SOME_DAYS}{_A_WEEK}|(?:once|twice){_A_WEEK})\b|{_DAYS_A_PERIOD}|{_SHARE_OF_TIME})"
    rf"|\b{_AT_HOME}{_AVAILABLE}{_THEN}{_ON_FRIDAYS}"
    rf"|\b{_AT_HOME}{_AVAILABLE}{_ANSWER_OCCASIONAL}"
    rf"|\b{_SOME_DAYS}(?:{_A_WEEK})?\s+(?:of\s+)?{_AT_HOME}\b"
    rf"|\b{_DAYS_A_PERIOD}\s+(?:of\s+)?{_AT_HOME}\b"
    rf"|\boccasional(?:ly)?\s+{_AT_HOME}\b|\b{_AT_HOME}{_AVAILABLE}\s+(?:occasionally|on\s+occasion)\b",
    re.IGNORECASE,
)

# "2 days a week in the office", "on-site three days per week": the rest of the
# week is at home. One to four days, as above, and only per week.
_AT_OFFICE = r"(?:(?:in|at|from)[-\s]+(?:(?:the|our|an?)\s+)?office|on[-\s]?site|in[-\s]person)"
_DAY_RANGE = r"(?:(?:[1-4]|one|two|three)\s*(?:-|\u2013|to|or)\s*)?"
_WEEKLY_AT_OFFICE = (
    rf"(?:{_AT_OFFICE}{_THEN}\(?(?:(?:up\s+to|for|at\s+least|about)\s+)?"
    rf"{_DAY_RANGE}(?:{_SOME_DAYS}{_A_WEEK}|(?:once|twice){_A_WEEK})"
    rf"|(?:{_SOME_DAYS}|once|twice){_A_WEEK}\s+{_AT_OFFICE}"
    rf"|{_SOME_DAYS}\s+{_AT_OFFICE}{_A_WEEK})\b"
)
_PART_TIME_AT_OFFICE = re.compile(rf"\b{_WEEKLY_AT_OFFICE}", re.IGNORECASE)
# "You don't need to be in the office 2 days a week" refuses it
_NO_OFFICE_DAYS = re.compile(
    rf"(?:\b(?:not|no|never|without)\b|n['\u2019]t\b)[^.;:!?\n]{{0,40}}?\b{_WEEKLY_AT_OFFICE}",
    re.IGNORECASE,
)

# A positive phrase inside its own denial. The words allowed between "not" and
# the phrase are listed, so "do not live near an office, remote work is
# available" is not read as a denial.
_PHRASE = (
    r"(?:(?:fully|full[- ]time|100%|permanent(?:ly)?)[-\s]+){0,3}"
    r"(?:remote(?:[- ](?:based|positions?|roles?|work|opportunit\w+))?"
    r"|telecommut\w+|work[- ]from[- ]home|wfh)"
)
_PHRASES = rf"{_PHRASE}(?:\s*(?:,|/|\bor\b|\band\b)\s*{_PHRASE}){{0,3}}"
_REFUSED = (
    r"(?:available|authorized|permitted|allowed|offered|approved|supported|provided"
    r"|possible|eligible|applicable|considered|an\s+option)"
)
_DENIED = re.compile(
    r"(?:(?:\bnot|n['\u2019]t|\bunable)\s+"
    r"(?:(?:able|currently|be|being|considered|designated|eligible|authorized|approved|suitable"
    r"|available|open|offer|allow|permit|support|provide|have|for|as|to|an?|any|virtual|hybrid|or)\s+)*"
    r"|\b(?:no|without)\s+"
    r"(?:(?:an?\s+)?(?:option|opportunity|ability|possibility)\s+(?:to|for|of)\s+)?"
    r"(?:(?:an?|any|virtual|hybrid|or)\s+)*"
    rf"|\bineligible\s+for\s+(?:an?\s+|any\s+)?){_PHRASES}\b"
    rf"|\b{_PHRASES}(?:\s+(?:options?|arrangements?|schedules?))?"
    r"(?:\s+(?:is|are|was|will|can|may)(?:\s+not|n['\u2019]t)"
    r"|\s+(?:cannot|can['\u2019]t|won['\u2019]t)|\s+not|\s*:\s*not)"
    rf"\s+(?:currently\s+)?(?:be\s+)?{_REFUSED}\b"
    rf"|\b{_PHRASES}\s+(?:is|are)\s+(?:currently\s+)?(?:unavailable|prohibited)\b"
    # "Remote work: No" and "Remote work eligible: No", but not "Work from home:
    # no experience needed"
    rf"|\b{_PHRASES}(?:\s+(?:options?|arrangements?|eligibility|{_REFUSED}))?\s*:\s*(?:no|none|n/a)(?=\s*(?:[.;,)\n]|$))"
    rf"|{_NON_REMOTE}",
    re.IGNORECASE,
)

# "This remote position is not eligible for visa sponsorship": the phrase names
# the job, and the words after the match say something else is refused. "Remote
# positions are not available for this role" is still a denial.
_NAMES_THE_JOB = re.compile(
    r"(?!not\b|n['\u2019]t|unable\b|no\b|without\b|ineligible).*\bremote[- ](?:positions?|roles?|opportunit)",
    re.IGNORECASE | re.DOTALL,
)
_REFUSES_SOMETHING_ELSE = re.compile(
    r"\s+(?:for(?!\s+(?:this|the|these|our)\s+(?:positions?|roles?|jobs?|openings?)\b)"
    r"|to|in|outside)\b",
    re.IGNORECASE,
)


def _drop_denial(m: re.Match[str]) -> str:
    """ " " for a phrase the posting rules out; the text itself for one it doesn't."""
    if _NAMES_THE_JOB.match(m[0]) and _REFUSES_SOMETHING_ELSE.match(m.string, m.end()):
        return m[0]
    return " "


def detect_remote(
    title: str | None,
    location_display: str | None = None,
    description: str | None = None,
) -> bool:
    denied = False
    for label in (title or "", location_display or ""):
        label = _FIELD_OF_WORK.sub(" ", label)
        offered, n_denials = _STRONG_DENIED.subn(" ", label)
        if _STRONG.search(offered):
            return True
        denied = denied or n_denials > 0
    if denied:
        return False
    desc = description or ""
    offered = _FAR_AWAY.sub(" ", _DENIED.sub(_drop_denial, desc))
    if not _POSITIVE.search(offered) or _PART_TIME_AT_HOME.search(desc):
        return False
    if _PART_TIME_AT_OFFICE.search(_NO_OFFICE_DAYS.sub(" ", desc)):
        return False
    return not _NEGATION.search(_NOT_HYBRID.sub(" ", _HYBRID_TECH.sub(" ", desc)))
