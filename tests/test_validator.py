import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "skills/blogger-theme/scripts/validate_blogger_theme.py"
STARTER = ROOT / "skills/blogger-theme/templates/starter-theme.xml"
EXAMPLES = sorted((ROOT / "examples").glob("*/*.xml"))


def run_validator(path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(path)],
        capture_output=True,
        text=True,
    )


class ValidatorTests(unittest.TestCase):
    def test_starter_theme_passes(self):
        result = run_validator(STARTER)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_example_themes_pass(self):
        self.assertGreaterEqual(len(EXAMPLES), 4)
        for example in EXAMPLES:
            with self.subTest(example=example.name):
                result = run_validator(example)
                self.assertEqual(result.returncode, 0, result.stdout)

    def test_malformed_xml_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.xml"
            bad.write_text("<html><head><title>x &copy; y</title></head></html>")
            result = run_validator(bad)
            self.assertEqual(result.returncode, 1)
            self.assertIn("ERROR", result.stdout)

    def test_missing_blog_widget_fails(self):
        theme = STARTER.read_text().replace("type='Blog'", "type='HTML'")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "no-blog.xml"
            path.write_text(theme)
            result = run_validator(path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("no Blog widget", result.stdout)


if __name__ == "__main__":
    unittest.main()
