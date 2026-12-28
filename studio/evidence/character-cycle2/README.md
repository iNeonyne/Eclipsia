# CHARACTER ART cycle2 — 2D sprite + texture/material audit/prep

Bound: HEAD `123a049`, live tree (parallel lanes editing elsewhere;
this lane touched only `game/scripts/hd2d/shard_metadata.gd` (new),
`game/scripts/hd2d/crystal_field_2d.gd` (+snapshot),
`game/tests/gdscript/test_hd2d_character_cycle2.gd` (new), and this
evidence dir). Finder "HD-2D character sprite" → roles
05-character-art + 07-texture-material, playbooks 120 (primary),
31, 41, 30, tools/unfaker. **No asset created/edited, no `.import`
or `export_presets.cfg` change, no push.** Strictly-final art: 0.
Elyra look verdict: pending Neonyne. 3D Elyra: stopped, untouched.

Reproduce: `python3 studio/evidence/character-cycle2/audit_character_sprites.py --color`
(log `logs/01-audit.txt`). RGBA MiB = decoded audit model (w·h·4),
not APK/file bytes; mipmaps add ~33% where generated.

## Verdicts

| Check | Result | Evidence |
|---|---|---|
| 256×384 cell, runtime Elyra | **PASS** | body+shard tres: 96 anims each (12 actions × 8 dirs), 376 regions, every region 256×384 |
| 8-dir guaranteed, runtime Elyra | **PASS** | dirs s/se/e/ne/n/nw/w/sw in both tres + shard JSON (47 entries/dir) |
| 8-dir, runtime cast (alba/maren/nia) | **FAIL** | wired tres = `idle`,`talk` only, no dirs; 8-dir gens exist (`*_cast8dir` 16 anims, `*_idle8dir` 8) but are not runtime-wired |
| 8-dir, NPC detailed (6) | **PASS** (metadata) | 25 anims/NPC incl. `dir_*`/`idle_*` ×8; frames 256×384, baseline y368 by folder contract |
| 8-dir, enemies | **FAIL** (wiring) | wired-by-nothing: `*_spriteframes` 5 anims no dirs; `*_core8dir` 16–40 anims exist unwired; no script references enemy tres |
| 12 shards | **PASS** (metadata) | shard JSON 376 entries, all exactly 12, ids 0–11; validator + tests below |
| Shard countability | **FAIL** (warning-grade) | closest pair 1.43 px (`attack_dual_sw_3`); 34 centres outside cell — baked sheet clips them |
| Skin hands (full health) | **NOT RUN** | skin-tone proxy present (elyra_ch1 body 9.39% opaque) but hands cannot be isolated without masks; no arm/hand rig layer exists to check. Visual/mask verdict = Neonyne |
| Navy on runtime Elyra | **PASS** (proxy) | navy 0.01% body / 0.047% shards; violet shadow/scarf 18.68% (allowed, 120 §7.1). Naive blue count (12%) is violet, not navy |
| Navy elsewhere | **FAIL** | shrine_keeper 27.83%, standard_remnant 15.96% (banner — heraldry, still >10% mass), messenger_boy 8.53%, remnant_soldier 5.08%, elyra_hd2d_8dir 4.48%, volume 3.06% of opaque |
| Residency | **FAIL** | audit 8/15, worst resident 2,063.85 MiB vs 80 hard / 64 target (`logs/05-residency.txt`, exit 1) |
| Missing `.import` | **PASS** (changed) | 0 missing now (was 63 / 695.70 MiB); generated sidecars sit untracked — commit-vs-exclude still owner decision |
| Page ≤2048 | **FAIL** | 72 shipped oversize pages |
| Preview/capture shipped | **FAIL** | 6 files, 95.23 MiB RGBA |
| Per-crystal metadata code prep | **PASS** | targeted test 7 tests / 128 asserts (`logs/03`); crystal regression 7 / 6,850 (`logs/04`); gdlint clean (`logs/02`) |
| Elyra look / device / playtest / listening | **NOT RUN** | no capture, device, or verdict claimed |
| Unfaker | **PASS** (installed) | v1.4.0 CLI at `~/workspace/tools/unfaker/unfake` (+README-INSTALL, MIT, imagequant arm's-length only); **installed** per `workflows/BOUNDARIES.md` Tool Status, `~/workspace/tools/ENV.md` table, and playbook `workflows/tools/unfaker.md` (INSTALLED) — correction 2026-12-28, earlier stale NOT INSTALLED claim withdrawn. Pixel Snapper: absent/banned, not used. Track B only; Elyra cast is Track A, so no Unfaker run on her |

## Inventory (top offenders, decoded RGBA)

`cast_ch1` 734.25 MiB/35 · `elyra` (old, export-excluded) 337.77 ·
`elyra_hd2d_16dir` 165.14 + combat_cycle5 122.68 · `elyra_ch1`
shards 141.01 + body atlas 141.0 + emissive 141.0 + shadow 141.0
(+rig_layers 24.0, preview/capture 34.43) = **622.45** ·
`elyra_hd2d_volume` 141.06 · `elyra_hd2d_8dir` 120.06 ·
`npc sprites_y368` 90.0 + portraits 6.75 · `elyra_lane3_256` 24.06.
Full table in `logs/01-audit.txt`.

Key structural facts: every tres region is exactly 256×384 (cell
PASS everywhere); the cost is frame count × full-cell pages, four
co-shipped Elyra generations, three co-shipped cast generations,
and elyra_ch1 shipping 4 layers (body/shards/emissive/shadow)
while the controller loads only 2.

## Shipping-set proposal (sizes = decoded RGBA MiB)

Runtime-referenced today: Elyra body+shards **282.01** (+mips ≈376),
cast alba/maren/nia **11.25**, NPC frames+portraits **78.75** —
character total ≈372 (≈466 with Elyra mips) vs 80 MiB whole-game
hard budget. Excluding everything unreferenced is necessary but
**not sufficient**; Elyra alone busts the budget.

| Step | Saves (RGBA MiB) | Needs |
|---|---:|---|
| Export-exclude previews/captures (6 files) | 95.23 | config approval |
| Export-exclude alternate Elyra sets (8dir/16dir/volume/lane3; `elyra/` already excluded) | 573.01 shipped-model | config + set-pick approval |
| Export-exclude cast 8dir gens (22 files) until wired | 630.00 | config; re-include per character when wired, one gen only |
| Export-exclude cast enemy `_atlas` gen (10 files, unwired) | 93.00 | integrator confirms enemy wiring plan first |
| Export-exclude elyra_ch1 emissive+shadow+rig_layers+preview | 340.43 | config (controller loads none of it) |
| Export-exclude NPC duplicate 8dir atlases (tres uses frames) | 18.00 | config |
| **Per-crystal shard nodes** (1× 44×88 sprite + JSON metadata) replacing baked shard pages | **≈141.0** | **art/visual approval** — unclips 34 centres, changes depth/alpha; code prep landed this cycle |
| Per-action streaming (locomotion body+shards 90; ultimate pair alone 36) | up to ≈192 resident | code lane + approval; load hitch = device NOT RUN |
| VRAM compression (ASTC/ETC2) on character pages | ≈÷4 decoded | import approval + alpha-fringe A/B + device NOT RUN |
| Split pages ≤2048 | 0 total (granularity only) | asset repack approval |

Recommended order: excludes first (no visual change), then
per-crystal shards, then streaming/compression A/B on device.

## Import-setting change list (proposal only, none applied)

Current: all character textures `compress/mode=0` (lossless),
`fix_alpha_border=true`, `detect_3d/compress_to=1`; mipmaps ON
only for elyra_ch1 atlas/shards/emissive/shadow (49 files),
OFF for cast/NPC/alternate sets — yet controller + NPC layer both
sample `LINEAR_WITH_MIPMAPS`, so cast/NPC minify without mips
(shimmer risk) while Elyra pays +33% mip memory. Residency audit
wants mipmaps OFF for all 2D; EF9 sampling A/B is NOT RUN, so
neither direction is locked.

1. Decide sampling once (EF9): linear+mips vs nearest+mips vs
   nearest-no-mips, Elyra+NPC+cast together. Then set
   `mipmaps/generate` uniformly on the *shipping* set only
   (49 elyra_ch1 files off, or ~230 cast/NPC files on).
2. `compress/mode` 0 → VRAM-compressed for shipping character
   pages only after alpha-scissor fringe A/B (device NOT RUN).
3. Commit or delete the 64 untracked generated `.import` files;
   do not commit imports for sets being export-excluded.
4. 3 unmipmapped model textures (briar atlas/emission, grass)
   `mipmaps/generate=true` — outside this lane, listed by audit.

## Code prep landed

- `game/scripts/hd2d/shard_metadata.gd` — schema/validator/
  frame-specs for per-crystal metadata. Validates landed JSON
  (376×12, coverage, ids, scale), warns on out-of-cell centres,
  near-overlap, and missing v2 fields (`depth_band`, `variant`,
  `alpha`, `emissive`, `mirror_of`) instead of inventing them.
  `frame_specs()` gives feet-relative px (pivot 128,368) per shard.
- `crystal_field_2d.gd::shard_metadata_snapshot()` — live
  per-crystal dicts in the same shape; read-only.
- Runtime rendering unchanged: baked shard sheet + sorting_offset
  stays until approval below. Independent code QC still required
  (maker ≠ QC).

## Approval list for Neonyne

1. Elyra look verdict on elyra_ch1 set (candidate, final art = 0)
   incl. skin-hands read and purple-cloak-tail strength.
2. Pick ONE shipping Elyra set + ONE cast generation; approve
   export-excludes in the table above (config text only).
3. Per-crystal shard nodes replacing baked shard pages
   (≈141 MiB saving; visual change: unclipped reach, per-shard
   depth) + v2 metadata fields authored per shard.
4. Navy masses: shrine_keeper robe, messenger_boy, remnant
   uniforms/banner — repaint (asset work) or record heraldry
   exception per character.
5. Sampling/import direction (mipmaps + VRAM compression) after
   EF9 A/B; device leg NOT RUN.
6. Commit-vs-delete untracked `.import` sidecars; update stale
   Unfaker records (ENV.md table, playbook tools/unfaker.md).
7. Enemy/cast 8-dir wiring choice: wire core8dir/cast8dir gens
   (residency cost per character 30–72 MiB decoded) or accept
   no-dir idle/talk cast + 5-anim enemies for Ch1.
