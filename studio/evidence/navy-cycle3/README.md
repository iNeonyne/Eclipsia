# Navy removal audit — cycle 3 (outside Elyra)

Date: 2026-12-28 · HEAD `123a049` (cycle-2 uncommitted tree; audit ran on working tree)
Ruling applied: navy is a colour-law violation everywhere, remove it; white/purple/red reserved.
Replacement heraldry/palette pending user decision D14 — no final heraldry invented here.
No asset edits, no git add/commit/push, `workflows/` untouched.

## Method
- Grep `\bnavy\b` and `0B1226` (case-insensitive) over text files in `game/ studio/ docs/ story/`
  (binary/import/qa-capture files excluded): **554 matching lines, 75 files**.
- **`#0B1226`: 0 hits anywhere in scope.** The actual navy values in tree are `#101E4A`
  (UiKit panel centre, now removed), `#1E2A5A` (banner spec), `Color(0.12,0.16,0.38)` (greybox banner).
- Near-navy hex scan (hue 200–255°, sat ≥0.25, val ≤0.65) over same scope, manifests excluded.
- `Color(r,g,b)` literal scan in `game/` code/scenes/themes/config (hue/sat/val as above),
  split true-navy (hue ≤~235°, G>R) vs indigo/violet-black (hue ≥240°, R≥G = purple family).
- Blue-token grep in `game/` code/scenes/themes. False positives excluded: `bluetooth`
  (export_presets), `channel_remap/blue=2` import metadata (665 occurrences in
  `studio/fullparallel/cycle2/asset02-manifest.json` alone), Elyra "no blue" prohibition mentions.

## Counts by class (navy-word lines, pre-fix)
| Class | Lines | Files |
|---|---:|---:|

| art/asset (manifest inventory) | 282 | 3 |
| historical/inventory | 78 | 16 |
| historical/inventory (lock/status/ticket reporting) | 63 | 12 |
| heraldry/design (pending D14) | 48 | 17 |
| art/asset (QC inventory) | 34 | 4 |
| code (comment/test/asset-path; token rows in §3) | 29 | 11 |
| art/asset | 11 | 6 |
| heraldry/design | 9 | 6 |
| **total** | **554** | **75** |

## Fixes made (code colour tokens only, existing approved replacement)
Approved replacement used: `UiKit.INK = Color(0.15, 0.125, 0.094)` — existing dark-neutral
token already in `game/scripts/ui/ui_kit.gd`. No new palette invented.

1. `game/scripts/ui/ui_kit.gd:14` (pre-fix) — deleted dead `const NAVY := Color(0.063,0.118,0.290)`
   (`#101E4A`); verified zero references in `game/**/*.gd`. Header palette-law comment updated
   to the navy-violation/D14 ruling; slider comment updated.
2. `game/scripts/ui/ui_kit.gd:107` (pre-fix) — settings-slider track `Color(0.10,0.14,0.30)` → `INK`.
3. `game/scripts/ui/map_objective_journal_screen.gd:129` — map canvas bg
   `Color(0.05,0.08,0.18,0.95)` → `Color(UiKit.INK, 0.95)` (file already cycle-2-dirty; surgical 1-line edit).
4. `game/scenes/ui/ui_test.gd:16` — test-scene bg `Color(0.043,0.07,0.16)` → INK value
   `Color(0.15,0.125,0.094)` with comment.

Not run: engine/headless test of edited files (NOT RUN — maker lane; independent QC owed).
`UiKit.NAVY` removal is reference-checked by grep only.

## Code colour tokens NOT fixed (no clear approved replacement / pending D14)
True-navy / near-navy literals remaining in code:
- `game/scripts/world/greybox_briarford.gd:23` `C_NAVY Color(0.12,0.16,0.38)` + use `:394`
  plaza banners, comment `:387` — **heraldry, pending D14** (do not recolour by invention).
- `game/scripts/ui/ui_kit.gd:23` `panels/panel_navy.png`, `game/assets/ui/theme/eclipsia_ui_theme.tres:6`
  same asset, `game/tests/gdscript/test_ui_kit.gd:18,20` asserts it — **art asset, pending D14 asset pass**.
- Navy scrims/dims/outlines/buttons (dark navy, hue 228–230°): `front_end_flow.gd:60`,
  `map_objective_journal_screen.gd:175`, `pause_settings_panel.gd:82`, `service_screen.gd:79`
  (dim `Color(0.01,0.02,0.06)`); `compact_hud.gd:187`, `dialogue_choice_polish.gd:41`,
  `ui_kit.gd:77` (outline `Color(0.02,0.03,0.08)`); `touch_controls.gd:381`,
  `mobile_touch_cluster.gd:602` (button disc `Color(0.04,0.06,0.14)`).
  Class: code token, fixable in principle, but **no shared approved scrim/outline token exists**
  (INK is a warm panel/text neutral; swapping scrims to it is a design tint change) — needs a
  named dark-neutral token decision, several files also cycle-2-dirty. List only.
- `game/scripts/ui/cast_catalog.gd:342` villager_man cloak `Color(0.34,0.42,0.52)` blue-grey —
  cast palette slot, design decision. List only.
- `game/scripts/combat3d/arena.gd:53` ground slate `Color(0.23,0.25,0.32)` (sat 0.22, below navy
  threshold) — borderline slate, list only.

