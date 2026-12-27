# Chapter 1 env/VFX 256 integration + texture memory (ticket B)

2026-12-26. Skills: `eclipsia_game_dev`, `game_making_workflow`,
`level_design`. Scope: env/VFX presentation + texture import
settings only — no cast, world-text, audio or level-graph edits;
no APK/publish/GitHub/delete. Everything is **candidate**, not
final (independent QC decides final). Gate 1A still not passed.

## Integrated (live in scene, self-installing view)

Data `Assets/Gameplay/Environment/EnvVfx256.cs` (pure, self-tested),
view `Assets/Presentation/Environment/EnvVfx256View.cs`
(self-installs like CityWorld256View; no bootstrap/scene edits
except the one-line telegraph sprite call). 848 placements (240 shelf cells and
323 water-underlay cells merge into meshes; 285 animated/
upright renderers, distance-culled):

- **Aldenmere shelf checkerboard fixed.** The band-1 shelf
  (4, 52.6, 24×10.4) terrace-top zone tiles read
  grass-checkerboard in `level-placement-256-unity-wall.png`.
  240 marble a/b cells + cracked-marble west flank +
  marble↔cracked transition column now cover the shelf top,
  merged into one mesh per texture (sorting −885: above terrace
  tiles −889, below the CityWorld256 plaza strip and props).
- **Animated clean water** on authored pool footprints that
  otherwise render the corruption-pool sprite (WestMapLevel
  follow-up): Millow millrace + west stream + south outflow
  Briar marsh south of the CityWorld256 reeds edge, three
  wilds ponds (clean-water loop), plus sparse bank-foam/ripple
  overlays: 212 animated water cells. A full-diamond base-water
  underlay (merged mesh per rect) fills the authored pool
  footprint diamond so no purple shows through transparent
  banks — including under the Briar stream, where CityWorld256
  owns the animated layer but the purple footprint still showed
  between its sprites. The banked stream-segment loop was tried
  and rejected in capture: its bank pattern repeats per 1×1
  diamond and reads as striped channels; it stays registered,
  not placed.
  Briar stream proper is skipped — CityWorld256 already placed
  stream/water there; doubling it would be a defect, and
  `EnvVfx256.Validate` asserts no placement doubles it.
  Water sorting = foot order −290 (above the pool sprite at
  −299, below shadows/actors). Renderers distance-cull at 28u
  every 0.25 s, so the active-renderer budget pays only for
  on-screen water.
- **Canon banner pair**: navy/muted-red-cross banner on the
  authored Briarford gate footprints (39.55/44.55, −20.85,
  scale 0.70 to authored 2.8u, placement-doc anchor); HD banner
  nodes suppressed in LateUpdate, never both sprites.
- **Ambient loops, one emitter each** at authored anchors:
  chimney smoke over Alba house, lanterns at the gate pair,
  laundry over the market-green margin, sign swing at the
  Briarford signpost, two grass-sway patches on the green.
- **Sanctuary cleanse ring** loop at the banner-road shrine POI.
- **Telegraphs**: enemy telegraphs now use the 256
  light/standard/heavy sheets (tier by true radius, frame by
  windup progress). Same 2×1u diamond as the retired PPU48
  sheet, so drawn == true radius is unchanged; the greyscale
  alpha tint/pulse contract is unchanged.

Registered but deliberately **not** swapped here: Dawnbrand arc,
dual-blade ribbons, boss sweep/slam, hit spark, dash trail,
heal ring (combat-timing reads — combat integrator owns the
flipbook swap; sheet specs/pivots are in `EnvVfx256.Sheets`),
and the 15 night/interior variants (CandidateIntegrationView /
CityWorld256View own the night stage; a second night owner
would fight them). Terrain base/transition families beyond
marble are likewise registered in the manifest for the level
team — field-stamping them over the authored zone tiles is a
level-graph decision, not a presentation overlay.

## Texture memory: measured, decided, implemented

Model: resident bytes if every Resources texture were loaded,
at imported size (2048 max-size clamp applied), RGBA32 before
vs Android format after. Streaming loads a subset; this is the
upper-bound comparison, not a device measurement.

| Group | n | Before (RGBA32) | After (Android) |
|---|---:|---:|---:|
| ASTC 6×6 (terrain/water/ambient/tiles) | 95 | 54.6 MiB | 6.1 MiB |
| ASTC 4×4 (VFX/props/banners) | 214 | 174.5 MiB | 43.6 MiB |
| Excluded cast/UI (untouched) | 159 | 262.6 MiB | 262.6 MiB |
| **Total Resources** | 468 | **491.6 MiB** | **312.3 MiB** |

