# Eclipsia — Asset-making optimization (Blazium 0.9.149)

> Adopted 2026-12-27 (Neonyne: research asset optimization, give to team).
> Master directive §5/§12/§13; canon §32/§34/§35 win on conflict.
> Validator: `tools/asset_validator.py` · Catalog: `docs/ASSET_CATALOG.md`
> (generated). Makers never self-QC; final = independent QC only.

## Measured baseline (2026-12-27, validator run)

- Project image/audio assets: **234** (128 PNG, 99 WAV, 13 OGG incl.
  candidate256; qa/ excluded) — **150 referenced, 84 unreferenced**,
  3 duplicate-content groups, 5 FAIL, 118 WARN at first run.
- Duplicates: portraits exist identically in `candidate256/portraits/`
  and `ui/` (3 pairs) — delete the candidate copies once `ui/` is the
  integrated home (hash-verified), or vice versa; never keep both.
- Colour counts: candidate256 HD sprites carry 3k–80k distinct RGBA
  colours — they are painterly HD, not palette pixel art. Palette
  discipline (below) applies to new LibreSprite work; HD set needs a
  re-author/quantise decision ticket, not silent pngquant.
- Elyra dash sheets 2048×3072 (>2048 WARN): split per direction or
  atlas-pack trimmed frames before production integration.
- Candidate packs outside project: ~7,297 image/audio files — mostly
  frames/variants/duplicates. Nothing enters `assets/` without a
  ticket, catalog entry, and QC status.

## Rules (enforced by validator where marked)

1. **One home, no duplicates [FAIL].** Same SHA-256 twice in `assets/`
   fails. Reference the one file; candidate → integrated = move, not copy.
2. **Naming [FAIL].** `snake_case`, pattern
   `<subject>_<variant>_<state>[_<dir>][_<frame>].png`
   (e.g. `elyra_dash_se_03.png`, `tile_battlefield_crater.png`,
   `sfx_blade_hit_1.wav`). Legacy exceptions only via
   `tools/asset_legacy_allowlist.txt` + rename ticket.
3. **Import [FAIL].** Every PNG: sibling `.import`,
   `compress/mode=0` lossless, `mipmaps/generate=false`,
   `fix_alpha_border=true`; project filter Nearest. Godot docs: VRAM
   Compressed/Basis are for 3D, not 2D elements; lossless = original
   quality. ETC2/ASTC VRAM only via a ticket proving no quality loss
   on device capture (large background/depth layers are the only
   plausible candidates).
4. **Size budgets [WARN].** No texture >4096 [FAIL]; >2048 needs
   atlas/VRAM review. Atlases ≤2048×2048, split by region/scene
   (West, UI, cast, VFX), never one mega-atlas for the whole game.
5. **Atlas + SpriteFrames.** One sheet PNG → AtlasTexture per frame →
   one SpriteFrames per character. Shared texture+material batches
   into one draw call; loose PNG per sprite breaks batches. Pack with
   PIL/spright (free), 2px padding, trim transparent borders
   (validator WARN >35% alpha waste), keep foot pivot in metadata.
   TileSet atlas sources for ground; MultiMesh/CanvasGroup for
   repeated props/particles.
6. **Palette + pixel density.** New world art: 256-density intent,
   shared palette ramps per material family, ≤1024 colours WARN
   (target far lower), no anti-aliased edges on silhouettes, integer/
   half-integer node scale, never blind-upscale 48/128 legacy.
7. **Audio.** Short SFX WAV (QOA import), music/ambience OGG Vorbis
   loop-safe, never MP3 loops. WAV >512KiB WARN → OGG candidate.
   One manifest (`audio_wiring.gd`) is the reference truth; unreferenced
   audio is catalogued unused, not shipped silently.