Blue (non-navy) tokens in game code/scenes/themes — list only, no ruling applied beyond navy:
- Sky/ambient/water/crystal (environmental): `game/scenes/main.tscn:8,10`,
  `greybox_briarford.gd:36,37` (`C_CRYSTAL`, `C_WATER`), `greybox_ch2_route.gd:23`,
  `combat3d/arena.gd:76`, `vfx/vfx_manager.gd:214`, `tools/capture_*.gd` backgrounds,
  `tests/gdscript/test_cycle7_integrator.gd:51` ford-water comment.
- Cyan/teal dash accent: `hud.gd:56`, `touch_controls.gd:206`, `mobile_touch_cluster.gd:40`
  `Color(0.35,0.8,0.85..0.9)` — gameplay accent, design call (teal is banned on Elyra, not stated for UI).
- Disabled grey-blue `Color(0.55,0.58,0.66)`: `ui_kit.gd:75`, `compact_hud.gd:845`,
  `assets/ui/theme/eclipsia_ui_theme.tres:58` — neutral-leaning; recolour needs contrast check on D14 panels.

Checked, NOT navy (indigo/violet-black, purple family, hue ≥240°): boot splash/clear colour
`project.godot:13,98`, `export_presets.cfg:73,77`; corruption/shard purples
`combat_vfx.gd:62-64`, `shard_forms.gd:176,932`, `combat_kit.gd:463`, `remnant_dummy.gd:46`;
dark violet scrims `npc_dialogue_trigger.gd:160`, `portrait_dialogue_overlay.gd:60`,
`touch_controls.gd:366`, `mobile_touch_cluster.gd:654`, `npc_staging.gd:191`, `arena.gd:74`.
Near-navy hexes in docs: `story/chapter1-assets/SPEC.md:166,229` `#1E2A5A` banner (heraldry/D14);
`QC-SHRINE.md:107` `#10182E`, `:158,199` slate-navy `#52608C/#384266` (art/QC inventory);
`QC-ENVIRONMENT.md:176` slate `#68798E` (art inventory). `game/art/source/.../make_tree.py:43`
`#1C2026` IRON = near-neutral, not navy. Elyra research purples (`story/research/pixel-character.md:89,94`)
out of scope.

## Art/asset navy (list only, no edits)
Files: `game/assets/ui/panels/panel_navy.png` (+.import),
`game/assets/world/west/props/west_prop_banner_navy{,_e,_n}.png` (+.imports),
`game/assets/models/registry/var_stall_canopy-navy.glb` (+.import; already removed from town
placements cycle-2, test asserts absence). UI kit is a navy/gold kit by construction
(`game/assets/ui/README_UI_KIT.md:9,16`; generator source not in tree) — full kit repaint is
the D14 asset pass, not a token swap. Character navy percentages already on record
(shrine_keeper 27.83%, remnant banner 15.96%, messenger 8.53%, remnant_soldier 5.08% —
`studio/tickets/P0-P1-TICKETS.md:485`, character-cycle2 evidence).

## Full navy-word file:line list by class (pre-fix line numbers)
Manifest/evidence bulk rows are grouped by file with every line number listed;
all other rows are one line each with snippet.


### art/asset (manifest inventory) (282)

- `game/assets/ui/manifest.json` ×235 — lines 24, 49, 74, 99, 124, 149, 174, 199, 224, 249, 274, 299, 324, 349, 374, 399, 424, 449, 474, 499, 524, 549, 574, 599, 624, 649, 674, 699, 724, 749, 774, 799, 824, 849, 874, 899, 924, 949, 974, 999, 1019, 1039, 1059, 1079, 1099, 1119, 1139, 1159, 1179, 1199, 1219, 1239, 1259, 1279, 1299, 1319, 1339, 1359, 1379, 1399, 1424, 1449, 1474, 1499, 1524, 1549, 1574, 1599, 1624, 1649, 1669, 1694, 1719, 1744, 1769, 1794, 1819, 1844, 1869, 1894, 1919, 1944, 1964, 1984, 2004, 2024, 2049, 2069, 2089, 2109, 2129, 2149, 2169, 2189, 2209, 2229, 2249, 2269, 2289, 2309, 2329, 2349, 2369, 2389, 2409, 2429, 2449, 2469, 2489, 2509, 2529, 2549, 2569, 2589, 2609, 2629, 2649, 2669, 2689, 2709, 2729, 2749, 2769, 2789, 2809, 2829, 2849, 2869, 2889, 2909, 2929, 2949, 2969, 2989, 3009, 3029, 3049, 3069, 3089, 3109, 3129, 3149, 3169, 3189, 3209, 3229, 3249, 3269, 3289, 3309, 3329, 3349, 3369, 3389, 3409, 3429, 3449, 3469, 3489, 3509, 3529, 3549, 3569, 3589, 3609, 3629, 3649, 3669, 3689, 3709, 3729, 3749, 3769, 3789, 3809, 3829, 3849, 3869, 3889, 3909, 3929, 3949, 3969, 3989, 4009, 4029, 4049, 4069, 4089, 4109, 4129, 4149, 4169, 4189, 4209, 4229, 4249, 4269, 4289, 4309, 4329, 4349, 4369, 4389, 4409, 4429, 4449, 4469, 4489, 4509, 4534, 4559, 4584, 4609, 4629, 4649, 4669, 4689, 4709, 4729, 4749, 4774, 4799, 4824, 4849, 4874, 4899, 4924, 4949, 4969, 4989, 5009, 5029, 5049, 5069
- `game/assets/world/west/manifest.json` ×39 — lines 761, 769, 786, 794, 811, 819, 1158, 1163, 1177, 1182, 1196, 1201, 1215, 1220, 1234, 1235, 1239, 1253, 1258, 1272, 1277, 1291, 1296, 1310, 1315, 1329, 1334, 1348, 1353, 1367, 1372, 1386, 1391, 1405, 1410, 1424, 1429, 1443, 1448
- `game/assets/world/west/props/manifest.json` ×8 — lines 45, 86, 127, 168, 249, 1690, 1891, 1976

