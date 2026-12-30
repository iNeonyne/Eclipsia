# Perf draw-call fix plan (Stage C, owner-adopted 2026-12-30)

Status: **PLAN ONLY — no scene/code changed by this lane. POCO NOT RUN**
(owner-gated). Sources: workflow research item 4
(`~/workspace/your_files/workflow-research-2026-12-30/README.md`) and
lane5 perf probe (`~/workspace/your_files/selftest/lane5-perf/README.md`,
Xvfb + llvmpipe, GL Compatibility, Blazium 0.9.149, `scenes/main.tscn`,
internal 482×272 in that run; owner resolution pick is now **640** wide).

## Current state: 1,923 draw calls (measured, headless renderer state)

| Fact (lane5, identical across 3 runs) | Value |
|---|---|
| Draw calls median = max | **1,923** (FAIL vs >500) |
| Objects / primitives in frame | 1,923 / 85,042 |
| Nodes / MeshInstance3D / MultiMesh nodes | 425 / 407 / 2 |
| Instanced surfaces | 409 |
| Unique meshes / unique tris / instanced tris (est) | 407 / 14,466 / 28,892 |
| Unique materials / textures | 89 / 1 (ViewportTexture) |
| Shadow lights / shadow casters | 1 / **407** |
| Texture / video / buffer memory | 10.07 / 16.83 / 6.76 MiB (PASS) |
| Frame time | headless software-GL only — **NOT POCO FPS, never quote as device** |

### Cause (arithmetic estimate from audit, not per-pass measured)

1. **383 GLB parts**: most of the 407 MeshInstance3D are individual GLB
   primitives (house GLB alone 242 primitives, Elyra 53). Each part is its
   own surface → its own draw, even though triangles total only ~29k.
2. **Outline `next_pass` doubles GLB draws** in the main pass:
   `game3d/scripts/main.gd` `mat_color(..., outline=true)` sets
   `m.next_pass = hull_mat` (inverted hull, `#4f2913`). Every outlined part
   is drawn twice.
3. **407 shadow casters** redrawn into a 4-split directional shadow map
   (positional shadow atlas 4096). Small props/grass-adjacent parts pay
   shadow draws for shadows nobody can see at 640.
4. 89 unique materials prevent batching even where geometry is static.

Triangles and memory are tiny; the scene is **draw-call-bound by
construction**. Grass already does it right: 1,200 instances, 1 MultiMesh.

## Target

- **≤500 draw calls target, ≤800 cap (guardrail, not wall:
  quality > caps, POCO device proof decides — never cut visible
  quality to fit the number)**, worst sampled frame, at
  **640** internal width, same camera pose set as lane5 probe.
- Reconcile with lane5 `budgets.json` (target 300 / FAIL >500): keep 300
  as stretch, adopt ≤500 pass / 501–800 usable-for-device-proof-only /
  >800 FAIL until first POCO capture calibrates. Update `budgets.json`
  only when the perf lane is merged into the repo (separate lane).
- Memory budgets unchanged (tex ≤256 MiB, video ≤512 MiB — currently PASS
  with huge headroom; merging must not regress them).
- No FPS claim until POCO capture (below). Headless PASS = "no obvious
  blowout", not "fast on device".

## Fix levers (in expected-impact order)

### 1. Merge static geometry per material, on the shared atlas
- Static GLB parts (house, well, trees, terrain props, fences, clutter
  that never moves/animates) merge into **one ArrayMesh surface per
  material** per chunk (see chunking). Target: house 242 parts → ≤8
  surfaces; whole static set 383 parts → ≤40 surfaces.
- Prerequisite: **one shared atlas** (candidate `a3d4de24` named by
  coordinator; not found in repo/git at plan time — verify which artifact
  that hash names before building on it) + one toon material family, so
  "per material" actually collapses. Vertex colour / atlas UV rect per
  part instead of 89 materials. UV rects need ≥2 px extruded padding
  (see `ATLAS-COMPRESSION-TRIAL.md`).
- Merge at build/import time (offline tool or editor script producing a
  merged GLB/ArrayMesh resource), **not** runtime per-frame. Keep source
  GLBs local as variants; merged output is a derived candidate, QC ≥75 +
  style ≥75 + owner look verdict before it replaces anything.
- Do NOT merge: Elyra/cast (animated), anything with stepped-animation
  sway, doors/interactables that move, hero props needing own outline.
- Collision/Y-sort proxies stay as separate invisible nodes; merging
  visuals must not merge gameplay volumes.

