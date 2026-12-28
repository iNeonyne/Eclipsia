# NPC integration prep — Ch1 (disjoint, staged only)

Source: `ch1-2h-integrator/FROZEN-INTEGRATION-CHECKLIST-cycle3.md` NPC
points 1–4 + 6 (point 5 enemies = combat lane, excluded). Nothing in
main/town/cast was edited. Deliverable: `npc_sprite_layer.gd` in this
folder, ready for the integrator to drop in at merge step 4.
Playbooks (finder): 47 ambient NPC town life, 42 interaction, 13
dialogue; billboard flags mirror the Elyra controller (01 §11).

## Verified facts this design rests on (read-only, 2026-12-28)

- `NpcStaging.STAGED`: alba (1.8,0,-6.8), nia (-3,0,-4),
  maren (-4.2,0,-4.6), millow_repairer (-14,0,10),
  ford_trader (20.5,0,2.2), villager_woman (4,0,2),
  villager_man (-6,0,3), villager_child (4.8,0,2.8). Kit bodies are
  `NPC_<id>`, plates `Nameplate_<id>`, one MultiMesh of contact
  discs, cull `CULL_END = SysPerfBudget.ACTOR_END` (48 m), face-player
  ≤6 m else home yaw to plaza (0,0,2). Main builds it in
  `_load_world` (~line 371): `NpcStaging.new()` → `add_child` →
  `build()`.
- cast_ch1 SpriteFrames exist unwired: `{nia,maren,alba}` idle 4f@6 +
  talk 6f@8, cell **320×384** today (manifest ground_y=368,
  figure px nia 262 / alba 308 / maren 348 incl. staff). Refit to
  256 wide is parallel; the layer accepts 256, tolerates 320 with a
  warning, rejects any other size to kit fallback.
- Dialogue speaker ids in data are exactly `alba/nia/maren` (+
  elyra/stage/choice/repairer/trader). Main already connects
  `line_shown(line_id, speaker)` but ignores speaker (`_speaker`) —
  talk wiring is a forward, no dialogue-system change needed.
- Alba interact is door-driven (`Marker_NPC_AlbaDoor`,
  `ALBA_INTERACT_RANGE 2.6`); this layer never touches it (point 4).
- Parallel detailed-NPC lane (`npc-detailed-ch1/`): 6 NEW ids
  (shrine_keeper, guard_captain, innkeeper, scout_cartographer,
  smith, messenger_boy), 256×384, 8-dir + idle/talk 2f, but feet
  **~y378, not 368**, and no STAGED positions/canon names yet.
  `char-scale-256x384/normalized/` has 256×384 single frames incl.
  repairer/trader/villagers (no SpriteFrames yet).

## Design: `npc_sprite_layer.gd` (class `NpcSpriteLayer`)

Table-driven (`SPECS`: id → SpriteFrames path + figure_px). Alba/
Nia/Maren enabled; repairer/trader/3 villagers have empty path =
kit body remains until cast lane delivers (point 2). A future NPC is
one SPECS row + one STAGED entry.

Per id, atomically: validate (staged, kit exists, resource exists,
idle+talk present, frame height 384, width 256/320) **before**
hiding anything → create AnimatedSprite3D at STAGED pos, FIXED_Y
billboard, alpha-cut discard @0.5, shaded=false, double_sided=false,
cast_shadow ON, cull via `RegionModels._apply_range(0, CULL_END)`,
idle playing with deterministic per-id frame offset (47: no
synchronised loops) → hide kit `NPC_<id>` → move nameplate to
figure top + 0.28 m. Any failure: warning + `kit_fallback:<reason>`
in returned status, kit stays visible — never an invisible NPC,
same contract as the Elyra hook. `unbind_all()` restores kits +
plate heights. `bind()` refuses non-positive display_height_m
rather than guessing the open resize decision, and is idempotent.

Talk/idle: `set_talking(speaker_id)` plays talk on that id, idle on
the rest; unknown/elyra/stage/choice idles everyone. Flip: single
front/right art, `flip_h` decided in screen space (screen-right
world dir at yaw 45 = (0.7071,0,-0.7071)), face player ≤6 m else
home-to-plaza, 0.15 m deadzone hysteresis. If capture shows art
faces screen-left, flip the one `ART_FACES_RIGHT` const. Own
`_process` mirrors NpcStaging (finds `ElyraProto` sibling);
`manual_mode` + `tick(focus)` for capture/tests.

