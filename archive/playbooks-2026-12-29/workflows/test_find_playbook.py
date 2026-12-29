#!/usr/bin/env python3
"""Golden-query tests for find_playbook.py (2026-12-28 locked decisions).

Run: python3 -m unittest workflows/test_find_playbook.py
     (or: python3 workflows/test_find_playbook.py)
"""
import contextlib
import importlib.util
import io
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("find_playbook",
                                              ROOT / "find_playbook.py")
finder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(finder)


def top(query, n=4):
    return [r[2] for _, r in finder.ranked_routes(query)[:n]]


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = finder.main(["find_playbook.py"] + argv)
    return code, out.getvalue() + err.getvalue()


class GoldenRoutingTests(unittest.TestCase):
    def test_save_corruption_104_first_then_20(self):
        tops = top("save corruption", 2)
        self.assertTrue(tops[0][0].startswith("104-"), tops)
        self.assertTrue(tops[1][0].startswith("20-"), tops)
        tops = top("fix save corruption", 2)
        self.assertTrue(tops[0][0].startswith("104-"), tops)
        self.assertTrue(tops[1][0].startswith("20-"), tops)

    def test_elyra_sprite_121_contract_plus_02_production(self):
        # 02 owns sprite-cast production route (BOUNDARIES): READ FIRST
        # alongside the 121 contract, never 02-as-3D-cast.
        tops = top("Elyra sprite", 3)
        flat = [p for primaries in tops for p in primaries]
        self.assertTrue(tops[0][0].startswith("121-"), tops)
        self.assertTrue(any(p.startswith("120-") for p in tops[1]), tops)
        self.assertTrue(any(p.startswith("02-") for p in tops[1]), tops)
        self.assertTrue(any(p.startswith("144-") for p in tops[2]), tops)

    def test_telegraph_and_animation_intent(self):
        self.assertTrue(top("telegraph timing", 1)[0][0].startswith("07-"))
        self.assertTrue(top("animation walk cycle", 1)[0][0]
                        .startswith("144-"))

    def test_tool_specific_routes(self):
        for query, target in (
                ("oxipng compress png", "tools/oxipng-pngquant.md"),
                ("gdlint gdformat", "tools/gdtoolkit.md"),
                ("tiled map", "tools/tiled.md"),
                ("android templates", "tools/android-toolchain.md"),
                ("inklecate compile", "tools/inklecate.md"),
                ("jsfxr sound", "tools/jsfxr.md"),
                ("uv python", "tools/uv.md"),
                ("studio ops", "39-"),
                ("sprite validator", "121-")):
            self.assertTrue(any(x.startswith(target)
                                for x in top(query, 1)[0]), query)

    def test_no_duplicate_route_entries(self):
        for label, _kw, primary, also, roles in finder.ROUTES:
            for group in (primary, also, roles):
                self.assertEqual(len(group), len(set(group)), label)
            self.assertFalse(set(primary) & set(also), label)

    def test_unfaker_not_track_a_read_first(self):
        for _, route in finder.ranked_routes("make HD-2D character sprite"):
            if route[2] and route[2][0].startswith("120-"):
                self.assertNotIn("tools/unfaker.md", route[2])
                break
        else:
            self.fail("120 route not ranked")
        # Unfaker itself is installed+allowed: no NOT INSTALLED note.
        self.assertEqual(finder._not_installed_notes("unfaker"), [])

    def test_git_lfs_routed(self):
        tops = top("git lfs", 1)
        self.assertIn("tools/git-lfs.md", tops[0])

    def test_accessibility_in_scope(self):
        self.assertIsNone(finder._fence("accessibility"))
        tops = top("accessibility text scale", 1)
        self.assertTrue(tops[0][0].startswith("16-"), tops)

    def test_not_installed_truth(self):
        for tool in ("krita", "inkscape", "audacity", "lmms",
                     "libresprite", "aseprite", "laigter", "sox",
                     "astcenc", "inklecate", "jsfxr", "uv"):
            self.assertTrue(any("NOT INSTALLED" in n for n in
                                finder._not_installed_notes(tool)), tool)
        for tool in ("unfaker", "tiled", "gltfpack", "oxipng", "pngquant",
                     "ffmpeg", "gitleaks"):
            self.assertEqual(finder._not_installed_notes(tool), [], tool)

    def test_uv_graphics_vs_python_tool(self):
        # Cycle 32: UV texture coordinates are not the uv runner.
        for query in ("blender 3d modeling topology uv baking",
                      "uv map unwrapping", "uv layers blender",
                      # Unmasked (no blender/mesh context to rescue
                      # the match): plurals + channel/set forms.
                      "uv layers", "uv maps", "uv coordinates",
                      "uv channel", "uv islands", "uv seams",
                      "uv textures", "uv texels", "uv packs",
                      "uv editors", "uv unwraps", "uv channels",
                      "uv set", "uv sets", "second uv channel",
                      # Graphics noun after use/using uv wins over
                      # Python-tool phrasing; stretching/packer stems.
                      "use uv map", "using uv layers in blender",
                      "how to use uv unwrapping", "uv stretching",
                      "uv packer", "uv unwrap", "uv packing"):
            self.assertEqual(finder._not_installed_notes(query), [],
                             query)
            self.assertNotIn("tools/uv.md", top(query, 1)[0], query)
            # UV-graphics work top-routes to the 03/04/12 family
            # (prop 03+12 or texture 04), never the engine-CLI
            # route (Blazium/Android) it used to tie/lose to on
            # the bare "uv" keyword.
            self.assertTrue(
                any(p.startswith(("03-", "04-", "12-", "141-"))
                    for p in top(query, 1)[0]), (query, top(query, 2)))
            self.assertNotIn("tools/blazium.md", top(query, 1)[0],
                             query)
            self.assertNotIn("tools/android-toolchain.md",
                             top(query, 1)[0], query)
        # Residual phrasings: prop route (03+12) exactly on top.
        for query in ("how to use uv unwrapping", "uv stretching",
                      "uv packer"):
            self.assertTrue(top(query, 1)[0][0].startswith(
                ("03-", "141-")), (query, top(query, 1)))
        for query in ("uv python runner venv", "install uv",
                      "uv pip install package", "uvx ruff",
                      # Bare use/using uv (no graphics noun), plain
                      # uv python and bare uvx stay the Python runner.
                      "use uv", "using uv", "uv python", "uvx"):
            self.assertTrue(any("NOT INSTALLED" in n for n in
                                finder._not_installed_notes(query)),
                            query)
            # Python-tool phrasing keeps tools/uv.md exactly on
            # top (the UV-graphics family boost must not fire).
            self.assertEqual(top(query, 1)[0], ["tools/uv.md"], query)
        # Bare "uv" alone is the tool name, not UV coordinates: the
        # uv route must be top (not the engine-CLI route it tied
        # 5-5), with the NOT INSTALLED note still present.
        for query in ("uv", " UV "):
            self.assertTrue(any("NOT INSTALLED" in n for n in
                                finder._not_installed_notes(query)),
                            query)
            self.assertEqual(top(query, 1)[0], ["tools/uv.md"], query)


