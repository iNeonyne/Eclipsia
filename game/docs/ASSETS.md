# Eclipsia Blazium — Assets manifest

## Current state (2026-12-27 studio cycle, post art-reset — supersedes below)

- **No QC for art (Neonyne, 2026-12-27, "No need for qc for art"):** art does not wait for an independent art-QC verdict to be used/promoted; candidate art that passes maker quality/consistency/cut/fringe checks is **usable / production-usable**. Neonyne's identity/look verdict still wins and can reject/reopen any asset. This supersedes the independent art-QC / strictly-final art gate for **art only**; code review, playthrough, device and listening proof gates, and publish/send/spend, canon/identity and resume-after-stop gates, remain unchanged. Gate 1A still 0/2, Chapter 1 not ready. Manifest `status` for the current Chapter 1 art set was
  promoted to `usable` on 2026-12-27 (test-only manifests left alone).
  The strictly-final / candidate-QC-pending wording in the snapshot
  below is superseded history, not a current gate.
- **Strictly-final: 0 (historical, gate retired 2026-12-27).** Neonyne's art reset deleted all prior art
  (7,432 files, 923.4 MiB; `docs/ART_RESET_2026-12-27.md`), including
  the `assets/candidate256/` set manifest below — that section is
  **history only**, do not restore or count it. Gate 1A 0/2,
  Chapter 1 not ready, device NOT RUN.
- **Candidate snapshot 2026-12-27 ~10:20 UTC** (parallel modular-asset
  teams landing work — count rose 267→427 within a minute; recount
  before quoting): **427 candidate PNGs** in `assets/` —
  `world/west/props/` 148, `world/west/vegetation/` 116,
  `world/west/cast/` 85, `world/west/vfx/` 32, `world/west/enemies/` 27,
  `ui/` 16, `world/west/buildings/` 3 (cottage, workshop, sanctuary
  shrine); counts include `_day`/`_n` (normal)/`_e` (emissive)
  variants, not distinct objects. `world/west/ground/`: 0 PNGs yet. Audio kept through reset: 111 files (wav/ogg).
  ~~Everything is candidate — not final until independent QC~~
  (superseded 2026-12-27 by the no-art-QC rule above: current
  Chapter 1 art is usable/production-usable after maker checks;
  in-scene playthrough + device proof remain Gate 1A gates).
- **Modular direction (Neonyne, 2026-12-27):** parts assembled in-game
  over full-house-only assets; sprites separate, no baked light/shadow,
  upper-left light, manifest `variant` field (`day` now; night/emissive
  as added rows). Asset rules + cut route below still apply.
- **Chapter 2 prep only:** `~/workspace/your_files/ch2-assets/`
  (`PREP_REPORT_CH2.md`, `ASSET_LIST_CH2.md` — 63 art entries + 13 audio
  reserve = 76/80 cap). No Ch.2 art generated, no dialogue drafted
  (not authorised); nothing builds ahead of Chapter 1.
- **Tools:** cut route = pixfix chroma (per-asset key colour) +
  despill/choke (detail below); Pixelorama 1.2.5, cosprite 0.1.0
  (localhost-only), spritefusion-sprite-normals, Laigter 1.13.1,
  spritefusion-pixel-snapper (optional cleanup only), PixelLight 2D
  1.1.0 addon (hand lights only — auto-glow made 103 lights), Resurrect
  64 palette (reference first, hard lock only on approval), Sculta
  0.5.1 (spatial reference only, not production art), OpenCode 2.6.7
  idle. rembg/BiRefNet deleted, not the route. Versions/licences/
  gotchas: `~/workspace/tools/APPS.md`. Project tools:
  `tools/asset_validator.py` (run per asset ticket; `--self-test`
  mutation must PASS), `tools/capture_*.gd/.sh` (real Blazium renderer
  captures, internal; to Neonyne only on ask), `tools/proof_ladder.sh`,
  `tools/residency_audit.py`, `tools/run_blazium.sh`. MCP/network
  editor services off without security review + Neonyne go.

---

# Historical: candidate256 import manifest (deleted in art reset — do not count/restore)

> **Engine (canon §34, Neonyne 2026-12-27): Blazium Engine 0.9.149
> + GDScript** (MIT Godot fork, Godot 4.8 line), superseding
> same-day Godot 4.8 (§33, history) and Unity. The import/counts
> below were recorded under Godot and are history until re-import
> and independent QC are re-run in Blazium — proof re-earned, NOT
> inherited. Gate 1A 0/2, Chapter 1 not ready, device NOT RUN.