Contact shadow (point 6): v1 keeps the NpcStaging discs — they are
one MultiMesh for all 8, so per-id removal means rebuilding the
MultiMesh in npc_staging (integrator/town call after judging
double-shadow vs baked AO at ortho 9). Layer deliberately does not
hack it.

## 256×384 pixel_size formula (one scale, frozen)

```
pixel_size  = display_height_m / 384          # shared, all characters
feet offset = (368 - 192) * pixel_size        # = 176 * pixel_size
node pos    = STAGED + (0, feet offset, 0)
figure h    = figure_px * pixel_size          # plate y = figure h + 0.28
cell width  = 256 * pixel_size  (320 exc. = 320 * pixel_size)
```

| cell height | pixel_size | feet off | Nia 262 | Alba 308 | Maren 348 | Elyra ~350 |
|---|---|---|---|---|---|---|
| 1.80 m | 0.00468750 | 0.825 m | 1.23 m | 1.44 m | 1.63 m | 1.64 m |
| 2.07 m | 0.00539062 | 0.949 m | 1.41 m | 1.66 m | 1.88 m | 1.89 m |
| 2.90 m | 0.00755208 | 1.329 m | 1.98 m | 2.33 m | 2.63 m | 2.64 m |

The layer takes `display_height_m` from the Elyra controller at bind
time, so whichever value the lane/coordinator locks, NPCs match
Elyra exactly — no second constant to drift. (Elyra-side warning
from cycle3 stands: her sprite sits at display_height_m/2, so a
368-baseline retarget floats her 16·pixel_size unless the lane
shifts pivot; NPC feet here are correct by construction.)

## Integrator hook (merge step 4, ~8 lines in main only)

```gdscript
# after npcs.build() in _load_world(); layer at origin, sibling of
# NpcStaging (positions are STAGED world coords):
var npc_sprites := NpcSpriteLayer.new()
npc_sprites.name = "NpcSpriteLayer"
add_child(npc_sprites)
# _hd2d = bound Elyra controller if present; else frozen fallback
# const the integrator sets when the resize decision lands.
var cell_m: float = _hd2d.display_height_m if _hd2d != null else NPC_CELL_M
print(npc_sprites.bind(npcs, cell_m)) # expect 3 bound, 5 kit_fallback
# + 6 kit_fallback:disabled_no_placement (detailed, cycle2)
# keep a member ref: var _npc_sprites: NpcSpriteLayer
```

```gdscript
func _on_dialogue_line_shown(_line_id: String, speaker: String) -> void:
	_dispatch_audio(&"dialogue_advance") # existing
	if _npc_sprites != null:
		_npc_sprites.set_talking(speaker)
# in _on_dialogue_finished: _npc_sprites.set_talking("")
```

File placement: `scripts/world/npc_sprite_layer.gd` (class_name
`NpcSpriteLayer`, no collision in project). Dependencies are
existing globals only: `NpcStaging.STAGED/CULL_END`,
`RegionModels._apply_range`.

## Test plan (integrator, at merge; NOT RUN here — prep only)

Static/headless asserts:
1. Bind with locked cell height → status: alba/nia/maren `bound`,
   other 5 `kit_fallback:no_detailed_sprite`; exactly 3
   `NPCSprite_*` in tree, 3 kits hidden, 5 kits visible.
2. Each sprite: billboard FIXED_Y, alpha_cut DISCARD, pixel_size ==
   display_height_m/384 exactly (same float as Elyra billboard),
   position == STAGED + (0, 176·pixel_size, 0), visibility_range_end
   == CULL_END, animation idle playing, frames desynced.
3. Fallback drills: point one SPECS path at a missing file / a
   wrong-height frames resource in a test bind → that kit visible,
   no sprite, warning, other two unaffected. bind(0.0) refused,
   all kits visible. unbind_all() → all 8 kits visible, plates at
   original heights. Double bind = no-op, still 3 sprites.
4. Talk: set_talking("nia") → nia talk, alba/maren idle;
   set_talking("elyra")/("") → all idle. In-game: Alba door prompt
   still triggers ≤2.6 m, dialogue lines flip talk per speaker,
   finish returns all to idle.
5. Flip: tick with focus screen-left/right of Nia → flip_h toggles;
   focus inside 0.15 m deadzone → unchanged; focus >6 m → home
   facing. Confirm authored facing direction in capture (flip
   ART_FACES_RIGHT if mirrored — check Maren staff side vs kit).
6. Headless import + run 180 + Autowork green (VM idle only).