class McReadyRoutingTests(unittest.TestCase):
    """MC-ready Elyra gate: 146, 126, 144, 145, 146 surface first."""

    CHAIN = ["146-", "126-", "144-", "145-", "146-"]
    QUERIES = ("MC-ready Elyra", "mc ready", "Elyra ready")

    def test_mc_ready_chain_ranked_first_in_order(self):
        for query in self.QUERIES + (
                "MC-ready", "ready Elyra", "is Elyra ready",
                "make Elyra MC-ready"):
            tops = top(query, 5)
            self.assertEqual([p[0][:4] for p in tops], self.CHAIN,
                             (query, tops))

    def test_mc_ready_cli_shows_all_five_read_first_in_order(self):
        for query in self.QUERIES:
            code, out = run(query.split())
            self.assertEqual(code, 0, (query, out))
            # First READ FIRST entry of each shown route, in order.
            firsts, in_read_first = [], False
            for line in out.splitlines():
                if line.strip() == "READ FIRST:":
                    in_read_first = True
                elif in_read_first and line.startswith("    workflows/"):
                    firsts.append(line.strip()[len("workflows/"):][:4])
                    in_read_first = False
            self.assertEqual(firsts, self.CHAIN, (query, out))

    def test_bare_ready_is_not_mc_ready(self):
        # "ready" without an MC/Elyra subject keeps its own owners
        # and never pulls the MC-ready chain to the front.
        for query, prefix in (("release ready", "35-"),
                              ("boss ready", "18-"),
                              ("chapter ready", "94-")):
            tops = top(query, 5)
            self.assertTrue(tops[0][0].startswith(prefix),
                            (query, tops))
            self.assertNotEqual([p[0][:4] for p in tops], self.CHAIN,
                                (query, tops))

    def test_mc_ready_pixel_snapper_still_banned(self):
        code, out = run(["MC-ready", "Elyra", "pixel", "snapper"])
        self.assertEqual(code, 0)
        self.assertIn("BANNED", out)
        self.assertNotIn("READ FIRST", out)


