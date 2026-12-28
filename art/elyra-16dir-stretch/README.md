# Elyra 16-dir stretch — intermediate 8 idle directions (candidate only)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Stretch lane, disjoint from core: nothing in main/gameplay/town/UI, the 8-dir
core folder, or project `elyra_lane3_256` was touched. Existing 8 were read
only to build the combined preview/atlas copies here. QC-gated integration
later; Neonyne verdict pending. Playbooks: 05 rig-animation, 30 art-direction,
31 character-design (via find_playbook.py).

## Contents
- `elyra_16dir_preview.png` — all 16 in rotation order S SSE SE ESE E ENE NE
  NNE / N NNW NW WNW W WSW SW SSW, intermediates tagged *NEW, dark+light.
- `elyra_16dir_atlas_256x384.png` — combined atlas 1024x1536, cell 256x384,
  same order, feet baseline y=368 (matches core).
- `elyra_intermediate8_atlas_256x384.png` — new 8 only, 1024x768.
- `directions/elyra_<sse|ese|ene|nne|nnw|wnw|wsw|ssw>.png` — 8 sprites.
- `shards/elyra_<dir>_shards.png` — separate white-crystal layers (colour
  extraction, same method as core rig_layers).
- `make_assets.py` reproducible chroma/slice script; `source/` generated sheets.

## Identity consistency check: PASS (candidate level)
All 8 intermediates: short white bob, red eyes where face visible, thin gold
halo, purple scarf + long purple tails, black armour dress gold trim + white
front panel, skin hands, separate floating white crystals, no blue/hood/weapon.
Same height/baseline as core (bbox top y=18, feet y=368, all 256x384).
Rotation sequence reads evenly in the 16 preview; no direction duplicates a
neighbour outright after correction pass.

## Limits (honest)
- Idle only — no walk/run/dash/combat for intermediates; 16-dir locomotion
  would need those sets per direction (big cost, decide after QC).
- WNW is a horizontal mirror of ENE: the generated WNW duplicated NW twice,
  mirror of the right back-profile is the true left intermediate. Asymmetric
  details (scarf fall, gold trim) flip vs a hand-authored WNW.
- ESE/E/ENE and NNE/NE, NNW/N steps are subtle (inherent at 22.5°); ESE vs
  ENE differ mainly in chest/white-panel visibility. In-game at ortho-9 phone
  size some intermediates may read as near-duplicates — playtest decides if
  16-dir is worth it vs 8-dir + smooth turning.
- Purple cloak tails stronger than lining-only (inherited from core style);
  shard count not reliably 12.
- Not integrated into main/gameplay/town; device NOT RUN.

## Cycle 2 (2026-12-28): SpriteFrames + sector map + shard-leak fix
Still candidate only, QC-gated, disjoint folder only (core 8 read-only).
Playbooks via finder: 05 rig-animation, 25 animation-combat-feel,
30 art-direction, 31 character-design. `make_cycle2.py` reproduces all of:
- `elyra_idle16_spriteframes.tres` — 16 animations `idle_<dir>` (1 frame
  each, facing order) over `elyra_16dir_atlas_256x384.png`; ext_resource
  path is the proposed import path
  `res://assets/characters/elyra/elyra_16dir_atlas_256x384.png` (fix on
  import if the atlas lands elsewhere).
- `elyra_facing16.json` + `elyra_facing16.gd` — facing sector map.
  Convention: screen space y-down, facing_index 0=E increasing clockwise
  in 22.5° sectors (matches `Vector2.angle()` and `DIR_NAMES` in
  `scripts/elyra.gd`); per-dir centre/sector/vector, atlas cell/region
  (atlas order is NOT facing order — table given), source sprite/shard
  paths. GD snippet adds sticky/hysteresis facing and `snap_to_8` for
  locomotion (no intermediate walk/dash/combat frames exist).