8. **Catalog discipline.** Every asset ticket updates the catalog
   (regenerate, don't hand-edit): used/unused, status
   placeholder/candidate/final, source. Unused = integrate on a
   ticket or delete non-needed (hash/reference-verified, reported).
   Export excludes (`candidate256/`, `qa/`) stay until integration
   moves the file out in the same ticket.
9. **Pipeline.** LibreSprite authors (batch CLI export sheets),
   Krita concept only, Inkscape icons, PIL validates/packs,
   SoX/Audacity audio batch. oxipng/pngquant do not shrink APK
   (engine re-encodes to `.ctex`); repo/web only.
10. **Proof.** Asset change = validator PASS (or FAILs ticketed) +
    headless import + internal real-renderer capture + independent QC.
    Device/FPS claims only from device runs.

## Benchmarks / sources

- Godot docs, Importing images + ResourceImporterTexture: lossless
  for 2D, VRAM/Basis for 3D, mipmaps +33% memory.
  https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- 2D batching: shared texture/material batches; atlases biggest win;
  draw order breaks batches. https://pixelbite.nanocorp.app/tips/godot-2d-sprite-batching
- Mobile atlases: 2048 max, MaxRects, 2px padding, split by scene.
  https://ilovesprites.com/blog/texture-atlas-mobile-godot-cocos-guide
- SpriteFrames pattern: sheet → AtlasTexture frames → one resource.
  https://ilovesprites.com/blog/godot-sprite-nuances-best-practices
- Reference games (technique only, master §5): CrossCode/Eastward
  dense authored tilesets + reusable props; Children of Morta biome
  material identity; Hyper Light Drifter restrained palette/signals;
  Unsighted/Death's Door compact readable arenas. Full studies stay
  in RESEARCH_LIBRARY.md to-study queue — no findings claimed here.

## Team tickets (backlog B-12)

- Delete duplicate portrait copies; rename dash sheets snake_case.
- Atlas-pack cast/VFX/UI; split dash sheets; TileSet atlas audit.
- HD colour-count decision: re-author palette vs accept painterly.
- Wire or delete 84 unreferenced (audio manifest first).

## Research addendum (independent research child, 2026-12-27)

**Dominant cost = resident RGBA texels** (4 B/px lossless), not PNG
size: 2048² atlas = 16 MiB (21.3 mipmapped), 512×256 diamond rect =
0.5 MiB (~50% transparent corners = VRAM + overdraw). Frame count ×
cell × directions is the mobile budget.

**Texture classes** (validator FAIL is class-A default; B/C need ticket):
A cast/telegraph/UI lossless, mip off, Nearest · B ground/large props
lossless first, mipmaps ON if zoom-out downscale real, ASTC-HQ only
after A/B capture · C soft VFX/glow/backgrounds VRAM+HighQuality or
Lossy · D masks/data lossless. ETC2 measured palette destruction
(56→1,029 colours, 44% pixels off ≥16); ASTC 4×4 far less (3.9%).
Never `size_limit` cubic resize on pixel art; Detect-3D flip = FAIL.

**Atlas:** group by co-visibility/residency (`ui_common`,
`elyra+common_vfx`, `region_<name>_ground/props`,
`encounter_<biome>_enemies`), occupancy ≥75% (goal 85%), rotation
off, dedupe exact+flipped frames share rect, shared materials +
instance uniforms. TileSet: author edge-to-edge, engine
`use_texture_padding` does padding; ground layer non-Y-sorted for
quadrant batching, props/cast Y-sorted.

**Animation economy** (Eastward ~70k frames warning; Children of
Morta memory/lifecycle postmortem; HLD constraint discipline):
author 5 dirs mirror 3 where identity allows; frame caps idle 4–6 /
walk-run 8 / attack 5–8 / skill 6–10 / hit 2–3; body/shards/VFX/
shadow separate layers, never bake forms; palette-swap variants;
holds via frame duration, not duplicate frames.

**Budgets (proposal, device-validate then lock):** resident combat
≤160 MiB (hard 224), always-resident ≤48, Elyra set ≤16 MiB,
enemy ≤8/NPC ≤4, draw calls ≤120 combat, SFX ≤100 KB typical,
music ≤3 MiB/track, ≤2–3 simultaneous OGG decoders, SFX mono QOA
explicit in `.import` (verify Blazium default), randomizer jitter
over variant files.

**Tools:** LibreSprite CLI batch/sheet/trim/split-layers pipeline;
spright stronger packer = tool-evaluation ticket (GPL, tool-only),
PIL stays validator. Palette PNG = no VRAM saving (RGBA8 convert).
UID/sidecar hygiene: commit `.import`/`.uid`, external `.tres`
SpriteFrames/materials, no `resource_local_to_scene` static copies.

## Cycle4 integrator (2026-12-28)
- Export diet: legacy 2D Elyra sheets, west enemy/cast
  normal+emissive, cast Elyra bodies, UI screens, macro ground
  excluded from APK (NPC cast bases + registry stay). Shipped
  texture RGBA 842.7 -> 364.1 MiB (streamed, not resident).
- Residency audit now measures worst resident = always 53.7 +
  worst region (south) 43.0 = 96.7 MiB vs 80 hard: FAIL.
  Lever: region atlas 512->256 (south -> ~11 MiB) or ASTC VRAM
  for model tex after device A/B. Model tex mipmaps fixed on
  (15 registry ground tex); 2D pixel pages stay mip-off.
- Culled worst view (tools/perf_worst_view.gd, r=16 m): plaza
  304 draws / 71k tris vs 180 budget: FAIL; spawn 152, ford 106.
  Lever: merge Briarford statics like RegionModels ground merge.

## Cycle5 integrator (2026-12-28)
- Briarford static merge: repeated models -> MultiMesh per mesh
  node (LOD0/LOD1 separate), unique models -> merge-by-material
  (flat colours fold into one vertex-colour surface). Culled plaza
  draws 304 -> 164 (budget 180), spawn 61, ford 30, alba_door 141;
  all-resident tris unchanged (297,755, geometry preserved).
  MultiMesh visibility range widened by spread radius (AABB-centre
  culling hid near instances; caught on capture, fixed).
- Region atlas residency: each model embedded its own copy of the
  region atlas (south 79 byte-identical 512^2 files). Materials now
  share one texture per *_atlas_512 family at load
  (RegionModels.share_atlas_textures; audit hash-verifies each
  family is single-hash, so zero quality loss). Residency audit now
  also counts Briarford registry statics (always in main): worst
  resident 53.65 always + 13.00 briarford + 8.25 west_ch1 =
  74.9 MiB vs 80 hard PASS (was 96.7 on the looser cycle4 model).
  APK shipped set unchanged (364.1 MiB streamed); deduping the
  duplicate atlas files on disk is a separate export ticket.
- Ch3-12 triggers in main: per-beat trigger points (zone entry /
  interact verb / defeat with zone fallback), next-beat only,
  chapter rollover respawns authored enemies; NPC idle staging
  (procedural bob/sway on existing bodies, no frame art yet).

## Cycle6 independent QC (2026-12-28)
- Duplicate atlas diet done (tools/dedupe_atlas.py): 447 GLBs
  rewritten embedded atlas -> uri shared/<family>.png, 447 sidecar
  PNG+.import deleted (hash-verified single-hash families), 8
  canonical in assets/models/registry/shared/ (mipmaps on).
  Shipped RGBA 364.1 -> 131.1 MiB; worst resident unchanged
  74.9 MiB (53.65 always + 13.00 briarford + 8.25 west_ch1) vs
  80 hard PASS, 64 target still exceeded. Registry 72M -> 50M.
  Remaining shipped duplicates: 86 groups pre-diet incl. var_*
  GLB pairs + tex_tree_detail copies (next diet ticket).