class Cycle6RealisticQueryTests(unittest.TestCase):
    """Realistic phrasings probed 2026-12-28 cycle 6 (finder robustness)."""

    def assert_top(self, query, prefix):
        tops = top(query, 1)
        self.assertTrue(tops and tops[0][0].startswith(prefix),
                        (query, tops))

    def test_save_corruption_phrasings(self):
        for query in ("my save file is corrupted after crash",
                      "corrupted save recovery",
                      "save data corrupted won't load"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("104-"), (query, tops))
            self.assertTrue(tops[1][0].startswith("20-"), (query, tops))

    def test_hd2d_sprite_bare_and_cleanup(self):
        # Bare query: 121 contract, then 120+02 production, then 121+02+31.
        tops = top("HD-2D sprite", 3)
        self.assertTrue(tops[0][0].startswith("121-"), tops)
        self.assertTrue(any(p.startswith("120-") for p in tops[1]), tops)
        self.assertTrue(any(p.startswith("02-") for p in tops[1]), tops)
        self.assertTrue(any(p.startswith("144-") for p in tops[2]), tops)
        # Cleanup intent flips production (120) ahead of the contract.
        self.assert_top("HD-2D sprite cleanup", "120-")

    def test_gloves_identity_is_elyra_contract_and_look(self):
        for query in ("gloves identity", "gloves",
                      "Elyra black cloth gloves gold trim identity"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("121-"), (query, tops))
            self.assertTrue(any(p.startswith("146-") for p in tops[1]),
                            (query, tops))

    def test_flask_healing_96_then_item_or_numbers(self):
        for query in ("flask healing", "flask",
                      "healing flask charges refill",
                      "how many flask charges before sanctuary"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("96-"), (query, tops))
            self.assertTrue(tops[1][0].startswith("71-"), (query, tops))
        tops = top("flask heal amount tuning", 2)
        self.assertTrue(tops[0][0].startswith("96-"), tops)
        self.assertTrue(tops[1][0].startswith("48-"), tops)

    def test_fast_travel_synonyms(self):
        for query in ("fast travel", "fast travel between sanctuaries",
                      "warp to sanctuary", "teleport to town",
                      "travel quickly back to town"):
            self.assert_top(query, "46-")
        # Bare teleport cheat stays dev-tools scope, not fast travel.
        self.assert_top("teleport cheat", "84-")

    def test_dmg_stage_namespace_vs_numeric_damage(self):
        # DMG<n> = Elyra damage stage (121/31), never damage numbers.
        for query in ("DMG damage", "DMG", "DMG3 gloves torn",
                      "damage state", "damage overlay frames"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("121-"), (query, tops))
            self.assertTrue(any(p.startswith("146-") for p in tops[1]),
                            (query, tops))
        self.assert_top("dmg numbers", "106-")
        self.assert_top("damage numbers", "106-")
        self.assert_top("DMG formula tuning", "48-")
        self.assert_top("how much DMG does sword do", "48-")

    def test_residency_phrasings(self):
        for query in ("residency", "asset residency streaming budget",
                      "keep textures resident in memory",
                      "texture residency memory"):
            self.assert_top(query, "113-")
        # Town residents are people (47), not memory residency.
        self.assert_top("town residents schedule", "47-")

    def test_cooking_phrasings(self):
        for query in ("cooking", "cooking system",
                      "cook a meal at hearth", "cooking recipes buffs",
                      "recipe for soup"):
            self.assert_top(query, "78-")
        # Bare recipes stay with crafting when crafting is the intent.
        self.assert_top("crafting recipes", "93-")


