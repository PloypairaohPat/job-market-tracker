"""From "rendered" to "published in the repo": narrative files, publish, index.

A report's narrative lives in docs/reports/<slug>/narrative.md, written and
committed by the owner, with one `##` heading per placeholder section of the
report (the module's SECTIONS). Three operations:

- `init_narrative` writes that file with the headings and, under each, an
  HTML comment saying what the section is for and where its numbers are.
  It never overwrites an existing file.
- `publish` renders the report from the views with the narrative merged in
  place of each `[TO WRITE: ...]` block (the "numbers from this run" lists
  are left out) and writes docs/reports/<slug>/report.md plus its PNGs. It
  refuses a demo/test database, a missing or unfinished narrative, and any
  guardrail failure, and warns about narrative figures this run's render
  doesn't contain.
- `update_index` rewrites the block between README_START and README_END in
  README.md: one row per published report, and the lead chart of the most
  recent one.

Nothing here writes narrative: every sentence of a published report's
narrative comes from the owner's narrative.md.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from types import ModuleType

from src.reports.catalog import REPORTS
from src.reports.guardrails import GuardrailError
from src.reports.markdown import PLACEHOLDER_MARK
from src.reports.provenance import DEMO_BANNER, REPO_ROOT, Provenance, is_demo_database
from src.reports.views import ViewReader

DOCS_REPORTS = REPO_ROOT / "docs" / "reports"
README = REPO_ROOT / "README.md"
README_START = "<!-- published-reports:start -->"
README_END = "<!-- published-reports:end -->"
INIT_COMMENT_TAG = "init-narrative:"
# Tracked files that publishing writes; their changes don't make the stamp "-dirty".
PUBLISH_OUTPUTS = ("docs/reports", "README.md")

_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_PLACEHOLDER_BLOCK = re.compile(rf"^> \*\*\[{PLACEHOLDER_MARK}: (?P<section>[^\]]+)\]\*\*")
_PERCENT = re.compile(
    r"(?<![\w.])((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\s?(?:%|per\s?cent\b)", re.IGNORECASE
)
# The low end of "40–45%", which has no sign of its own. Three digits at most, so
# "from 2025 to 45%" isn't read as a range.
_PERCENT_RANGE = re.compile(
    r"(?<![\w.,])(\d{1,3}(?:\.\d+)?)\s?(?:[-\u2013\u2014]|to\b)\s?"
    r"\d+(?:\.\d+)?\s?(?:%|per\s?cent\b)",
    re.IGNORECASE,
)
# "22.8 pp", "22.8 percentage points", "a 22.8-percentage-point gap". Without the
# sign: the narrative says which side is higher in words.
_POINTS = re.compile(
    r"(?<![\w.])(\d+(?:\.\d+)?)[\s-]?(?:pp|percentage[\s-]points?)\b", re.IGNORECASE
)
_DOLLARS = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*([kKmM])?\b")
# "$80,000–95,000" and "$80–95k", whose high end has no "$" of its own.
_DOLLAR_RANGE = re.compile(
    r"\$\s?\d[\d,]*(?:\.\d+)?\s?[kKmM]?(?P<link>\s?[-\u2013\u2014]\s?|\s?to\s)"
    r"(?P<high>(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\s?(?P<suffix>[kKmM])?\b"
    r"(?!\s?(?:%|per\s?cent\b))"
)

# A link to the repo root from reports/<slug>/, where a plain render is written.
_LINK_TO_ROOT = re.compile(r"\]\(\.\./\.\./")

# In the published-by comment: the images that came from the narrative, so that the
# next publish can tell the owner's files from the report's charts.
_OWN_IMAGES = "Images from the narrative:"
_OWN_IMAGES_LIST = re.compile(rf"^<!-- Published by .*{_OWN_IMAGES} (.+) -->$", re.MULTILINE)


class PublishRefused(Exception):
    """Publishing stopped for a stated reason; nothing was written."""


@dataclass
class PublishResult:
    path: Path
    charts: list[str]
    warnings: list[str] = field(default_factory=list)


# --------------------------------------------------------------------- #
# narrative files


def narrative_path(slug: str, docs_dir: Path = DOCS_REPORTS) -> Path:
    return docs_dir / slug / "narrative.md"


def sections_of(slug: str) -> dict[str, str]:
    return dict(REPORTS[slug].SECTIONS)


def init_narrative(slug: str, docs_dir: Path = DOCS_REPORTS) -> tuple[Path, bool]:
    """Create the narrative template. Returns (path, created); never overwrites."""
    path = narrative_path(slug, docs_dir)
    if path.exists():
        return path, False
    module = REPORTS[slug]
    views = ", ".join(f"`{v}`" for v in module.VIEWS)
    lines = [
        f"# {module.TITLE}: narrative",
        "",
        "<!-- "
        f"{INIT_COMMENT_TAG} one `##` section per placeholder in the report. Write each "
        f"section below its heading, then run `python -m src.reports {slug} --publish`. HTML "
        "comments like this one are dropped when publishing. -->",
    ]
    for section, purpose in module.SECTIONS.items():
        lines += [
            "",
            f"## {section}",
            "",
            "<!-- "
            f"{INIT_COMMENT_TAG} {purpose} Numbers: render the report "
            f"(`python -m src.reports {slug}`) and use the list under "
            f"'[{PLACEHOLDER_MARK}: {section}]' in reports/{slug}/report.md. Every figure "
            f"there comes from the views {views}. -->",
        ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path, True


@dataclass(frozen=True)
class Narrative:
    sections: dict[str, str]  # heading -> text with HTML comments removed
    line_of: dict[str, int]  # heading -> line number (1-based) of the heading
    raw_lines: list[str]


def read_narrative(slug: str, docs_dir: Path = DOCS_REPORTS) -> Narrative:
    """Parse and validate narrative.md. Raises PublishRefused naming the reason."""
    path = narrative_path(slug, docs_dir)
    if not path.exists():
        raise PublishRefused(
            f"{path} doesn't exist. Create it with `python -m src.reports {slug} "
            "--init-narrative`, write each section, then publish."
        )
    try:
        raw = path.read_text(encoding="utf-8-sig")  # a byte-order mark is not text
    except UnicodeDecodeError as exc:
        raise PublishRefused(
            f"{path} isn't saved as UTF-8; in Notepad, use Save as and choose UTF-8"
        ) from exc
    lines = raw.splitlines()
    sections: dict[str, list[str]] = {}
    line_of: dict[str, int] = {}
    preamble: list[str] = []
    current: str | None = None
    for i, line in enumerate(lines, start=1):
        if line.startswith("## "):
            current = line[3:].strip()
            if current in sections:
                raise PublishRefused(f"{path}: section {current!r} appears twice")
            sections[current] = []
            line_of[current] = i
        elif current is not None:
            sections[current].append(line)
        elif not line.startswith("# "):  # the file's own title
            preamble.append(line)
    if sections and _COMMENT.sub("", "\n".join(preamble)).strip():
        raise PublishRefused(
            f"{path}: there is text above the first `##` section, which no section of the "
            "report would show; move it into a section"
        )
    expected = sections_of(slug)
    unknown = [s for s in sections if s not in expected]
    if unknown:
        raise PublishRefused(
            f"{path}: unknown section(s) {unknown}; the report's sections are {list(expected)}"
        )
    missing = [s for s in expected if s not in sections]
    if missing:
        raise PublishRefused(f"{path}: missing section(s) {missing}")
    cleaned: dict[str, str] = {}
    for section in expected:
        body = "\n".join(sections[section])
        # Comments go first: the init comment names the "[TO WRITE: ...]" block
        # in the render, and the owner may leave it in place.
        text = _COMMENT.sub("", body).strip()
        if "<!--" in text:
            raise PublishRefused(
                f"{path}: section {section!r} has an HTML comment that is never closed (`-->`); "
                "GitHub would hide everything after it"
            )
        if not text:
            what = "holds only the init comment" if INIT_COMMENT_TAG in body else "is empty"
            raise PublishRefused(f"{path}: section {section!r} {what}")
        if PLACEHOLDER_MARK in text:
            raise PublishRefused(
                f"{path}: section {section!r} still contains the placeholder mark "
                f"{PLACEHOLDER_MARK!r}"
            )
        cleaned[section] = text
    return Narrative(cleaned, line_of, lines)


# --------------------------------------------------------------------- #
# merge + checks


def merge(rendered: str, narrative: Narrative, slug: str) -> str:
    """Replace each placeholder block with its narrative, and the generated-by
    comment with a published-by one. The provenance stamp is kept. The render's
    links to repo files get one more `../`: docs/reports/<slug>/ is a level deeper
    than reports/<slug>/. The narrative's own links are left as written."""
    blocks = rendered.rstrip("\n").split("\n\n")
    out: list[str] = []
    seen: list[str] = []
    for block in blocks:
        m = _PLACEHOLDER_BLOCK.match(block)
        if m:
            section = m.group("section")
            if section not in narrative.sections:
                raise PublishRefused(f"the render has a section {section!r} the narrative lacks")
            out.append(narrative.sections[section])
            seen.append(section)
        elif block.startswith("<!-- Generated by `python -m src.reports"):
            images = [m.group(2) for s in narrative.sections.values() for m in _IMAGE.finditer(s)]
            own = f" {_OWN_IMAGES} {' '.join(images)}" if images else ""
            out.append(
                f"<!-- Published by `python -m src.reports {slug} --publish`. Tables, charts and "
                "numbers are recomputed from the SQL views; the narrative sections come from "
                f"docs/reports/{slug}/narrative.md. Edit that file and publish again rather than "
                f"editing this one.{own} -->"
            )
        else:
            out.append(_LINK_TO_ROOT.sub("](../../../", block))
    unused = [s for s in narrative.sections if s not in seen]
    if unused:
        raise PublishRefused(f"the render has no placeholder for section(s) {unused}")
    text = "\n\n".join(out) + "\n"
    if PLACEHOLDER_MARK in text:
        raise PublishRefused(f"the published text still contains {PLACEHOLDER_MARK!r}")
    return text