### historical/inventory (78)

- `studio/evidence/cast8dir-cycle3/README.md` ×1 — lines 10
- `studio/evidence/ch1-route-2026-12-28/logs/00-import.log` ×1 — lines 1326
- `studio/evidence/character-cycle2/README.md` ×3 — lines 29, 30, 124
- `studio/evidence/character-cycle2/audit_character_sprites.py` ×8 — lines 4, 170, 172, 178, 184, 196, 217, 252
- `studio/evidence/character-cycle2/logs/01-audit.txt` ×12 — lines 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117
- `studio/evidence/gate1a-cycle3/README.md` ×8 — lines 31, 75, 113, 140, 149, 187, 205, 335
- `studio/evidence/perf-2026-12-28/logs/03-cycle5-targeted.txt` ×12 — lines 10635, 10646, 10647, 10658, 10659, 10670, 25044, 25055, 25056, 25067, 25068, 25079
- `studio/evidence/perf-2026-12-28/logs/04-import-resume.txt` ×2 — lines 1336, 5213
- `studio/evidence/quest-2026-12-28/logs/00-import.log` ×1 — lines 1330
- `studio/evidence/quest-2026-12-28/logs/test_gameplay_quest_lane.log` ×15 — lines 11502, 11510, 11518, 20064, 20072, 20080, 28626, 28634, 28642, 37188, 37196, 37204, 45750, 45758, 45766
- `studio/evidence/quest-2026-12-28/logs/test_story_chain_main.log` ×6 — lines 10635, 10646, 10647, 10658, 10659, 10670
- `studio/evidence/systems-2026-12-28/logs/00-import.log` ×1 — lines 1327
- `studio/evidence/town-cycle2/README.md` ×4 — lines 21, 45, 46, 48
- `studio/evidence/truth-2026-12-28/logs/02-import.txt` ×2 — lines 1327, 8546
- `studio/evidence/truth-2026-12-28/logs/08-town-perf-probe.txt` ×1 — lines 162
- `studio/fullparallel/cycle2/asset02-manifest.json` ×1 — lines 6916

### historical/inventory (lock/status/ticket reporting) (63)

