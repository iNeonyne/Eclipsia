# Lane2 — Pipeline Core (Eclipsia 3D-pixel rebuild)

Minimal one-project skeleton: the repeatable path from model source to
integrated, proven asset. Isolated folder only — Eclipsia repo
untouched, nothing deleted/committed/pushed/spent. Candidate only;
pivot/look verdict is the user's, QC >=75 with style-fit blocker,
device proof before scale-up. **POCO device proof: NOT RUN.**

Target look: Robert-K/godot-3d-pixel-art environment (MIT, attribution
in `project/vendor-license/`). Story/world/Elyra identity carry over;
this lane is pipeline, not art direction.

## Structure
```
lane2-pipeline/
  README.md                  this file: stages, budgets, verdicts
  docs/SLICE_PROOF_GATE.md   Slice Proof gate definition (before Gate 1A)
  qc/qc_ledger.csv           one row per asset (status/QC/verdict/proof)
  qc/README.md               ledger rules (one QC bar: 75)
  tools/model_pipeline.py    Blender/Marmor/Python route interface (stub)
  tools/proof_render.sh      import + render + verify, one command
  tools/verify_proof.py      PNG size + non-blank check
  proof/                     proof renders (480x270 -> 1280x720)
  project/                   THE one Blazium project (the game skeleton)
    project.godot            Mobile on Android, Compatibility desktop proof
    scenes/main.tscn         entry scene -> scripts/main.gd (proof scene)
    scripts/main.gd          proof scene: exercises the whole core
    scripts/rendering/       Robert-K texel camera + display (MIT)
    scripts/animation/       stepped_animation.gd (8-12 fps pose helper)
    scripts/sun.gd           sun_direction shader global (Robert-K)
    shaders/                 flexible_toon, inverted_hull_outline (#4F2913),
                             pixel_art_upscale, cloud_shadows (inc, unused)
    godrays/                 FAKE godray quads (labelled fake, not volumetric)
    assets/models/           GLBs copied from t3ssel8r-test-v3 (not moved)
    assets/materials/        shared .tres materials (empty: code-built for now)
    procedural/              runtime ArrayMesh modular builders (GDScript)
    generators/              offline sources beside outputs (.py/.pipe)
    vendor-license/          Robert-K MIT text + ATTRIBUTION.md
```

## Render core (what the proof exercises)
- 3D in `SubViewport` 480x270 (+2px padding for sub-pixel shift),
  MSAA off, ortho camera yaw 45 / pitch 30 dimetric (stated, never mix),
  texel-snapped camera + display texel-error shift (Robert-K), pixel-art
  box-filter upscale to 1280x720 window. 480->1280 is 2.67x non-integer;
  if chunkiness verdict wants clean integer, 640x360->1280x720 is 2x.
- Flexible Toon (cuts 3, wrap 0) flat colours; muted palette, outline
  **#4F2913 never black**.
- Outline = inverted hull `next_pass` — Mobile-safe. Depth+normal Sobel
  outlines need the Forward+-only normal buffer and would break on
  POCO/Mobile; do not adopt them. Hull cost = 1 extra pass per outlined
  mesh: outline hero/house/tree/character only, never ground/grass.
- Godrays = **FAKE** additive quads (Robert-K method), alpha ~0.03,
  modulated by sun/time/weather. Not volumetric, not shadow sampling.
- Stepped animation 12 fps (`SteppedAnimation`): walk swing, foliage
  sway. Camera stays texel-snapped smooth; UI stays native-res smooth.

## Pipeline stages (input -> output / check / failure action)
| # | Stage | Input | Output | Automated check | On failure |
|---|---|---|---|---|---|
| 0 | Target proof | reference/look target | approved keyframe at game size | user verdict recorded | no mass production; redo keyframe |
| 1 | Spec freeze | role list (exact count) | one-page spec + budgets | contradictions -> TRUTH.md | stop, resolve before making |
| 2 | Generate | `generators/*.py/.pipe` + seed | `assets/models/*.glb` | `tools/model_pipeline.py` dry-run/execute, strict eval (Marmor) | fix source, regenerate; keep old as variant |
| 3 | Recolour/style | GLB flat colours | toon + hull outline in scene | palette/outline #4F2913, no black | adjust albedo bands, not geometry |
| 4 | Proof render | asset in proof scene | `proof/*.png` 480x270->1280x720 | `tools/proof_render.sh` + non-blank verify | fix scene/camera, re-render |
| 5 | Independent QC | proof + budgets | ledger row, score >=75 | maker != reviewer, style-fit >=75 | redo failing axis only |
| 6 | Integration | QC-pass asset | in game scene, collision, anchors, export includes it | candidates/legacy excluded from export | fix hooks; asset stays candidate |
| 7 | Device proof | slice with asset class | POCO FPS/thermal/touch numbers | budgets below, Mobile renderer | cut effects/budgets before content |
| 8 | User verdict | integrated slice | final / redo | verdict in ledger | user's word final over QC |
| 9 | Scale | proven single lane | seeded variants, parallel lanes | per-variant ledger rows | back to stage 2 per variant |

## Budgets (chosen starting limits — name them as chosen, revise by proof)
- Internal res 480x270 (alt 640x360); window/device upscale Nearest/box.
- Renderer Mobile on Android; Forward+-only effects guilty until
  device-proven. MSAA 3D off.
- Draw calls target <~150 town view; repeats via MultiMesh chunks
  (one MultiMesh can't cull per-instance), shared materials.
- 1 directional shadow, atlas <=2048 production (4096 in proof only);
  small real-light budget (<=8), fake light pools/emissive first.
- Tris: prop <=2k, tree <=1k, character <=5k, house <=10k before
  LOD/merge (v3 house 9,676 = ceiling, decimate for multiples).
- Outline passes counted in draw calls; ground/grass never outlined.
- Textures flat/vertex colour first; ASTC/ETC2 atlases when painted.

## Reproduce
```
cd lane2-pipeline
bash tools/proof_render.sh            # import + render + verify
python3 tools/model_pipeline.py --route blender \
  --input project/generators/house.py \
  --output project/assets/models/house.glb   # dry-run interface check
```

## PASS / FAIL / NOT RUN (2026-12-30, this lane)
- Skeleton structure + attribution + ledger + gate doc: PASS (files above).
- Proof render 480x270->1280x720 non-blank: **PASS**
  `proof/proof_480x270_to_1280x720.png` (1280x720, 308,706 bytes,
  luminance stddev 15.33, 12,290 unique colours at 320x180; Blazium
  0.9.149 xvfb GL Compatibility, llvmpipe). House/Elyra/well/trees read
  in-scene; Elyra white bob + gold halo + purple outfit readable.
- Model pipeline interface stub (dry-run): **PASS** all 3 routes
  (blender/marmor/python resolve to installed tools, commands printed,
  nothing executed). `--execute` generation: NOT RUN in this lane.
- GDScript parse (gdparse): PASS. First render attempt FAILed on a
  `fract()` parse error in the stepped helper; fixed + timeout guard
  added to proof script, re-render PASS (recorded for honesty).
- Mobile-renderer shader compile: NOT RUN (desktop Compatibility proof).
- POCO FPS / thermal / touch / cold-start: **NOT RUN**.
- User look verdict on this skeleton: NOT RUN (owed; candidate only).
- Slice Proof gate: NOT PASSED (see docs/SLICE_PROOF_GATE.md).
