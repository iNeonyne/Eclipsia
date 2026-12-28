# glTF Transform CLI — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Companion contract: `workflows/41-asset-pipeline-import-validation.md`
> §7.2/§8.2 — that file wins on conflict. Local record:
> `tools/APPS.md (machine-local record, wiped/not in repo)`.

## Version / path / licence
- **@gltf-transform/cli 4.5.1**, `tools/gltf/node_modules/.bin/gltf-transform (machine-local, wiped)`
  (npm local install, `--ignore-scripts`, ~66 MB with deps incl. its
  own gltfpack copy — native `tools/bin/gltfpack` preferred for packing).
  **MIT.** Verified locally: `--version` → `4.5.1`, command list via
  `--help`, per-command help via `help <command>`.
- Node tool: deterministic, scriptable, headless — fits agent CI.
  No network use (`--allow-net` stays off; inputs are local files).

## Eclipsia use
- **Primary GLB inspector/validator** (Layer B, playbook 41 §8.2):
  `inspect` for meshes/materials/textures/extensions/draw-call proxy,
  `validate` (Khronos validator; nonzero exit on errors) as the gate.
- **Safe cleanup passes** on engine-bound GLBs: `dedup`, `prune`,
  `weld`, careful `resize` — no compression extensions emitted.
- **Static-only `join`** to cut draw calls when inspect proves mesh
  count is the cost (well v2: 276 meshes), with named-node protection.
- **`simplify` for LOD copies** / proven over-budget statics, with
  error cap + border lock + capture-compare.
- Before/after evidence for the manifest: counts, not just bytes.
  Well test locally: optimize 1.41 MB → 879 KB was quantize+512
  textures = **size proof only, engine-unsafe** (see bans).

## When NOT to use
- **`optimize` with defaults — banned.** Default chain (verified in
  local `help optimize`): dedup → instance → palette → flatten →
  join (incl. named) → weld → simplify → resample → prune → sparse →
  texture-compress auto (≤2048) → **`--compress meshopt`**. That
  emits `EXT_meshopt_compression` Blazium refuses, and flatten/join
  silently destroys names, collision suffixes, sockets, skeletons.
  If `optimize` is ever used, every dangerous step is explicitly off
  (command below) — individual passes are still preferred.
- **Never join/flatten rigged characters/enemies.** Join implicitly
  runs dedup+flatten; skeleton, skin weights, animation targets and
  named sockets do not survive as contracted. Rigged = inspect/
  validate/dedup/prune only, then import + anim proof.
- Banned emitters for engine-bound GLBs (playbook 41 §7.2):
  `draco`, `meshopt`, `quantize` (required `KHR_mesh_quantization`
  refused), `etc1s`/`uastc` (KTX2/Basis unproven), `webp`/`avif`
  texture extensions unproven, `instance` (`EXT_mesh_gpu_instancing`
  unproven — use MultiMesh), `palette` (merges materials into palette
  textures; breaks shared `mat_*` contract + pixel palette).
- Not a modeller/UV tool: `unwrap`/`tangents` only on ticket
  (tangents only if normal maps adopted); fix source in Blender.
- Not a texture-pipeline shortcut: `resize` without a texel-density
  argument = density drift; engine import decides lossless vs VRAM.

## Step workflow
1. `inspect` + `validate` the Blender-exported GLB; record counts.
   No problem shown = no optimisation pass.
2. Pick **one** pass for the proven problem (table below), output to
   a new file, never in place. Source GLB stays regenerable.
3. Re-`inspect` + `validate`; diff meshes/surfaces/tris/materials/
   textures/animations; confirm suffix nodes (`-colonly`…) survive.
4. Extensions audit: `extensionsRequired` ∩ banned set = ∅.
5. One-asset headless Blazium import + scene walk + capture
   (day/night, iso zoom, beside Elyra/well). Not re-imported = `NOT RUN`.
