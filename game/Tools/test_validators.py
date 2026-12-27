"""Negative tests: each validator must FAIL on deliberately broken data.

Run: python3 -m unittest test_validators -v   (from this directory)
"""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import validate_camera
import validate_ch1_art256
import validate_collision_sorting
import validate_combat
import validate_greybox
import production256_scan as scan256
from validator_common import csharp_balance, load_data


class ValidatorNegativeTests(unittest.TestCase):
    def setUp(self):
        self.data = load_data()

    def test_shipped_data_passes_everything(self):
        for module in (validate_greybox, validate_collision_sorting,
                       validate_camera, validate_combat):
            self.assertTrue(module.validate(copy.deepcopy(self.data)).ok,
                            module.__name__)

    def test_soft_lock_grant_behind_own_gate_fails(self):
        data = copy.deepcopy(self.data)
        # Move the Dawnbrand grant into the clearing, behind its own gate.
        for node in data["nodes"]:
            if node["id"] == "sanctuary":
                node["grants"] = []
            if node["id"] == "clearing":
                node["grants"] = ["dawnbrand_resonance"]
        self.assertFalse(validate_greybox.validate(data).ok)

    def test_walled_off_route_fails(self):
        data = copy.deepcopy(self.data)
        rows = [list(r) for r in data["grid"]["rows"]]
        for y in range(data["grid"]["height"]):  # wall across the south road
            rows[y][20] = "#"
        data["grid"]["rows"] = ["".join(r) for r in rows]
        self.assertFalse(validate_greybox.validate(data).ok)

    def test_blocker_on_critical_path_fails(self):
        data = copy.deepcopy(self.data)
        wagon = next(p for p in data["props"] if p["id"] == "wagon_south")
        wagon["at"] = [24.5, 28.5]  # parked on the path centreline
        self.assertFalse(validate_collision_sorting.validate(data).ok)

    def test_telegraph_band_below_floor_fails(self):
        data = copy.deepcopy(self.data)
        data["depth_bands"] = ["telegraph", "floor", "decal", "ysorted",
                               "vfx", "floating_text", "ui"]
        self.assertFalse(validate_collision_sorting.validate(data).ok)

    def test_oversized_half_view_fails_landmark_or_clamp(self):
        data = copy.deepcopy(self.data)
        # A view taller than the level can never satisfy clamp-inside.
        data["metrics"]["camera"]["half_view_u"] = [9.0, 40.0]
        self.assertFalse(validate_camera.validate(data).ok)

    def test_unfair_telegraph_fails(self):
        data = copy.deepcopy(self.data)
        boss = next(e for e in data["combat"]["enemies"] if e["tier"] == "boss")
        boss["attacks"][0]["windup_s"] = 0.40  # slam too fast to run out of
        boss["attacks"][0]["big"] = False
        self.assertFalse(validate_combat.validate(data).ok)

    def test_ttk_out_of_band_fails(self):
        data = copy.deepcopy(self.data)
        boss = next(e for e in data["combat"]["enemies"] if e["tier"] == "boss")
        boss["hp"] = 20000
        self.assertFalse(validate_combat.validate(data).ok)

    def test_encounter_cap_breach_fails(self):
        data = copy.deepcopy(self.data)
        data["encounters"][1]["simultaneous_telegraphs"] = 5
        self.assertFalse(validate_combat.validate(data).ok)


class CSharpBalanceTests(unittest.TestCase):
    """QC-09: braces in strings/comments/chars must not false-fail, and
    genuinely unbalanced code must still fail (mutation check)."""

    def test_braces_in_literals_and_comments_ignored(self):
        src = (
            'class A { string s = "}{("; char c = \'{\'; // caller\'s }\n'
            '  string url = "http://x/{y}"; /* } ( */ string v = @"a""}";\n'
            '  string i = $"hp {Hp} }}"; }'
        )
        self.assertEqual(csharp_balance(src), (0, 0, 0))

    def test_unbalanced_code_fails(self):
        self.assertNotEqual(csharp_balance("class A { void M() { }"), (0, 0, 0))
        self.assertNotEqual(csharp_balance("class A { int[] a = new int[2; }"),
                            (0, 0, 0))


