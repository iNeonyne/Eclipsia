#!/usr/bin/env python3
"""Synthetic tests for rd_mimic.py — run: python3 test_rd_mimic.py"""
import hashlib, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "rd_mimic.py")
sys.path.insert(0, HERE)
import rd_mimic as rd

PASS = FAIL = 0


def check(name, cond, extra=""):
    global PASS, FAIL
    if cond:
        PASS += 1; print(f"PASS {name}")
    else:
        FAIL += 1; print(f"FAIL {name} {extra}")


def run(args, cwd):
    r = subprocess.run([sys.executable, TOOL] + args, cwd=cwd,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{args}\n{r.stdout}\n{r.stderr}")
    return json.loads(r.stdout)


with tempfile.TemporaryDirectory() as td:
    # synthetic character: white bg, interior white highlight, red eyes,
    # gold shard detached, grey AA fringe ring
    img = np.full((200, 160, 4), 255, np.uint8)
    img[40:160, 50:110, :3] = (60, 30, 90)          # body purple
    img[55:75, 65:95, :3] = (240, 210, 190)          # face
    img[62:68, 70:76, :3] = (220, 20, 30)            # eye L
    img[62:68, 84:90, :3] = (220, 20, 30)            # eye R
    img[58:62, 76:84, :3] = (255, 255, 255)          # interior white highlight
    img[20:26, 74:86, :3] = (230, 180, 60)           # gold shard (detached)
    img[39, 50:110, :3] = (200, 200, 200)            # grey fringe row
    src = os.path.join(td, "in.png"); Image.fromarray(img).save(src)

    rep = run([src, "out.png", "--height", "120", "--colors", "16",
               "--report", "qa.json"], td)
    out = np.array(Image.open(os.path.join(td, "out.png")))
    check("colors<=16", rep["colors"] <= 16, rep["colors"])
    check("binary alpha", rep["alpha_values"] == [0, 255])
    check("transparent RGB zeroed", (out[out[..., 3] == 0, :3] == 0).all())
    check("interior white kept", rep["near_white_px"] > 0)
    pal = rep["palette"]
    check("red accent in palette", any(
        int(p[1:3], 16) > 150 and int(p[3:5], 16) < 90 for p in pal), pal)
    check("gold accent in palette", any(
        int(p[1:3], 16) > 180 and 120 < int(p[3:5], 16) < 220 for p in pal), pal)
    check("recon error reported", "recon_deltaE_mean" in rep)

    # determinism
    run([src, "out2.png", "--height", "120", "--colors", "16"], td)
    h = lambda p: hashlib.md5(open(os.path.join(td, p), "rb").read()).hexdigest()
    check("deterministic", h("out.png") == h("out2.png"))

    # outline inside budget
    rep = run([src, "out3.png", "--height", "120", "--colors", "16", "--outline"], td)
    check("outline within budget", rep["colors"] <= 16 and rep["outline_px"] > 0,
          (rep["colors"], rep["outline_px"]))

    # fixed palette round-trip: export then reuse -> identical colours set
    run([src, "out4.png", "--height", "120", "--colors", "16",
         "--palette-out", "pal.gpl"], td)
    rep = run([src, "out5.png", "--height", "120", "--palette", "pal.gpl"], td)
    check("fixed palette reuse", rep["colors"] <= 16 and h("out4.png") == h("out5.png"))

    # dither stays in palette
    rep = run([src, "out6.png", "--height", "120", "--colors", "8",
               "--dither", "0.05"], td)
    check("dither in budget", rep["colors"] <= 8)

    # magenta background auto-detect
    img2 = img.copy(); img2[img2[..., 0] == 255] = (255, 0, 255, 255)
    src2 = os.path.join(td, "in2.png"); Image.fromarray(img2).save(src2)
    rep = run([src2, "out7.png", "--height", "120", "--colors", "16"], td)
    check("auto bg colour", rep["background_color"] == "#ff00ff", rep["background_color"])
    check("magenta bg removed", rep["background_px_removed"] > 10000)

    # batch: shared palette across frames
    os.makedirs(os.path.join(td, "frames"))
    for i, shift in enumerate((0, 6, -6)):
        f = np.roll(img, shift, axis=1)
        Image.fromarray(f).save(os.path.join(td, "frames", f"f{i}.png"))
    rep = run(["frames", "batch_out", "--height", "120", "--colors", "16"], td)
    check("batch frames", rep["frames"] == 3)
    pals = [set(r["palette"]) for r in rep["files"]]
    check("batch shared palette", all(p <= set(rep["shared_palette"]) for p in pals))
    check("batch outputs exist", len(os.listdir(os.path.join(td, "batch_out"))) == 3)
    sizes = {tuple(r["size"]) for r in rep["files"]}
    check("batch same canvas (no jitter)", len(sizes) == 1, sizes)

    # sheet -> atlas + gif
    sheet = np.zeros((200, 320, 4), np.uint8); sheet[..., 3] = 0
    sheet[10:90, 10:70] = img[40:120, 50:110]
    sheet[10:90, 170:230] = img[40:120, 50:110]
    src3 = os.path.join(td, "sheet.png"); Image.fromarray(sheet).save(src3)
    rep = run([src3, "sheet_out.png", "--height", "100", "--width", "160",
               "--no-crop", "--sheet", "2x1", "--colors", "16"], td)
    check("sheet atlas", os.path.isfile(os.path.join(td, "sheet_out_atlas.json")))
    check("sheet gif", os.path.isfile(os.path.join(td, "sheet_out.gif")))
    check("sheet frame size", rep["frame_size"] == [80, 100], rep["frame_size"])

    # unit: palette builder does not waste slots on near-duplicates
    rng = np.random.default_rng(0)
    reds = np.tile(np.array([[200, 40, 40]]), (5000, 1)) + rng.integers(-6, 7, (5000, 3))
    others = np.array([[20, 20, 60], [240, 220, 200], [60, 160, 80],
                       [230, 180, 60], [120, 60, 160]] * 40)
    pal = rd.build_palette(np.vstack([reds, others]).astype(np.uint8), 8)
    lab = rd.srgb_to_oklab(pal.astype(float))
    d = np.sqrt(((lab[:, None] - lab[None]) ** 2).sum(axis=2))
    d[d == 0] = 9
    check("no near-duplicate palette slots", d.min() > 0.03, round(float(d.min()), 4))

    # QC v2 regressions: silent failures must fail loudly
    def run_fail(args):
        r = subprocess.run([sys.executable, TOOL] + args, cwd=td,
                           capture_output=True, text=True)
        return r.returncode != 0
    check("alpha-thresh>1 rejected", run_fail([src, "x.png", "--alpha-thresh", "1.5"]))
    check("negative width rejected", run_fail([src, "x.png", "--width", "-5"]))
    check("bad bg rejected", run_fail([src, "x.png", "--bg", "blue"]))
    check("bad bg hex rejected", run_fail([src, "x.png", "--bg", "#zzz"]))
    check("batch preview rejected", run_fail(["frames", "bo2", "--preview", "p.png"]))
    check("missing input rejected", run_fail(["nope.png", "x.png"]))
    # palette PNG round-trip in
    run([src, "out8.png", "--height", "120", "--colors", "16",
         "--palette-out", "pal.png"], td)
    rep = run([src, "out9.png", "--height", "120", "--palette", "pal.png"], td)
    check("palette png input", rep["colors"] <= 16 and rep["requested_colors"] <= 16)

print(f"\n{PASS} passed, {FAIL} failed")
sys.exit(1 if FAIL else 0)