Real-renderer capture (Xvfb, ortho 9, beside Elyra):
7. Town shot: Alba/Nia/Maren + Elyra one-scale read vs door height;
   feet planted on ground (no float/sink), plates clear of heads,
   no double body, kit villagers/repairer/trader unchanged.
8. Double-shadow read: baked AO + disc + cast shadow — keep or drop
   discs for sprited ids (point 6 decision, needs MultiMesh rebuild
   in npc_staging if dropped).
9. Talk shot mid-dialogue; roof/HUD occlusion re-judged.
Device/touch/FPS/playtest/Neonyne verdict: NOT RUN, unchanged.

## Cycle2: detailed NPCs parametric-disabled + sector option

The 6 detailed ids (shrine_keeper 338, guard_captain 352,
innkeeper 330, scout_cartographer 322, smith 326,
messenger_boy 258 figure px = manifest `target_height_px`,
verify vs measured bbox at import) are now SPECS rows with
parametric fields on every row: `enabled`, `ground_y`,
`facing_mode` (`flip`|`sector8`), `kit_required`. Detailed rows:
`enabled=false, ground_y=378, facing_mode=sector8,
kit_required=false`, path = proposed
`res://assets/characters/npc_detailed_ch1/<id>_spriteframes.tres`
(not an existing resource). `bind()` returns
`kit_fallback:disabled_no_placement` for each before touching
path/staging/kit — no warning spam, nothing spawned or hidden.
Expected bind status is now 3 bound + 5 `no_detailed_sprite` +
6 `disabled_no_placement` (14 rows). Existing 8 rows keep their
exact statuses/behaviour.

### Re-anchor formula (feet 378 vs frozen 368)

```
feet_offset(ground_y) = (ground_y - 192) * pixel_size
  368 -> 176*ps    378 -> 186*ps    delta = 10*ps
  delta m: 0.047 @1.80 cell, 0.054 @2.07, 0.076 @2.90
reanchor_shift_px(378) = 368 - 378 = -10   (art up 10 px)
```

Two valid routes, pick ONE per asset set, never both (both
misplants feet by exactly 10·ps — float if art shifted AND
ground_y=378 kept, sink if neither): **A (preferred, frozen
rule)** art lane shifts frames up 10 px, spec `ground_y=368`;
**B (supported now)** art as-is, spec `ground_y=378`, node sits
10·ps higher, feet planted identically. Figure height and plate
y (`figure_px*ps + 0.28`) are ground_y-free, so both routes read
the same size; only cell headroom differs (top margin 368 vs
378 px above ground). Baseline cannot be validated from a
texture — `ground_y` is a contract with the art lane, checked
in capture (feet planted), not in `_validate_frames`.

### Sector-selection option design (sector8)

For 8-dir sets, replacing flip_h. Authored dirs are assumed
**screen-relative** (`s`=facing viewer, `e`=screen-right,
`n`=away — typical sprite-sheet naming; capture must confirm,
see below). Facing vector → angle from toward-camera axis
(0.7071,0,0.7071) toward screen-right (0.7071,0,-0.7071):
`phi = atan2(dot(v,right), dot(v,toward))`,
`idx = round(phi/45) mod 8`, order `s se e ne n nw w sw`.
World-compass reads: east→se, south→sw, north→ne, west→nw
(camera in the SE quadrant at yaw 45). Hysteresis: switch only
past boundary +7.5° (`SECTOR_HYSTERESIS_DEG`), 0.15 m deadzone
keeps current sector — no boundary flicker (47). Home facing =
toward plaza, player facing ≤6 m, same as flip mode.

SpriteFrames contract when enabling: `idle`+`talk` (S-facing,
compat/desync) **plus all 8 `idle_<dir>`** (detailed dir PNGs
are single-frame idles; multi-frame allowed). Validation is
atomic: a partial set falls back whole (`missing_anim:idle_ne`
etc.), never pops mid-turn. Talk art is S-only, so talk plays
only in the front arc (s/se/sw); facing away, sector idle
continues instead of snapping the body around. `flip_h` is
never set in sector8 (mirrored dirs are authored/mirrored in
the set itself; asymmetric props already flip there — detailed
lane limit, unchanged).

Capture-verify before enabling: if `s` art does not face the
viewer in-scene (e.g. set is world-compass), rotate by a
constant index offset in `sector_for()` only, re-capture.
SE/NE are shear-derived and W/NW/SW mirrors in the current set,
so sector quality is candidate-grade until redrawn.

### Enabling a detailed NPC later (checklist, no code change)

1. Canon name/role decided (writers/Neonyne) + STAGED position
   in NpcStaging (placement is town/canon lane, not this layer).
