# gltfpack — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Companion contract: `workflows/41-asset-pipeline-import-validation.md`
> §7.2 (allowed/banned optimiser flags) — that file wins on conflict.
> Local record: `tools/APPS.md (machine-local record, wiped/not in repo)`.

## Version / path / licence
- **gltfpack 1.3** (meshoptimizer, zeux), `tools/bin/gltfpack (machine-local, wiped)`
  (4.0 MB native binary, reinstalled 2026-12-27 for the 3D iso pivot;
  ubuntu zip SHA-256 matched GitHub release digest per APPS.md).
  **MIT.** Verified locally: `tools/bin/gltfpack -h` prints `gltfpack 1.3`.
- A second copy rides inside glTF Transform's npm deps
  (`tools/gltf/…`); the native `tools/bin/gltfpack` is preferred —
  one pinned binary, no Node in the loop.

## Eclipsia use
- **Restricted GLB optimiser for static props/kit** when inspect shows a
  real problem (too many meshes/nodes/surfaces): merge-by-material,
  prune/collapse redundant nodes, vertex-cache/fetch reordering —
  in **no-quantization, no-compression mode only** (below).
- **LOD-copy simplification** (`-si`) for proven over-budget statics,
  never the only LOD0; lock borders (`-slb`) on kit pieces.
- JSON report (`-r report.json`) as manifest evidence: before/after
  mesh/material/vertex counts, not just bytes.
- What it is good at upstream (web): quantization + meshopt compression
  for download size. **That headline use is banned here** — see below.

## When NOT to use — CRITICAL Godot/Blazium limits
Godot 4 **refuses required extensions** gltfpack emits by default
(playbook 41 §0.3/§7.2; assume Blazium = stock Godot until a recorded
0.9.149 smoke test proves otherwise):

| Banned flag | Emits | Why banned |
|---|---|---|
| *(default, no flag)* | required `KHR_mesh_quantization` | Refused on import. **Defaults are unsafe.** |
| `-c` / `-cc` / `-cz` / `-cf` | `EXT_`/`KHR_meshopt_compression` | Refused; `-cf` fallback still unproven |
| `-tc` / `-tu` (KTX2/Basis), `-tw` (WebP) | `KHR_texture_basisu` / `EXT_texture_webp` | Unproven in Blazium + palette-shift risk for pixel textures; status `NOT RUN`, not assumed |
| `-mi` | `EXT_mesh_gpu_instancing` | Unproven; use Blazium MultiMesh |
| `-vp/-vt/-vn/-vc`, `-at/-ar/-as` tuning | quantization precision | Meaningless/banned with `-noq`; do not "tune" your way back |
| Blender Draco export (adjacent) | `KHR_draco_mesh_compression` | Same refusal class |

Also NOT for:
- **Rigged characters/enemies as a join/merge step.** Merging/flattening
  destroys skeleton structure, named sockets, collision-suffix nodes
  (`-colonly` etc.), per-part fade splits (roof/wall occlusion),
  animation targets. Characters: no join; if gltfpack touches one at
  all, `-noq -kn -km`, preserve animation, import + anim test — and
  prefer fixing in Blender instead.
- Shrinking the APK by bytes alone: file size ≠ FPS. 276 meshes cost
  more than tri count (well v2, playbook 41 §9.1). Optimise
  node/surface count first; Godot compresses meshes itself on import.
- Texture resizing to fix texel density (`-ts/-tl`): density drift.
  Fix size at paint/export time; resize only with a density argument.

## Step workflow
1. **Inspect first, always** (glTF Transform): meshes, materials,
   textures, extensions, draw-call proxy. No problem shown = no pass.
2. Confirm the asset class allows merging: static prop/kit yes;
   house shell only if roof/front-wall fade split survives; rigged no.
3. Run the safe command (below) to a **new file**, never in place;
   keep the Blender-exported GLB as the regenerable source output.
4. **Extensions audit**: parse output JSON chunk; `extensionsRequired`
   ∩ {Draco, EXT/KHR meshopt, `KHR_mesh_quantization`,
   `KHR_texture_basisu`, `EXT_texture_webp/avif`} must be ∅.
5. Re-validate (`gltf-transform validate`), diff counts vs manifest
   (nodes/surfaces/tris/materials; suffix nodes still present).