def _number(text: str) -> float:
    return float(text.replace(",", ""))


def _dollar_value(number: str, suffix: str | None) -> float:
    value = _number(number)
    if suffix:
        # rounded to cents: 64.1 * 1000 is a hair under 64,100 in floating point
        value = round(value * (1_000 if suffix.lower() == "k" else 1_000_000), 2)
    return value


def _dollar_figures(text: str) -> list[tuple[str, float]]:
    """(as written, value) of every dollar figure in `text`, both ends of a range."""
    ranges = {m.start(): m for m in _DOLLAR_RANGE.finditer(text)}
    figures = []
    for m in _DOLLARS.finditer(text):
        shown, low = m.group(0).strip(), _dollar_value(m.group(1), m.group(2))
        r = ranges.get(m.start())
        if r:
            suffix = r["suffix"]
            high = _dollar_value(r["high"], suffix)
            if suffix and not m.group(2) and low < 1_000:
                low = _dollar_value(m.group(1), suffix)  # "$80–95k" starts at 80k
            # "$95,000 – 1,483 postings" and "$80,000 to 200 postings" aren't ranges
            looks_like_money = suffix or "," in r["high"] or r["link"].strip() == r["link"]
            if high > low and looks_like_money:
                whole = r[0].strip()
                figures += [(f"{shown} (in {whole})", low)]
                figures += [(f"{r['high']}{suffix or ''} (in {whole})", high)]
                continue
            low = _dollar_value(m.group(1), m.group(2))
        figures.append((shown, low))
    return figures