### 2. MultiMesh for repeats
- Repeated identical props (grass already done; add: fence posts, stones,
  flowers, roof tiles/shingles if instanced, trees of same variant,
  crates/barrels, lanterns' bodies) → one MultiMeshInstance3D per
  (mesh, material) per chunk. Per-instance colour via instance colour
  where palette variation is needed, not new materials.
- `cast_shadow` off for small MultiMesh clutter (below); custom AABB set
  so culling is per-chunk, not per-instance-pop.

### 3. Outline discipline: hero/near only
- Inverted-hull `next_pass` only on: Elyra/cast, hero interactables, and
  near-camera foreground silhouettes where the outline carries the look.
- Static merged architecture/terrain: **no next_pass** — bake the read
  into palette contrast / trim geometry / atlas edge darkening instead.
  This alone removes roughly one full redraw of every outlined GLB part.
- If a merged chunk needs an outline read, outline the merged surface
  once (1 extra draw per chunk), never per original part.
- Verify look at 640 game size in context; outline removal is a style
  change → owner verdict, QC style ≥75 gate. Candidate ≠ done.

### 4. Shadow discipline
- `cast_shadow = OFF` for: grass/small clutter, tiny props, godray quads
  (already off), anything whose shadow is sub-texel at 640, merged
  ground/terrain receivers.
- Keep casters: buildings, trees, cast, large props — the silhouettes
  that ground the scene. Budget: **≤80 shadow casters** in slice view.
- Reduce directional splits 4 → 2 if shadow quality at 640 holds
  (verify visually); cap shadow distance to slice view, not whole map.
  Positional atlas 4096 → trial 2048 (only 1 shadow light today).
- Fake/blob shadows or baked AO decals for small props if grounding is
  lost — cheaper than real casters, style-checked.

### 5. Visibility-range clutter cull (fade OFF)
- `GeometryInstance3D.visibility_range_end` (+ margin) on clutter
  MultiMeshes/small props so off-view clutter costs zero draws.
- **`visibility_range_fade_mode = DISABLED` (fade off)** — fade uses
  transparency/dither paths that break the pixel look and can cost more
  than they save on mobile. Hard pop at range edge, placed beyond the
  640 view/frustum margin so players never see it.
- Occlusion culling already enabled in `project.godot`; keep, verify it
  isn't costing more CPU than it saves on POCO (logger + Arm capture).

### 6. Chunking
- Split static merged geometry + MultiMeshes into spatial chunks
  (e.g. per plot / ~16–24 m cells, aligned to Watabou layout blocks) so
  frustum/occlusion culling drops whole chunks. One mega-merged mesh for
  the whole town defeats culling and re-inflates draws off-screen.
- Chunk = merge unit + MultiMesh unit + visibility unit. Streaming later
  loads/unloads chunks; don't build streaming now (slice first).

## Staged steps, each verified before the next

Verification harness for every step: lane5 perf lane rerun
(`run_perf.sh` → `check_perf_budget.py`) on the same scene/poses, plus a
640 capture for look. Record draws/objects/prims/casters/materials in the
step PR/ledger line. A step that doesn't move its metric is reverted,
not stacked.

| # | Step | Expected effect | Verify (PASS criteria) |
|---|---|---|---|
| 0 | Baseline rerun at 640 (probe poses), freeze numbers | Reproducible 1,923-class baseline at owner resolution | metrics.json archived; checker FAILs draws as today |
| 1 | Shadow discipline only (casters off small, splits trial) | −several hundred shadow draws | casters ≤80; draws drop; 640 shot: grounding intact, QC style check |
| 2 | Outline hero/near only | Removes ~1× outlined-part redraw | draws drop by outlined-part count; owner look verdict on 640 shot |
| 3 | Shared atlas + material collapse (89 → ≤12) | Enables merge; fewer state changes | material count in audit; palette/look unchanged at 640 |
| 4 | Merge static per material per chunk | 383 parts → ≤40 static surfaces | MeshInstance/surface counts; draws ≤800 cap; collision/Y-sort spot checks |
| 5 | MultiMesh repeats + visibility cull (fade off) | Clutter → handful of draws | MultiMesh instance audit; no visible pop in camera sweep capture |
| 6 | Chunking pass if still >500 | Off-view chunks culled | worst-pose draws **≤500**; checker PASS |
| 7 | POCO capture with in-code logger (below) | First real FPS/frame-time truth | 60 s log: p50/p95/p99 frame time, draws, mem; budgets calibrated/locked or plan revised |

Steps 1–2 are cheap and reversible — do them before any merge tooling.
Step 3–4 depend on the atlas candidate being identified/QC'd; don't merge
onto an unapproved atlas.

## Device proof order (POCO X6 Pro, owner-gated, NOT RUN)

1. **In-code logger first** (free, no new tooling): staged candidate
   `studio/perf/perf_logger.gd` — 60 s capture to `user://`, draw calls /
   primitives / FPS / frame-time percentiles. See its header for
   integration. This is the first number allowed to be called POCO FPS.
2. **Arm Performance Studio second** (free; Mali-G615 in Dimensity
   8300-Ultra supported per research item 4) — only if logger shows a
   GPU-bound or unexplained frame cost. Needs owner device session;
   install/connection NOT RUN.
3. **AGI / RenderDoc parked** — second opinion only if Arm + logger
   disagree or a specific draw/pass must be inspected. POCO AGI support
   and Vulkan-vs-GLES renderer path are unverified (research); don't
   spend lane time until a question exists that only they answer.
   Perfetto rejected for GPU (research).

## Risks / non-goals

- Merging kills per-part animation/editability → source GLBs kept local
  as variants, merged = derived; re-merge is a build step, not hand work.
- Outline/shadow removal can flatten the look → every step ships a 640
  in-context shot; style <75 or owner reject = revert that step.
- GL Compatibility (current) vs Mobile/Vulkan renderer cost differs;
  headless draws transfer, frame times do not. Renderer decision is a
  POCO-capture output, not a plan assumption.
- No HLOD/auto-LOD now (texel popping, research park); revisit only if
  POCO profile proves need after ≤500 draws.
- GLBs stay local (LFS exceeded); no push/publish/spend in this lane.