- `shards/elyra_<dir>_shards.png` FIXED in place: legacy colour extraction
  leaked white hair (ESE/ENE/WNW/WSW), dress panel (SSE/SSW/WSW) and chest
  highlights, and missed grey shard facets. Fixed = whole detached alpha
  islands that are pale/low-saturation (floating shards; rejects gold halo
  + purple cloak tips) plus diamond-like peripheral on-body components;
  WNW layer = exact mirror of ENE. Totals over 8 intermediates: legacy
  11,040px → fixed 8,668px (5,946 leak px removed, 3,574 shard px
  recovered). Proof: `elyra_shards_fix_preview.png` (magenta before/after),
  metrics `elyra_shards_fix_report.json`. Residual limit: 1–2 small
  on-body highlights may remain (e.g. WSW hip); core-8 shard layers in
  `../elyra-8dir/rig_layers` were out of scope and may share the leak.
- `elyra_16dir_rotation_strip.png` — 16 in facing_index rotation order
  (E→ENE, wraps to E), index+degrees labelled, dark/light rows.
- Proof: python cross-check json/tres/gd/atlas-cell pixels vs sprites PASS;
  Blazium 0.9.149 headless temp project loaded the .tres (16 anims,
  256x384 frames) and GD sector/boundary/hysteresis/snap asserts PASS.
  In-game integration, playtest and device still NOT RUN.

## Cycle 3 (2026-12-28): walk bob/lean frames + temp-project test
Candidate only, QC-gated, disjoint folder only (core 8 read-only inputs,
same recipe applied so 16-dir continuity can be judged; nothing core
overwritten, no main/gameplay/town/UI edits). `make_cycle3.py` reproduces:
- `elyra_walk16_atlas_256x384.png` — 2048x6144, 8 frame cols x 16 rows in
  facing order (E..ENE), cell 256x384, feet baseline y=368.
- `elyra_walk16_spriteframes.tres` — `walk_<dir>` x16, 8 frames, 10 fps,
  loop; proposed import path
  `res://assets/characters/elyra/elyra_walk16_atlas_256x384.png`.
- `elyra_walk16_preview.gif` (S/ESE/E/NNE 2x2, 8 frames @100ms) +
  `elyra_walk16_strip.png` (ESE/S strips, dark+light).
- `elyra_walk16_report.json` — recipe + per-frame metrics.
Method: feet-anchored procedural warp of each idle sprite — two-step bob
(-6px stretch at passing f2/f6, 0 at contact f0/f4), lean into facing x
(8px at E/W, 0 at N/S), alternating sway 3.5px, cloak-hem swing 4px;
shard layer cleared from body (on-body holes nearest-filled), composited
back phase-lagged (bob -9px, lag 0.7rad) so crystals trail. Validation:
feet_max_y=367 in all 128 cells, bbox top 11-18 (bob visible), per-step
changed px 21k-34k in ESE/S spot checks; strip inspected dark+light, no
holes/fringe/smeared panel visible. Temp-project proof: Blazium 0.9.149
headless (`walk16_test/test_walk16.gd`, atlas+tres copied to the proposed
res:// path in /tmp) — 16 walk anims x 8 frames x 256x384 @10fps loop,
AnimatedSprite2D play/frame-step, idle16 tres still loads: PASS.
Limits (honest):
- NOT an authored walk cycle: legs/arms do not step, skirt/cloak do not
  redraw per step; at large display size it will read as gliding/bobbing.
  It tests 16-dir locomotion readability + gives intermediates a moving
  state; authored intermediate walk sets are still the real fix.
- Core-8 shard layers carry the legacy leak (1,136-1,696 on-body px
  cleared+filled per core dir vs 0-299 intermediates); filled areas are
  nearest-pixel smears under the lagged shards — invisible in the strip,
  but core shard fix remains out of scope here.
- N/S lean is sway-only (no toward/away-from-camera lean); WNW still the
  ENE mirror, now also in walk. Atlas is 9.7MB uncompressed PNG.
- Not integrated; in-game, playtest, device NOT RUN. `snap_to_8` in
  elyra_facing16.gd can be retired for walk only if QC accepts this.
