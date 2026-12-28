# RESIDENCY phase A (non-asset-adjacent) — cycle3 — 2026-12-28

Bound: HEAD `123a049` + uncommitted cycle-2 WIP (not touched).
Lane scope: audit + evidence only. No git add/commit/push, no
`workflows/`, no asset deletion/move/reimport, no `.import` or
`export_presets.cfg` change (all D13-gated). **No code patch landed**
— see §5 for why, and the disjoint file list for the next lane.
Reproduce: `python3 studio/evidence/residency-cycle3/measure_residency.py`
(log `logs/01-measure.txt`); audit rerun `logs/02-residency-audit.txt`
(8/15 PASS, exit 1 — unchanged FAIL).

Units: RGBA MiB = decoded w·h·4 (audit model). Mip overhead (~+33%
where generated) is **not** in the audit number; file/APK bytes are
much smaller (lossless PNG). Device VRAM: NOT RUN.

## 1. Headline: two different problems, do not conflate them

| Measure | MiB | What it means |
|---|---:|---|
| Audit worst resident | **2,063.85** vs 80 hard / 64 target | always 2,057.23 + briarford registry 4.19 + worst region west_ch1 2.44. "Always" = every shipped non-registry, non-screen-UI texture — a shipped-set bound, **not** a measured runtime load |
| All shipped | 2,084.41 (913 tex of 1,869) | APK-side bound |
| Actually wired at boot (characters) | **372.00 base / ~466 with Elyra mips** | Elyra body+shards tres + 3 cast tres + 6 detailed-NPC tres, all pages eager (below) |
| Town/region textures | 4.19 + 2.44 | registry streaming works; not the offender |
| Unreferenced shipped | 1,710.41 (674 tex) | never loaded by scripts/scenes (scan caveats §3); pure APK + audit-model waste |

Consequence: **D13 export-excludes fix the audit number and APK size
but save ~0 runtime MiB** (unreferenced pages never load). Runtime
residency (~466 MiB characters alone, 5.8× hard budget) only moves
with code streaming / per-crystal shards / compression / mip policy.
Both tracks are needed; neither alone reaches 80.

## 2. What loads at boot vs per-region (fresh measurement)

Boot path: `scenes/main.tscn` → `main_3d.gd` → `_hook_elyra_hd2d()`
loads controller → `load()` of both Elyra SpriteFrames `.tres`
(`elyra_hd2d_controller.gd:124-128`); `NpcSpriteLayer.bind()` loads
all 9 enabled NPC `.tres` up front (`npc_sprite_layer.gd:237-239`).
A `.tres` load pulls every ext_resource page, so all actions/dirs
are resident from boot — no lazy/streamed character loading exists
today (`streaming_coordinator.gd` header says the same for world
cells: decisions tracked, nothing threaded-loaded/freed yet;
`auto_threaded_loads` default-off; that file is cycle-2 WIP).

| Boot set | Pages | Base MiB | +mip est |
|---|---:|---:|---:|
| Elyra body (12 action pages) | 12 | 141.00 | 188.00 |
| Elyra shards (12 action pages) | 12 | 141.00 | 188.00 |
| Cast alba/nia/maren (1 atlas each) | 3 | 11.25 | 11.25 |
| Detailed NPC ×6 (34 frame pages each) | 204 | 78.75 | 78.75 |
| **Character boot total** | **231** | **372.00** | **~466.00** |
| Briarford registry + worst region (west_ch1) | — | 6.63 | — |
| HUD/UI/portraits/audio/meshes | — | not measured here | NOT RUN |

Elyra per-action (body+shards): ultimate 36.00; idle/walk/run/talk/
attack×3/death 24.00 each; dash/hurt/kneel 18.00 each.
Locomotion+talk+hurt+kneel = 150.00; attacks+ultimate+death =
132.00. Body-only halves: locomotion set 75.00.

Per-region: registry shipped total 22.75 MiB (78 tex) but streamed —
briarford 4.19 always-in-main + worst streamed region 2.44.
Screen-UI shipped 2.43 MiB (40 tex), already excluded from audit
"always". Region/town code needs no residency work.

## 3. Shipped-set offenders (audit model)

Shipped by dir: `cast_ch1` 734.25 (35) · `elyra_ch1` 622.45 (115) ·
`elyra_hd2d_16dir` 287.82 (53) · `elyra_hd2d_volume` 141.06 (58) ·
`elyra_hd2d_8dir` 120.06 (49) · `npc_detailed_ch1` 96.75 (210) ·
`elyra_lane3_256` 24.06 (65) · registry 22.75 · ui 20.83 · rest ~13.

