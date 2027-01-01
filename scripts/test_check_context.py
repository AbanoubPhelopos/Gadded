"""Regression cases for the offline documentation check."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_context import FEATURE_MAP, INDEX, check


class ContextChecks(unittest.TestCase):
    def setUp(self) -> None:
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.files = {
            INDEX: "[Features](features/README.md)",
            FEATURE_MAP: "[Upload](upload.md)",
            "context/features/upload.md": (
                "## Code\n[Parser](../../backend/src/parser.py)\n"
                "## Tests\n[Case](../../backend/tests/test_parser.py)"
            ),
            "backend/src/parser.py": "",
            "backend/tests/test_parser.py": "",
        }

    def verify(self) -> list[str]:
        for name, body in self.files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        return check(self.root, set(self.files))

    def test_valid_map_skips_examples_and_external_links(self) -> None:
        self.files[INDEX] += "\n[Web](https://example.org)\n```\n[Example](absent)\n```"
        self.assertEqual(self.verify(), [])

    def test_broken_link_reports_line_and_case(self) -> None:
        self.files[INDEX] += "\n[Bad](Features/README.md)"
        self.assertIn(f"{INDEX}:2: broken local link", self.verify()[0])

    def test_missing_links_and_orphan(self) -> None:
        self.files[FEATURE_MAP] = ""
        self.files["context/features/upload.md"] = "## Code\n## Tests"
        errors = self.verify()
        for expected in ("unreachable", "missing from feature map", "## Code", "## Tests"):
            self.assertTrue(any(expected in error for error in errors))

    def test_english_rule_in_archive(self) -> None:
        self.files["context/archive/log.md"] = "\u0627"
        self.assertTrue(any("use English" in error for error in self.verify()))