In-scope env/VFX: **229.1 → 49.7 MiB (4.6×)**. Tool:
`Tools/texture_import_android.py` (`--check` is wired into
`Tools/validate_env_vfx_256.py`); it rewrote 309 `.meta`
Android platform overrides. ASTC enum values (4×4=48, 6×6=50)
verified against the Unity 6000.3.31f1 toolchain assembly.

Decisions and why:

- **Android-only ASTC override.** Editor/Standalone stay
  uncompressed so QC screenshots judge authored pixels, not
  the codec. This supersedes the "Compression: None" line in
  `PIXEL-ART-UNITY-PIPELINE.md` §3 for Android only; point
  filter, mipmaps off, sRGB and PPU are unchanged.
- **6×6 vs 4×4.** 256 PPU art displays at ~100 screen px per
  world unit on the POCO-class camera (ortho half-height 6u),
  so ground/water texels downsample ~2.5× before the panel —
  ASTC 6×6 artifacts sit below that. VFX/telegraphs/props keep
  4×4 for hard alpha edges and signal-colour crispness.
- **2048 clamp kept, not raised.** Oversized sheets (boss
  6144×384) already import downscaled; `EnvVfx256View` slices
  frames proportionally and rescales effective PPU, so pivots
  and world size are exact at any clamp. Raising the clamp
  would buy texels the panel cannot show (boss frame 768px
  authored vs ~300px on screen; clamped frame is 256px).
- **No trim/atlas repack.** Diamond tiles' alpha bbox is the
  full canvas (tips touch the edges), so trim saves nothing
  there. Sheet repacking would duplicate textures while the
  originals remain in Resources (everything in Resources
  ships; deleting/moving them needs a delete gate), so it
  would *increase* shipped size today. Revisit when a delete
  gate allows retiring originals.
- **Renamed to the naming standard** on integration: the 109
  copies moved from `env256_*` in the Production root to
  `Production/Tiles/TIL_Env256*`, `Production/VFX/VFX_Env256*`,
  `Production/Environment/ENV_Env256*` (GUIDs preserved) and
  registered in `Tools/asset_naming_manifest.json` — they were
  unregistered and failing `validate_asset_naming.py`, which
  now passes 9/9. The three validators that encoded the old
  "uncompressed on every platform" rule (`validate_shrine`,
  `validate_asset_naming`, and the ASTC check in
  `validate_env_vfx_256`) now encode this policy: compression
  only as the Android ASTC override.
- **Env256 metas aligned** to the other 256 sets: Sprite type,
  Single mode, alphaIsTransparency (were Default/0/0), keeping
  256 PPU / point / no mips on all 109.
- **Cast is the remaining risk, untouched here:** 159 excluded
  textures are 262.6 MiB clamped (cast256 sheets are 108 MiB
  each raw, ~12 MiB clamped). Cast owner should apply the same
  ASTC policy or a tighter clamp; UI text/icons need a
  legibility check before any codec.

## Verification

- `EnvVfx256SelfTests` PASS; all assemblies compile
  (`run_self_tests.sh`). One unrelated suite
  (`WorldTextSelfTests`, parallel world-text ticket) failed in
  the same run — not env/VFX files.
- `Tools/validate_env_vfx_256.py` PASS (46 referenced sprites
  exist, 109 env256 metas on contract, ASTC policy OK);
  registered in `run_validators.py --all`.
- Maker env/VFX validator: 122 assets, 0 fails/warns (re-run).
- Unity captures (real scene, 2400×1080, candidate art):
  `Docs/env-vfx-256-unity-shelf.png` (marble shelf, cracked
  west flank, no grass checkerboard),
  `Docs/env-vfx-256-unity-millrace.png` (continuous clean
  water, no purple pool read), `Docs/env-vfx-256-unity-banner.png`
  (canon banner pair + lanterns at the Briarford gate). Each
  run asserts validate PASS (848 placements), 285 placed /
  0 missing, shelf meshes, 212 water sprites, banner pair +
  HD suppression, telegraph frames for all three tiers.
- `run_validators.py --all`: env/VFX, naming (9/9), shrine and
  18 others PASS; remaining FAILs are parallel tickets'
  (`validate_ch1_art256` cast-sheet magenta, cast owner).

## Honest limits

- Candidate only: no independent QC, no POCO device proof, no
  ASTC on-device visual check (codec artifacts at phone size
  are modelled, not measured), no thermal/FPS claim.
- Shelf marble reads plain/repetitive at capture scale and
  the millrace water is wide (two diamond columns over a 1.8u
  footprint); both are candidate-QC calls, not hidden.
- Water/shelf overlays are presentation only: collision,
  blocking and the level graph are unchanged; the corruption
  pool sprite still exists under the water overlay (sorting
  hides it) until the level team retires it at the source.
- Ambient/VFX art is the procedural candidate set; QC may send
  pieces back for hand polish (maker README limits stand).
- Night variants, combat flipbooks and non-marble terrain
  families are registered, not placed (owners named above).