- `studio/03-ROADMAP-P0-P1.md:23` - **Navy is a violation** — remove from all new work. Replacement
- `studio/03-ROADMAP-P0-P1.md:97` - **Navy elsewhere: FAIL.** Runtime Elyra is clean by proxy (0.01%
- `studio/03-ROADMAP-P0-P1.md:100` of opaque pixels. Town lane removed ordinary-cloth navy in new work
- `studio/03-ROADMAP-P0-P1.md:101` but retained heraldic banner navy — that retention is **not**
- `studio/03-ROADMAP-P0-P1.md:102` reconciled with the navy-violation lock and rides D14/C2-NAVY-01.
- `studio/03-ROADMAP-P0-P1.md:219` check; navy purge per D14 outcome; 16-dir only as stretch after
- `studio/03-ROADMAP-P0-P1.md:226` navy elsewhere **FAIL**; skin hands/EF1–EF9/look verdict **NOT RUN**.
- `studio/03-ROADMAP-P0-P1.md:334` \| Character/cast (character-art) \| 8-dir wiring audit/fix, shard metadata, navy inventory \| Phase C \|
- `studio/03-ROADMAP-P0-P1.md:349` C2-EF9-01; C2-PLACE-01, C2-NAVY-01 (incl. heraldic banner);
- `studio/03-ROADMAP-P0-P1.md:365` \| D14 \| Navy replacement heraldry/palette (removal from new work already locked; incl. heraldic banner retention conflict) \| New work navy-free, no invented replacement \| C2-NAVY-01, banner/stall dres
- `studio/03-ROADMAP-P0-P1.md:392` \| R6 \| Navy/identity drift across parallel makers (banner retention vs violation lock) \| New work ships navy or invented replacement \| C2-NAVY-01 audit per cycle; D14 pack; maker conformance + Neonyne
- `studio/03-ROADMAP-P0-P1.md:401` EF9 density/scale verdict open; consumable/S2-S3/residency/navy/
- `studio/06-VERTICAL-SLICE-PREP.md:37` (**navy is a violation — remove from new work**, replacement TBD
- `studio/06-VERTICAL-SLICE-PREP.md:174` \| Props \| well (v3 candidate), stairs (v3 candidate), market stall, lamp, fence, banner pole + banner (navy-free, D14), crate, barrel, cart, notice board, orchard tree (1, street dressing), shrine off
- `studio/CHANGELOG.md:8` - D1/D12 pre-built shapes acknowledged (consumable behind QA flag, 'skill_milestones' save field) — decisions remain Neonyne's, defaults locked/refused. Heraldic banner navy retention flagged unreconc
- `studio/CHANGELOG.md:13` - Locks restated everywhere touched: HD-2D detailed 2D cast 256x384 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (removed 
- `studio/CHANGELOG.md:15` - Cycle-2 tickets appended to 'tickets/P0-P1-TICKETS.md' with all mandatory fields (C2-RES-01, C2-TRUTH-02, C2-EF9-01, C2-AUDIO-01, C2-UI-01, C2-QUEST-01, C2-CONSUME-01, C2-S23-01, C2-PLACE-01, C2-NAV
- `studio/CHANGELOG.md:389` + off-palette audit, day/night/fog single-transform + purple-vs-navy
- `studio/CURRENT.md:16` **navy is a violation — remove from all new work** (replacement
- `studio/CURRENT.md:62` Every-prop matrix / device / renderer NOT RUN. Ordinary-cloth navy
- `studio/CURRENT.md:63` removed in new town work, **but heraldic banner navy was retained
- `studio/CURRENT.md:64` as "canon" — unreconciled with the navy-violation lock**, rides
- `studio/CURRENT.md:65` D14/C2-NAVY-01; do not cite as approved.
- `studio/CURRENT.md:79` unwired (8-dir gens exist, unwired), navy elsewhere FAIL
- `studio/CURRENT.md:114` 4. C2-PLACE-01 placeholder inventory + Q-8 register; C2-NAVY-01
- `studio/CURRENT.md:115` navy purge audit incl. heraldic-banner retention (D14).
- `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md:7` > hands, navy is a violation (remove from new work), Pixel Snapper
- `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md:114` - D14 navy replacement heraldry/palette — navy removal from new work
- `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md:116` call. Until then new work ships without navy and without an invented
- `studio/GATE-MAP.md:29` \| C HD-2D sprite cast \| partial — Elyra metadata PASS; cast/enemy 8-dir unwired FAIL, shard countability FAIL, navy elsewhere FAIL, EF9 NOT RUN \| G1A-P items 1, 3 \| — \|
- `studio/GATE-MAP.md:70` pre-empt Neonyne. Heraldic banner navy retention is unreconciled
- `studio/GATE-MAP.md:71` with the navy lock (D14).
- `studio/LEDGER.md:39` countability, navy elsewhere). Route PASS is headless/scripted
- `studio/LEDGER.md:61` \| D14 \| Navy replacement heraldry/palette (navy removal from new work is locked; replacement is not invented). **Unreconciled:** town lane retained heraldic banner navy+red cross as "canon" and remnan
- `studio/STATUS.md:16` navy is a violation (remove from new work; heraldic banner retention
- `studio/STATUS.md:26` 8-dir unwired, shard countability, navy elsewhere). D1/D12 shapes
- `studio/ch2-ch3/STORY-PACK.md:17` Elyra purpose = protect world / free trapped Aevon / absorb corruption; "kill a god" is only an in-world partial claim, never narrator truth, and not stated in Ch.2–3 (cap is Ch.5). Creator/motive/tra
- `studio/p0/P0-CAM-01/project/main.gd:162` # Banner pole with navy banner + red cross (heraldry read test), far-left of plaza.
- `studio/p0/P0-CAM-01/report.md:34` pole (navy banner, red cross), trees, low camera-side fence, Elyra proxy
- `studio/p0/P0-CAM-01/report.md:80` \| Roof navy / south-wall cream, % screen (street 16:9) \| 13.85 / 7.22 \| 14.43 / 7.55 \| roofs dominate both* \|
- `studio/tickets/P0-P1-TICKETS.md:210` > Ranked next-cycle tickets after game cycle 1 (HEAD '123a049'). Every ticket carries all mandatory fields verbatim ('../05-TICKET-SYSTEM.md'). Locks: HD-2D detailed 2D cast 256x384, 8-dir guaranteed/
- `studio/tickets/P0-P1-TICKETS.md:227` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:254` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:278` - **Scope OUT:** Mass repaint/rescale before ranking; final-art claims; navy in any arm
- `studio/tickets/P0-P1-TICKETS.md:282` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:309` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:337` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:365` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:393` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:420` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:443` - **Scope OUT:** Replacing placeholders with final art; navy dressing; gate upgrades
- `studio/tickets/P0-P1-TICKETS.md:447` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:459` ### C2-NAVY-01 · Navy purge audit for new work + replacement decision pack
- `studio/tickets/P0-P1-TICKETS.md:460` - **ID:** C2-NAVY-01
- `studio/tickets/P0-P1-TICKETS.md:462` - **Title:** Navy purge audit for new work + replacement decision pack
- `studio/tickets/P0-P1-TICKETS.md:467` - **Outcome:** No new work ships navy; replacement heraldry decision is teed up with options
- `studio/tickets/P0-P1-TICKETS.md:468` - **Why:** Navy is now a violation; historical banners/canopy variants and docs still reference it
- `studio/tickets/P0-P1-TICKETS.md:474` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne
- `studio/tickets/P0-P1-TICKETS.md:477` - **Acceptance criteria:** Audit list complete with classification; new-work guidance navy-free; D14 options filed for Neonyne
- `studio/tickets/P0-P1-TICKETS.md:479` - **Verification commands:** grep -R -i navy studio/ (classified output in evidence)
- `studio/tickets/P0-P1-TICKETS.md:484` - **Final status:** NOT RUN — ordinary-cloth navy removed in new town work, but heraldic banner navy retained as "canon": unreconciled with navy-violation lock, not approved, rides D14
- `studio/tickets/P0-P1-TICKETS.md:485` - **Cycle-2 outcome:** Character audit navy FAILs (shrine_keeper 27.83%, remnant banner 15.96%, messenger 8.53%, remnant_soldier 5.08%). Evidence '../evidence/character-cycle2/', '../evidence/town-cyc
- `studio/tickets/P0-P1-TICKETS.md:502` - **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin hands, navy is a violation (none in ne

### heraldry/design (pending D14) (48)

- `docs/docs/00_MASTER_GDD.md:111` navy banners with red cross, helmets/shields/swords among remains, green
- `docs/docs/00_MASTER_GDD.md:426` \| **West** \| Coast, plains, white-marble battlefield and ruined kingdom; warm cracked stone, gold shrine, navy/red banners, reclaiming green, purple corruption pools distinct from Elyra's white crysta
- `docs/docs/01_LORE_WORLD_BIBLE.md:265` ruins, navy banners, green reclaim over plains/coast/ancient settlements.
- `docs/docs/01_LORE_WORLD_BIBLE.md:325` **Confirmed first slice (Chapter 1, *Ashes of the West*, Gate 1A — 1A-Greybox → 1A-Production):** a small reusable slice of this battlefield — awakening spot, first sanctuary, route marker toward the 
- `docs/docs/01_LORE_WORLD_BIBLE.md:327` **Western identity (delegated small-detail canon, Neonyne, 2026-12-26; §7.3.1):** the West is grief held alongside ordinary life. Warm cracked stone, white marble, navy banners, and green reclaim fram
- `docs/docs/02_STORY_BIBLE.md:181` \| **West** \| Coast, plains, white-marble battlefield and ruined kingdom; warm cracked stone, gold shrine, navy/red banners, reclaiming green, purple corruption pools distinct from Elyra's white crysta
- `docs/docs/04_ART_ASSET_BIBLE.md:173` - Maintain palette semantics in §4. The new references do not authorize navy roofs, decorative red masses, purple crystal colors, or other violations of gameplay color language. Region-specific materi
- `docs/docs/04_ART_ASSET_BIBLE.md:308` \| **Red** \| Elyra's eyes and gems; enemy telegraphs (coral/red fill + bright pulsing edge + shape redundancy); heraldic red cross on navy banners. Muted brick/terracotta roof material only, within QC-
- `docs/docs/04_ART_ASSET_BIBLE.md:311` \| **Navy** \| Banners with red cross and route/church signage, within QC-RUBRIC §3.1 limits (vivid navy ≤10% opaque per HD prop, ≤1 navy banner per village prop/scene rule). \| Blue/teal on Elyra; navy 
- `docs/docs/04_ART_ASSET_BIBLE.md:403` presentation is warm marble, best overall dark navy panel + thin
- `docs/docs/04_ART_ASSET_BIBLE.md:404` gold border. On dark, navy/teal subjects need a faint warm rim/
- `docs/docs/07_DECISIONS_NEEDED.md:383` \| **West** \| Coast, plains, white-marble battlefield and ruined kingdom; warm cracked stone, gold shrine, navy/red banners, reclaiming green, purple corruption pools distinct from Elyra's white crysta
- `story/ART_AND_LEVEL_DESIGN_BENCHMARK.md:35` - The first-area material identity: warm cracked battlefield stone, pale marble ruins, reclaiming green growth, golden sanctuary details, navy/red heraldry and visually distinct violet-black corruptio
- `story/DECISIONS_NEEDED.md:254` **Region improvements (delegated decision, Muse, 2026-12-26 — summary; cast names retained — 'cast unchanged' superseded for production scope by §24.10 demotions):** Species concentrations are real bu
- `story/PIXEL_ART_PRODUCTION_BIBLE.md:163` - Navy is reserved for the defined banner/signage role.
- `story/PIXEL_ART_PRODUCTION_BIBLE.md:289` \| Palette \| Measured palette audit and semantic check \| Off-role red/purple/white/gold/navy or unclear element/corruption signal \|
- `story/chapter1-assets/SPEC.md:109` \| Signal colours (one meaning per hue) \| Gold = sanctuary/safe · purple/black-violet = corruption (Elyra dress lining only, never decoration/curtains) · navy + red cross = church/route guidance · cora
- `story/chapter1-assets/SPEC.md:132` red eyes/gems/telegraph/heraldic + muted roof ≤35%; navy
- `story/chapter1-assets/SPEC.md:165` telegraph coral '#FF5A4E', sanctuary gold light '#FFD98A', navy banner
- `story/chapter1-assets/SPEC.md:206` golden shrine, navy banners with red cross, green reclaiming grass,
- `story/chapter1-assets/SPEC.md:224` \| **E-04 Sanctuary shrine (landmark prop)** \| First sanctuary: Dawnbrand resonance, heal/repair/save anchor, region landmark visible from crater exit. Gold = safe \| **Superseded (2026-12-26 HD approva
- `story/chapter1-assets/SPEC.md:226` \| **E-06 Marble ruins kit** — columns (whole/broken), walls, arches, gate pylons, plaza fragments, clearing pillars \| 'approach' cover rhythm, 'clearing' 4 pillars (boss arena landmark), Aldenmere app
- `story/chapter1-assets/SPEC.md:227` \| **E-07 War remains props** — helmets, shields, broken weapons, wagon, armour pieces, soldier remains clusters, stakes/markers \| Environmental storytelling: wake scene ("grass grows through it", helm
- `story/chapter1-assets/SPEC.md:229` \| **E-09 Route guidance kit** — navy banners (standing/hung), signposts, mile shrines, road markers, ford markers \| Guidance without arrows: banner line sanctuary→Briarford→Veywatch, decision-point fr
- `story/chapter1-assets/SPEC.md:230` \| **E-10 Briarford village kit** — houses, village shrine (small), fences, stalls, well, orchard props, plaza tiles, ford bank \| 'briarford' settlement (dense): Alba's home exterior, first-meal arriva
- `story/chapter1-assets/SPEC.md:234` \| **E-14 Veywatch / Aldenmere-approach dressing** — palisade, watch tower, register post, approach rubble/pools dressing, vista framing \| 'veywatch' exterior foreshadow (access in Ch.1 [Open]), Aldenm
- `story/chapter1-assets/SPEC.md:270` \| **F-03 Title / menu / save / settings** — ECLIPSIA logo, title backdrop (West vista treatment, no character art), main menu, continue/new/load slots, settings + accessibility (remap, mirrored touch,
- `story/chapter1-assets/SPEC.md:275` \| **F-08 Status / crystal upgrade / bestiary / map screens** — status (level), crystal upgrade + skill trees (Offensive/Defensive/Mobility, sanctuary-only free respec), materials, bestiary index/entry
- `story/chapter1-assets/SPEC.md:321` \| **L-01 Wake staging kit** — crater heart crystal (white, cracked), banner pair framing exit, hero helmet placement, clear awakening patch dressing \| 'ch1_wake' teach bowl, NE exit sightline to shrin
- `story/content/chapter-outlines-detail.md:199` golden shrine, navy/red-cross banners, reclaiming green, purple
- `story/content/chapter1-ashes-of-the-west-draft.md:44` stone, white marble columns broken and green with vines, navy banners with
- `story/content/chapter1-ashes-of-the-west-draft.md:85` **Fallen banner:** Navy cloth, red cross. The stitching is careful. Someone
- `story/content/chapter1-ashes-of-the-west-draft.md:627` the dead, its navy banner unfurled and blackening at the edges with
- `story/content/side-quests-and-environment.md:194` mended navy banner at Veywatch Post; scouts on later visits stop at the
- `story/content/side-quests-and-environment.md:651` white marble ruins with vines, golden sanctuary shrine, navy banners with
- `story/content/side-quests-and-environment.md:663` 2. **Aldenmere layer.** White marble plaza slabs, broken columns, and navy
- `story/content/side-quests-and-environment.md:691` \| Navy banner, torn, on a plaza pole \| Aldenmere standard-bearers; the kingdom announcing itself \| Whose field this was — the remains become anonymous \|
- `story/content/side-quests-and-environment.md:716` - **Banner Cloth, Mismatched.** "A strip of navy banner cloth from the
- `story/content/side-quests-and-environment.md:837` Layers: exodus road watch under church post timber and navy banners;
- `story/first-area/PIXEL-ART-PILOT.md:9` Create one polished, playable-camera composition that looks like Eclipsia at native phone size: a scarred battlefield being reclaimed by nature, with pale marble ruins, a warm sanctuary focal point, r
- `story/framework.md:93` red/coral core. Other open decisions remain open (§15). Approved first-area style reference (locked 2026-12-26): '~/workspace/ruinlight-design/first-area-style-reference.webp' (copy of '~/workspace/im
- `story/gdd-canon.md:74` > Dawnbrand Arc unlock presentation, and weather/time-of-day/final palette. Approved first-area style reference (locked 2026-12-26): '~/workspace/ruinlight-design/first-area-style-reference.webp' (cop
- `story/gdd-canon.md:929` - **Capital/hub — Aldenmere (ruined, post-exodus):** the fallen post-exodus majority-human capital, built after the flight west from Threnos/Center — white marble, navy banners and broken plazas; no k
- `story/gdd-canon.md:932` - **Look:** warm cracked stone and white marble ruins, navy banners, and
- `story/gdd-canon.md:3510` the small heraldic cross, navy is banners/route/church, at most
- `story/gdd-canon.md:3511` one navy banner with small red cross per prop. Alba's rite is
- `story/plan.md:41` preserved in gdd-canon.md §19 / roadmap.md. Approved first-area style reference (locked 2026-12-26): '~/workspace/ruinlight-design/first-area-style-reference.webp' (copy of '~/workspace/imagine_media/
- `story/story-asset-list.md:106` ### West — grief/ordinary life (Ch.1–3, return Ch.9) · warm stone, white marble/vines, navy banners red cross, green reclaim, purple pools

### art/asset (QC inventory) (34)

- `story/chapter1-assets/QC-ENVIRONMENT.md:33` corruption assets; heraldic red cross on navy banners is correct.
- `story/chapter1-assets/QC-ENVIRONMENT.md:71` \| E-09 Route guidance \| PASS (core) \| **FAIL** \| Banner is correct and instantly readable (navy, red cross, shape carries in greyscale); signpost has no readable text, correct. But torn banner is near
- `story/chapter1-assets/QC-ENVIRONMENT.md:76` \| E-14 Veywatch/Aldenmere (Should) \| FAIL \| **FAIL** \| House recolour only (blue-grey roof + navy/red-cross sign — guidance colours as house decoration); no palisade, tower, register post, approach dr
- `story/chapter1-assets/QC-ENVIRONMENT.md:84` 2. **Signal-colour leaks:** navy stall awning, Veywatch sign, plaza red
- `story/chapter1-assets/QC-ENVIRONMENT.md:180` - **Signal leaks:** navy and signal-red pixels occur **only** in the
- `story/chapter1-assets/QC-RUBRIC.md:148` \| **Red** \| Elyra's **eyes and gems** (forehead, chest); **enemy telegraphs** (fill + edge, §8); the approved heraldic red cross on navy banners. Muted brick/terracotta **roof material only**, within 
- `story/chapter1-assets/QC-RUBRIC.md:151` \| **Navy** \| Banners with red cross (approved style reference) and route/church signage, within the §3.1 area limits. \| Blue/teal on Elyra herself; navy roofs, awnings, walls or other decorative masse
- `story/chapter1-assets/QC-RUBRIC.md:163` must not count as red/navy signal, so each definition requires the
- `story/chapter1-assets/QC-RUBRIC.md:182` HD prop is allowed only as the heraldic cross on a navy banner
- `story/chapter1-assets/QC-RUBRIC.md:188` - **Navy — banners/signage only:** vivid navy (hue 210–255°,
- `story/chapter1-assets/QC-RUBRIC.md:191` banner (with red cross) or route/church sign; ≤1 navy banner per
- `story/chapter1-assets/QC-RUBRIC.md:192` village prop (scene rule: one navy banner max in Briarford,
- `story/chapter1-assets/QC-RUBRIC.md:193` SPEC E-09/E-10). A navy roof/awning/wall mass, or any single
- `story/chapter1-assets/QC-RUBRIC.md:194` contiguous navy region >5% that is not a banner/sign, fails.
- `story/chapter1-assets/QC-RUBRIC.md:408` black/gold arch, white crystal on pedestal, navy banners with red
- `story/chapter1-assets/QC-RUBRIC.md:431` Sanctuary cloth should move to navy/black/gold, reserving purple
- `story/chapter1-assets/QC-RUBRIC.md:469` Tiles use correct 2:1 diamonds; banner (navy/red cross), corruption
- `story/chapter1-assets/QC-RUBRIC.md:529` saturated red heraldic-only ≤2%), any navy awning/roof/wall mass
- `story/chapter1-assets/QC-RUBRIC.md:530` on 'briarford_market_stall'/'briarford_house' (navy banner/sign
- `story/chapter1-assets/QC-RUBRIC.md:531` only, ≤10%, contiguous non-banner navy ≤5%), and confirm
- `story/chapter1-assets/QC-RUBRIC.md:561` vivid-purple ≤0.03%, vivid-navy ≤9.76%, white crystals only,
- `story/chapter1-assets/QC-SHRINE.md:81` ('#C1273A'/'#8E1B2A') on navy banners; gold fittings/trim; cream
- `story/chapter1-assets/QC-SHRINE.md:87` on pedestal, navy/red-cross banners and iso steps read in a 0.7 s
- `story/chapter1-assets/QC-SHRINE.md:90` - Palette semantics for crystal/red/navy/gold (§3): white crystal only,
- `story/chapter1-assets/QC-SHRINE.md:95` hue-shifted stone/gold/navy ramps; signature shapes (crystal,
- `story/chapter1-assets/QC-SHRINE.md:105` tassels navy/black with gold tips; target 0 purple px.
- `story/chapter1-assets/QC-SHRINE.md:110` navy-plum face or thin gold/navy edge strip inside the dark-plum
- `story/chapter1-assets/QC-SHRINE.md:156` 1. Tassels navy/black + gold tips/beads — **0 purple px** all frames
- `story/chapter1-assets/QC-SHRINE.md:158` 2. Slate-navy rim/value step ('#52608C'/'#384266', 339 rim px/frame)
- `story/chapter1-assets/QC-SHRINE.md:160` side face, navy interior value-step band — silhouette reads on
- `story/chapter1-assets/QC-SHRINE.md:205` 1. Purple — PASS. Tassels read navy/black with gold bead/tip at
- `story/chapter1-assets/QC-UI-AUDIO.md:217` 4. **[#4 F-03] Fixed.** Logo is filled gold serif with navy outline + white
- `story/chapter1-assets/QC-UI-AUDIO.md:219` Residual: proof backdrop is navy-black, not SPEC's dark plum, and the
- `story/chapter1-assets/QC-UI-AUDIO.md:243` marker carry a steel-blue/navy ring (navy is rubric-allowed; watch it

### code (comment/test/asset-path; token rows in §3) (29)

- `game/scenes/world/briarford_models.gd:577` # Navy is reserved heraldry (30): ordinary stall cloth never
- `game/scenes/world/briarford_models.gd:578` # navy (was var_stall_canopy-navy, removed cycle2).
- `game/scripts/dialogue.gd:28` ## Surfaces are navy/gold UI-kit textures via UiKit (candidate kit,
- `game/scripts/dialogue.gd:30` ## text, navy nameplate, kit buttons; no plain flat plate.
- `game/scripts/hd2d/shard_metadata.gd:21` ## Skin-hands / navy / look verdicts are art gates (Neonyne),
- `game/scripts/hud.gd:8` ## Surfaces are navy/gold UI-kit textures via UiKit (candidate kit,
- `game/scripts/ui/compact_hud.gd:749` # out on bright ground. Same navy panel texture, same batch
- `game/scripts/ui/front_end_flow.gd:94` ## fixed 640-tall panel left ~35% empty navy under the title
- `game/scripts/ui/ui_kit.gd:3` ## Shared navy/gold UI-kit styling for Main HUD, journal and dialogue.
- `game/scripts/ui/ui_kit.gd:8` ## Palette law: navy/gold/white crystal; red = danger/low-HP only;
- `game/scripts/ui/ui_kit.gd:9` ## parchment panels (journal/dialogue) take dark ink text, navy
- `game/scripts/ui/ui_kit.gd:14` const NAVY := Color(0.063, 0.118, 0.290) ## #101E4A panel centre
- `game/scripts/ui/ui_kit.gd:55` ## Kit panel surface. Unknown kinds fall back to the navy HUD panel
- `game/scripts/ui/ui_kit.gd:62` ## Navy/gold button states (primary/secondary/small share geometry).
- `game/scripts/ui/ui_kit.gd:101` ## Settings slider: navy track, gold fill, kit knob. Track/fill are
- `game/scripts/ui/ui_kit.gd:128` ## Speaker nameplate label: navy kit plate, gold text, centred.
- `game/scripts/world/greybox_briarford.gd:24` const C_AWNING := Color(0.38, 0.46, 0.40) # ordinary cloth: muted sage, never navy
- `game/scripts/world/greybox_briarford.gd:387` # Plaza disc + banner poles (heraldic navy field, small red cross) at well.
- `game/tests/gdscript/test_hd2d_character_cycle2.gd:5` ## hands and navy gates stay with Neonyne (NOT RUN here).
- `game/tests/gdscript/test_town_cycle2_lane.gd:4` ## route/clipping/occlusion audit, EF6 door constants, navy
- `game/tests/gdscript/test_town_cycle2_lane.gd:38` # Navy is heraldry-only: awning cloth must not be the navy field.
- `game/tests/gdscript/test_town_cycle2_lane.gd:40` "awning is not reserved navy")
- `game/tests/gdscript/test_town_cycle2_lane.gd:55` var navy: Array[String] = []
- `game/tests/gdscript/test_town_cycle2_lane.gd:60` if "canopy-navy" in String(rec["path"]):
- `game/tests/gdscript/test_town_cycle2_lane.gd:61` navy.append(String(root.name))
- `game/tests/gdscript/test_town_cycle2_lane.gd:64` assert_true(navy.is_empty(),
- `game/tests/gdscript/test_town_cycle2_lane.gd:65` "no navy ordinary-cloth stall: %s" % str(navy))
- `game/tests/gdscript/test_ui_kit.gd:2` ## Navy/gold UI-kit integration: HUD/journal/dialogue surfaces are
- `game/tests/gdscript/test_ui_kit.gd:18` # Unknown kinds fall back to navy, never an unstyled plate.

### art/asset (11)

- `game/assets/README.md:24` marble/vines, golden shrine, navy banners red cross, green reclaiming grass,
- `game/assets/README.md:68` dragging broken sword, tattered navy/purple cloak (red-cross banner scrap
- `game/assets/README.md:85` Bottom-centre pivot '(width/2, height)' unless noted: navy red-cross banner
- `game/assets/characters/cast_ch1/README.md:33` derived from Soldier + navy banner, support read = tall pole), Battlefield
- `game/assets/ui/README_UI_KIT.md:9` Palette law: navy/gold/white crystal; red = danger/low-HP/boss only;
- `game/assets/ui/README_UI_KIT.md:16` \| panels \| 15 \| 9-slice navy/parchment/dark, dialogue, nameplate, tooltip, modal, inventory/map/skilltree/settings/sanctuary/journal, quest tracker, title \|
- `game/assets/world/west/BRIARFORD_HOUSE_TREE_SPEC.md:86` House-only: plaster + roof-tile ramps, banner navy/red, glass.
- `game/assets/world/west/README.md:4` - Procedural (exactness): telegraphs F7-F11 (drawn=strike geometry in manifest notes, iso 2:1), UI U1-U5/U10-U14 navy/gold, portraits U6-U9 identity crops from cast sprites.
- `game/assets/world/west/README.md:7` Limits: idle = procedural bob TEST frames; walk = 2 generated stride poses cycled TEST, not authored cycles; attack/dash/hurt/down poses not yet authored; direction labels = intended grid order (verif
- `game/assets/world/west/benchmark/ARCH_BENCHMARK_SPEC.md:14` does not authorise the reference's navy roof. 37 opaque colours total
- `game/assets/world/west/benchmark/ARCH_BENCHMARK_SPEC.md:25` \| arch_banner.png \| 76x112 \| (38,12) \| pole centre/hang point; navy, red cross, gold border/fringe \|

### heraldry/design (9)

- `game/data/model_catalog.json:3375` "id": "var_stall_canopy-navy",
- `game/data/model_catalog.json:3378` "path": "res://assets/models/registry/var_stall_canopy-navy.glb",
- `game/docs/IMPROVEMENT_LOG.md:449` main HUD plain dark plate vs navy/gold UI-kit candidate (kit not
- `studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md:48` - Preserve established palette/canon laws. In particular, do not casually repurpose the reserved meanings of white, purple or red. **Navy is a violation (Neonyne lock 2026-12-28): remove it from all n
- `studio/MODEL-REGISTRY.md:196` \| var_stall_canopy-navy \| 'your_files/models-variants/var_stall_canopy-navy.glb' \| 66660 \| 84693a4e7405750a \| candidate-variant \|
- `studio/MODELS-WHOLE-GAME.md:65` cross ≤1 per prop, West/church only (**navy is a violation —
- `studio/MODELS-WHOLE-GAME.md:196` \| Kharum Gathering (seasonal capital) \| Clan tent shells ×3 sizes, communal-pot fire circles, story-fire ring, hunt-law totem/bone arch, banner rows (clan colours; navy is a violation in new work), em
- `studio/p0/MODELS-NEEDED-CH1.md:40` \| 7 \| Briarford shrine/sanctuary (B2) \| 1 \| 2–4k + floating crystal \| Marble/gold pixel texture, white crystal emissive, one navy cloth w/ small red cross; step collision; LOD1 \| Missing \|
- `studio/p0/MODELS-NEEDED-CH1.md:78` 5. Shrine/sanctuary crystal + banner heraldry (navy, small red cross,

## Verdict
- Code navy tokens with a clear approved replacement: **fixed (4 changes, §Fixes)**.
- Remaining navy is heraldry/design pending D14 (banners, UI kit assets, canon docs),
  art/asset inventory, historical reporting, or scrim/outline tokens awaiting a named
  dark-neutral token. Navy removal overall: **FAIL until D14 + asset pass** (honest status,
  not PASS). Edited-code test/QC: **NOT RUN**.

