---
name: sprite-cut-tools
description: >
  Eclipsia sprite cutting toolchain: OpenCV deterministic alpha/connected-component fixes
  and MobileSAM prompted segmentation in the cut-tools venv. Use when cutting, cleaning
  or separating sprite sheets and source art. Not for pixel-art style (pixel-art),
  palette locking, or final cleanup verdict (user).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Sprite cut tools (MobileSAM + OpenCV)

> Eclipsia locks win: whole-sprite chibi, 1px outline, candidate never final without
> independent QC + user look verdict at game size. Verified 2026-12-30 (SOURCE.md).

## Installed truth
- venv `~/workspace/tools/cut-tools/venv` (Python 3.12): **OpenCV 5.1.0** headless (Apache-2.0, import smoke PASS 2026-12-30), torch CPU + torchvision, timm, numpy, pillow.
- **MobileSAM** repo `~/workspace/tools/cut-tools/MobileSAM` (Apache-2.0), weights `weights/mobile_sam.pt` (~39MB). Smoke script `~/workspace/tools/cut-tools/sam_smoke.py`.
- Run everything with the venv python: `~/workspace/tools/cut-tools/venv/bin/python script.py`. Never pip-install into system python for this lane.

## Order of operations — deterministic first
1. **OpenCV first**: alpha threshold, connected components (keep/drop islands by area + position), contour/bounding-box crops, flood-fill background removal, morphology cleanup. Reproducible, explainable, diff-able — this is the default path for sheet cuts.
2. **MobileSAM only when** deterministic cuts fail on larger source art: prompt with box + points, take mask as a *proposal*, then clean with OpenCV (components, hole fill, edge snap to alpha).
3. **Known limit (ENV.md smoke)**: at ~108px game size SAM merged black-on-black parts (cape IoU 0.484, scarf 0.472 vs fixed layers). Never overwrite layers/final sprites with raw SAM masks at game scale; segment big, downscale after.
4. After any cut: clean transparent RGB (no colour bleed in alpha=0 pixels), pad + anchor consistently, palette-lock with the established route, check 1px outline survived.

## Method rules
- Work on copies; source art untouched. Name outputs with method + params so a cut is reproducible.
- Measure, don't eyeball: component counts/areas, mask IoU vs reference where one exists, alpha histogram before/after.
- Batch only after one frame passes QC; a sheet-wide bad threshold multiplies damage.
- Proof = numbered before/after at game size + metrics; independent QC; user verdict final. "Cut cleanly" without game-size proof is NOT RUN.

## Not this skill
Style/palette decisions (`pixel-art`, tileset-style-matching), generation (sprite-gen), snapper comparisons (own lane; follow current user ruling in memory/ENV.md).