Status of EVERYTHING in `assets/candidate256/`: **CANDIDATE — NOT FINAL.**
Copied into the port (now Blazium) for integration/QC; no asset is promoted to final
by this import. Independent QC + in-scene/device proof still required
(makers never self-QC). Pure 2D isometric pixel art; no 3D/Blender renders.
Unity `.meta` files were NOT copied.

> **Export exclusion (QC5-6, 2026-12-27):** `assets/candidate256/` (incl.
> portraits + elyra_dash, not yet integrated — no script/scene references)
> and `assets/qa/` (contact sheet, QA evidence only) are excluded from the
> Android APK via `exclude_filter="*assets/candidate256/*, *assets/qa/*"`
> in `export_presets.cfg`. Files stay on disk for integration/QC; when a
> candidate is integrated, move/copy it out of `candidate256/` (or narrow
> the filter) in the same ticket, or it will silently not ship.
> Icon B (crystal eclipse, from Unity `Assets/AppIcon/`) is integrated at
> `assets/ui/icon/` (192 main / 432 adaptive+monochrome / 512 splash) and
> wired in the preset launcher/splash + `project.godot` config/icon and
> boot_splash/image.

## Asset rules (Neonyne, 2026-12-27)

- **Keep sprites separate.** Each object is its own transparent PNG.
  Don't bake lights or shadows into the art; leave the ground shadow out
  (runtime/contact shadow is a separate sprite, never part of the object).
- **Consistent light direction:** upper-left light on every asset, so
  runtime lighting looks right.
- **Manifest `variant` field:** every asset row carries `variant`, with
  `day` as the only value for now. Night/emissive later = adding rows
  (`variant: night` / `variant: emissive`), not restructuring.
