"""Unit tests for scripts/check_brain.py (no AI). Run: python3 -m unittest tests/test_check_brain.py"""
import datetime as dt
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_brain  # noqa: E402

TODAY = dt.date(2026, 12, 10)


def kinds(problems):
    return sorted((k, p) for _, k, p, _, _ in problems)


class RealBrain(unittest.TestCase):
    def test_finds_exactly_the_four_structural_plants(self):
        _, problems = check_brain.check(TODAY, 90)
        self.assertEqual(kinds(problems), [
            ("decision has no date", "brain/decisions/dec-05-inhouse-editing.md"),
            ("missing source", "brain/clients/kestrel-energy.md"),
            ("orphan page", "brain/people/lena-fischer.md"),
            ("stale", "brain/deals/brightwater-autumn-renewal.md"),
        ])


class Fixtures(unittest.TestCase):
    """Break a copy of the Brain on purpose and check each rule fires."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "brain", self.tmp / "brain")
        shutil.copytree(ROOT / "sources", self.tmp / "sources")
        self.page = self.tmp / "brain/deals/halden-matchday.md"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_check(self):
        return {k for _, k, p, _, _ in check_brain.check(TODAY, 90, self.tmp)[1] if p.endswith("halden-matchday.md")}

    def edit(self, old, new):
        text = self.page.read_text()
        self.assertIn(old, text)
        self.page.write_text(text.replace(old, new))

    def test_broken_link(self):
        self.edit("../clients/halden-fc.md", "../clients/no-such-page.md")
        self.assertIn("broken link", self.run_check())

    def test_missing_source_file(self):
        self.edit("- sources/2026-11-30-deals-export.csv", "- sources/does-not-exist.csv")
        self.assertIn("source not found", self.run_check())

    def test_missing_section(self):
        self.edit("## Summary", "## Overview")
        self.assertIn("missing section", self.run_check())

    def test_bad_date(self):
        self.edit("Last checked: 2026-11-30", "Last checked: last week")
        self.assertIn("bad date", self.run_check())

    def test_stale_limit_is_configurable(self):
        _, problems = check_brain.check(TODAY, 5, self.tmp)
        self.assertGreater(sum(k == "stale" for _, k, _, _, _ in problems), 1)


if __name__ == "__main__":
    unittest.main()
