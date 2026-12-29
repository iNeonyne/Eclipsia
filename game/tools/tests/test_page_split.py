#!/usr/bin/env python3
"""Tests for game/tools/page_split.py (cycle14, maker lane).

Synthetic fixtures only -- no repo assets are read or written.
Run: python3 game/tools/tests/test_page_split.py
Independent QC owed; maker tests are not QC.
"""
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import page_split as ps  # noqa: E402
from PIL import Image  # noqa: E402

TOOL = os.path.join(os.path.dirname(__file__), "..", "page_split.py")
PLANNER = {
    "state_mib": {"idle": 12.0, "walk": 18.0, "attack": 21.0,
                  "hurt": 6.0, "death": 15.0, "talk": 18.0},
    "elyra_mib": {"idle": 12.0, "attack": 12.0, "talk": 12.0},
    "elyra_cap": 54.0, "cast_cap": 72.0, "overhead": 37.47,
    "max_safe": 512.0,
}
GD = """const MAX_SAFE_MIB := 512.0
const ELYRA_CAP_RGBA_MIB := 54.0
const CAST_CACHE_CAP_RGBA_MIB := 72.0
const OVERHEAD_RESERVE_RGBA_MIB := 37.47
const STATE_RGBA_MIB := {
\t"idle": 12.0, "walk": 18.0, "attack": 21.0,
\t"hurt": 6.0, "death": 15.0, "talk": 18.0,
}
const ELYRA_ACTION_RGBA_MIB := {
\t"idle": 12.0, "talk": 12.0, "attack": 12.0,
}
"""