- **Key background colour chosen per asset (Neonyne 2026-12-27):** generate on a clean plain key background whose colour is opposite / absent from the subject, so cutouts stay easy. White only when subject has no white/pale parts (bad for white crystal/marble/hair); magenta/green key when subject lacks that colour (never magenta where purple corruption/scarf must survive, never green for foliage); black only when subject has no dark cloak/roof. Record key colour in manifest.
- **Default cut route — combined pixfix chroma + despill/choke (Neonyne 2026-12-27, "Use it"):** (1) generate on the per-asset key colour above; (2) cut with pixfix chroma-key so the key is removed everywhere, including enclosed holes flood-fill cannot reach — e.g. magenta: `tools/bin/pixfix --no-config process in.png out.png --chroma-key FF00FF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite` (substitute the asset's key hex; tune tolerance up for a noisy key — the 0.05 default left heavy residue in testing; `--remove-bg` mode is NOT the default for saturated keys); (3) despill/choke pass after pixfix: choke edge pixels carrying a strong key-colour tint (~1 px bite, up to 2 passes), despill/unmix the key colour in a ~2 px edge band while protecting matching subject colours, then trim to a binary-alpha (0/255) transparent PNG. Validate fringe + interior key-colour counts (target 0) and dark/light/saturated previews before calling it an asset. Evidence (shrine HQ on magenta, 2026-12-27): combined = 0 fringe / 0 interior magenta, ~1.4 s/image; pixfix alone = 701 fringe / 20 interior; flood-fill alone = 7,682 interior magenta left in enclosed gaps. Caveats: pixfix grid-2 snap slightly pixelates detail and choke trims thin tips — inspect thin detail, never choke harder to fix a loose key. Flood-fill alone or another route only when combined fails, with the reason recorded; rembg/BiRefNet was deleted 2026-12-27 and is not the route.

- **Tool defaults (tooling integrator 2026-12-27, report `~/workspace/tooling-integrator/TOOLING_REPORT.md`):** normals = spritefusion-sprite-normals defaults for every asset type (architecture/vegetation/stone-emissive; Laigter recorded-exception only, alpha reapplied); PixelLight 2D = few hand `PLLight`s, `PLAuto.lights=false` always (auto-glow made 103 lights); Tiled = greybox/reference only, production maps = `TileMapLayer`+`TileSet`; spright atlases ≤2048, padding ≥2, no rotation, diffuse/`_n`/`_e` identical rects (batch10 native needs multiple sheets — 3.14x one 2048² sheet); Resurrect 64 palette = generation/consistency guide only, original colours kept, no hard lock/quantise of finished sprites.

## Counts (exact, verified on disk after import)

| Group | PNGs |
|---|---:|
| `assets/candidate256/cast_hd/` | 37 |
| `assets/candidate256/portraits/` | 3 |
| `assets/candidate256/elyra_dash/` | 2 |
| `assets/candidate256/ground_props/` | 11 |
| **Total new candidate PNGs** | **53** |
| Matching `.png.import` files | 53 |

Pre-existing legacy set under `assets/{characters,tiles,props,vfx,ui,qa}/`
(48-PPU-era slice assets, see `assets/README.md`) was left untouched;
`candidate256/` is kept separate so the two scales never mix silently.

## Quarantine (excluded, NOT imported)

Tomas/Vey speaking-in-Chapter-1 quarantine: `tomas_hd.png`,
`tomas_hd_idle.png`, `vey_hd.png`, `vey_hd_idle.png` (4 files) were
deliberately excluded from the 41-file CastHD source. Do not add them to
Chapter 1 scenes/dialogue without a canon/continuity decision.
(`veywatch_house_hd.png` is a building, not Vey, and IS included.)

## Import settings (nearest / pixel-crisp)

- Project default already set under Godot (history; verify on Blazium re-import):
  `rendering/textures/canvas_textures/default_texture_filter=0` in
  `project.godot` (opens unchanged in Blazium; `project.blazium`
  conversion is a toolchain step) — 0 = **Nearest**. Per-texture
  `.import` files carry no filter field; filtering is project/CanvasItem level,
  so do not set any CanvasItem `texture_filter` override to Linear.
- All 53 generated `.png.import` files verified: `compress/mode=0`
  (Lossless), `mipmaps/generate=false`, `process/fix_alpha_border=true`,
  `process/size_limit=0` (no downscale — dash sheets stay 2048x3072).
- Headless proof (Godot-era history): `Godot_v4.8-stable_linux.x86_64 --headless --path . --import`
  exited 0, reimported exactly the 53 new PNGs, no errors reported.
  Blazium `--headless` re-import is owed/NOT RUN.

## PPU / scale convention (256 PPU -> Blazium)

Unity source convention: **256 px = 1 world unit** (e.g. a ~324 px tall cast
sprite is ~1.27 units; dash cell 512x768 = 2x3 units, foot row y=640).

Blazium 2D has no PPU: 1 unit = 1 px at node scale 1. Pick ONE project-wide
pixels-per-unit and scale every candidate256 sprite uniformly:

    node.scale = Vector2.ONE * (chosen_px_per_unit / 256.0)

- If the world is authored in raw pixels with a 256 px tile step: scale 1.0.
- If the world uses a 128 px tile step (matching the legacy 128x64 iso
  tiles): scale 0.5 for all candidate256 world sprites.
- Never scale X/Y differently (iso squash belongs to tile geometry/camera,
  not sprite distortion), and prefer integer/half-integer results so
  Nearest filtering stays crisp.
- Portraits (464x464) are UI: size them in UI layout, ignore world PPU.
- Caveat: `ground_props/` Final10 pieces are smaller canvases
  (96x128..288x144) from an older set — their native PPU is NOT verified
  256; QC must confirm their world scale against cast_hd before mixing.
  They were the strictly-final 10 in Unity, but in this Blazium port they are
  still candidate-not-final until Blazium-side independent QC passes.
- Pivots are not baked in PNGs: set Sprite2D offset/centered per character
  foot point in scene/code (dash foot y=640/768 per cell, see below);
  cast_hd single sprites need foot-point measurement during integration.

## Files


### Cast HD (37) — cast, enemies, weapon forms, plus embedded ground/prop pieces (tiles, houses, walls, fence, grave, cliff, depth layers)

| File | Size (px) | Bytes | SHA-256 (12) | Source | Status |
|---|---:|---:|---|---|---|
| `assets/candidate256/cast_hd/alba_hd.png` | 190x314 | 49,007 | `250585af787f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/alba_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/alba_hd_idle.png` | 190x314 | 62,328 | `7407ab58a261` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/alba_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/boss_remnant_hd.png` | 379x484 | 171,649 | `4932bf5d44b7` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/boss_remnant_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/boss_remnant_hd_attack.png` | 379x484 | 221,114 | `79042f5c7fa7` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/boss_remnant_hd_attack.png` | candidate-not-final |
| `assets/candidate256/cast_hd/boss_remnant_hd_idle.png` | 379x484 | 205,150 | `96f7bd3b7918` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/boss_remnant_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/cliff_strata_hd.png` | 256x256 | 5,080 | `464f611f0df3` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/cliff_strata_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/corruption_crystal_hd.png` | 298x324 | 94,290 | `4585ae520443` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/corruption_crystal_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/depth_foreground_hd.png` | 1024x320 | 4,793 | `f6765721d000` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/depth_foreground_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/depth_skyline_hd.png` | 1024x320 | 4,184 | `88bbef1f08ca` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/depth_skyline_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_frontline_hd.png` | 241x324 | 72,271 | `2b823bd5c181` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_frontline_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_frontline_hd_attack.png` | 241x324 | 89,968 | `4afe18cb0f79` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_frontline_hd_attack.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_frontline_hd_idle.png` | 241x324 | 84,657 | `369b0aada9d1` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_frontline_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_rusher_hd.png` | 226x314 | 58,160 | `595508bb1876` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_rusher_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_rusher_hd_attack.png` | 226x314 | 74,577 | `c881ff5116d5` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_rusher_hd_attack.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_rusher_hd_idle.png` | 226x314 | 69,523 | `84192f1a1aea` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_rusher_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_shield_hd.png` | 335x344 | 100,360 | `080c6f3e5e8f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_shield_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_shield_hd_attack.png` | 335x344 | 123,570 | `1f68762ac964` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_shield_hd_attack.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_shield_hd_idle.png` | 335x344 | 114,956 | `a5cf465ab30e` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_shield_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_swarm_hd.png` | 219x194 | 35,468 | `e739ec313fb4` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_swarm_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_swarm_hd_attack.png` | 219x194 | 44,145 | `b9320069c967` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_swarm_hd_attack.png` | candidate-not-final |
| `assets/candidate256/cast_hd/enemy_swarm_hd_idle.png` | 219x194 | 42,036 | `d30658622c9f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/enemy_swarm_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/form_dual_blades_hd.png` | 261x264 | 42,622 | `171fb9f5f1e8` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/form_dual_blades_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/form_scythe_hd.png` | 293x324 | 33,969 | `0cb3ce675362` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/form_scythe_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/form_sword_hd.png` | 223x304 | 22,149 | `f6b5d94fbf5a` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/form_sword_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/grave_hd.png` | 198x244 | 53,017 | `79bb6128224f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/grave_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/marble_wall_hd.png` | 282x324 | 96,916 | `1d9f084f45d8` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/marble_wall_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/marble_wall_hd_ne.png` | 282x324 | 95,969 | `74bd16099682` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/marble_wall_hd_ne.png` | candidate-not-final |
| `assets/candidate256/cast_hd/maren_hd.png` | 208x324 | 61,574 | `558d4e43968f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/maren_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/maren_hd_idle.png` | 208x324 | 78,609 | `2adb7301d0a3` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/maren_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/millow_house_hd.png` | 392x404 | 161,419 | `083f7d40d39f` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/millow_house_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/nia_hd.png` | 168x284 | 44,458 | `59b1b424f2a4` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/nia_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/nia_hd_idle.png` | 168x284 | 54,989 | `2b3c8815917e` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/nia_hd_idle.png` | candidate-not-final |
| `assets/candidate256/cast_hd/tile_hd_crater.png` | 256x128 | 35,769 | `8f8c6bd8a090` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/tile_hd_crater.png` | candidate-not-final |
| `assets/candidate256/cast_hd/tile_hd_graves.png` | 256x128 | 41,732 | `53eab83a0821` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/tile_hd_graves.png` | candidate-not-final |
| `assets/candidate256/cast_hd/veywatch_house_hd.png` | 376x484 | 180,709 | `02725ae75b48` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/veywatch_house_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/wood_fence_hd.png` | 279x244 | 53,127 | `2f9a2c059132` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/wood_fence_hd.png` | candidate-not-final |
| `assets/candidate256/cast_hd/wood_fence_hd_ne.png` | 279x244 | 54,159 | `00e22576e620` | `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/wood_fence_hd_ne.png` | candidate-not-final |

### Portraits (3) — dialogue UI, not world-scale

| File | Size (px) | Bytes | SHA-256 (12) | Source | Status |
|---|---:|---:|---|---|---|
| `assets/candidate256/portraits/portrait_elyra.png` | 464x464 | 81,091 | `e9dcaf1e6ff8` | `~/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_elyra.png` | candidate-not-final |
| `assets/candidate256/portraits/portrait_maren.png` | 464x464 | 43,490 | `d1cd916e5b5f` | `~/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_maren.png` | candidate-not-final |
| `assets/candidate256/portraits/portrait_nia.png` | 464x464 | 58,700 | `5fa0ac92bc8d` | `~/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_nia.png` | candidate-not-final |

### Elyra dash sheets (2) — 8 dirs x 4 frames total; each 2048x3072, 4x4 grid of 512x768 cells, foot/baseline y=640 per cell; P0 rows S/SE/E/NE, P1 rows N/NW/W/SW; cols anticipation/launch/full-stretch/recover

| File | Size (px) | Bytes | SHA-256 (12) | Source | Status |
|---|---:|---:|---|---|---|
| `assets/candidate256/elyra_dash/CHAR_ElyraCHoodOff_Dash_Sheet_P0_256.png` | 2048x3072 | 1,662,892 | `b82706c4a7fa` | `~/workspace/studio-prep/cycle3-cast/q4-dash/CHAR_ElyraCHoodOff_Dash_Sheet_P0_256.png` | candidate-not-final |
| `assets/candidate256/elyra_dash/CHAR_ElyraCHoodOff_Dash_Sheet_P1_256.png` | 2048x3072 | 1,630,372 | `f16e347d41e4` | `~/workspace/studio-prep/cycle3-cast/q4-dash/CHAR_ElyraCHoodOff_Dash_Sheet_P1_256.png` | candidate-not-final |

### Ground / prop candidates (11) — Final10 props (10, contact sheet excluded) + ford stones

| File | Size (px) | Bytes | SHA-256 (12) | Source | Status |
|---|---:|---:|---|---|---|
| `assets/candidate256/ground_props/01_sanctuary_shrine.png` | 192x256 | 9,046 | `ad09aa6ced0b` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/01_sanctuary_shrine.png` | candidate-not-final |
| `assets/candidate256/ground_props/02_marble_gate.png` | 192x256 | 6,485 | `b0a5006c06ec` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/02_marble_gate.png` | candidate-not-final |
| `assets/candidate256/ground_props/03_navy_banner.png` | 96x192 | 2,088 | `ada8dbb165ba` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/03_navy_banner.png` | candidate-not-final |
| `assets/candidate256/ground_props/04_briarford_house.png` | 192x192 | 4,819 | `56ead2edd63e` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/04_briarford_house.png` | candidate-not-final |
| `assets/candidate256/ground_props/05_marble_column.png` | 96x192 | 2,960 | `ee0d004db480` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/05_marble_column.png` | candidate-not-final |
| `assets/candidate256/ground_props/06_tree.png` | 128x192 | 3,003 | `b841df8835d8` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/06_tree.png` | candidate-not-final |
| `assets/candidate256/ground_props/07_war_wagon.png` | 192x128 | 3,142 | `9c06c3206054` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/07_war_wagon.png` | candidate-not-final |
| `assets/candidate256/ground_props/08_corruption_pool_thorns.png` | 128x128 | 2,271 | `29124dd0e661` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/08_corruption_pool_thorns.png` | candidate-not-final |
| `assets/candidate256/ground_props/09_white_crystal_cluster.png` | 96x128 | 1,897 | `6e8863889a76` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/09_white_crystal_cluster.png` | candidate-not-final |
| `assets/candidate256/ground_props/10_road_sanctuary_tiles.png` | 288x144 | 3,187 | `ed6e43b8623b` | `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/10_road_sanctuary_tiles.png` | candidate-not-final |
| `assets/candidate256/ground_props/ford_stones_hd.png` | 441x262 | 112,067 | `1073fce95e07` | `~/workspace/Eclipsia/Assets/Presentation/Production/Environment/TilesRoad/ford_stones_hd.png` | candidate-not-final |

## Sources summary

- cast_hd: `~/workspace/Eclipsia/Assets/Presentation/Production/CastHD/*.png`
  (41 in source, 37 imported, 4 quarantined above).
- portraits: `~/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_*.png` (3).
- elyra_dash: `~/workspace/studio-prep/cycle3-cast/q4-dash/CHAR_ElyraCHoodOff_Dash_Sheet_P{0,1}_256.png` (2).
- ground_props: `~/workspace/Eclipsia/Assets/Presentation/Production/Final10/*.png`
  (10, `final-10-sheet.png` contact sheet excluded) +
  `~/workspace/Eclipsia/Assets/Presentation/Production/Environment/TilesRoad/ford_stones_hd.png` (1).
  The wider Environment tree (131 PNGs) was NOT bulk-imported — pull pieces
  ticket-by-ticket so scale/QC status stays known.

