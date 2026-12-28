import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "new_ticket.py"
spec = importlib.util.spec_from_file_location("new_ticket", SCRIPT)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

class TicketScaffoldTests(unittest.TestCase):
    def test_slug_is_filesystem_safe(self):
        self.assertEqual(mod.slug("Touch UI: Dodge / Roll"), "touch-ui-dodge-roll")

    def test_creates_complete_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["new_ticket.py", "UI-014", "Touch dodge feels responsive", "--owner", "UI lead",
                    "--reviewer", "QA lead", "--output-dir", tmp]
            with patch.object(sys, "argv", args):
                mod.main()
            files = list(Path(tmp).glob("*.md"))
            self.assertEqual(len(files), 1)
            body = files[0].read_text(encoding="utf-8")
            for required in ("UI-014", "Touch dodge feels responsive", "UI lead", "QA lead",
                             "Acceptance criteria", "Test-first and verification plan",
                             "Independent review", "NOT RUN"):
                self.assertIn(required, body)

    def test_refuses_to_overwrite_existing_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["new_ticket.py", "UI-014", "Touch dodge", "--output-dir", tmp]
            with patch.object(sys, "argv", args):
                mod.main()
            target = next(Path(tmp).glob("*.md"))
            original = target.read_text(encoding="utf-8")
            with patch.object(sys, "argv", args), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    mod.main()
            self.assertEqual(target.read_text(encoding="utf-8"), original)

if __name__ == "__main__":
    unittest.main()
