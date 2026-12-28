import contextlib
import importlib.util
import io
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


finder = load("find_playbook", "workflows/find_playbook.py")
nt = load("new_ticket", "tools/studio/new_ticket.py")


def top(query, n=4):
    return [r[2] for _, r in finder.ranked_routes(query)[:n]]


class FinderGoldenTests(unittest.TestCase):
    def test_save_corruption(self):  # 104 first, then 20 (2026-12-28)
        self.assertTrue(top("fix save corruption", 2)[0][0].startswith("104-"))
        self.assertTrue(top("fix save corruption", 2)[1][0].startswith("20-"))

    def test_hd2d_character_sprite(self):
        tops = top("make HD-2D character sprite")
        for i, prefix in enumerate(("120-", "121-", "121-")):
            self.assertTrue(any(p.startswith(prefix) for p in tops[i]),
                            (i, tops))
        elyra = top("Elyra sprite", 3)  # 121 contract + 02 production
        self.assertTrue(elyra[0][0].startswith("121-"), elyra)
        flat = [p for primaries in elyra for p in primaries]
        self.assertTrue(any(p.startswith("02-") for p in flat), elyra)
        self.assertTrue(any(p.startswith("31-") for p in flat), elyra)

    def test_misroutes_and_plurals(self):
        for query, prefix in (("weather", "72-"), ("corruption", "73-"),
                              ("sanctuary", "95-"), ("bosses", "18-")):
            self.assertTrue(top(query, 1)[0][0].startswith(prefix), query)

    def test_sprite_tools_not_installed(self):
        for query in ("libresprite", "laigter", "aseprite"):
            self.assertTrue(any("NOT INSTALLED" in n
                                for n in finder._not_installed_notes(query)))

    def test_negative_routing(self):
        for query in ("localization", "marketing", "monetization",
                      "desktop WASD controls", "gamepad",
                      "translate dialogue", "add IAP", "ads",
                      "Steam release", "Windows port", "PC version",
                      "controller support"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded")
            self.assertIn("NOT routed", msg)
        self.assertIsNone(finder._fence("accessibility"))  # in scope PB-D11
        kind, msg = finder._fence("use pixel snapper")
        self.assertEqual(kind, "banned")
        self.assertIn("Unfaker", msg)

    def test_exit_codes_and_truncation(self):
        with contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(finder.main(["f", ""]), 2)
            self.assertEqual(finder.main(["f", "--bogus"]), 2)
            self.assertEqual(finder.main(["f", "--grep"]), 2)
            self.assertEqual(finder.main(["f", "zzzzqqq"]), 1)
            finder.grep("the")
        self.assertIn("truncated: showing 40 of", out.getvalue())

    def test_router_appendix_preserved_and_relative_paths(self):
        existing = (ROOT / "workflows/ROUTER.md").read_text(encoding="utf-8")
        rendered = finder.render_router(existing)
        self.assertIn("## Studio operating contract", rendered)
        self.assertIn("OPERATING-CONTRACT.md", rendered)
        self.assertNotIn("~/workspace/workflows", rendered)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            finder.show(finder.ROUTES[0])
        self.assertIn("workflows/", buf.getvalue())
        self.assertNotIn("~/workspace", buf.getvalue())


class TicketSchemaTests(unittest.TestCase):
    def test_mandatory_labels_verbatim(self):
        self.assertEqual(nt.MANDATORY_LABELS, [
            "ID", "Lane", "Title", "Status", "Priority", "Owner", "Reviewer",
            "Outcome", "Why", "Scope IN", "Scope OUT", "Dependencies",
            "Affected paths", "Touch map", "Canon/creative constraints",
            "Risks", "Playbooks/roles/skills", "Acceptance criteria",
            "Test-first plan", "Verification commands", "Evidence", "Budget",
            "Rollback/checkpoint", "Independent review verdict",
            "Final status"])
        body = nt.render("P0-AUD-01", "T", "o", "r", "P0", "Vibe Spike", "1d")
        for label in nt.MANDATORY_LABELS:
            self.assertIn(f"**{label}:**", body)
        self.assertIn("allowed:", body)
        self.assertIn("forbidden:", body)
        self.assertIn("escalation:", body)

    def test_ready_status_regex_case_insensitive(self):
        # Validator must schema-enforce READY/Ready/ready tickets alike
        # (uppercase READY tickets exist in P0-P1-TICKETS.md).
        src = (ROOT / "tools/studio/validate_studio.py").read_text(
            encoding="utf-8")
        m = re.search(r're\.search\(r"([^"]*Status:[^"]*Ready[^"]*)",\s*'
                      r'sec, re\.IGNORECASE\)', src)
        self.assertIsNotNone(m, "Ready regex must use re.IGNORECASE")
        pat = re.compile(m.group(1), re.IGNORECASE)
        for status in ("READY", "Ready", "ready", "ReAdY"):
            self.assertRegex(f"- **Status:** {status}", pat)
            self.assertRegex(f"Status: {status}", pat)
        self.assertNotRegex("- **Status:** NOT READY", pat)
        self.assertNotRegex("- **Status:** NOT RUN", pat)
        tickets = (ROOT / "studio/tickets/P0-P1-TICKETS.md").read_text(
            encoding="utf-8")
        self.assertIn("**Status:** READY", tickets)


if __name__ == "__main__":
    unittest.main()