def stale_numbers(narrative: Narrative, rendered: str) -> list[str]:
    """Narrative percentages, percentage-point gaps and dollar figures that this
    run's render doesn't contain, each with its line number in narrative.md.

    Gaps are checked only when the render prints some (Report 1): elsewhere the
    owner subtracts two rates, and every such gap would get a false warning."""
    percents = {_number(m.group(1)) for m in _PERCENT.finditer(rendered)}
    points = {float(m.group(1)) for m in _POINTS.finditer(rendered)}
    dollars = {value for _, value in _dollar_figures(rendered)}
    warnings = []
    in_comment = False
    for i, line in enumerate(narrative.raw_lines, start=1):
        # skip HTML comments, which can span lines
        visible = ""
        rest = line
        while rest:
            if in_comment:
                end = rest.find("-->")
                if end < 0:
                    rest = ""
                else:
                    in_comment, rest = False, rest[end + 3 :]
            else:
                start = rest.find("<!--")
                if start < 0:
                    visible, rest = visible + rest, ""
                else:
                    visible, rest, in_comment = visible + rest[:start], rest[start + 4 :], True
        for m in _PERCENT_RANGE.finditer(visible):
            if float(m.group(1)) not in percents:
                warnings.append(
                    f"narrative.md line {i}: {m.group(1)} (in {m.group(0)}) is not in this run"
                )
        for m in _PERCENT.finditer(visible):
            if _number(m.group(1)) not in percents:
                warnings.append(f"narrative.md line {i}: {m.group(0).strip()} is not in this run")
        for m in _POINTS.finditer(visible):
            if points and float(m.group(1)) not in points:
                warnings.append(f"narrative.md line {i}: {m.group(0)} is not in this run")
        for shown, value in _dollar_figures(visible):
            if value not in dollars:
                warnings.append(f"narrative.md line {i}: {shown} is not in this run")
    return warnings


