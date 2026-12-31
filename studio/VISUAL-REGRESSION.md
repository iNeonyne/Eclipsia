# Seeded visual regression — Eclipsia

Adopted 2026-12-30 (workflow research item 8, owner adopted Stage B).

## Decision: reuse existing golden diff, no new tool

The existing self-test compare
(`~/workspace/your_files/selftest/lane1-boot-render/golden_compare.py`) is
already diff%-capable with per-channel tolerance — **not** naive byte
equality. Per research item 8 ("adapt only if naive equality"), pixelmatch
(ISC) and odiff (MIT) are therefore **not installed**; one diff tool only.
The compare was vendored into the repo so the gate is self-contained:
`studio/tools/visual_regression/golden_compare.py` (same CLI/semantics,
plus `--json` evidence; Pillow only). SSIM/LPIPS stay parked.

## Contract

- **Fixed capture conditions**: same camera, light, seed, pose/frame count,
  resolution **640** (640×360 proofs; owner 640 pick) for every compared
  pair. A diff between differently-seeded/lit captures is meaningless.
- **Baseline = owner-approved only.** A baseline PNG becomes golden only
  after owner look verdict on that exact image; record verdict + date next
  to the baseline. The tool deliberately has **no `--update-golden`** —
  re-baselining is a deliberate, recorded act, never a CI side effect.
  (The lane1 boot golden predates this contract: it is a determinism
  baseline, not an owner-approved look baseline — label it as such wherever
  used, and replace with an owner-approved 640 capture at Slice Proof.)
- **diff% is evidence, never a quality score.** It answers "did pixels
  change vs the approved baseline?", not "is it good?". Quality remains
  independent QC ≥85 + style ≥85 + owner verdict. Never put diff% in a
  QC score, Space verdict card as a grade, or gate table as art PASS.
- Threshold default 1.0% differing pixels, channel tolerance 8 (absorbs
  GPU/driver rounding; lane1 proved 0.0000% run-to-run on llvmpipe).
  Size mismatch = FAIL (exit 2), never silently resized.
- Diff image (`--diff-out`, red = changed) is the Space/review evidence;
  attach it, don't just quote the number.

## Usage

```bash
python3 studio/tools/visual_regression/golden_compare.py \
    golden_640.png capture_640.png --diff-out diff.png --json evidence.json
# exit 0 PASS (diff% <= threshold) / 1 FAIL / 2 usage-IO-size
```

## Evidence (actual runs 2026-12-30)

- Self-test 640×360 pair: identical `PASS diff_pct=0.0000%`, mutated
  `FAIL diff_pct=25.0000%` (`run_selftest.sh`).
- Real lane1 boot proof: golden vs output `PASS diff_pct=0.0000%`
  (1280×720), vs mutated `FAIL diff_pct=25.1086%`.
- Real Elyra model2 640×360 day proof vs itself `PASS diff_pct=0.0000%`,
  vs magenta-block mutation `FAIL diff_pct=6.2500%`. (Proof image only;
  model2 itself is owner-rejected — regression evidence ≠ approval.)

## Temporal regression (owner adopted 2026-12-30 16:11)

Stills regression cannot see flicker/z-fighting/popping. For moving
surfaces (animation, water/grass/lamp shaders, day/night, camera,
LOD swap, Slice Proof) the proof is a sequence, per
WORKFLOW-ADAPTS.md §5: in-engine 640×360, ≥30 frames / 1 s, clip +
contact sheet (≥6 frames) + first/last stills, deterministic stepped
time where possible.

- Compare consecutive frames with the same compare tool: report
  mean/max differing-pixel % across the sequence. Expected-motion
  regions changing is normal; static regions changing frame-to-frame
  is a flicker/z-fight finding, reported as its own axis
  PASS/FAIL/NOT RUN — never hidden inside a mean.
- Baseline sequences follow the same rule as baseline stills:
  owner-approved only, no auto-update, re-baselining is a recorded
  deliberate act.
- Loop seam check: last frame vs first frame diff stated for looping
  animation/shaders.