6. **One-asset headless Blazium import** + scene walk + capture beside
   Elyra/well at gameplay zoom, day/night. An optimiser output that
   has not re-imported is `NOT RUN`, however small it is.
7. Record command line + tool version + before/after counts in the
   manifest. Independent agent reruns Layer B/C (proof claim).

## Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
GT=tools/gltf/node_modules/.bin/gltf-transform
$GT inspect  asset.glb
$GT validate asset.glb

# ONLY engine-safe gltfpack route (playbook 41 §7.2):
tools/bin/gltfpack -i in.glb -o out.glb -noq -kn -km -r report.json
#   -noq  disable quantization -> no extensions (larger file: the point)
#   -kn   keep named nodes + meshes on named nodes (sockets/suffixes)
#   -km   keep named materials, disable named-material merging
#   -r    JSON report for the manifest

# LOD copy simplification (never the only LOD0; kit = lock borders):
tools/bin/gltfpack -i in.glb -o lod1.glb -noq -kn -km -si 0.5 -slb
#   -si R target tri/point ratio; -se E error cap (default 0.01)
#   -sa aggressive / -sp permissive: ticket-only, capture-compare

# Extensions audit (must print []):
python3 - <<'PY'
import json,struct,sys
d=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',d[12:16])[0]
g=json.loads(d[20:20+n]); print(g.get('extensionsRequired',[]))
PY
out.glb
```
Animation note: default resamples at 30 Hz (`-af`); `-noq` route still
reorders/prunes — verify clip names, loop flags, length after import.
`-ke` keeps extras only if the manifest actually uses them.

## Gotchas / failure modes
- **Running bare `gltfpack -i -o`** silently produces a quantized file
  Blazium refuses — or worse, imports empty. This is the #1 trap;
  "quantize-only is safe" is false for Godot (playbook 41 §13).
- `-noq` output can be **larger** than input on already-clean assets.
  That is correct behaviour, not a bug: win = fewer meshes/surfaces,
  or don't run it.
- Merging is by material: two parts sharing a material but needing
  separate visibility (roof fade, door swing, destructible) get fused.
  Feature list first, optimiser second.
- `-kn` protects *named* nodes only. Unnamed meaningful parts still
  collapse — name contract (playbook 41 §3) is a precondition.
- Simplify eats silhouettes and opens kit seams without `-slb`;
  iso distance is fairly constant, so a bad LOD pops visibly.
- Texture flags (`-tc/-tw/-ts/-tl/-tp`) change format/size inside the
  GLB and bypass the engine texture-import decision (lossless vs
  VRAM ETC2/ASTC, Nearest). Banned/unproven above — don't sneak them.
- Well v2 history: `-kn -km` 1.41 MB → 919 KB was a **size proof only**;
  import/look/FPS were `NOT RUN`. Never quote bytes as performance.

## QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Command used `-noq -kn -km`, no banned flag | recorded in manifest | any banned flag/default run | command not recorded |
| `extensionsRequired` audit = ∅ banned set | script output saved | any banned extension present | not parsed |
| `gltf-transform validate` errors = 0 | exit 0, warnings reviewed | errors > 0 | not run |
| Counts vs brief (meshes/surfaces/tris/materials) | within budget, suffix nodes present | over budget / suffix lost | not diffed |
| Headless Blazium import + scene walk | clean log, structure matches | import error / missing nodes | not imported |
| Capture vs reference (day/night, iso zoom) | silhouette/texel/palette hold | pop, seam gap, merged feature | no capture |
| Device FPS/thermal claim | measured on POCO X6 Pro | regression | **default: NOT RUN** |

## Verdict
~~**KEEP — restricted.** Keep the binary for `-noq -kn -km` static~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
merge/prune and LOD-copy simplification with the audit chain above.
Demote/ban every compression/quantization/texture-encode mode for
engine-bound GLBs until a recorded Blazium 0.9.149 smoke test (one
asset, import + capture + device) proves a mode — then update
playbook 41 §7.2 first, this file second.

## Sources
- https://meshoptimizer.org/gltf/
- https://raw.githubusercontent.com/zeux/meshoptimizer/b2330430776a95a1545f03fc7bf16927f8cadc59/gltf/README.md
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (1.3 pin, path, caution),
  `workflows/41-asset-pipeline-import-validation.md` §7.2/§8/§13,
  `tools/bin/gltfpack -h` (flag wording verified 2026-12-27).