def uncommitted_report_inputs(repo_root: Path = REPO_ROOT) -> list[str]:
    """Tracked files under sql/views/ or src/reports/ with uncommitted changes."""
    try:
        out = subprocess.run(
            ["git", "status", "--porcelain", "--", "sql/views", "src/reports"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    return [line[3:] for line in out.splitlines() if line.strip()]


# --------------------------------------------------------------------- #
# publish


def publish(
    slug: str,
    reader: ViewReader,
    docs_dir: Path = DOCS_REPORTS,
    readme: Path | None = README,
    *,
    allow_demo: bool = False,
) -> PublishResult:
    """Render `slug` with its narrative merged in and write it under docs_dir.

    `allow_demo` exists for tests only (the CLI never sets it): it lets the
    path run on a demo/test database, and the published file keeps the demo
    banner.
    """
    module: ModuleType = REPORTS[slug]
    database = reader.database_name()
    if is_demo_database(database) and not allow_demo:
        raise PublishRefused(
            f"database {database!r} is a demo/test database (its name contains 'demo' or "
            "'test'): synthetic numbers are never published as findings"
        )
    narrative = read_narrative(slug, docs_dir)
    if readme is not None:
        _block_span(readme, readme.read_text(encoding="utf-8"))  # refuse before writing

    frames = {view: reader.read(view) for view in module.VIEWS}
    data = module.compute(frames)
    provenance = Provenance.collect(database, reader.rows_read, ignore_dirty=PUBLISH_OUTPUTS)
    with tempfile.TemporaryDirectory() as tmp:
        rendered_path = module.render(data, provenance, Path(tmp))  # guardrails run here
        rendered = rendered_path.read_text(encoding="utf-8")
        text = merge(rendered, narrative, slug)
        check = getattr(module, "check_published", None)
        if check is not None:
            check(data, narrative.sections, text)
        if provenance.is_demo and DEMO_BANNER not in text:
            raise GuardrailError("a report published from a demo database lost its banner")
        warnings = stale_numbers(narrative, rendered)

        out = docs_dir / slug
        out.mkdir(parents=True, exist_ok=True)
        for name in _old_charts(out, narrative):
            (out / name).unlink(missing_ok=True)
        charts = []
        for png in sorted(rendered_path.parent.glob("*.png")):
            shutil.copy2(png, out / png.name)
            charts.append(png.name)
        path = out / "report.md"
        path.write_text(text, encoding="utf-8")
    if readme is not None:
        update_index(readme, docs_dir)
    return PublishResult(path, charts, warnings)


def _old_charts(out: Path, narrative: Narrative) -> set[str]:
    """Charts the previously published report.md shows, for removal. Never an
    image a narrative uses or used, or one no report has shown: those are the owner's."""
    previous = out / "report.md"
    if not previous.exists():
        return set()
    text = previous.read_text(encoding="utf-8")
    shown = {m.group(2) for m in _IMAGE.finditer(text)}
    shown -= set(_own_images(text))
    own = "\n".join(narrative.raw_lines)
    return {name for name in shown if Path(name).name == name and name not in own}


def _own_images(text: str) -> list[str]:
    """The narrative's images in a published report, as its comment lists them."""
    listed = _OWN_IMAGES_LIST.search(text)
    return listed.group(1).split() if listed else []


# --------------------------------------------------------------------- #
# README index


@dataclass(frozen=True)
class Published:
    slug: str
    title: str
    published_at: datetime
    lead_chart: str | None
    lead_alt: str


_TITLE = re.compile(r"^# (.+)$", re.MULTILINE)
_GENERATED = re.compile(r"^\| Generated at \| (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC \|$", re.M)
_IMAGE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+\.png)\)$", re.MULTILINE)


