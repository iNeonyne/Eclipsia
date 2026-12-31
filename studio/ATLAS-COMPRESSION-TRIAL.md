# Atlas compression trial plan (Stage C, owner-adopted 2026-12-30)

Status: **PLAN ONLY — NOT RUN. POCO-gated** (owner device session).
Source: workflow research item 12
(`~/workspace/your_files/workflow-research-2026-12-30/README.md`).
Companion: `studio/PERF-DRAWCALL-PLAN.md` (shared atlas is the merge
prerequisite; compression choice must not break the pixel palette).

## Question

For the shared atlas (candidate `a3d4de24` named by coordinator — verify
which artifact that hash names; not found in repo/git at plan time) at
**640** internal width on POCO X6 Pro (Dimensity 8300-Ultra, Mali-G615):
**Lossless vs ASTC 4×4 vs Basis (KTX2)** — which keeps palette fidelity
(pixel-art look, outline `#4F2913`, flat colour fields) at acceptable
memory/load cost?

Prior from research: pixel art — ETC2 worst, ASTC best compressed
(spritepilot Godot VRAM-compression write-up). ETC2 is therefore not a
trial arm; include only if a non-ASTC fallback device enters scope.

## Arms (same atlas, same scene, same 640 capture poses)

| Arm | Encoding | Expected trade |
|---|---|---|
| A | Lossless (PNG import, no VRAM compression) | Reference truth for palette; largest VRAM/download |
| B | ASTC 4×4 (Blazium import VRAM compression, ASTC) | ~8 bpp; best compressed fidelity per research; Mali-G615 supports ASTC |
| C | Basis Universal in KTX2 (ETC1S and/or UASTC — pick one after KTX2-in-GLB check) | Smallest download, transcodes on device; palette drift risk highest (ETC1S), UASTC closer to ASTC |

Fixed across arms: atlas pixels, UV rects, padding, mipmaps setting
(record it — mip generation interacts with padding/bleed), texture
filter (Nearest for pixel look), renderer, scene, camera poses,
capture script. One variable at a time.

## Preconditions (verify before any POCO time is spent)

1. **KTX2-in-GLB in Blazium — verify first, headless.** Research lists
   this as unverified. Minimal test: one GLB with KHR_texture_basisu /
   KTX2 texture → Blazium 0.9.149 import → Xvfb capture → texture
   present, correct colours, no import errors. If Blazium rejects it,
   Arm C becomes "Basis as standalone .ktx2 textures referenced by
   materials" or is dropped — record which, don't force GLB embedding.
   (Local tools exist: `~/workspace/tools/ktx-software/` toktx 4.4.2,
   astcenc — encoding offline is not the blocker; engine import is.)
2. Atlas UV discipline: every sprite/part rect has **≥2 px extruded
   padding** (edge pixels replicated outward, not transparent/black),
   UVs inset to rect interior, no rect touches atlas border without
   padding. Mechanical check: UV-rect audit script (all UVs inside
   declared rects, padding present) — reuse/extend the GLB gate checks
   from research item 3. Compression blocks (ASTC 4×4) straddling rect
   edges are exactly where bleed/drift appears; padding is the defence.
3. Palette reference extracted: list of authored palette colours
   (atlas source, pre-compression) with pixel counts — the drift
   measurement baseline.
4. Draw-call plan step 3 (material/atlas collapse) at least at candidate
   stage, so the trial measures the real atlas, not a throwaway.

## Palette drift measurement (offline, before POCO)

For each arm, decode the compressed atlas back to pixels (astcenc
decompress / toktx transcode+decode / engine capture of a flat test
quad per rect) and compare against Arm A source:

- **Per-colour drift**: for each authored palette colour, mean/max
  ΔRGB (and ΔE2000 if tooling handy) of pixels authored as that colour.
  Report worst 10 colours — flat fields and `#4F2913` outline first.
- **Off-palette pixel %**: pixels whose decoded colour is >threshold
  (e.g. ΔRGB > 8) from every authored colour. Pixel art reads as
  "dirty" when flat fields gain off-palette speckle.
- **Edge bleed**: pixels within 2 px of a rect border vs rect interior
  drift, reported separately — catches padding failures compression
  would otherwise hide in averages.
- **Alpha integrity** (if atlas has alpha): alpha error + colour bleed
  into transparent texels (premultiplication surprises).
- **640 in-context capture** per arm (same poses as perf probe):
  pixel-diff % vs Arm A capture + owner look verdict. Numbers inform,
  owner decides; candidate ≠ done, style ≥85 gate applies.

Suggested pass bar (calibrate on first run, don't lock blind):
off-palette ≤1% of opaque pixels, worst flat-field colour ΔRGB ≤6,
outline colour recognisably `#4F2913` at 640, no visible bleed in
capture. ASTC 4×4 is expected to pass; if it doesn't, try ASTC with
larger padding / smaller block footprint per rect before abandoning.

## POCO measurements (owner session, NOT RUN)

Same build/scene per arm, logger (`studio/perf/perf_logger.gd`) 60 s:

- Texture/video memory max (logger) + APK/PCK size + atlas file size.
- Frame-time p50/p95/p99 + draw calls (should be identical across arms;
  if not, something else changed — stop and find it).
- Load time to first frame (cold start, 3 runs/arm, median).
- Visual: 640 captures on-device screenshot vs Arm A; owner verdict.
- Thermal/battery: only if a longer soak is already happening; a 60 s
  arm swap can't price thermals honestly — don't claim it.

## Decision criteria

1. **Fidelity gate first**: arm must pass palette-drift bar + owner look
   verdict at 640. A smaller file that dirties flat colour loses.
2. Among passing arms, pick smallest **download + VRAM** unless load
   time regresses materially (>~15% cold-start) or transcode hitches
   appear in logger p99.
3. If Lossless memory is already trivial (lane5: 10 MiB texture total —
   atlas growth to full slice may change this), Lossless winning is a
   legitimate outcome: compression complexity must earn its place.
4. Record decision + numbers in TRUTH/ledger; losing arms kept as
   variants (import presets), not deleted.

## Non-goals / parks

- No ETC2 arm (research: worst for pixel art), no JPEG/WebP atlas
  (palette bleed), no per-texture one-off formats — one atlas policy.
- No meshopt/Draco/quantized GLBs (Godot import rejects; research).
- gltfpack `-tc` KTX2 path only if KTX2-in-GLB verifies; its optimize
  defaults stay banned (research item 3).