2. SpriteFrames at the spec path meeting the contract above;
   route A or B for ground_y, figure_px re-measured.
3. Kit body + nameplate optional: `kit_required=false` spawns
   standalone and moves a `Nameplate_<id>` only if one exists;
   contact disc is staging's MultiMesh (point 6, unchanged).
4. Flip `enabled=true` for that row; bind status becomes
   `bound`, talk/flip/sector wiring already generic.

### Test asserts (cycle2)

- `test_npc_sprite_layer.py` — static/math, runnable anywhere:
  SPECS rows/flags, re-anchor arithmetic at 1.8/2.07/2.9,
  sector table + hysteresis + deadzone. Run this cycle: PASS.
- `test_npc_sprite_layer.gd` — in-project runtime asserts
  (integrator at merge): statics, sector cases, bind vs empty
  stub (6 disabled, 5 no_detailed_sprite, 3 no_kit_body, double
  bind no-op, bind(0) refused, unbind clears). Also run this
  cycle headless against stub NpcStaging/RegionModels globals
  in /tmp (project untouched): PASS. Real-project run NOT RUN.

## Blockers / open decisions (none block the snippet itself)

1. **display_height_m resize decision open** (1.8 vs 2.07 vs 2.9) —
   layer is parametric; integrator passes Elyra's locked value.
   Judging NPC scale before that lock is meaningless.
2. **cast_ch1 still 320 wide** — tolerated exception; 256 refit
   parallel. When it lands, only the .tres/atlas change; SPECS
   paths unchanged if filenames hold. If refit renames files,
   update 3 path strings.
3. **Detailed-NPC lane baseline 378 ≠ 368** and ids not in STAGED/
   canon — cycle2: rows added parametric-disabled with per-id
   `ground_y=378` (route B) + sector8 option; still cannot bind
   until staging/canon places them and SpriteFrames exist.
   Route A (art up 10 px, ground_y=368) remains preferred.
4. **Repairer/trader/villagers**: normalized single frames exist,
   no idle/talk SpriteFrames — kit bodies remain (by design).
5. Character texture filter: snippet uses linear+mipmaps matching
   Elyra's current viewport; if Elyra lane locks nearest, one line.
6. Nameplate for sprited NPCs uses figure_px from today's manifest;
   refit must keep figure px or SPECS rows update with it.

Status: **ready to merge** pending blockers 1–2 landing (both
parametric/tolerated in code); proof NOT RUN (no project files
touched, per disjoint task).

## Cycle3: detailed-NPC placement + canon flags + merge patch draft

`PLACEMENT-CYCLE3.md`: Briarford positions/home facings for the 6
detailed NPCs (shrine_keeper -10.8,-3.6; guard_captain 11,5.2;
innkeeper 5.2,2.2; scout_cartographer 10.8,7.8; smith -6.4,-1.6;
messenger_boy 2.2,8.6), woman/child re-stage to well, per-id canon
flags (all unnamed ambient proposals, none canon; guard "Captain"
title AMBER-RED vs Captain Vey), Option A DETAILED_STAGED design.
`merge-patch-cycle3.patch`: DRAFT for integrator (staging + layer
SPECS/_ground/home_target + cycle8 keep-clear; main hook unchanged).
y368 tres completed 6/6 during prep — patch enables all 6,
with sed path-namespacing step in its header. Clearances PASS via
`test_placement_cycle3.py`. No project files touched; capture/
device/verdict NOT RUN.

## Cycle4: patch validated vs current tree, cycle4 patch supersedes cycle3

`VALIDATION-CYCLE4.md` + `merge-patch-cycle4.patch` +
`test_cycle4_patch.py` (PASS). Cycle3 patch was not applyable
(no hunk counts, stray-space lines, missing `}` context) and
stale: y368 tres paths already namespaced (no sed), cast_ch1
already 256 wide (blocker 2 closed), Maren figure 348→336,
README `_hd2d` hook broken vs main (var `elyra_hd2d`, null in
`_load_world`, controller canvas now 640×1024) — cycle4 patch
carries the main hook with explicit `NPC_CELL_M := 2.9` (A/B
mirror, not a lock; blocker 1 now = lock it with Elyra A/B).
Placement/canon (PLACEMENT-CYCLE3) unchanged and re-verified.
Nothing applied; capture/device/verdict NOT RUN.

## Cycle5: patch re-validated vs moving tree + cell-height A/B pack

