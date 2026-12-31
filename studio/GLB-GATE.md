# Mechanical GLB gate — Eclipsia

Adopted 2026-12-30 (workflow research item 3, owner adopted Stage B).
Tool: `studio/tools/glb_gate/` (repo has no top-level `tools/`, so it lives
under `studio/tools/`; deduped — no prior GLB gate existed in repo).

**Validator/gate PASS ≠ art QC.** This gate only proves an export is
mechanically sound. Done still = gate PASS + independent QC ≥85 + style ≥85
+ integrated in `game3d/` + owner verdict (AGENTS-LEAN). A gate PASS on an
owner-rejected model changes nothing about the rejection.

## Usage

```bash
python3 studio/tools/glb_gate/glb_gate.py MODEL.glb --profile character
python3 studio/tools/glb_gate/glb_gate.py MODEL.glb --profile building \
    --uv-rect 0,0,0.5,0.5 --uv-padding 0.00195   # atlas sub-rect + 2px@1024
studio/tools/glb_gate/run_selftest.sh            # fixtures generated in /tmp
```

Exit 0 PASS / 1 FAIL / 2 usage-IO. `--json OUT` writes machine evidence.
GLBs are read in place, never copied or committed (LFS budget exceeded).

## Layers

1. **Khronos glTF-Validator** (Apache-2.0) — spec compliance. Installed
   2026-12-30 as official npm build `gltf-validator@2.0.0-dev.3.10` in
   `~/workspace/tools/gltf-validator/` (outside repo, like other toolchain).
   Gate auto-discovers it (`$GLTF_VALIDATOR_DIR` override); absent = WARN
   "NOT RUN", or FAIL with `--require-validator`.
2. **glTF-Transform `inspect` only** (MIT, v4.5.1 already in
   `~/workspace/tools/`). **BAN, explicit in code** (`BANNED_TRANSFORM_COMMANDS`
   + assert): `optimize dedup prune quantize draco meshopt resize weld
   simplify instance palette join flatten …` are never invoked — their
   defaults silently rewrite geometry/UVs/materials. Inspect is inventory
   evidence only.
3. **Custom checks** (`glb_gate.py`, stdlib only, no deps):
   - signed volume on closed shells (≤0 = inverted winding FAIL)
   - vertex-normal vs face-normal agreement (<0.90 FAIL)
   - missing/zero/NaN normals, NaN positions, index range, non-triangle modes
   - degenerate triangles, boundary + non-manifold edge counts
     (position-welded, so split-vertex exports count correctly;
     boundary = WARN open shell, FAIL with `--strict-closed`)
   - node contract: unique names; `COL_*` collision, `anchor_*` empty
     attachment nodes, `_LOD<n>` suffix preferred (`LOD<n>_` prefix accepted
     legacy); required per profile or `--require-col/-anchor/-lod1`
   - 1 material / 1 atlas: ≤1 render material, ≤1 baseColor texture
     (`COL_*` exempt; override `--max-materials/-textures`)
   - tri + primitive budgets on the largest **simultaneous** render set
     (one LOD level at a time, `COL_*` excluded) — file totals also reported
   - UVs inside `--uv-rect` inset by `--uv-padding` (bleed guard;
     `--allow-uv-wrap` only for intentional tiling)
   - banned extensions FAIL: `EXT_meshopt_compression`,
     `KHR_draco_mesh_compression`, `KHR_mesh_quantization` (Blazium/Godot
     import rejects them)

## Budgets (provisional defaults, NOT owner locks — override per asset)

| profile | max tris | max prims | requires |
|---|---|---|---|
| generic | 50,000 | 16 | — |
| prop | 2,000 | 4 | — |
| character | 15,000 | 12 | anchor_*, _LOD1 |
| building | 20,000 | 12 | COL_*, _LOD1 |

Prims are a draw-call proxy (perf lane owns the ≤500 scene target); tighten
when Slice Proof perf data exists. Do not raise a budget to make a FAIL go
away without recording why in the asset's evidence.

## Licences

Khronos glTF-Validator Apache-2.0 · glTF-Transform MIT (Don McCurdy) ·
gate/fixtures/compare code is Eclipsia's own, stdlib + Pillow (visual tool).

## Evidence

`studio/tools/glb_gate/SELFTEST-EVIDENCE.md` — actual runs 2026-12-30:
good fixture PASS, known-bad (inverted/no-normals/UV-out/2-material/
degenerate) FAIL, inverted-only FAIL, Elyra concept4 model2 read-only FAIL
(1 contract fail; geometry clean — see evidence; model is owner-rejected
regardless). Re-run `run_selftest.sh` after any gate change; a gate that
has not been seen to FAIL known-bad output is not a gate.