def _lead_chart(text: str) -> re.Match[str] | None:
    """The first chart the report drew. An image in the narrative's Headline comes
    before it and isn't one, unless the narrative repeats a chart of the report."""
    images = list(_IMAGE.finditer(text))
    own = Counter(_own_images(text))
    shown = Counter(m.group(2) for m in images)
    return next((m for m in images if shown[m.group(2)] > own[m.group(2)]), None)


def published_reports(docs_dir: Path = DOCS_REPORTS) -> list[Published]:
    """Every docs/reports/<slug>/report.md, newest first."""
    found = []
    for path in sorted(docs_dir.glob("*/report.md")):
        text = path.read_text(encoding="utf-8")
        title = _TITLE.search(text)
        stamp = _GENERATED.search(text)
        if not title or not stamp:
            continue
        image = _lead_chart(text)
        found.append(
            Published(
                slug=path.parent.name,
                title=title.group(1).strip(),
                published_at=datetime.strptime(stamp.group(1), "%Y-%m-%d %H:%M:%S"),
                lead_chart=image.group(2) if image else None,
                lead_alt=image.group(1) if image else "",
            )
        )
    return sorted(found, key=lambda p: (p.published_at, p.slug), reverse=True)


def index_block(reports: list[Published], docs_dir: Path, readme: Path) -> str:
    """The README block (markers included) for these published reports."""
    base = Path(_relpath(docs_dir, readme.parent))
    if not reports:
        body = (
            "The reports are rendered from the SQL views and published here as each "
            "narrative is written; see [docs/reports.md](docs/reports.md)."
        )
    else:
        lines = ["| Report | Published |", "|---|---|"]
        for r in reports:
            link = (base / r.slug / "report.md").as_posix()
            lines.append(f"| [{r.title}]({link}) | {r.published_at:%Y-%m-%d} |")
        latest = reports[0]
        if latest.lead_chart:
            chart = (base / latest.slug / latest.lead_chart).as_posix()
            lines += ["", f"![{latest.lead_alt}]({chart})"]
        body = "\n".join(lines)
    return f"{README_START}\n{body}\n{README_END}"


def _relpath(target: Path, start: Path) -> str:
    import os

    return os.path.relpath(target.resolve(), start.resolve())


def _block_span(readme: Path, text: str) -> tuple[int, int]:
    """Where the README block starts and ends in `text`, markers included."""
    start, end = text.find(README_START), text.find(README_END)
    if start < 0 or end < start:
        raise PublishRefused(
            f"{readme} has no published-reports block ({README_START} ... {README_END})"
        )
    return start, end + len(README_END)


def update_index(readme: Path = README, docs_dir: Path = DOCS_REPORTS) -> bool:
    """Rewrite the README block. Returns whether the file changed."""
    text = readme.read_text(encoding="utf-8")
    start, end = _block_span(readme, text)
    block = index_block(published_reports(docs_dir), docs_dir, readme)
    new = text[:start] + block + text[end:]
    if new == text:
        return False
    readme.write_text(new, encoding="utf-8")
    return True