`VALIDATION-CYCLE5.md` + `AB-CELL-HEIGHT-CYCLE5.md` +
`merge-patch-cycle5.patch` + `test_cycle5_ab.py` (PASS 39).
Cycle4 patch still applied cleanly, but its `NPC_CELL_M=2.9`
default was the Elyra controller's 640x1024/ortho-12 display
height copied onto a 384 cell at ortho 9 (+40% vs kit
neighbours). Cycle5 patch = cycle4 hunks byte-identical except
provisional `NPC_CELL_M=2.07` (kit-parity: Alba 308px->1.66m =
kit height; 1.8 shrinks bound NPCs 13-15% below remaining kit
bodies, 2.9 inflates ~40%) + corrected comment. A/B pack:
full figure/screen/plate tables, Elyra parity conversion
(cell 1.8/2.07/2.9 <-> controller display 1.69/1.94/2.72),
capture protocol; lock needs ortho-9 capture + Neonyne verdict.
Drift: cast idle8dir tres landed (no talk; flip patch
unaffected, do not repoint SPECS), Elyra 256x384 lane in tree.
Nothing applied; capture/device/verdict NOT RUN. Re-run
test_cycle5_ab.py before apply (drift alarms).

## Cycle6: patch kept validated + capture protocol ready (no apply)

`VALIDATION-CYCLE6.md` + `CAPTURE-PROTOCOL-CYCLE6.md` +
`capture_npc_ab_cycle6.gd` + `test_cycle6_capture.py` (PASS 44;
cycle5/4/placement/layer suites also PASS). No cycle6 patch:
cycle5 patch (NPC_CELL_M=2.07 provisional) still applies clean,
targets unmoved; drift since cycle5 = Elyra/cast-idle8dir/ui
writes only. Capture pack is one-command post-apply: 3 cells x
8 framings = 24 PNGs, ortho 9, HUD on, home facing, Elyra
parity-retuned per cell via runtime rebind (const never edited),
aborts if ortho!=9/patch absent, fails if bind !=9; script
parse-checked in Blazium headless. Judge checklist + lock
procedure in protocol. Nothing applied; capture/device/verdict
NOT RUN.

## Cycle7: patch re-validated vs Elyra integration, pin aliased (no apply)

`VALIDATION-CYCLE7.md` + `merge-patch-cycle7.patch` +
`CAPTURE-PROTOCOL-CYCLE7.md` + `capture_npc_ab_cycle7.gd` +
`test_cycle7_elyra.py` (PASS; cycle6/5/4/placement/layer suites
also PASS after re-deriving their controller-canvas asserts).
Elyra integration landed during prep: main hooks her
(`_hook_elyra_hd2d`, `hd2d_status=bound`, pin
`ELYRA_DISPLAY_CELL_M=2.07`) and her controller retargeted
640×1024 → same 256×384/y368 cell as NPCs (figure 1.88 m,
20.9% ortho-9; cycle5 31.3% claim dead). Cycle7 patch = cycle5
hunks byte-identical except `NPC_CELL_M :=
ELYRA_DISPLAY_CELL_M` (one scale source; const-alias verified
in Blazium headless). Capture pack: 25 PNGs, aborts unless
Elyra bound, canvas-adaptive parity (384 display=cell; 1024
revert guard), as-shipped regression shot. Dialogue speakers
unchanged (39/29/23), idle8dir still no talk. Nothing applied;
capture/device/verdict NOT RUN. Re-run test_cycle7_elyra.py
before apply (drift alarms).

## Cycle8: patch kept validated + char-scale cross-check (no apply)

`VALIDATION-CYCLE8.md` + `test_cycle8_scale.py` (PASS; cycle7/6/5/
4/placement/layer suites also PASS, no asserts re-derived). No
cycle8 patch: cycle7 patch (8ec16514…) still applies/reverse-
checks, all targets hash-identical to cycle7. New input: char-
scale lane's settled snapshot proposes a 1.8 m cell standard vs
the provisional 2.07 kit-parity pin (bound cast 13–15% below kit
neighbours @1.8; Elyra 18.2% ortho-9) — recorded as A/B evidence
for the cycle7 capture pack, NOT adopted; lock needs capture +
Neonyne verdict, then flip the one aliased const. Manifest
figure_px agrees with SPECS except smith 325 vs 326 and Elyra
350 vs 349 (1px, plate-only). Townsfolk normalized single frames
exist in char-scale lane; no SpriteFrames, 9 bound / 5
kit_fallback unchanged. Nothing applied; capture/device/verdict
NOT RUN. Re-run test_cycle8_scale.py + test_cycle7_elyra.py
before apply (drift alarms).