6. Manifest: command line, version, before/after counts, gate table.
   Independent rerun for production (proof claim, makers don't self-QC).

| Problem (from inspect) | Pass | Notes |
|---|---|---|
| Duplicate accessors/textures/materials | `dedup` | Lossless; first resort |
| Unreferenced data, unused attributes | `prune` | Watch solid-texture→factor conversion |
| Split vertices blocking simplify | `weld` | Before `simplify` |
| Many static meshes, one material | `join --keepNamed true` | Static only; implicit flatten |
| Over-budget tris (LOD copy) | `simplify --ratio 0.5 --error 0.001 --lock-border true` | Lossy; capture-compare |
| Texture oversized vs density lock | `resize --width 256 --height 256` | Density argument required |

## Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
GT=tools/gltf/node_modules/.bin/gltf-transform
$GT --version
$GT inspect  asset.glb
$GT validate asset.glb        # nonzero exit = FAIL gate

# Safe cleanup (no compression extensions):
$GT dedup  in.glb out.glb
$GT prune  in.glb out.glb
$GT weld   in.glb out.glb
$GT resize in.glb out.glb --width 256 --height 256

# Static join only — protect named nodes/meshes:
$GT join in.glb out.glb --keepNamed true
#   --keepMeshes true = only join primitives inside same mesh (safer)

# LOD-copy simplify (weld first; error = fraction of mesh radius):
$GT weld     in.glb welded.glb
$GT simplify welded.glb lod1.glb --ratio 0.5 --error 0.001 --lock-border true

# optimize ONLY fully disarmed (prefer individual passes above):
$GT optimize in.glb out.glb --compress false --texture-compress false \
  --instance false --palette false --flatten false --join false \
  --simplify false --texture-size 256
#   verify with inspect that nothing else moved; texture-size still caps!

# Extensions audit (must print []):
python3 - <<'PY'
import json,struct,sys
d=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',d[12:16])[0]
g=json.loads(d[20:20+n]); print(g.get('extensionsRequired',[]))
PY
out.glb
```

## Gotchas / failure modes
- **Defaults are web-first**: meshopt compression, join-named,
  instance-min 5, palette-min 5, texture cap 2048. Every default must
  be read (`help optimize`) before any `optimize` run — version bumps
  can add steps. Pin stays 4.5.1 until re-audited.
- `join` on reused meshes can **increase** vertex count (help text
  warns); inspect before/after, don't assume smaller = faster.
- `prune` removes "unreferenced" data — a socket/empty a script looks
  up by name, or a not-yet-wired animation, can look unreferenced.
  Diff node names, not just counts.
- `simplify --ratio 0` + tiny error (the optimize default shape)
  still changes geometry; LOD0 stays the Blender original unless a
  ticket proves otherwise. Split-vertex topology limits the simplifier.
- `dedup` merging materials can collapse two `mat_*` that must stay
  separate for external-material override or fade. Check names after.
- Embedded-texture duplicates: dedup helps, but shared atlas should
  be extracted/shared at import (playbook 41 §7.3), not copied per GLB.
- Validate PASS ≠ engine PASS: spec-valid quantized/meshopt files
  still fail Blazium import. Extensions audit + import are separate gates.

## QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| `inspect` before/after recorded | counts in manifest | bytes-only claim | not inspected |
| `validate` errors = 0 | exit 0, warnings reviewed | errors > 0 | not run |
| No banned emitter/default `optimize` | command recorded, disarmed | draco/meshopt/quantize/KTX2/WebP/instance/palette used | command unknown |
| Rigged asset not joined/flattened | skeleton/clips intact post-import | join/flatten on rigged | not checked |
| `extensionsRequired` audit = ∅ banned | script output saved | banned extension present | not parsed |
| Headless Blazium import + capture | clean, look holds | import error / visual break | not imported |
| Device FPS claim | measured on device | regression | **default: NOT RUN** |

## Verdict
~~**KEEP — primary inspector/validator + restricted cleanup.**~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
`inspect`/`validate`/`dedup`/`prune`/`weld` are the default GLB gate;
`join`/`simplify`/`resize` are ticket-scoped with proof; `optimize`
defaults and all compression-extension emitters are demoted/banned
for engine-bound files until a recorded Blazium smoke test + playbook
41 §7.2 update says otherwise.

## Sources
- https://gltf-transform.dev/cli
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (4.5.1 pin, well test, bans),
  `workflows/41-asset-pipeline-import-validation.md` §7.2/§8.2/§13,
  `gltf-transform --help` / `help optimize|join|simplify` (verified 2026-12-27).