class Production256ScanTests(unittest.TestCase):
    """Mutation/negative proof for the Production256/cast256 scan:
    each deliberately broken input must FAIL, the intact one pass.
    (The pre-fix scans were blind to cast256 sheets, accepted the
    superseded Elyra v3 as integrated, false-failed the Env256
    folder reuse, and OOM-killed on 28M-px sheets. Single-tree
    since A3-1 2026-12-27: Resources-only, a resurrected
    Presentation pair copy must FAIL stale.)"""

    GOOD = {"name": "CHAR_Test_Sheet_256", "category": "cast256-candidate",
            "canvas_px": [3584, 6144], "cell_px": [512, 768],
            "rows_top_to_bottom": list(scan256.EXPECTED_DIRS),
            "cols_left_to_right": ["idle0", "idle1", "walk0", "walk1",
                                   "walk2", "walk3", "act"]}

    def test_good_cast256_geometry_passes(self):
        self.assertEqual(scan256.sheet_geometry_fails(
            dict(self.GOOD), (3584, 6144)), [])

    def test_swapped_direction_rows_fail(self):
        bad = dict(self.GOOD)
        bad["rows_top_to_bottom"] = ["SE", "S", "E", "NE",
                                     "N", "NW", "W", "SW"]
        self.assertTrue(scan256.sheet_geometry_fails(
            bad, (3584, 6144)))

    def test_canvas_cell_mismatch_fails(self):
        # 8 cols declared in code/manifest but canvas holds 7.
        bad = dict(self.GOOD)
        bad["cols_left_to_right"] = self.GOOD["cols_left_to_right"] + ["x"]
        self.assertTrue(scan256.sheet_geometry_fails(
            bad, (3584, 6144)))
        # Resources size disagrees with manifest canvas.
        self.assertTrue(scan256.sheet_geometry_fails(
            dict(self.GOOD), (3072, 6144)))
        # Missing sole Resources copy.
        self.assertTrue(scan256.sheet_geometry_fails(
            dict(self.GOOD), None))

    def test_wrong_cast_cell_and_tile_canvas_fail(self):
        bad = dict(self.GOOD, cell_px=[256, 384],
                   canvas_px=[1792, 3072])
        self.assertTrue(scan256.sheet_geometry_fails(
            bad, (1792, 3072)))
        tile = {"name": "TIL_Test_256", "category": "tile",
                "canvas_px": [256, 128]}
        self.assertTrue(scan256.sheet_geometry_fails(
            tile, (256, 128)))

    def test_runtime_character_parse_sheet_vs_legacy(self):
        text = ('{ "cast_nia", new CharSpec { Sheet = "CHAR_Nia_Sheet_256",'
                ' Cols = 7, DeclaredH = 1.125f } },\n'
                '{ "enemy_rusher", new CharSpec { Sheet = '
                '"CHAR_EnemyRusher_Sheet_256", FxSheet = '
                '"VFX_EnemyRusherFx_Sheet_256", Cols = 9 } },\n'
                '{ "cast_vey", new CharSpec { File = "vey_hd" } },')
        chars = scan256.parse_runtime_characters(text)
        self.assertEqual(chars["cast_nia"]["cols"], 7)
        self.assertEqual(chars["enemy_rusher"]["fx_sheet"],
                         "VFX_EnemyRusherFx_Sheet_256")
        self.assertEqual(chars["cast_vey"]["legacy_file"], "vey_hd")
        self.assertIsNone(chars["cast_vey"]["sheet"])

    def test_rejected_environment_folder_rule(self):
        meta256 = "spritePixelsToUnits: 256\nfilterMode: 0"
        # Legitimate Env256 reuse passes...
        self.assertEqual(scan256.rejected_environment_fails(
            {"ENV_Env256BannerNavyRedCross": meta256}), [])
        # ...a returning rejected PPU48 file fails...
        self.assertTrue(scan256.rejected_environment_fails(
            {"tile_grass_a": "spritePixelsToUnits: 48"}))
        # ...and an Env256-named impostor at PPU48 fails.
        self.assertTrue(scan256.rejected_environment_fails(
            {"ENV_Env256Fake": "spritePixelsToUnits: 48"}))
        self.assertTrue(scan256.rejected_environment_fails(
            {"ENV_Env256NoMeta": None}))

    def test_streaming_stats_counts_exactly(self):
        from PIL import Image
        im = Image.new("RGBA", (4, 2))
        im.putdata([
            (255, 0, 255, 255),    # magenta predicate
            (150, 40, 200, 255),   # vivid purple (+ magenta)
            (10, 20, 30, 128),     # semi-alpha
            (10, 20, 30, 0),       # transparent
            (255, 0, 0, 255),      # bright red predicate
            (240, 240, 240, 255),  # clean opaque
            (0, 0, 0, 255),
            (0, 0, 0, 255),
        ])
        s = validate_ch1_art256.stats(im, chunk_rows=1)
        self.assertEqual(s["opaque_px"], 6)
        self.assertEqual(s["semi_alpha"], 1)
        self.assertEqual(s["colours"], 5)
        self.assertGreater(s["magenta_pct"], validate_ch1_art256.MAGENTA_MAX_PCT)
        self.assertGreater(s["vivid_purple_pct"],
                           validate_ch1_art256.VIVID_PURPLE_MAX_PCT)
        self.assertGreater(s["bright_red_pct"],
                           validate_ch1_art256.BRIGHT_RED_MAX_PCT)
        clean = Image.new("RGBA", (8, 8), (240, 240, 240, 255))
        s2 = validate_ch1_art256.stats(clean)
        self.assertEqual((s2["semi_alpha"], s2["magenta_pct"],
                          s2["vivid_purple_pct"], s2["bright_red_pct"]),
                         (0, 0.0, 0.0, 0.0))

    def test_empty_body_cell_fails(self):
        from PIL import Image
        entry = {"name": "CHAR_Test_Sheet_256", "cell_px": [4, 4],
                 "rows_top_to_bottom": ["S", "SE"],
                 "cols_left_to_right": ["idle0", "idle1"]}
        im = Image.new("RGBA", (8, 8), (200, 200, 200, 255))
        self.assertEqual(validate_ch1_art256.empty_body_cells(im, entry), [])
        # Blank the SE/idle1 cell: a missing direction frame.
        for y in range(4, 8):
            for x in range(4, 8):
                im.putpixel((x, y), (0, 0, 0, 0))
        self.assertEqual(validate_ch1_art256.empty_body_cells(im, entry),
                         [("SE", "idle1")])
        # VFX layers are exempt (idle FX may be empty).
        vfx = dict(entry, name="VFX_TestFx_Sheet_256")
        self.assertEqual(validate_ch1_art256.empty_body_cells(im, vfx), [])

    def test_unregistered_runtime_sheet_fails_scan(self):
        """End-to-end on a synthetic tree: a runtime-wired sheet
        missing from manifest_256.json must FAIL the scan (the
        Elyra/CRY registry gap), registering it must clear it, and
        a resurrected Presentation pair copy must FAIL stale
        (Resources-only single tree, A3-1)."""
        import json
        import tempfile
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            pres = root / scan256.STALE_PRES_REL
            res = root / scan256.RES_REL
            res.mkdir(parents=True)
            (root / "Assets/Gameplay").mkdir(parents=True)
            (root / "Assets/Presentation").mkdir(parents=True, exist_ok=True)
            meta = "\n".join(scan256.META_NEEDLES)
            entry = {"name": "CHAR_Test_Sheet_256",
                     "category": "cast256-candidate",
                     "canvas_px": [512, 6144], "cell_px": [512, 768],
                     "rows_top_to_bottom": list(scan256.EXPECTED_DIRS),
                     "cols_left_to_right": ["idle0"],
                     "status": "candidate",
                     "resources_key": "Production256/CHAR_Test_Sheet_256"}
            Image.new("RGBA", (512, 6144),
                      (200, 200, 200, 255)).save(
                          res / "CHAR_Test_Sheet_256.png")
            (res / "CHAR_Test_Sheet_256.png.meta").write_text(meta)
            (root / "Assets/Gameplay/ProductionArt.cs").write_text(
                '{ "cast_test", new CharSpec { Sheet = '
                '"CHAR_Test_Sheet_256", Cols = 1 } }')
            (root / "Assets/Presentation/ElyraSprite.cs").write_text("")
            manifest = {"status": "candidate", "ppu": 256, "assets": []}
            (res / scan256.MANIFEST_NAME).write_text(json.dumps(manifest))
            result = scan256.scan(root)
            self.assertTrue(any("NOT registered" in f
                                for f in result["fails"]), result["fails"])
            manifest["assets"] = [entry]
            (res / scan256.MANIFEST_NAME).write_text(json.dumps(manifest))
            result = scan256.scan(root)
            self.assertEqual(result["fails"], [])
            # Mutation: resurrecting the deleted Presentation pair
            # copy is a stale-copy FAIL, never a required pair.
            pres.mkdir(parents=True)
            Image.new("RGBA", (512, 6144),
                      (200, 200, 200, 255)).save(
                          pres / "CHAR_Test_Sheet_256.png")
            result = scan256.scan(root)
            self.assertTrue(any("stale copy" in f
                                for f in result["fails"]), result["fails"])


if __name__ == "__main__":
    unittest.main()