def cell_colour(i):
    return (i % 256, (i // 256) % 256, (i * 37) % 256, 255)


def write_page(path, cols, rows, seed=0):
    """Page of distinct-colour cells, row-major index order.
    Seed varies content so unrelated fixture pages are not
    byte-identical (which the pipeline would alias)."""
    img = Image.new("RGBA", (cols * 256, rows * 384))
    for i in range(cols * rows):
        x, y = (i % cols) * 256, (i // cols) * 384
        img.paste(Image.new("RGBA", (256, 384),
                            cell_colour(i + seed * 1000)),
                  (x, y))
    img.save(path)
    return img


def write_tres(path, exts, anims):
    """exts: [(id, res_path)]; anims: [(name, loop, speed,
    [(duration, ext_id, (x, y))])]"""
    subs, n = [], 0
    anim_strs = []
    for name, loop, speed, frames in anims:
        frame_strs = []
        for duration, ext_id, (x, y) in frames:
            n += 1
            subs.append(
                f'[sub_resource type="AtlasTexture" '
                f'id="AtlasTexture_{n}"]\n'
                f'atlas = ExtResource("{ext_id}")\n'
                f'region = Rect2({x}, {y}, 256, 384)\n')
            frame_strs.append(
                f'{{"duration": {duration:.3f}, "texture": '
                f'SubResource("AtlasTexture_{n}")}}')
        anim_strs.append(
            f'{{"frames": [{", ".join(frame_strs)}], '
            f'"loop": {str(loop).lower()}, "name": &"{name}", '
            f'"speed": {speed:.1f}}}')
    lines = [f'[gd_resource type="SpriteFrames" '
             f'load_steps={n + len(exts) + 1} format=3]', ""]
    for ext_id, res in exts:
        lines.append(f'[ext_resource type="Texture2D" '
                     f'path="{res}" id="{ext_id}"]')
    lines += [""] + subs + ["[resource]", "animations = ["
                            + ", ".join(anim_strs) + "]", ""]
    pathlib.Path(path).write_text("\n".join(lines))


def stream_anims(states, cols=8):
    """Cast-style: anims in order, cells stream row-major.
    states: [(state, frames, speed, loop, suffixes)]"""
    anims, idx = [], 0
    for state, frames, speed, loop, suffixes in states:
        for suffix in suffixes:
            fr = []
            for _ in range(frames):
                fr.append((1.0, "1_atlas",
                           ((idx % cols) * 256,
                            (idx // cols) * 384)))
                idx += 1
            anims.append((f"{state}_{suffix}", loop, speed, fr))
    return anims, idx


def grid_anims(action, frames, speed, loop, ext_id):
    """Elyra-style: row = dir, col = frame."""
    return [(f"{action}_{d}", loop, speed,
             [(1.0, ext_id, (c * 256, r * 384))
              for c in range(frames)])
            for r, d in enumerate(ps.DIRS8)]


def make_tree(root):
    """Minimal fake game tree plan_all can discover."""
    root = pathlib.Path(root)
    (root / "scripts/world").mkdir(parents=True)
    (root / "scripts/world/cast_residency.gd").write_text(GD)
    cast = root / "assets/characters/cast_ch1"
    elyra = root / "assets/characters/elyra_ch1"
    cast.mkdir(parents=True)
    elyra.mkdir(parents=True)
    # Cast: idle(4f)+walk(6f) stream on 8-col page: 80 cells.
    anims, n = stream_anims([("idle", 4, 6.0, True, ps.DIRS8),
                             ("walk", 6, 9.0, True, ps.DIRS8)])
    assert n == 80
    write_page(cast / "testling_core8dir_atlas.png", 8, 10, seed=1)
    write_tres(cast / "testling_core8dir_spriteframes.tres",
               [("1_atlas", "res://assets/characters/cast_ch1/"
                             "testling_core8dir_atlas.png")], anims)
    # Boss phases: p2+p3, 24 cells each, stream on 8-col page.
    states = [(s, f, 6.0, True, [p])
              for p in ("p2", "p3")
              for s, f in [("idle", 4), ("walk", 6),
                           ("attack", 7), ("hurt", 2),
                           ("death", 5)]]
    anims, n = stream_anims(states)
    assert n == 48
    write_page(cast / "corrupted_remnant_boss_phases_atlas.png",
               8, 6, seed=2)
    write_tres(cast / "corrupted_remnant_boss_phases_"
                      "spriteframes.tres",
               [("1_atlas", "res://assets/characters/cast_ch1/"
                             "corrupted_remnant_boss_phases_"
                             "atlas.png")], anims)
    # Elyra body: idle + attack_dual/sword (identical pages,
    # different speed) ; shards: idle/talk identical pages.
    for layer, actions in [
            ("body", [("idle", 6.0), ("attack_dual", 14.0),
                      ("attack_sword", 11.0)]),
            ("shards", [("idle", 6.0), ("talk", 6.0)])]:
        sub = elyra / ("atlas" if layer == "body" else "shards")
        sub.mkdir()
        exts, anims = [], []
        for i, (action, speed) in enumerate(actions):
            fname = f"elyra_{action}_{layer}.png"
            # attack_sword / talk copy the canonical page bytes.
            canon = {"attack_sword": "attack_dual",
                     "talk": "idle"}.get(action)
            if canon:
                (sub / fname).write_bytes(
                    (sub / f"elyra_{canon}_{layer}.png")
                    .read_bytes())
            else:
                write_page(sub / fname, 4, 8, seed=10 + i
                               + (0 if layer == 'body' else 5))
            ext_id = str(i + 1)
            exts.append((ext_id, f"res://assets/characters/"
                                 f"elyra_ch1/{sub.name}/{fname}"))
            anims += grid_anims(action, 4, speed, True, ext_id)
        write_tres(elyra / f"elyra_{layer}_spriteframes.tres",
                   exts, anims)
    return root


class PlanAll(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = make_tree(pathlib.Path(self.tmp.name) / "game")

    def tearDown(self):
        self.tmp.cleanup()

    def test_plan_geometry_costs_and_aliases(self):
        plan = ps.plan_all(self.root)
        t = ps.totals(plan)
        # cast 2 + boss 2 + body 3 + shards 2 = 9 groups;
        # aliases: attack_sword, shards talk.
        self.assertEqual(t["groups"], 9)
        self.assertEqual(t["alias_groups"], 2)
        self.assertEqual(t["canonical_groups"], 7)
        self.assertEqual(t["output_oversize_pages"], 0)
        self.assertEqual(t["output_rgba_mib"],
                         t["distinct_source_rgba_mib"])
        by_state = {(g["family"], g["state"]): g
                    for g in plan["groups"]}
        walk = by_state[("cast", "walk")]
        self.assertEqual(walk["group_id"], "cast:testling:walk")
        self.assertEqual([p["width"] for p in walk["pages"]],
                         [1536, 1536])  # 6 frames x 256
        self.assertTrue(all(p["height"] == 1536
                            for p in walk["pages"]))
        self.assertEqual(walk["rgba_mib"], 18.0)
        self.assertEqual(walk["pages"][0]["dirs"],
                         ["s", "se", "e", "ne"])
        self.assertEqual(walk["pages"][1]["dirs"],
                         ["n", "nw", "w", "sw"])
        sword = by_state[("elyra-body", "attack_sword")]
        self.assertTrue(sword["alias_of"])
        self.assertTrue(all(p["shared"] for p in sword["pages"]))
        self.assertEqual(sword["pages"][0]["file"],
                         "elyra_attack_dual_body_dirhalf0.png")
        self.assertEqual(sword["anims"][0]["speed"], 11.0)
        boss = by_state[("boss-phases", "p2")]
        self.assertEqual((boss["pages"][0]["width"],
                          boss["pages"][0]["height"]),
                         (1536, 1536))  # 24 cells exact tile
        self.assertEqual(boss["rgba_mib"], 9.0)

    def test_split_verify_pixel_identity_and_tamper(self):
        out = pathlib.Path(self.tmp.name) / "out"
        manifest = ps.split(ps.plan_all(self.root), out, self.root)
        self.assertEqual(ps.verify(out, self.root), [])
        self.assertEqual(manifest["totals"]["tres_files"], 9)
        # Independent spot check: walk_sw frame 5 is source
        # stream cell 32 + 7*6 + 5 = 79 -> (1792, 3456); it
        # lands in half1 row 3 (sw), col 5.
        src = Image.open(self.root / "assets/characters/cast_ch1"
                         / "testling_core8dir_atlas.png")
        half = Image.open(out / "testling_walk_dirhalf1.png")
        self.assertEqual(
            src.crop((1792, 3456, 2048, 3840)).tobytes(),
            half.crop((1280, 1152, 1536, 1536)).tobytes())
        # Alias tres keeps sword names/speed on dual pages.
        parsed = ps.parse_tres(
            out / "elyra_attack_sword_body_dirhalf_"
                  "spriteframes.tres")
        self.assertEqual(parsed["anims"][0]["name"],
                         "attack_sword_s")
        self.assertEqual(parsed["anims"][0]["speed"], 11.0)
        self.assertIn("elyra_attack_dual_body_dirhalf0.png",
                      list(parsed["ext"].values())[0])
        # Tamper: flip a pixel -> verify must FAIL.
        page = out / "testling_idle_dirhalf0.png"
        img = Image.open(page).convert("RGBA")
        img.putpixel((0, 0), (1, 2, 3, 255))
        img.save(page)
        failures = ps.verify(out, self.root)
        self.assertTrue(any("hash mismatch" in f
                            or "pixels differ" in f
                            for f in failures), failures)

    def test_split_is_deterministic(self):
        hashes = []
        for name in ("out1", "out2"):
            out = pathlib.Path(self.tmp.name) / name
            ps.split(ps.plan_all(self.root), out, self.root)
            hashes.append({
                p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(out.iterdir())})
        self.assertEqual(hashes[0], hashes[1])

    def test_refuses_shipped_assets_out(self):
        with self.assertRaises(ps.SplitError):
            ps.split(ps.plan_all(self.root),
                     self.root / "assets/characters/split",
                     self.root)
        self.assertFalse(
            (self.root / "assets/characters/split").exists())

    def test_cli_plan_split_verify_and_guard(self):
        out = pathlib.Path(self.tmp.name) / "cli-out"
        for argv, want in [
                (["plan"], 0),
                (["split", "--out", str(out)], 0),
                (["verify", "--out", str(out)], 0),
                (["split", "--out",
                  str(self.root / "assets/x")], 1)]:
            r = subprocess.run(
                [sys.executable, TOOL, *argv,
                 "--game-root", str(self.root)],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, want,
                             (argv, r.stdout, r.stderr))
        manifest = json.loads((out / "manifest.json").read_text())
        self.assertEqual(manifest["proposed_import"]
                         ["compress/mode"], 0)
        self.assertFalse(list(out.glob("*.import")))


class PlanErrors(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def plan_one(self, anims, cols=8, rows=10, family="cast"):
        write_page(self.dir / "a.png", cols, rows)
        write_tres(self.dir / "a.tres", [("1_atlas", "a.png")],
                   anims)
        return ps.plan_tres(self.dir / "a.tres", family, "x",
                            self.dir, PLANNER)

    def test_missing_dir_rejected(self):
        anims, _ = stream_anims(
            [("idle", 4, 6.0, True, ps.DIRS8[:-1])])
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims)

    def test_unknown_state_rejected(self):
        anims, _ = stream_anims(
            [("dance", 4, 6.0, True, ps.DIRS8)])
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims)

    def test_nine_frames_exceeds_dirhalf_width(self):
        # 9 frames/dir -> half page 2304 wide > 2048: the
        # pipeline must refuse, not emit an oversize page.
        anims, _ = stream_anims(
            [("idle", 9, 6.0, True, ps.DIRS8)], cols=8)
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims, rows=10)

    def test_nonuniform_frames_rejected(self):
        anims, _ = stream_anims(
            [("idle", 4, 6.0, True, ps.DIRS8)])
        anims[0][3].pop()
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims)

    def test_duplicate_source_cell_rejected(self):
        anims, _ = stream_anims(
            [("idle", 4, 6.0, True, ps.DIRS8)])
        name, loop, speed, frames = anims[1]
        anims[1] = (name, loop, speed,
                    [anims[0][3][0]] + frames[1:])
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims)

    def test_phase_untileable_rejected(self):
        # 11 cells: only 11x1 (2816w) or 1x11 (4224h) tile.
        anims, _ = stream_anims(
            [("idle", 11, 6.0, True, ["p2"])], cols=8)
        with self.assertRaises(ps.SplitError):
            self.plan_one(anims, rows=2, family="boss-phases")

    def test_attack_state_geometry(self):
        # Widest cast state: 7f -> 1792x1536 halves, 21 MiB.
        anims, _ = stream_anims(
            [("attack", 7, 10.0, False, ps.DIRS8)])
        groups = self.plan_one(anims, rows=7)
        self.assertEqual(len(groups), 1)
        g = groups[0]
        self.assertEqual([(p["width"], p["height"])
                          for p in g["pages"]],
                         [(1792, 1536), (1792, 1536)])
        self.assertEqual(g["rgba_mib"], 21.0)
        self.assertFalse(g["anims"][0]["loop"])


class PlannerAlias(unittest.TestCase):
    def test_alias_chain_resolves(self):
        # D27 shape: MAX_SAFE_MIB := GUIDE_MIB := 512.0.
        with tempfile.TemporaryDirectory() as tmp:
            gd = pathlib.Path(tmp) / "cast_residency.gd"
            gd.write_text(GD.replace(
                "const MAX_SAFE_MIB := 512.0",
                "const GUIDE_MIB := 512.0\n"
                "const MAX_SAFE_MIB := GUIDE_MIB"))
            self.assertEqual(
                ps.planner_constants(gd)["max_safe"], 512.0)


class QuantizedAlphaGuard(unittest.TestCase):
    """cast-cycle20 S2: palette-quantized RGBA rewrites opaque
    alpha 255 -> 254; split() must refuse such sources so the
    shipping split pages never inherit the defect silently."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = make_tree(pathlib.Path(self.tmp.name) / "game")
        self.atlas = (self.root / "assets/characters/cast_ch1"
                      / "testling_core8dir_atlas.png")

    def tearDown(self):
        self.tmp.cleanup()

    def _quantize_atlas(self):
        img = Image.open(self.atlas).convert("RGBA")
        alpha = img.getchannel("A").point(
            lambda a: 254 if a == 255 else a)
        img.putalpha(alpha)
        img.save(self.atlas)

    def test_alpha_audit_signatures(self):
        hard = ps.alpha_audit(self.atlas)
        self.assertFalse(hard["quantized_alpha"])
        self.assertEqual(hard["alpha254"], 0)
        self.assertGreater(hard["alpha255"], 0)
        self._quantize_atlas()
        bad = ps.alpha_audit(self.atlas)
        self.assertTrue(bad["quantized_alpha"])
        self.assertEqual(bad["alpha255"], 0)
        self.assertGreater(bad["alpha254"], 0)
        # Genuine semi alpha (fade/shadow) with an opaque body
        # is not the quantization signature.
        fade = pathlib.Path(self.tmp.name) / "fade.png"
        img = Image.new("RGBA", (64, 64), (10, 20, 30, 255))
        img.paste(Image.new("RGBA", (64, 16), (10, 20, 30, 90)),
                  (0, 48))
        img.save(fade)
        self.assertFalse(ps.alpha_audit(fade)["quantized_alpha"])

    def test_split_refuses_quantized_source(self):
        self._quantize_atlas()
        out = pathlib.Path(self.tmp.name) / "out"
        with self.assertRaises(ps.SplitError) as ctx:
            ps.split(ps.plan_all(self.root), out, self.root)
        self.assertIn("quantized-alpha", str(ctx.exception))
        self.assertFalse(out.exists())

    def test_split_override_allows_quantized_source(self):
        self._quantize_atlas()
        out = pathlib.Path(self.tmp.name) / "out"
        manifest = ps.split(ps.plan_all(self.root), out,
                            self.root,
                            allow_quantized_alpha=True)
        self.assertGreater(manifest["totals"]["output_pages"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
