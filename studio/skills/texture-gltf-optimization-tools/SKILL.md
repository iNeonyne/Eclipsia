---
name: texture-gltf-optimization-tools
description: Use astcenc, KTX-Software (toktx/ktxinfo), gltfpack, and glTF-Transform for Eclipsia ASTC/KTX2 GPU texture compression and glTF/GLB inspection, validation, simplification, and meshopt optimization. Use for Android texture formats, .astc/.ktx2 encoding, GLB size/VRAM reduction, or checking a model before integration.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: toolchain
  domain: gpu-texture-gltf
---

# GPU texture / glTF optimization tools (Eclipsia local toolchain)

Docs-only skill. No bundled scripts. Tool truth: `~/workspace/tools/ENV.md`.
All binaries are symlinked in `~/workspace/tools/bin/`:
`export PATH="$HOME/workspace/tools/bin:$PATH"`.

## Installed versions and paths (ENV.md, verified 2026-12-29/30)

| Tool | Version | Path | Job |
|---|---|---|---|
| astcenc | 5.7.1 (ARM, avx2 build) | `~/workspace/tools/astcenc/` | ASTC encode/decode/test |
| KTX-Software | 4.4.2 (`ktx`, `toktx`, `ktxinfo`, `ktx2check`, `ktxsc`, `ktx2ktx2`) | `~/workspace/tools/ktx-software/` | KTX2/Basis (ETC1S/UASTC) encode + inspect |
| gltfpack (meshoptimizer) | 1.3 | `~/workspace/tools/gltfpack/` | one-shot GLB compress/simplify/KTX2 textures |
| glTF-Transform CLI | 4.5.1 | `~/workspace/tools/gltf-transform/` | inspect/validate/optimize GLB, fine-grained steps |

Verify flags against the installed binary (`<tool> --help` / `astcenc -help` /
`gltfpack -h`) before inventing options; web examples target other versions.

## ASTC — the Android texture route

- **Use astcenc for ASTC. This toktx build cannot ASTC-encode**
  (`--encode astc` = feature not included, verified 2026-12-29). KTX-Software
  here is for Basis/KTX2 (ETC1S/UASTC), not ASTC.
- Smoke-verified: PNG → `.astc` 6x6 thorough.

```sh
astcenc -cs in.png out.astc 6x6 -thorough     # -cs = LDR sRGB; -cl linear, -ch HDR
astcenc -ds out.astc roundtrip.png            # decode to eyeball/diff the loss
astcenc -ts in.png out.astc 6x6 -thorough     # test mode: quality metrics
```

- Block size = quality/size dial: 4x4 near-lossless and large, 6x6 balanced
  default, 8x8+ only for soft/background textures. Prove at game size on
  device-class hardware; ASTC is lossy and 1px detail/linework suffers first.
- sRGB vs linear must match the texture's role (colour = sRGB, data/normal
  = linear); a wrong profile is a visual bug, not a size win.
- Final 2D game: ASTC applies where the engine/import path actually consumes
  it (verify in Blazium/Unity import), not as a blanket PNG replacement.
  Shipped PNGs still follow pngquant → oxipng (see
  `sprite-image-pipeline-tools`).

## KTX-Software 4.4.2 (KTX2 / Basis)

```sh
toktx --t2 --uastc 2 out.ktx2 in.png     # UASTC: higher quality, larger (normals/ORM)
toktx --t2 --bcmp out.ktx2 in.png        # ETC1S: smaller (colour maps where size wins)
ktxinfo out.ktx2; ktx2check out.ktx2     # inspect + validate before integration
```

- ETC1S artifacts break normal/ORM maps — UASTC for those, ETC1S for colour.
- UASTC without supercompression can exceed the PNG; check bytes, not vibes.
- A `.ktx2` nobody's loader reads is dead weight: confirm engine support and
  transcoding path in the actual build before batch-encoding.

## glTF-Transform 4.5.1 (inspect first, then optimize)

```sh
gltf-transform inspect model.glb         # geometry/texture/draw-call report
gltf-transform validate model.glb        # spec validation, zero errors required
gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2
gltf-transform dedup in.glb out.glb; gltf-transform prune in.glb out.glb
gltf-transform meshopt in.glb out.glb    # geometry+animation meshopt
gltf-transform uastc in.glb out.glb      # KTX2 UASTC textures (shells out to toktx)
gltf-transform etc1s in.glb out.glb      # KTX2 ETC1S textures (needs toktx on PATH)
```

- `optimize` defaults may not fit the scene: inspect first, then pick steps.
- Never stack Draco **and** meshopt on one file; they are alternative
  encodings and the runtime decoder must match the choice.
- Keep names/animations/materials the game references; prune/dedup can strip
  things a later system expects. Diff inspect reports before/after.

## gltfpack 1.3 (meshoptimizer, one-shot)

```sh
gltfpack -i in.glb -o out.glb -cc              # meshopt compression
gltfpack -i in.glb -o out.glb -cc -tc          # + KTX2 (Basis) textures
gltfpack -i in.glb -o out.glb -cc -tu          # UASTC textures (quality, larger)
gltfpack -i in.glb -o out.glb -si 0.5 -se 0.01 # simplify to 50%, 1% error cap
```

- Texture classes: `-tc/-tu/-tq/-ts/-tl` accept `color,normal,attrib`
  classes (e.g. UASTC normals, ETC1S colour) — use them, don't blanket-encode.
- Simplification is a look decision: error cap set, silhouette checked at
  game size, LODs numbered. `-sa` (aggressive) only with explicit reason.
- Choose gltfpack (fast one-shot) **or** glTF-Transform (fine control) per
  asset and record which; running both blindly double-compresses.

## Verification (required, every asset)

1. `gltf-transform validate` zero errors + inspect before/after (tris,
   textures, bytes, draw calls).
2. Load in the running engine and screenshot at game size — a valid GLB can
   still have flipped normals, lost vertex colours, or broken tangents.
3. Decoder match: meshopt/Draco/KTX2 output needs the matching runtime
   support in the shipped build, proven on device, not assumed.
4. Report PASS / FAIL / NOT RUN honestly; optimized candidate ≠ final asset.

## Eclipsia overrides

- Current direction is 2D high top-down (Cainos anchor); 3D/GLB work is
  variants/parked unless the user reopens it. Do not batch-optimize parked
  meshes into "progress". M2 mesh rules and no-3D-model-sharing still apply.
- POCO X6 Pro class budgets: report size/VRAM/tris; device proof NOT RUN
  until measured on the phone.
- Keep editable sources; optimized GLB/KTX2/ASTC are derived outputs, never
  the only copy. Old different models stay as variants, not deleted.
- Related skills: `blender-export-pipelines`, `blender-game-optimization`,
  `blender-asset-qa`, `blazium-performance`. This skill owns the CLI
  compression/inspection layer beneath them.
