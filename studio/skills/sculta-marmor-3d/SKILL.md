---
name: sculta-marmor-3d
description: >
  Eclipsia headless scripted 3D: Sculta 0.6.0 and Marmor 0.8.0 pipe-language modelling,
  strict eval, render/inspect proof and GLB export for props and blockouts. Use when
  building exact-dimension 3D props/blockouts from scripts. Not for sculpted characters,
  Blender work (blender-* skills) or generated meshes (meshy/tripo skills).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Sculta + Marmor (scripted headless 3D)

> Eclipsia locks win: Chapter 1 first, 2D high top-down final game — 3D here serves props,
> blockouts and reference only unless user redirects. No mob/character 3D models until user
> says so. Candidate never final without QC + user verdict. Verified 2026-12-30 (SOURCE.md).

## What they are / installed truth
- **Sculta 0.6.0** `~/workspace/tools/bin/sculta` (+ `sculta-mcp`), MIT, wrong-nebula/sculta. ENV.md: doctor PASS, Elyra primitive blockout + dagger prop strict-eval PASS, GLB + quad PNG. Good for props/blockouts, not sculpted characters.
- **Marmor 0.8.0** `~/workspace/tools/bin/marmor` (+ `marmor-mcp`); docs-only folder `~/workspace/tools/marmor/` holds README/LICENSE/NOTICE (no binary there). Marmor is a GPL-3.0-or-later fork of Forma (Sculta's former name) by AndreaDev3D: same pipe language plus materials/painting, animation, game_ready LOD/collision, bundled agent skills. Smoke PASS 2026-12-30: both eval'd `box(1,1,1)` strict → watertight GLB.
- **GPL caution**: Marmor binary use is fine; do not copy its bundled skill text/code into the repo/game without licence review. Read its guides on demand instead: `marmor skills` lists 21 topics, `marmor skills NAME` prints one. Likewise `sculta spec [--topic T]` / `marmor spec --topic T` print the language — consult before writing scripts, don't guess syntax.

## Workflow
```bash
~/workspace/tools/bin/sculta eval --strict --scene --out prop.glb --render prop.png script.pipe
~/workspace/tools/bin/marmor eval --strict --scene --out prop.glb --render prop.png script.pipe
~/workspace/tools/bin/sculta inspect prop.glb        # measure an existing mesh
~/workspace/tools/bin/marmor lint --strict script.pipe
```
1. Script named parts with real dimensions; `--scene` or only the last part exports (classic silent-loss bug).
2. `--strict` always: non-manifold/boolean-shift failures must fail loud. Read the report: `WT=ok`, `NM=0 B=0`, volume, bbox vs intended size.
3. Render quad view + inspect numbers; proof at intended game size/context, not just a pretty render.
4. Pick tool: Sculta for plain exact props (MIT, proven here); Marmor when materials/painting, LOD/collision packaging or its topic guides are needed — and record why, since outputs/licence differ.
5. Keep the `.pipe` script as source beside the GLB; mesh without script is not reproducible.

## QC gate
Strict eval PASS + bbox/volume match + render reviewed + integration test in Blazium + independent QC + user verdict. Watertight ≠ looks right; render ≠ in-game.
