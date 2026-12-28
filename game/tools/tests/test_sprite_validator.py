#!/usr/bin/env python3
"""Tests for game/tools/sprite_validator.py (CAST8-07, maker lane).

Synthetic fixtures only -- no repo assets are read or written.
Run: python3 -m unittest game.tools.tests.test_sprite_validator
 or: python3 game/tools/tests/test_sprite_validator.py
Independent QC owed; maker tests are not QC.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import sprite_validator as sv  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

VALIDATOR = os.path.join(os.path.dirname(__file__), "..",
                         "sprite_validator.py")


def good_master():
    """512x768 D23 master: good_cell geometry scaled x2,
    feet bbox bottom = 736 (= 2*368 pivot)."""
    return good_cell().resize((512, 768), Image.NEAREST)


def good_cell(colour=(240, 240, 240, 255)):
    """256x384 cell, body bottom exactly on feet baseline 368."""
    im = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([88, 68, 167, 367], fill=colour)          # white body
    d.rectangle([88, 68, 167, 167], fill=(120, 40, 180, 255))  # purple
    d.rectangle([118, 200, 137, 239], fill=(200, 30, 30, 255))  # red
    return im


class PerFrameChecks(unittest.TestCase):
    def check(self, im, tier="elyra", size=(256, 384), state=None):
        return sv.check_image(im, "fixture", tier, size, state=state)

    def test_good_elyra_cell_passes(self):
        r = self.check(good_cell())
        self.assertEqual(r["status"], "PASS", r)
        self.assertEqual(r["metrics"]["bbox_bottom"], 368)
        self.assertEqual(r["metrics"]["feet_baseline"], 368.0)
        for colour in ("white", "purple", "red"):
            self.assertGreater(r["metrics"][colour], 20)
        self.assertEqual(r["metrics"]["navy"], 0)

    def test_master_512x768_accepted_only_in_master_mode_d23(self):
        # D23: master authored 512x768 in 256x384 runtime cell.
        self.assertEqual(sv.MASTER_SIZE["elyra"], (512, 768))
        self.assertNotIn("boss", sv.MASTER_SIZE)
        self.assertNotIn("shard", sv.MASTER_SIZE)
        r = sv.check_image(good_master(), "m", "elyra",
                           (512, 768), master=True)
        self.assertEqual(r["status"], "PASS", r)
        self.assertTrue(r["metrics"]["master"])
        self.assertEqual(r["metrics"]["runtime_cell"], [256, 384])
        self.assertEqual(r["metrics"]["bbox_bottom"], 736)
        self.assertEqual(r["metrics"]["feet_baseline"], 736.0)
        # Without --master a 512 master is NOT a runtime cell.
        r = self.check(good_master())
        self.assertTrue(any("cell 512x768" in f and "--master" in f
                            for f in r["fails"]), r)
        # A 256 cell is not a master either.
        r = sv.check_image(good_cell(), "c", "elyra",
                           (512, 768), master=True)
        self.assertTrue(any("master 256x384" in f
                            for f in r["fails"]), r)

    def test_master_geometry_thresholds_scale_x2_d23(self):
        # Feet 16px above master pivot: WARN at master scale
        # (>8), would FAIL unscaled (>12). Shift body up 16.
        im = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        im.paste(good_master(), (0, -16))
        r = sv.check_image(im, "m", "elyra", (512, 768),
                           master=True)
        self.assertFalse(any("feet baseline" in f
                             for f in r["fails"]), r)
        self.assertTrue(any("feet baseline" in w
                            for w in r["warns"]), r)

    def test_wrong_cell_fails(self):
        r = self.check(Image.new("RGBA", (128, 192), (0, 0, 0, 0)))
        self.assertTrue(any("cell 128x192" in f for f in r["fails"]))

    def test_no_alpha_fails(self):
        r = self.check(Image.new("RGB", (256, 384), (10, 10, 10)))
        self.assertTrue(any("no alpha" in f for f in r["fails"]))

    def test_palette_trns_counts_as_alpha(self):
        im = good_cell().convert("P", palette=Image.ADAPTIVE, colors=16)
        im.info["transparency"] = bytes([0] + [255] * 255)
        r = self.check(im, tier="npc")
        self.assertFalse(any("no alpha" in f for f in r["fails"]), r)

    def test_semi_transparent_share_fails(self):
        im = good_cell()
        d = ImageDraw.Draw(im)
        d.rectangle([20, 68, 87, 367], fill=(200, 200, 200, 100))
        r = self.check(im, tier="npc")
        self.assertTrue(any("semi-transparent" in f for f in r["fails"]), r)

    def test_alpha_254_body_is_not_semi(self):
        # Palette-atlas body value: must not flag the whole body.
        im = good_cell()
        alpha = im.getchannel("A").point(lambda v: 254 if v else 0)
        im.putalpha(alpha)
        r = self.check(im, tier="npc")
        self.assertFalse(any("semi-transparent" in f for f in r["fails"]), r)

    def test_navy_blue_allowed_every_tier_d21_purple_not_navy(self):
        # D21: blue incl. navy allowed; counts are metrics only.
        navy = good_cell(colour=(16, 30, 74, 255))   # #101E4A, G > R
        for tier in ("elyra", "npc", "enemy"):
            r = self.check(navy, tier=tier)
            self.assertGreater(r["metrics"]["navy"], 0, (tier, r))
            self.assertFalse(any("NAVY" in f or "navy" in f or "blue" in f
                                 for f in r["fails"]), (tier, r))
            self.assertFalse(any("navy" in w or "blue" in w
                                 for w in r["warns"]), (tier, r))
        # Elyra blue chest-core mass: saturated blue, allowed.
        core = good_cell()
        ImageDraw.Draw(core).rectangle([120, 140, 131, 150],
                                       fill=(53, 182, 255, 255))
        r = self.check(core, tier="elyra")
        self.assertGreater(r["metrics"]["blue"], 100, r)
        self.assertFalse(any("blue" in f for f in r["fails"]), r)
        self.assertFalse(any("blue" in w for w in r["warns"]), r)
        purple = good_cell(colour=(61, 27, 107, 255))  # Elyra purple, R > G
        r = self.check(purple, tier="elyra")
        self.assertEqual(r["metrics"]["navy"], 0, r)
        self.assertFalse(any("NAVY" in f or "blue" in f
                             for f in r["fails"]), r)

    def test_feet_baseline_off_fails_and_shadow_ignored(self):
        im = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([88, 68, 167, 340], fill=(240, 240, 240, 255))
        r = self.check(im, tier="npc")
        self.assertTrue(any("feet baseline" in f for f in r["fails"]), r)
        # Faint baked shadow below the feet must not move the baseline.
        shadow = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).ellipse([58, 360, 197, 380],
                                       fill=(6, 5, 11, 80))
        im2 = Image.alpha_composite(shadow, good_cell())
        r2 = self.check(im2, tier="npc")
        self.assertEqual(r2["metrics"]["bbox_bottom"], 368)
        self.assertFalse(any("feet baseline" in f for f in r2["fails"]), r2)

    def test_edge_contact_fails(self):
        im = good_cell()
        ImageDraw.Draw(im).rectangle([0, 100, 30, 200],
                                     fill=(240, 240, 240, 255))
        r = self.check(im, tier="npc")
        self.assertTrue(any("edge contact" in f for f in r["fails"]), r)

    def test_death_fade_endpoint_warns_not_fails(self):
        im = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
        r = self.check(im, tier="enemy", state="death")
        self.assertEqual(r["status"], "WARN", r)
        r = self.check(im, tier="enemy", state="idle")
        self.assertEqual(r["status"], "FAIL", r)

    def test_shard_must_be_white_dominant(self):
        im = Image.new("RGBA", (64, 96), (0, 0, 0, 0))
        ImageDraw.Draw(im).rectangle([22, 10, 41, 85],
                                     fill=(120, 40, 180, 255))
        r = self.check(im, tier="shard", size=(64, 96))
        self.assertTrue(any("white-family" in f for f in r["fails"]), r)


class TresAndBatchChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = self.tmp.name
        # Minimal Godot project so res:// resolves.
        open(os.path.join(self.root, "project.godot"), "w").close()
        os.makedirs(os.path.join(self.root, "assets"))

    def write_atlas_tres(self, anims):
        """anims: {name: frames}; one atlas row per animation."""
        rows = len(anims)
        cols = max(anims.values())
        atlas = Image.new("RGBA", (256 * cols, 384 * rows), (0, 0, 0, 0))
        cell = good_cell()
        subs, anim_txt, n = [], [], 0
        for row, (name, frames) in enumerate(sorted(anims.items())):
            refs = []
            for col in range(frames):
                atlas.paste(cell, (256 * col, 384 * row))
                n += 1
                subs.append(
                    f'[sub_resource type="AtlasTexture" id="AT{n}"]\n'
                    f'atlas = ExtResource("1")\n'
                    f'region = Rect2({256 * col}, {384 * row}, 256, 384)\n')
                refs.append(f'{{"duration": 1.0, '
                            f'"texture": SubResource("AT{n}")}}')
            anim_txt.append(
                f'{{"frames": [{", ".join(refs)}], "loop": true, '
                f'"name": &"{name}", "speed": 6.0}}')
        atlas.save(os.path.join(self.root, "assets", "atlas.png"))
        tres = os.path.join(self.root, "assets", "set.tres")
        with open(tres, "w") as f:
            f.write('[gd_resource type="SpriteFrames" format=3]\n\n'
                    '[ext_resource type="Texture2D" '
                    'path="res://assets/atlas.png" id="1"]\n\n'
                    + "\n".join(subs)
                    + '\n[resource]\nanimations = ['
                    + ", ".join(anim_txt) + "]\n")
        return tres

    def enemy_anims(self, drop=()):
        anims = {}
        for state in ("idle", "walk", "attack", "hurt", "death"):
            for direction in sv.DIRS8:
                if (state, direction) not in drop:
                    anims[f"{state}_{direction}"] = 2
        return anims

    def test_complete_enemy_set_passes(self):
        tres = self.write_atlas_tres(self.enemy_anims())
        results, fails, warns, info = sv.check_tres(
            tres, "enemy", (256, 384), 8, True)
        self.assertEqual(fails, [])
        self.assertTrue(all(r["status"] == "PASS" for r in results),
                        [r for r in results if r["status"] != "PASS"][:2])
        self.assertEqual(len(results), 80)

    def test_missing_direction_and_state_fail(self):
        anims = self.enemy_anims(drop={("walk", "nw"), ("walk", "w"),
                                       ("walk", "sw")})
        del anims["attack_s"]
        for direction in sv.DIRS8:
            anims.pop(f"hurt_{direction}", None)
        tres = self.write_atlas_tres(anims)
        _, fails, _, _ = sv.check_tres(tres, "enemy", (256, 384), 8, True)
        self.assertTrue(any("'walk' directions missing" in f
                            for f in fails), fails)
        self.assertTrue(any("missing required state 'hurt'" in f
                            for f in fails), fails)

    def test_death_8dir_contract_cycle19(self):
        # No death exception any tier: runtime death_<dir> x8.
        self.assertNotIn("death", sv.DIR_EXCEPTIONS.get("elyra", {}))
        anims = {}
        for state in ("idle", "walk", "run", "attack_dual",
                      "hurt", "death"):
            for direction in sv.DIRS8:
                anims[f"{state}_{direction}"] = 2
        tres = self.write_atlas_tres(anims)
        _, fails, _, _ = sv.check_tres(
            tres, "elyra", (256, 384), 8, True)
        self.assertEqual(fails, [])
        # s-only Elyra death now fails missing 7 dirs.
        for direction in sv.DIRS8[1:]:
            del anims[f"death_{direction}"]
        tres = self.write_atlas_tres(anims)
        _, fails, _, _ = sv.check_tres(
            tres, "elyra", (256, 384), 8, True)
        self.assertTrue(any("'death' directions missing" in f
                            for f in fails), fails)

    def test_named_talk_front_arc_exception(self):
        anims = {}
        for state in ("idle", "walk"):
            for direction in sv.DIRS8:
                anims[f"{state}_{direction}"] = 2
        for direction in ("s", "se", "sw"):
            anims[f"talk_{direction}"] = 2
        tres = self.write_atlas_tres(anims)
        _, fails, _, _ = sv.check_tres(tres, "named", (256, 384), 8, True)
        self.assertEqual(fails, [])

    def test_partial_mode_skips_completeness(self):
        tres = self.write_atlas_tres({"idle_s": 2})
        _, fails, _, _ = sv.check_tres(tres, "enemy", (256, 384), 8, False)
        self.assertEqual(fails, [])

    def test_shard_manifest_count(self):
        # D24: idle = 0 floating crystals (ditched/paused);
        # non-idle count unchanged (weapon forms OPEN decision).
        self.assertEqual(sv.EXPECTED_IDLE_CRYSTALS, 0)
        good = {"idle_s_0": [],
                "walk_s_0": [{"i": j} for j in range(12)],
                "attack_dual_s_0": [{"i": j} for j in range(12)]}
        path = os.path.join(self.root, "shards.json")
        with open(path, "w") as f:
            json.dump(good, f)
        fails, info = sv.check_shard_manifest(path, 12)
        self.assertEqual(fails, [])
        self.assertEqual(info["frames"], 3)
        good["walk_s_0"] = good["walk_s_0"][:11]
        with open(path, "w") as f:
            json.dump(good, f)
        fails, _ = sv.check_shard_manifest(path, 12)
        self.assertTrue(any("shard count 11" in f for f in fails), fails)
        # Floating idle crystals (any count) are non-conforming.
        good["walk_s_0"] = [{"i": j} for j in range(12)]
        good["idle_s_0"] = [{"i": j} for j in range(6)]
        with open(path, "w") as f:
            json.dump(good, f)
        fails, _ = sv.check_shard_manifest(path, 12)
        self.assertTrue(any("idle" in f and "!= 0" in f
                            for f in fails), fails)

    def test_cli_master_mode_and_tres_rejected_d23(self):
        png = os.path.join(self.root, "elyra_idle_s.png")
        good_master().save(png)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--master", "--no-directions", png],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("master D23", out.stdout)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--no-directions", png],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        tres = self.write_atlas_tres({"idle_s": 1})
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--master", tres], capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "boss",
             "--master", "--no-directions", png],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)

    def test_cli_exit_codes_and_summary(self):
        tres = self.write_atlas_tres(self.enemy_anims())
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "enemy", "--summary",
             tres], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("PASS", out.stdout)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "enemy",
             os.path.join(self.root, "nope.png")],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 2)



class ElyraFinalCycle15Test(unittest.TestCase):
    """Cycle-15 lock (game gate mirror): 512x768 master / 256x384
    cell, shared 128 palette, no idle crystals, spine core back
    only, purple scarf/lining, no ear units. Maker tests, not QC."""

    FIXTURE_COLOURS = [(240, 240, 240), (120, 40, 180),
                       (200, 30, 30), (30, 80, 200)]

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        colours = self.FIXTURE_COLOURS + [(i, i, i) for i in range(124)]
        assert len(set(colours)) == 128
        self.palette_path = os.path.join(self.dir.name, "pal.json")
        with open(self.palette_path, "w") as fh:
            json.dump({"colours": ["#%02x%02x%02x" % c
                                   for c in colours]}, fh)
        self.palette = sv.load_palette(self.palette_path)

    def final(self, im, label="elyra_idle_s_00.png"):
        return sv.check_image(im, label, "elyra", (512, 768),
                              master=True, palette=self.palette,
                              max_colours=128, elyra_final=True)

    def test_lock_constants_and_tokens(self):
        self.assertEqual(sv.ELYRA_MASTER_SIZE, (512, 768))
        self.assertEqual(sv.ELYRA_RUNTIME_CELL, (256, 384))
        self.assertEqual(sv.ELYRA_PALETTE_COLOURS, 128)
        self.assertEqual(sv.EXPECTED_IDLE_CRYSTALS, 0)
        self.assertTrue(sv.has_ear_token("elyra_ear_unit_n.png"))
        self.assertFalse(sv.has_ear_token("elyra_heart_s.png"))
        self.assertEqual(sv.direction_of("elyra_idle_side_00.png"), "e")

    def test_final_front_master_passes(self):
        r = self.final(good_master())
        self.assertEqual(r["fails"], [], r)
        self.assertEqual(r["metrics"]["off_palette_px"], 0)

    def test_spine_core_back_only(self):
        im = good_master()
        ImageDraw.Draw(im).rectangle([240, 380, 270, 440],
                                     fill=(30, 80, 200, 255))
        r = self.final(im, "elyra_idle_s_00.png")
        self.assertTrue(any("blue core visible on front/side" in f
                            for f in r["fails"]), r)
        r = self.final(good_master(), "elyra_idle_n_00.png")
        self.assertTrue(any("spine core missing" in f
                            for f in r["fails"]), r)
        r = self.final(im, "elyra_idle_n_00.png")
        self.assertEqual(r["fails"], [], r)

    def test_purple_and_off_palette_and_cap(self):
        im = good_master()
        ImageDraw.Draw(im).rectangle([176, 136, 335, 335],
                                     fill=(240, 240, 240, 255))
        r = self.final(im)
        self.assertTrue(any("purple scarf/lining" in f
                            for f in r["fails"]), r)
        im = good_master()
        ImageDraw.Draw(im).rectangle([200, 400, 220, 420],
                                     fill=(1, 2, 3, 255))
        r = self.final(im)
        self.assertTrue(any("off-palette" in f for f in r["fails"]), r)
        r = sv.check_image(good_master(), "m", "elyra", (512, 768),
                           master=True, max_colours=2)
        self.assertTrue(any("colours used" in f for f in r["fails"]), r)

    def test_idle_detached_crystal_fails_halo_exempt(self):
        im = good_master()
        ImageDraw.Draw(im).rectangle([40, 200, 70, 260],
                                     fill=(240, 240, 240, 255))
        r = self.final(im, "elyra_idle_s_00.png")
        self.assertTrue(any("detached component" in f
                            for f in r["fails"]), r)
        r = self.final(im, "elyra_idle_halo_s_00.png")
        self.assertFalse(any("detached" in f for f in r["fails"]), r)

    def test_cli_final_ear_palette_size_and_tres_rejected(self):
        good = os.path.join(self.dir.name, "elyra_idle_s_00.png")
        good_master().save(good)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", self.palette_path, good],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        ear = os.path.join(self.dir.name, "elyra_idle_ear_fin_s_00.png")
        good_master().save(ear)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", self.palette_path, ear],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("NO ear units", out.stdout)
        small_pal = os.path.join(self.dir.name, "small.json")
        with open(small_pal, "w") as fh:
            json.dump(["#000000"], fh)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", small_pal, good],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
