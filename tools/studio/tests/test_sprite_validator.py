#!/usr/bin/env python3
"""Tests for tools/studio/sprite_validator.py (121 §9, 120 §9 M15).

Single navy/blue threshold (BOUNDARIES PB-D4): largest 4-connected
navy-or-blue component > 5 px at alpha > 16 = FAIL on every tier;
1-5 px = WARN. Run: python3 -m pytest tools/studio/tests/test_sprite_validator.py
or python3 -m unittest discover -s tools/studio/tests -p 'test_sprite*.py'
"""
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

    def test_navy_six_connected_fails_every_tier(self):
        for tier in ("elyra", "npc", "enemy", "small", "boss", "shard"):
            r = self.check(patches=[((100, 200, 105, 200), NAVY)], tier=tier,
                           name=f"x_{tier}_s_00.png")
            self.assertTrue(any("NAVY/BLUE" in f for f in r["fails"]), (tier, r))

    def test_navy_five_connected_warns_not_fails(self):
        r = self.check(patches=[((100, 200, 104, 200), NAVY)])
        self.assertFalse(any("NAVY/BLUE" in f for f in r["fails"]), r)
        self.assertTrue(any("speck" in w for w in r["warns"]), r)

    def test_blue_mass_fails_non_elyra(self):
        r = self.check(patches=[((100, 200, 130, 220), BLUE)], tier="enemy")
        self.assertTrue(any("NAVY/BLUE" in f for f in r["fails"]), r)

    def test_purple_scarf_mass_is_not_navy(self):
        r = self.check(patches=[((100, 200, 150, 260), PURPLE)], tier="elyra")
        self.assertEqual(r["metrics"]["navy"], 0, r)
        self.assertEqual(r["metrics"]["blue"], 0, r)
        self.assertFalse(any("NAVY/BLUE" in f for f in r["fails"]), r)

    def test_alpha_handling(self):
        # semi-transparent fringe (alpha 64) counts as mass
        r = self.check(patches=[((100, 200, 109, 200), (20, 30, 90, 64))])
        self.assertTrue(any("NAVY/BLUE" in f for f in r["fails"]), r)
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

    def test_death_subset_s_only_passes(self):
        r = self.run_cli(["npc_death_s_00.png"])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_interact_talk_subset_passes(self):
        r = self.run_cli([f"npc_talk_{d}_00.png" for d in ("s", "se", "sw")])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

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


if __name__ == "__main__":
    unittest.main()
