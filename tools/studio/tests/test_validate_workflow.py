import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_workflow import collect_markdown_link_errors, collect_required_file_errors


class WorkflowValidatorTests(unittest.TestCase):
    def test_required_operating_files_are_reported_when_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors = collect_required_file_errors(Path(tmp), ("AGENTS.md", "studio/00-CHARTER.md"))
            self.assertIn("Missing required file: AGENTS.md", errors)
            self.assertIn("Missing required file: studio/00-CHARTER.md", errors)

    def test_required_files_pass_when_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in ("AGENTS.md", "studio/00-CHARTER.md"):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("# fixture\\n", encoding="utf-8")
            self.assertEqual([], collect_required_file_errors(
                root, ("AGENTS.md", "studio/00-CHARTER.md")
            ))

    def test_local_links_detect_missing_targets_and_allow_external_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "studio").mkdir()
            (root / "studio/CURRENT.md").write_text("# Headline\\n", encoding="utf-8")
            (root / "studio/README.md").write_text(
                "[good](CURRENT.md#headline) [bad](missing.md) "
                "[web](https://example.com) [anchor](#top)\\n", encoding="utf-8"
            )
            errors = collect_markdown_link_errors(root, ["studio/README.md"])
            self.assertEqual(1, len(errors))
            self.assertIn("missing.md", errors[0])

    def test_links_resolve_relative_to_source_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "studio").mkdir()
            (root / "studio/CURRENT.md").write_text("# Current\\n", encoding="utf-8")
            (root / "studio/README.md").write_text("[current](CURRENT.md)\\n", encoding="utf-8")
            self.assertEqual([], collect_markdown_link_errors(root, ["studio/README.md"]))


if __name__ == "__main__":
    unittest.main()
