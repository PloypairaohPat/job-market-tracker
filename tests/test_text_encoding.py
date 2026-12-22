"""Text files are UTF-8 on every machine, whatever the locale's encoding is.

Python opens a text file in the locale's encoding unless told otherwise. That
is UTF-8 on Linux (CI, the server) and cp1252 on a Windows console, which has
no "≥" or "−": the reports print both, so a render that works in CI stopped
with UnicodeEncodeError on Windows.
"""

import ast
import io
from pathlib import Path

import pytest

from src.reports import publish as pub
from src.reports.catalog import REPORTS
from tests import (
    test_report_disclosure,
    test_report_employers,
    test_report_salary,
    test_report_skill_demand,
)

ROOT = Path(__file__).resolve().parents[1]
FRAMES = {
    module.SLUG: tests.frames
    for module, tests in (
        (test_report_disclosure.disclosure, test_report_disclosure),
        (test_report_employers.employers, test_report_employers),
        (test_report_salary.salary, test_report_salary),
        (test_report_skill_demand.skill_demand, test_report_skill_demand),
    )
}


class FakeReader:
    def __init__(self, frames):
        self.frames = frames
        self.rows_read = {}

    def read(self, view):
        self.rows_read[view] = len(self.frames[view])
        return self.frames[view]

    def database_name(self):
        return "jobmarket"


@pytest.fixture
def windows_encoding(monkeypatch):
    """Make pathlib's default text encoding cp1252, as on a Windows console."""
    real = io.text_encoding
    monkeypatch.setattr(
        io, "text_encoding", lambda enc, stacklevel=2: "cp1252" if enc is None else real(enc)
    )


def test_the_fixture_reproduces_the_windows_failure(tmp_path, windows_encoding):
    with pytest.raises(UnicodeEncodeError):
        (tmp_path / "x.md").write_text("n ≥ 15")


@pytest.mark.parametrize("slug", sorted(REPORTS))
def test_every_report_renders_and_publishes_on_windows(tmp_path, windows_encoding, slug):
    path, _ = pub.init_narrative(slug, tmp_path)
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        lines += [line, "", "Invented text – n ≥ 15."] if line.startswith("## ") else [line]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = pub.publish(slug, FakeReader(FRAMES[slug]()), tmp_path, None)
    md = result.path.read_text(encoding="utf-8")
    assert md.count("Invented text – n ≥ 15.") == len(REPORTS[slug].SECTIONS)


# --------------------------------------------------------------------- #
# every other text file the code opens


def _implicit_encodings(source: str) -> list[int]:
    """Line numbers of open/read_text/write_text calls in text mode that leave
    the encoding to the locale."""
    # (position of `encoding`, position of `mode`) in the positional arguments
    positions = {"read_text": (0, None), "write_text": (1, None)}
    found = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        if isinstance(node.func, ast.Name) and node.func.id == "open":
            enc_at, mode_at = 3, 1
        elif isinstance(node.func, ast.Attribute) and node.func.attr == "open":
            enc_at, mode_at = 2, 0
        elif isinstance(node.func, ast.Attribute) and node.func.attr in positions:
            enc_at, mode_at = positions[node.func.attr]
        else:
            continue
        keywords = {k.arg: k.value for k in node.keywords}
        mode = keywords.get("mode")
        if mode is None and mode_at is not None and len(node.args) > mode_at:
            mode = node.args[mode_at]
        binary = isinstance(mode, ast.Constant) and "b" in str(mode.value)
        if not binary and "encoding" not in keywords and len(node.args) <= enc_at:
            found.append(node.lineno)
    return found


def test_the_scan_sees_what_it_should():
    bad = "p.write_text(x)\np.read_text()\nopen(p)\np.open('w', newline='')\nopen(p, 'w')\n"
    assert _implicit_encodings(bad) == [1, 2, 3, 4, 5]
    good = (
        "p.write_text(x, encoding='utf-8')\np.read_text('utf-8')\nopen(p, 'rb')\n"
        "p.open('wb')\np.open(mode='rb')\nopen(p, encoding='utf-8')\n"
    )
    assert _implicit_encodings(good) == []


def test_no_text_file_is_opened_in_the_locale_encoding():
    found = [
        f"{path.relative_to(ROOT).as_posix()}:{line}"
        for folder in ("src", "scripts")
        for path in sorted((ROOT / folder).rglob("*.py"))
        for line in _implicit_encodings(path.read_text(encoding="utf-8"))
    ]
    assert found == []
