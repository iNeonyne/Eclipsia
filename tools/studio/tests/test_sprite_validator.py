#!/usr/bin/env python3
"""Tests for tools/studio/sprite_validator.py (121 §9, 120 §9 M15).

Blue/navy ALLOWED on every tier (LEDGER D21; supersedes PB-D4):
navy/blue counts + largest 4-connected component (alpha > 16)
are reported metrics only, never FAIL/WARN -- incl. Elyra's
small glowing blue chest core. Independent QC owed (maker tests
are not QC). Run: python3 -m pytest tools/studio/tests/test_sprite_validator.py
or python3 -m unittest discover -s tools/studio/tests -p 'test_sprite*.py'
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw  # noqa: E402
import sprite_validator as sv  # noqa: E402

VALIDATOR = os.path.join(os.path.dirname(__file__), "..", "sprite_validator.py")
NAVY = (20, 30, 90, 255)
BLUE = (30, 80, 200, 255)
PURPLE = (90, 50, 170, 255)  # violet: R > G, must not read as navy/blue


def make_sprite(path, patches=(), body=(100, 60, 155, 367)):
    """256x384 cell, feet bbox bottom = 368, body height 308."""
    im = Image.new("RGBA", (256, 384), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle(body, fill=(240, 240, 240, 255))          # white mass
    d.rectangle((110, 80, 145, 120), fill=PURPLE)          # scarf purple
    d.rectangle((120, 65, 135, 75), fill=(200, 30, 30, 255))  # red eyes/gem
    for box, colour in patches:
        d.rectangle(box, fill=colour)
    im.save(path)
    return path


class ColourLawTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def check(self, patches=(), tier="npc", name="npc_idle_s_00.png", **kw):
        p = make_sprite(os.path.join(self.dir.name, name), patches, **kw)
        return sv.check_file(p, tier, sv.TIER_SIZE[tier])

    def test_clean_sprite_passes(self):
        r = self.check()
        self.assertEqual(r["fails"], [], r)
        self.assertEqual(r["metrics"]["navy_blue_max_component"], 0)

    def test_navy_allowed_every_tier_d21(self):
        # D21: navy mass is a reported metric, never FAIL/WARN.
        # (Shard tier may still FAIL white-dominance on other
        # grounds; assert only that navy/blue is not the reason.)
        for tier in ("elyra", "npc", "enemy", "small", "boss", "shard"):
            r = self.check(patches=[((100, 200, 130, 220), NAVY)], tier=tier,
                           name=f"x_{tier}_s_00.png")
            self.assertGreater(r["metrics"]["navy"], 0, (tier, r))
            self.assertGreater(r["metrics"]["navy_blue_max_component"], 5,
                               (tier, r))
            self.assertFalse(any("NAVY" in f or "navy" in f or "blue" in f
                                 for f in r["fails"]), (tier, r))
            self.assertFalse(any("navy" in w or "blue" in w or "speck" in w
                                 for w in r["warns"]), (tier, r))

    def test_blue_chest_core_allowed_elyra_d21(self):
        # Small glowing blue chest core mass (candidate was 125px).
        r = self.check(patches=[((120, 140, 131, 150), BLUE)], tier="elyra")
        self.assertGreater(r["metrics"]["blue"], 100, r)
        self.assertFalse(any("NAVY" in f or "blue" in f
                             for f in r["fails"]), r)
        self.assertFalse(any("blue" in w for w in r["warns"]), r)

    def test_blue_mass_allowed_non_elyra_d21(self):
        r = self.check(patches=[((100, 200, 130, 220), BLUE)], tier="enemy")
        self.assertGreater(r["metrics"]["blue"], 0, r)
        self.assertFalse(any("NAVY" in f or "blue" in f
                             for f in r["fails"]), r)

    def test_purple_scarf_mass_is_not_navy(self):
        r = self.check(patches=[((100, 200, 150, 260), PURPLE)], tier="elyra")
        self.assertEqual(r["metrics"]["navy"], 0, r)
        self.assertEqual(r["metrics"]["blue"], 0, r)
        self.assertFalse(any("NAVY/BLUE" in f for f in r["fails"]), r)

    def test_alpha_handling(self):
        # semi-transparent fringe (alpha 64) counts in the navy
        # metric (D21: reported only, not a FAIL)
        r = self.check(patches=[((100, 200, 109, 200), (20, 30, 90, 64))])
        self.assertGreater(r["metrics"]["navy_blue_max_component"], 5, r)
        self.assertFalse(any("NAVY" in f for f in r["fails"]), r)
        # alpha <= 16 stray noise and alpha=0 dilation RGB do not count
        for alpha in (16, 0):
            r = self.check(patches=[((100, 200, 130, 220), (20, 30, 90, alpha))],
                           name=f"a{alpha}_s_00.png")
            self.assertEqual(r["metrics"]["navy_blue_max_component"], 0, (alpha, r))

    def test_padding_warn_and_fail(self):
        r = self.check(body=(3, 60, 155, 367), name="pad3_s_00.png")
        self.assertTrue(any("padding 2-3px" in w for w in r["warns"]), r)
        r = self.check(body=(1, 60, 155, 367), name="pad1_s_00.png")
        self.assertTrue(any("padding <2px" in f for f in r["fails"]), r)


class MasterSizeTest(unittest.TestCase):
    """D23: 512x768 master authored in 256x384 runtime cell."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def make_master(self, name="elyra_idle_s_00.png"):
        p = make_sprite(os.path.join(self.dir.name, "cell.png"))
        with Image.open(p) as im:
            master = im.resize((512, 768), Image.NEAREST)
        out = os.path.join(self.dir.name, name)
        master.save(out)
        os.remove(p)
        return out

    def test_master_accepted_only_in_master_mode(self):
        self.assertEqual(sv.MASTER_SIZE["elyra"], (512, 768))
        self.assertNotIn("boss", sv.MASTER_SIZE)
        p = self.make_master()
        r = sv.check_file(p, "elyra", (512, 768), master=True)
        self.assertEqual(r["fails"], [], r)
        self.assertTrue(r["metrics"]["master"])
        self.assertEqual(r["metrics"]["runtime_cell"], [256, 384])
        r = sv.check_file(p, "elyra", sv.TIER_SIZE["elyra"])
        self.assertTrue(any("cell 512x768" in f and "--master" in f
                            for f in r["fails"]), r)

    def test_master_cli_and_no_master_tier(self):
        p = self.make_master()
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--master", "--no-directions", p],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("master D23", out.stdout)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "boss",
             "--master", "--no-directions", p],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)


class DirectionGroupingTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def run_cli(self, names, *extra):
        for i, n in enumerate(names):
            # vary a pixel so frames are not duplicate hashes
            make_sprite(os.path.join(self.dir.name, n),
                        patches=[((100 + i, 300, 100 + i, 300), (10, 10, 10, 255))])
        return subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "npc", *extra, self.dir.name],
            capture_output=True, text=True)

    def test_death_full_8dir_passes_cycle19(self):
        # Runtime death_<dir> x8 (enemy + Elyra): full set passes.
        r = self.run_cli([f"npc_death_{d}_00.png" for d in sv.DIRS8])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_death_s_only_fails_missing_dirs_cycle19(self):
        # s-only death is no longer a 121 subset exception.
        r = self.run_cli(["npc_death_s_00.png"])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("missing", r.stdout)

    def test_down_full_8dir_passes_s_only_fails_cycle19(self):
        r = self.run_cli([f"npc_down_{d}_00.png" for d in sv.DIRS8])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        # fresh dir contents would merge groups; use enemy tier
        # death partial (7 dirs) as the missing-dir probe instead
        r = self.run_cli([f"enemy_death_{d}_00.png"
                          for d in sv.DIRS8[:-1]], "--tier", "enemy")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_interact_talk_subset_passes(self):
        r = self.run_cli([f"npc_talk_{d}_00.png" for d in ("s", "se", "sw")])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_talk_full_8dir_passes_cycle20(self):
        # Named-cast runtime talk_<dir> x8 (NpcSpriteLayer.anim_for):
        # full set passes, same contract class as death cycle19.
        r = self.run_cli([f"npc_talk_{d}_00.png" for d in sv.DIRS8])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_talk_partial_neither_subset_nor_full_fails_cycle20(self):
        # 5 dirs is neither the {s,se,sw} front arc nor full 8.
        r = self.run_cli([f"npc_talk_{d}_00.png"
                          for d in ("s", "se", "e", "ne", "n")])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("missing", r.stdout)

    def test_work_authored_subset_passes(self):
        r = self.run_cli(["npc_work_e_00.png", "npc_work_w_00.png"])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_walk_missing_directions_fails(self):
        r = self.run_cli(["npc_walk_s_00.png", "npc_walk_e_00.png"])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("missing", r.stdout)

    def test_no_direction_tokens_fails_without_flag(self):
        r = self.run_cli(["npc_portrait_neutral.png"])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        r = self.run_cli([], "--no-directions")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_duplicate_across_directions_fails(self):
        p = make_sprite(os.path.join(self.dir.name, "npc_walk_e_00.png"))
        with open(p, "rb") as fh:
            data = fh.read()
        with open(os.path.join(self.dir.name, "npc_walk_w_00.png"), "wb") as fh:
            fh.write(data)
        r = subprocess.run([sys.executable, VALIDATOR, "--tier", "npc",
                            "--no-directions", self.dir.name],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("duplicate frame across directions", r.stdout)


class IdleCrystalD24Test(unittest.TestCase):
    """D24: crystal companion ditched/paused; idle = 0 crystals."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def _crystal_file(self, name):
        im = Image.new("RGBA", (64, 96), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.polygon([(32, 4), (52, 48), (32, 92), (12, 48)],
                  fill=(245, 245, 250, 255))
        path = os.path.join(self.dir.name, name)
        im.save(path)
        return path

    def test_expected_idle_crystals_is_zero_d24(self):
        self.assertEqual(sv.EXPECTED_IDLE_CRYSTALS, 0)

    def test_idle_crystal_layer_fails_d24(self):
        r = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "shard",
             "--no-directions",
             self._crystal_file("elyra_idle_crystal_00.png")],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("0 floating idle crystals", r.stdout)

    def test_non_idle_crystal_not_failed_by_d24(self):
        # Weapon-form implications OPEN: non-idle crystal files
        # are not failed by the idle rule.
        r = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "shard",
             "--no-directions",
             self._crystal_file("elyra_attack_crystal_00.png")],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)



class ElyraFinalCycle15Test(unittest.TestCase):
    """Cycle-15 lock: 512x768 master / 256x384 cell, shared 128
    palette, no idle crystals, spine core back only, purple
    scarf/lining, no ear units. Maker tests, not QC."""

    FIXTURE_COLOURS = [(240, 240, 240), (90, 50, 170),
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

    def master(self, name="elyra_idle_s_00.png", patches=()):
        cell = make_sprite(os.path.join(self.dir.name, "cell.png"),
                           patches=patches)
        with Image.open(cell) as im:
            big = im.resize((512, 768), Image.NEAREST)
        out = os.path.join(self.dir.name, name)
        big.save(out)
        os.remove(cell)
        return out

    def final(self, path):
        return sv.check_file(path, "elyra", (512, 768), master=True,
                             palette=self.palette, max_colours=128,
                             elyra_final=True)

    def test_lock_constants(self):
        self.assertEqual(sv.ELYRA_MASTER_SIZE, (512, 768))
        self.assertEqual(sv.ELYRA_RUNTIME_CELL, (256, 384))
        self.assertEqual(sv.ELYRA_PALETTE_COLOURS, 128)
        self.assertEqual(sv.EXPECTED_IDLE_CRYSTALS, 0)
        self.assertEqual(len(self.palette), 128)

    def test_palette_formats_and_ear_direction_tokens(self):
        for name, text in (("p.gpl", "GIMP Palette\n240 240 240\n"),
                           ("p.hex", "#f0f0f0\n")):
            p = os.path.join(self.dir.name, name)
            with open(p, "w") as fh:
                fh.write(text)
            self.assertEqual(sv.load_palette(p), {(240, 240, 240)})
        sw = os.path.join(self.dir.name, "sw.png")
        Image.new("RGBA", (2, 1), (240, 240, 240, 255)).save(sw)
        self.assertEqual(sv.load_palette(sw), {(240, 240, 240)})
        self.assertTrue(sv.has_ear_token("elyra_ear_disc_s.png"))
        self.assertTrue(sv.has_ear_token("elyra_earfin_n.png"))
        self.assertFalse(sv.has_ear_token("elyra_heart_s.png"))
        self.assertEqual(sv.direction_of("elyra_idle_back_00.png"), "n")
        self.assertEqual(sv.direction_of("elyra_idle_ne_00.png"), "ne")

    def test_final_front_master_passes(self):
        r = self.final(self.master())
        self.assertEqual(r["fails"], [], r)
        self.assertEqual(r["metrics"]["off_palette_px"], 0)
        self.assertLessEqual(r["metrics"]["colours_used"], 128)

    def test_spine_core_back_only(self):
        blue = [((120, 140, 135, 180), BLUE)]
        r = self.final(self.master("elyra_idle_s_00.png", blue))
        self.assertTrue(any("blue core visible on front/side" in f
                            for f in r["fails"]), r)
        r = self.final(self.master("elyra_idle_n_00.png"))
        self.assertTrue(any("spine core missing" in f
                            for f in r["fails"]), r)
        r = self.final(self.master("elyra_idle_n_00.png", blue))
        self.assertEqual(r["fails"], [], r)

    def test_purple_scarf_lining_required(self):
        white_over = [((110, 80, 145, 120), (240, 240, 240, 255))]
        r = self.final(self.master(patches=white_over))
        self.assertTrue(any("purple scarf/lining" in f
                            for f in r["fails"]), r)

    def test_off_palette_and_colour_cap_fail(self):
        r = self.final(self.master(
            patches=[((100, 200, 110, 210), (1, 2, 3, 255))]))
        self.assertTrue(any("off-palette" in f for f in r["fails"]), r)
        p = self.master()
        r = sv.check_file(p, "elyra", (512, 768), master=True,
                          max_colours=2)
        self.assertTrue(any("colours used" in f for f in r["fails"]), r)

    def test_idle_detached_crystal_fails_halo_exempt(self):
        detached = [((20, 100, 35, 130), (240, 240, 240, 255))]
        r = self.final(self.master("elyra_idle_s_00.png", detached))
        self.assertTrue(any("detached component" in f
                            for f in r["fails"]), r)
        r = self.final(self.master("elyra_idle_halo_s_00.png", detached))
        self.assertFalse(any("detached" in f for f in r["fails"]), r)

    def test_cli_final_palette_size_ear_and_runtime_cell(self):
        good = self.master()
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", self.palette_path, good],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        small_pal = os.path.join(self.dir.name, "small.json")
        with open(small_pal, "w") as fh:
            json.dump(["#000000"], fh)
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", small_pal, good],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        ear = self.master("elyra_idle_ear_disc_s_00.png")
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", self.palette_path, ear],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("NO ear units", out.stdout)
        cell = make_sprite(os.path.join(self.dir.name,
                                        "elyra_idle_s_01.png"))
        out = subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--elyra-final", "--no-directions",
             "--palette", self.palette_path, cell],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("512x768", out.stdout)


class McReadyLayersTest(unittest.TestCase):
    """121 cycle-21 MC-ready: transparent frame, halo interior,
    true separate layers + exact recomposite, feet anchor,
    palette incl. semi edge. Maker tests, not QC."""

    GOLD = (240, 180, 60)
    COLOURS = [(240, 240, 240), (90, 50, 170), (200, 30, 30),
               (30, 80, 200), GOLD]

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        colours = self.COLOURS + [(i, i, i) for i in range(123)]
        assert len(set(colours)) == 128
        self.palette_path = os.path.join(self.dir.name, "pal.json")
        with open(self.palette_path, "w") as fh:
            json.dump(["#%02x%02x%02x" % c for c in colours], fh)
        self.palette = sv.load_palette(self.palette_path)

    def layer_images(self, halo_filled=False, feet_bottom=735):
        body = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        d = ImageDraw.Draw(body)
        d.rectangle((200, 120, 311, feet_bottom), fill=(240, 240, 240, 255))
        d.rectangle((230, 130, 245, 140), fill=(200, 30, 30, 255))
        d.rectangle((200, 400, 311, feet_bottom), fill=(60, 60, 60, 255))
        scarf = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        ImageDraw.Draw(scarf).rectangle(
            (220, 180, 291, 260), fill=(90, 50, 170, 255))
        halo = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo)
        if halo_filled:
            hd.ellipse((196, 20, 315, 109), fill=self.GOLD + (255,))
        else:
            hd.ellipse((196, 20, 315, 109), outline=self.GOLD + (255,),
                       width=6)
        empty = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        return {"body": body, "scarf": scarf, "halo": halo,
                "core": empty.copy(), "weapon": empty.copy(),
                "effects": empty.copy()}

    def write_group(self, stem="elyra_idle_s_f0", **kw):
        layers = self.layer_images(**kw)
        paths = {}
        for name, im in layers.items():
            p = os.path.join(self.dir.name, f"{stem}_{name}_512x768.png")
            im.save(p)
            paths[name] = p
        canvas = Image.new("RGBA", (512, 768), (0, 0, 0, 0))
        for name in ("body", "core", "scarf", "halo", "weapon",
                     "effects"):
            canvas.alpha_composite(layers[name])
        comp = os.path.join(self.dir.name, f"{stem}_512x768.png")
        canvas.save(comp)
        return comp, paths

    def run_mc(self, *paths):
        return subprocess.run(
            [sys.executable, VALIDATOR, "--tier", "elyra",
             "--mc-ready", "--no-directions",
             "--palette", self.palette_path, *paths],
            capture_output=True, text=True)

    def test_mc_ready_group_passes_and_recomposites(self):
        comp, paths = self.write_group()
        out = self.run_mc(comp, *paths.values())
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("mc-ready", out.stdout)

    def test_missing_effects_layer_and_recomposite_diff_fail(self):
        comp, paths = self.write_group()
        out = self.run_mc(comp, *[p for n, p in paths.items()
                                  if n != "effects"])
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("missing layers ['effects']", out.stdout)
        # Baked extra patch on the composite: layers no longer
        # recomposite to it (MC4 hole/ghost).
        with Image.open(comp) as im:
            im = im.convert("RGBA")
        ImageDraw.Draw(im).rectangle((210, 300, 230, 330),
                                     fill=(200, 30, 30, 255))
        im.save(comp)
        out = self.run_mc(comp, *paths.values())
        self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
        self.assertIn("recomposite differs", out.stdout)

    def test_filled_halo_disc_fails_interior(self):
        comp, paths = self.write_group(halo_filled=True)
        r = sv.check_file(paths["halo"], "elyra", (512, 768),
                          master=True, palette=self.palette,
                          max_colours=128, mc_ready=True)
        self.assertTrue(any("halo interior not transparent" in f
                            for f in r["fails"]), r)
        self.assertGreater(r["metrics"]["halo_interior_alpha_frac"], 0.2)

    def test_layer_files_not_failed_as_bodies(self):
        # Halo ring + empty front core/weapon/effects are correct
        # layers, not failed opaque-fraction/feet/body checks.
        _, paths = self.write_group()
        for name in ("halo", "core", "weapon", "effects"):
            r = sv.check_file(paths[name], "elyra", (512, 768),
                              master=True, palette=self.palette,
                              max_colours=128, mc_ready=True)
            self.assertEqual(r["fails"], [], (name, r))
            self.assertEqual(r["metrics"]["layer"],
                             "scarf-skirt" if name == "scarf" else name)

    def test_feet_anchor_design_target_gates_mc_idle(self):
        # Sole 20 master px above pivot: general band only WARNs
        # (FAIL >24), MC-ready idle anchor FAILs (dy <= 8).
        comp, _ = self.write_group(feet_bottom=715)
        r = sv.check_file(comp, "elyra", (512, 768), master=True,
                          palette=self.palette, max_colours=128,
                          elyra_final=True)
        self.assertFalse(any("feet anchor" in f for f in r["fails"]), r)
        r = sv.check_file(comp, "elyra", (512, 768), master=True,
                          palette=self.palette, max_colours=128,
                          mc_ready=True)
        self.assertTrue(any("feet anchor" in f for f in r["fails"]), r)
        self.assertEqual(r["metrics"]["anchor_dy"], -20)

    def test_transparent_stray_and_semi_palette_gate_mc(self):
        comp, _ = self.write_group()
        with Image.open(comp) as im:
            im = im.convert("RGBA")
        d = ImageDraw.Draw(im)
        d.rectangle((150, 300, 160, 310), fill=(240, 240, 240, 8))
        d.rectangle((199, 300, 199, 310), fill=(1, 2, 3, 64))
        im.save(comp)
        r = sv.check_file(comp, "elyra", (512, 768), master=True,
                          palette=self.palette, max_colours=128,
                          mc_ready=True)
        self.assertTrue(any("stray alpha" in f for f in r["fails"]), r)
        self.assertTrue(any("off-palette" in f for f in r["fails"]), r)
        self.assertGreater(r["metrics"]["transparent_frac"], 0.5)

    def test_detached_halo_ring_is_not_a_crystal(self):
        # Ring detached above the body: halo, not floating crystal.
        # A filled gold disc in the same place: halo-interior FAIL.
        for filled, expect in ((False, None), (True, "halo interior")):
            comp, _ = self.write_group(
                stem=f"elyra_idle_s_f{int(filled)}", halo_filled=filled)
            r = sv.check_file(comp, "elyra", (512, 768), master=True,
                              palette=self.palette, max_colours=128,
                              elyra_final=True)
            if expect is None:
                self.assertEqual(r["fails"], [], r)
                self.assertGreater(r["metrics"]["detached_max_px"], 200)
                self.assertEqual(
                    r["metrics"]["detached_nonhalo_max_px"], 0)
            else:
                self.assertTrue(any(expect in f for f in r["fails"]), r)


if __name__ == "__main__":
    unittest.main()