class FenceTests(unittest.TestCase):
    def test_desktop_wasd_fenced(self):
        for query in ("desktop WASD controls", "gamepad support",
                      "keyboard controls", "ultrawide desktop port"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("mobile-only Android", msg)
            self.assertIn("NOT routed", msg)
        code, out = run(["desktop", "WASD", "controls"])
        self.assertEqual(code, 0)
        self.assertIn("FENCE", out)
        self.assertNotIn("READ FIRST", out)

    def test_excluded_topics_fenced(self):
        for query in ("localization", "marketing", "monetization"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("NOT routed", msg)

    def test_banned_tool_query(self):
        kind, msg = finder._fence("use pixel snapper to clean sprites")
        self.assertEqual(kind, "banned")
        self.assertIn("BANNED", msg)
        self.assertIn("Unfaker", msg)
        code, out = run(["pixel", "snapper", "cleanup"])
        self.assertEqual(code, 0)
        self.assertIn("BANNED", out)
        self.assertNotIn("READ FIRST", out)

    def test_synonym_fences(self):
        for query in ("translate dialogue", "add IAP", "ads",
                      "Steam release", "Windows port", "PC version",
                      "controller support", "gamepad"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("NOT routed", msg, query)
        self.assertIsNone(finder._fence("character controller physics"))
        kind, _ = finder._fence("snapper cleanup")
        self.assertEqual(kind, "banned")

    def test_colour_fences_and_warnings(self):
        # Blue/navy use is allowed (PB-D4, 2026-12-28): never fenced.
        for query in ("navy UI palette", "blue outfit",
                      "add navy to the palette", "blue chest core"):
            self.assertIsNone(finder._fence(query), query)
        # Purple telegraphs stay fenced (PB-D5).
        kind, msg = finder._fence("purple telegraph")
        self.assertEqual(kind, "violation")
        self.assertIsNone(finder._fence("remove navy from UI"))
        self.assertTrue(any("blue/navy is allowed" in w
                            for w in finder._warnings("remove navy from UI")))
        self.assertTrue(any("3D Elyra" in w
                            for w in finder._warnings("3D Elyra model")))
        code, out = run(["navy", "UI", "palette"])
        self.assertEqual(code, 0)
        self.assertNotIn("FENCE", out)
        self.assertIn("READ FIRST", out)

    def test_navy_removal_phrasings_route_with_warning(self):
        # Removal/audit intent is fix work: routed, never fenced.
        for query in ("navy removal", "removing navy from palette",
                      "get rid of the navy blue palette",
                      "strip navy colour", "purge blue from UI",
                      "eliminate navy", "check for navy in sprite",
                      "remove blue tint"):
            self.assertIsNone(finder._fence(query), query)
            self.assertTrue(finder._warnings(query), query)
        # Colour-law owner 30 first; UI context routes to 16 first.
        self.assertTrue(top("navy removal", 1)[0][0].startswith("30-"))
        self.assertTrue(top("remove navy from UI", 1)[0][0]
                        .startswith("16-"))
        code, out = run(["navy", "removal"])
        self.assertEqual(code, 0)
        self.assertIn("READ FIRST", out)
        self.assertIn("WARNING", out)
        # Asking to use the colour routes too (blue allowed, PB-D4).
        for query in ("navy UI palette", "blue outfit",
                      "add navy to the palette"):
            self.assertIsNone(finder._fence(query), query)

    def test_snapper_and_wasd_realistic_phrasings_fenced(self):
        for query in ("Pixel Snapper", "pixel-snapper cleanup",
                      "use Pixel Snapper to clean sprite"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "banned", query)
            self.assertIn("Unfaker", msg, query)
        for query in ("desktop WASD", "add WASD movement",
                      "keyboard and mouse controls"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("mobile-only Android", msg, query)

    def test_grep_line_truncation_announced(self):
        code, out = run(["--grep", "the"])
        self.assertIn("truncated: showing 40 of", out)
        self.assertIn("[line truncated]", out)

    def test_playbook_meta_routes_to_scout(self):
        # Cycle 10 usability: meta words must not land on in-game
        # subjects (105 chapter card, 66 state matrix, 115 update).
        for query in ("summary card for long playbook",
                      "update README index counts",
                      "role coverage matrix audit",
                      "playbook index hygiene"):
            self.assertTrue(
                top(query, 1)[0][0].startswith("roles/17-"),
                (query, top(query, 2)))

    def test_empty_query(self):
        code, out = run([""])
        self.assertEqual(code, 2)
        self.assertIn("empty query", out)

    def test_grep_respects_fences(self):
        code, out = run(["--grep", "pixel snapper"])
        self.assertEqual(code, 0)
        self.assertIn("BANNED", out)
        self.assertNotIn("READ FIRST", out)  # fence only, no command lines
        code, out = run(["--grep", "localization"])
        self.assertIn("FENCE", out)
        code, out = run(["--grep", "desktop"])
        self.assertIn("dead scope", out)

    def test_grep_never_returns_snapper_commands(self):
        code, out = run(["--grep", "snapper"])
        for line in out.splitlines():
            if "snapper" in line.lower():
                self.assertRegex(line.lower(),
                                 r"banned|do not|never|not use|strike|delete")


class KeyframeIdleBlockerRoutingTests(unittest.TestCase):
    """Keyframe Approval / Idle B daggers / BLOCKER-NOTE routing.

    Before this cycle all three landed on animation (05), combat
    (07) or patch notes (27): "keyframe" was only a 05 keyword,
    "idle"/"dagger" had no weapon-layer intent, and "note" meant
    patch notes. Owners: keyframe approval = 121 §0A canonical,
    then 126 review, then 120 §1A production; Idle B held daggers
    = 123 Idle-B exception; BLOCKER vs NOTE severity = 126 §5.
    """

    def assert_chain(self, query, prefixes):
        tops = top(query, len(prefixes))
        self.assertEqual(len(tops), len(prefixes), (query, tops))
        for primaries, prefix in zip(tops, prefixes):
            self.assertTrue(primaries[0].startswith(prefix),
                            (query, tops))

    def test_keyframe_approval_121_126_120(self):
        for query in ("keyframe approval",
                      "keyframe approval workflow",
                      "approve the keyframe", "locked keyframe",
                      "keyframe replacement",
                      "Tier 1 keyframe approval", "Elyra keyframe",
                      "keyframe packet"):
            self.assert_chain(query, ["121-", "126-", "120-"])
        # Approval packet alone is the 126 §6 packet, still 126.
        self.assert_chain("approval packet", ["126-"])

    def test_idle_b_daggers_123_121_120(self):
        for query in ("Idle B daggers", "Idle B held daggers",
                      "idle b grip", "idle b weapon layer",
                      "idle a weapon hidden", "idle c weapon empty",
                      "floating crystals idle",
                      "idle floating crystals", "ready stance"):
            self.assert_chain(query, ["123-", "121-", "120-"])
        # Bare Idle B is the keyframe/ready stance: contract leads.
        self.assert_chain("idle b", ["121-", "123-", "120-"])

    def test_blocker_note_126_121_120(self):
        for query in ("BLOCKER NOTE", "BLOCKER vs NOTE",
                      "blocker severity", "NOTE severity",
                      "validator WARN NOTE", "zero BLOCKER",
                      "standing BLOCKER escalation", "waive BLOCKER",
                      "Tier 2 BLOCKER NOTE", "Tier 2 conformance"):
            self.assert_chain(query, ["126-", "121-", "120-"])

    def test_negative_controls_keep_their_owners(self):
        # Animation keyframing / idle motion stay on 144/145.
        for query in ("animation keyframe",
                      "keyframe animation timing",
                      "keyframe principles", "idle animation"):
            self.assert_chain(query, ["144-"])
        # Patch/release notes and bare note stay off 126.
        self.assert_chain("patch notes", ["27-"])
        self.assert_chain("note", ["27-"])
        self.assertFalse(top("release notes", 1)[0][0]
                         .startswith("126-"))
        # Combat dagger design stays 07; weapon layer stays 123.
        self.assert_chain("dual daggers combat", ["07-"])
        self.assert_chain("weapon layer daggers", ["123-"])


class AuditLaneETests(unittest.TestCase):
    """Lane E audit 2026-12-28: routes/index/fences/sanctuary/Ch1 kit."""

    def assert_top(self, query, prefix):
        tops = top(query, 1)
        self.assertTrue(tops and tops[0][0].startswith(prefix),
                        (query, tops))

    def test_166_routes_resolve_and_cover_all_topics(self):
        self.assertEqual(len(finder.ROUTES), 166)
        labels = [r[0] for r in finder.ROUTES]
        self.assertEqual(len(labels), len(set(labels)))
        for label, _kw, primary, also, roles in finder.ROUTES:
            self.assertTrue(primary, label)
            for f in primary + also + roles:
                self.assertTrue((ROOT / f).is_file(), (label, f))
        topics = {p.name for p in ROOT.glob("[0-9]*.md")}
        self.assertEqual(len(topics), 152)
        primaries = {f for r in finder.ROUTES for f in r[2]}
        self.assertEqual(topics - primaries, set())

    def test_readme_index_matches_152_topics(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("**152 topics**", readme)
        self.assertIn("**166 finder routes**", readme)
        rows = re.findall(
            r"^\| (\d+|—|tools/|roles/) \| \[([^\]]+)\]\(([^)]+)\) \|"
            r" (.+?) \|$", readme, re.M)
        for _num, text, link, _title in rows:
            self.assertEqual(text, link)
            self.assertTrue((ROOT / link).is_file(), link)
        topic_rows = [r for r in rows if r[0].isdigit()]
        self.assertEqual(len(topic_rows), 152)
        self.assertEqual({r[2] for r in topic_rows},
                         {p.name for p in ROOT.glob("[0-9]*.md")})
        for num, _text, link, title in topic_rows:
            self.assertTrue(link.startswith(num + "-"), (num, link))
            h1 = next(line[2:].strip() for line in
                      (ROOT / link).read_text(encoding="utf-8",
                                              errors="ignore")
                      .splitlines() if line.startswith("# "))
            # Index drops the "NN — " prefix and trailing " (Eclipsia)".
            h1 = re.sub(r"^\d+ — ", "", h1)
            h1 = re.sub(r" \(Eclipsia\)$", "", h1)
            self.assertEqual(title, h1, link)

    def test_tools_index_matches_28_tool_files(self):
        tools = {p.name for p in (ROOT / "tools").glob("*.md")}
        tools.discard("README.md")
        self.assertEqual(len(tools), 28)
        index = (ROOT / "tools" / "README.md").read_text(encoding="utf-8")
        self.assertIn("28 tool files", index)
        rows = re.findall(r"^\| \[([^\]]+)\]\(([^)]+)\) \|$",
                          index, re.M)
        self.assertEqual({link for _text, link in rows}, tools)

    def test_router_in_sync_with_routes(self):
        router = (ROOT / "ROUTER.md").read_text(encoding="utf-8")
        self.assertEqual(finder.render_router(router), router)
        rows = [line for line in router.splitlines()
                if line.startswith("| ")
                and not line.startswith("| If your task")]
        self.assertEqual(len(rows), 166)

    def test_sanctuary_phrasings(self):
        for query in ("sanctuary", "sanctuary system",
                      "activate the sanctuary",
                      "sanctuary safety radius",
                      "chapter 1 sanctuary",
                      "cleanse ledger sanctuary"):
            self.assert_top(query, "95-")
        # Specific intents keep their owners, 95 second.
        for query, first in (("heal at sanctuary", "96-"),
                             ("sanctuary respawn", "92-"),
                             ("sanctuary spacing", "21-"),
                             ("sanctuary fast travel", "46-"),
                             ("save at sanctuary", "20-")):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith(first), (query, tops))
            self.assertTrue(tops[1][0].startswith("95-"), (query, tops))
        self.assert_top("sanctuary hearth cooking", "78-")
        self.assert_top("warp to sanctuary", "46-")

    def test_pb_d4_blue_allowed_and_routed(self):
        for query in ("PB-D4", "PB-D5", "blue chest core",
                      "glowing blue chest core", "navy outfit"):
            self.assertIsNone(finder._fence(query), query)
            self.assert_top(query, "30-")
        # Blue telegraph: not fenced (PB-D4), but RED lock warned.
        self.assertIsNone(finder._fence("blue telegraph"))
        self.assertTrue(any("telegraphs are RED" in w
                            for w in finder._warnings("blue telegraph")))
        self.assert_top("blue telegraph", "07-")
        # Purple crystal/shard: warned (white lock), never fenced.
        for query in ("purple crystal", "purple shards"):
            self.assertIsNone(finder._fence(query), query)
            self.assertTrue(any("WHITE" in w
                                for w in finder._warnings(query)), query)

    def test_ch1_kit_queries(self):
        for query in ("chapter 1 kit", "Ch1 kit", "town kit",
                      "chapter 1 starter kit", "Briarford kit",
                      "modular building kit", "house kit"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("69-"), (query, tops))
            self.assertTrue(tops[1][0].startswith("03-"), (query, tops))
        self.assert_top("chapter 1 town", "06-")
        self.assert_top("chapter 1 combat", "07-")
        # Character/identity kits are not the building kit.
        self.assertFalse(top("identity kit clone", 1)[0][0]
                         .startswith("69-"))
        self.assertFalse(top("character kit", 1)[0][0].startswith("69-"))

    def test_platform_dead_scope_variants(self):
        for query in ("ios port", "iphone version", "ipad build",
                      "mouse", "mouse support", "arrow keys movement"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("mobile-only Android", msg, query)
        # Touch joystick is in-scope UI, not dead scope.
        self.assertIsNone(finder._fence("touch joystick"))
        self.assert_top("touch joystick", "16-")

    def test_gitleaks_secret_scan_not_collectibles(self):
        # Cycle 26: credential-secrets queries must not land on
        # 80-secrets-collectibles; gitleaks tool route first, 38 second.
        for query in ("gitleaks", "gitleaks secret scan before push",
                      "secret scan", "scan for leaked credentials",
                      # Cycle 29 (seed 29): history/staged phrasings
                      # also landed on 80 before the intent fix.
                      "secret committed git history",
                      "pre-commit staged secret check",
                      "password in git history",
                      "rotate leaked token",
                      # Cycle 30 (seed 30): API/private-key, exposed/
                      # scanning, token-leak, hardcoded and successor
                      # phrasings landed on 97/80/74 or unrouted.
                      "leaked API key",
                      "api key committed",
                      "private key committed",
                      "exposed secret in repo",
                      "secret in commit",
                      "secret scanning",
                      "token leak",
                      "hardcoded password",
                      "betterleaks",
                      # Cycle 31 (seed 31): env/service-account/
                      # signing-key/detection phrasings landed on
                      # git-lfs/82/40/97/80 or unrouted.
                      "secret in env file",
                      "env file committed",
                      "service account json committed",
                      "password in code",
                      "detect secrets in code",
                      "secret detection",
                      "check for secrets",
                      "signing key leaked",
                      "ssh key committed",
                      "check repo for leaked keys",
                      "gitleaksignore fingerprint",
                      "export preset credentials committed"):
            tops = top(query, 2)
            self.assertEqual(tops[0][0], "tools/gitleaks.md", (query, tops))
            self.assertTrue(tops[1][0].startswith("38-"), (query, tops))
        # In-game secrets still route to 80.
        self.assert_top("hidden secrets collectibles", "80-")
        self.assert_top("secret area hidden chest", "80-")
        # Cycle 30 negative controls: in-game key / token-economy
        # phrasings must not be captured by the credential intent.
        self.assert_top("locked door key", "97-")
        self.assert_top("secret key door", "97-")
        self.assert_top("token economy lean briefs", "74-")
        # Cycle 31 negative controls: in-game secret hunting and
        # vendor/service phrasing stay out of the credential intent.
        self.assert_top("check for hidden secrets", "80-")
        self.assert_top("hidden secret area", "80-")

    def test_design_roadmap_role_routes_10_not_texture(self):
        # Cycle 31 (seed 31, role 02 sampled): role 02's title
        # phrasing landed on 04 texture ("design" keyword).
        for query in ("design roadmap role", "design roadmap owner",
                      "roadmap role"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("10-"), (query, tops))
            self.assertTrue(tops[1][0].startswith("09-"), (query, tops))

    def test_agents_game_making_orchestration_routes_39(self):
        # Cycle 27 (seed 27, role 16 sampled): role 16's title phrasing
        # must land on 39 + role 16, not research 44 / map-making 06.
        for query in ("ai agents making games",
                      "agents game making orchestration"):
            self.assert_top(query, "39-")

    def test_cycle37_icon_and_role06_title_phrasings(self):
        # Cycle 37 (seed 37): 51 sampled — its title phrasing landed
        # on research 44/map 06; role 06 sampled — its title landed
        # on 32 (roles 03/13), not a role-06 route.
        for query in ("icon making game ui", "make game ui icons",
                      "icon ui"):
            tops = top(query, 2)
            self.assertTrue(tops[0][0].startswith("51-"), (query, tops))
            self.assertTrue(tops[1][0].startswith("16-"), (query, tops))
        for query in ("prop environment art", "environment art role",
                      "role 06 prop art"):
            tops = top(query, 1)
            self.assertTrue(tops[0][0].startswith("03-"), (query, tops))
        # Gitleaks phrasings re-probed cycle 37 stay on tools/gitleaks.
        for query in ("gitleaks dir scan workflows",
                      "scan workflows for secrets",
                      "pre-push secret gate",
                      "check for leaked credentials"):
            self.assert_top(query, "tools/gitleaks.md")

    def test_studio_knowledge_handoffs_129_first(self):
        # mr-mak adoption (129): handoff files, asset SHA manifest,
        # portable skills and the context/knowledge/processes index
        # are 129's subject, not 74 (context economy), 41 (asset
        # pipeline), 49 (in-game skills) or Scout index hygiene.
        for query in ("handoff files", "handoff file",
                      "asset SHA manifest", "SHA manifest for assets",
                      "portable skills", "portable skill",
                      "context knowledge processes index",
                      "context/knowledge/processes index",
                      "studio knowledge handoffs portable skills"):
            self.assert_top(query, "129-")

    def test_two_muse_studio_137_first(self):
        # Two-Muse studio (137): lane split, claim board, cross-Muse
        # handoff/QC assignment. Generic handoff files stay 129 (above)
        # and freshness stays 136; only the inter-Muse contract is 137.
        for query in ("two muse studio", "claim board",
                      "cross-muse QC", "lane split two muses"):
            self.assert_top(query, "137-")

    def test_ledger_namespace(self):
        # Bare D<n> = studio LEDGER queue, not a playbook lock.
        self.assert_top("ledger D4", "39-")
        self.assert_top("studio ledger", "39-")


if __name__ == "__main__":
    unittest.main()