- **Alternate cast sets co-shipped**: 4 Elyra generations beyond the
  wired `elyra_ch1` body+shards (16dir 287.82 incl. combat_cycle5,
  volume 141.06, 8dir 120.06, lane3 24.06) + `elyra_ch1`
  emissive/shadow/rig_layers 306.00 the controller never loads +
  cast unwired generations 723.00 (cast8dir/core8dir/idle8dir
  630.00 + enemy/boss atlases 93.00; only alba/maren/nia
  `_atlas` 11.25 is wired). Runtime-reference scan (scripts+scenes,
  `.tres` ext_resources expanded): referenced shipped 374.00 MiB /
  239 tex; unreferenced 1,710.41 / 674. Caveats: scan misses
  dynamic paths — `dialogue.gd` portrait convention, registry GLB
  textures via `model_streaming.gd`, UI manifest names (ui 19.83 of
  the unreferenced is likely convention-loaded). Character-dir
  numbers are not affected by those caveats; the one runtime ref
  into an alternate set is `crystal_field_2d.gd` →
  `elyra_hd2d_8dir/crystal_shard_2d.png` (0.06 MiB; controller
  header says crystal_field is unused by main, kept for tests).
  `elyra_hd2d_16dir` has only a comment reference (`combat_pose.gd:12`).
- **Preview/capture shipped: 6 files, 95.23 MiB** —
  `elyra_ch1_preview.png` 22.43 (1400×4200),
  `preview_cycle4_run_dash.{jpg,png}` 20.06×2,
  `elyra_ch1_engine_capture.png` 12.00,
  `preview_cycle5_combat.{jpg,png}` 10.34×2. Zero runtime refs.
- **Duplicate waste: 123.60 MiB RGBA / 10.41 MiB file bytes, 94
  groups.** Top: 6 identical elyra shadow pages (waste 60.00),
  3 identical attack body pages (24.00), idle=talk shard pages
  (12.00) = 96.00 of it; rig_layers↔lane3 dupes 0.38×many;
  by area: characters 111.06, npc_detailed 11.25, models 0.88,
  ui 0.41. Note overlap: most waste sits inside sets already slated
  for D13 exclusion (shadow, lane3) — after the §4 waterfall the
  remaining in-set waste is ~36 MiB (attack body 24 + idle/talk
  shards 12), which is the part dedupe/aliasing can still win.
- **Mipmapped 2D: 49 pages, 564.01 base, ~188.00 mip overhead est**
  (elyra_ch1 atlas 12 + shards 13 + emissive 12 + shadow 12). This
  overhead is real VRAM on top of the 2,063.85 audit number; on the
  boot set alone it is ~94 MiB. Conversely 3 model textures lack
  mips (`briar_building_atlas_640`, `briar_building_emission_640`,
  `ground_detail_grass_bright_512`; 4.13 MiB base) — shimmer risk,
  negligible size. Sampling direction is EF9-pending (controller
  samples LINEAR_WITH_MIPMAPS), so neither flip is locked.
- **Oversize pages >2048: 72 shipped, 1,269.57 MiB** — cast_ch1
  12/516.00 (incl. 4× 4096×4608 = 72.00 each), elyra_ch1 49/586.43,
  16dir 11/167.14; dims mostly 1024×3072 (36), 768×3072 (14),
  2048×3840 (7), 1536×3072 (6). Splitting saves 0 total MiB; it
  buys streaming granularity and ≤2048 compliance only.

## 4. Non-overlapping exclude waterfall (D13, sequential)

Applied to shipped 2,084.41; each step measured on what remains
(no double-counting previews inside alternate sets etc.):

| Step | −MiB | Files | Remaining shipped |
|---|---:|---:|---:|
| preview/capture | 95.23 | 6 | 1,989.18 |
| volume + lane3_256 (unreferenced) | 165.12 | 123 | 1,824.06 |
| hd2d_16dir (comment-only ref) | 227.02 | 49 | 1,597.03 |
| hd2d_8dir (keep crystal_shard_2d 0.06) | 120.00 | 48 | 1,477.03 |
| elyra_ch1 emissive+shadow+rig_layers | 306.00 | 88 | 1,171.03 |
| cast unwired gens (cast8dir/core8dir/idle8dir) | 630.00 | 22 | 541.03 |
| cast remaining unwired (enemy/boss) | 93.00 | 10 | 448.03 |
| npc_detailed duplicate 8dir atlases | 18.00 | 6 | **430.03** |

After all of it: shipped 430.03, audit worst-resident still ~5×
hard budget, boot character load unchanged at 372/~466. Excludes
are necessary hygiene, not a residency fix — exactly as
release-cycle2 and character-cycle2 reported; this lane adds the
non-overlapping arithmetic and the boot-load split.

## 5. Ranked reduction plan

### (a) Do-now code (no asset/.import/export change; next lane, not landed here)

Why not landed: per-action loading changes controller/NPC bind
behaviour mid cycle-2 integration; `main_3d.gd`,
`streaming_coordinator.gd`, `region_models.gd`, `dialogue.gd` are
uncommitted WIP. Disjoint files for the follow-up lane:
`game/scripts/hd2d/elyra_hd2d_controller.gd`,
`game/scripts/world/npc_sprite_layer.gd` (both clean at HEAD),
plus new tests. Independent QC required (maker ≠ QC).

1. **Per-action-group Elyra loading, code-built SpriteFrames.**
   Build frames in code from existing pages (no `.tres` edit),
   resident set = locomotion+talk+hurt+kneel (150.00 base / 200
   with mips), attacks/ultimate/death (132.00) threaded-loaded on
   combat entry, freed on exit (`ResourceLoader.load_threaded_*` +
   drop refs; verify cache actually releases — device NOT RUN).
   Resident saving vs today: **−132.00 base / −176 with mips**,
   at the cost of a combat-entry load hitch (unmeasured).
   Finer split (idle/walk/run/dash only = 90.00) saves more but
   talk/hurt can trigger anywhere — hitch risk, not recommended
   as step 1.
2. **Page aliasing for byte-identical pages (code side of dedupe).**
   Attack body ×3 identical → load one page for all three actions
   (−24.00 base / −32 mips when attacks resident); idle=talk shards
   → one page (−12.00 / −16). Only possible once frames are
   code-built (item 1); with `.tres` loading both pages load anyway.
3. **NPC proximity lazy-bind.** Bind detailed NPCs (13.12 each,
   78.75 total) + cast (3.75 each) on approach radius instead of
   all 9 at boot; unload on leave. Saving depends on how many are
   co-visible: keeping ≤3 detailed + ≤2 cast resident ≈ 46.9 vs
   90.0 today (**~−43**, estimate, placement-dependent). Needs
   hysteresis to avoid pop-in; nameplate/kit fallback already exists.
4. **Cache limits.** `dialogue.gd` `_portrait_cache` is unbounded
   (small textures, low MiB — hygiene, ~0 claimed saving);
   cap it when dialogue WIP lands. Region streaming caps already
   pass audit (max_resident 25, byte budget 64 MiB) — no change.
5. **Audit-model honesty (tooling).** Extend `residency_audit.py`
   with a boot-wired subtotal (this lane's script is the prototype)
   so "always" stops reading as runtime load. 0 MiB; prevents
   false PASS/FAIL reasoning next cycle. `game/tools/` is disjoint.

Projected runtime after (a)1+2+3: characters ≈ 150 (Elyra loco,
−12 alias) + ~47 NPC + town 6.63 ≈ **~192 base / ~238 with mips**
— still >80. Code alone does not reach budget; see (c).

### (b) Needs D13 approval (asset-adjacent config; nothing staged)

1. Export-exclude waterfall §4: **−1,654.38 shipped MiB** total
   (95.23 previews first — zero-risk; then alternate sets per
   shipping-set pick; cast gens re-included one generation at a
   time only when wired, 30–72 MiB per character).
2. `.import` commit-vs-exclude for the 63 generated sidecars
   (695.70 MiB of pages became "shipped" only once imports existed;
   do not commit imports for sets being excluded).
3. Mip policy on shipping set only, after EF9 sampling A/B:
   49 elyra_ch1 pages off = **−188.00 overhead est** (−94 on boot
   set); or cast/NPC on = +33% on 90.00. 3 model textures on.
4. Dedupe canonicalisation (repoint `.tres`/manifest refs):
   123.60 waste gross, **~36 MiB** still relevant post-waterfall;
   registry sidecar dedupe via `tools/dedupe_atlas.py --apply`
   (APK bytes, runtime already shared in memory).

### (c) Art re-export / visual-change (Neonyne look verdict)

1. **Per-crystal shard nodes** replacing baked shard pages:
   **−141.00 base / −188 with mips** (all actions), code prep
   already landed (`shard_metadata.gd`, character-cycle2); visual
   change (unclipped centres, per-shard depth). With (a)1 this
   makes Elyra locomotion body-only 75.00 base.
2. **VRAM compression (ASTC/ETC2) on character pages**: ~÷4 decoded
   (372 → ~93 boot; loco-only 150 → ~38) — import approval +
   alpha-scissor fringe A/B + device proof, all NOT RUN. This is
   the only lever that reaches 80 with margin while keeping
   256×384×8-dir frame counts; treat ÷4 as an estimate, not a claim.
3. **Page splits ≤2048**: 0 MiB total; enables finer streaming
   granularity for (a)1 and audit compliance. Do after set pick,
   only on shipping pages (24 Elyra body/shard pages post-waterfall).
4. Frame-count / cell-size reduction: not proposed — breaks the
   256×384 / 8-dir direction lock; listed only to close the option.

**Path to ≤80 (illustrative, estimates labelled):** (b) excludes →
audit/APK sane; (a)1+3 streaming → ~192 base runtime; (c)1
per-crystal → ~129 (Elyra loco body 75 + NPC ~47 + town 6.63); (c)2 ASTC ÷4 on the remainder → ~30–50 +
town 6.63. Without (c)2, ≤80 needs loco-only Elyra body (75) +
near-zero NPC residency — not credible. G6 stays FAIL until
device-measured.

## 6. Verdicts

- Residency audit: **FAIL** 8/15, worst 2,063.85 vs 80/64 (rerun,
  log 02). G6: **FAIL** (unchanged).
- Boot character load 372.00 base / ~466 mip-inclusive: measured
  from wired `.tres` page sets (log 01), not device VRAM.
- Device/FPS/thermal/APK/listening/playtest: **NOT RUN**.
- Landed this lane: this evidence dir only
  (`README.md`, `measure_residency.py`, `logs/01-02`). No code,
  asset, `.import`, export-preset, workflow, or git changes.
