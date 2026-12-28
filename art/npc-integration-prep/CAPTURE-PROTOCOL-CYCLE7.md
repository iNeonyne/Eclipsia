# Capture protocol — NPC integration + cell-height A/B (cycle7, ready)

Disjoint prep, nothing applied, capture **NOT RUN**. Supersedes
`CAPTURE-PROTOCOL-CYCLE6.md` (kept as history): Elyra integration
landed in main AND her controller retargeted to the NPC cell
since cycle6, so parity is same-cell and there is an as-shipped
regression shot. Script: `capture_npc_ab_cycle7.gd` (this
folder). Machine-checked: `test_cycle7_elyra.py`.

## What changed since cycle6 (tree, verified cycle7)

- Main hooks Elyra herself: `_load_world()` then
  `_hook_elyra_hd2d()`, `hd2d_status` must read `bound`
  (12 crystals checked, 3D fallback otherwise), pin
  `ELYRA_DISPLAY_CELL_M := 2.07` set on the controller before
  `add_child`/`bind_player`. NPC bind in the patch sits inside
  `_load_world`, before the Elyra hook — order is independent.
- Controller retargeted (05:21 UTC, during cycle7 prep):
  640×1024 Skeleton2D rig **replaced** by baked 256×384 cell
  (`CELL`, feet pivot (128,368), figure 349px), two
  AnimatedSprite3D layers (`ElyraBillboard` + `ElyraShards`),
  `display_height_m` default 2.07 with live-rescale setter,
  `pixel_size = display/384` — identical scale/pivot contract
  to the NPC layer. As-shipped Elyra figure = 349×2.07/384 =
  **1.88 m, 20.9% of ortho-9** (cycle5 "2.81 m / 31.3%" is
  dead; do not quote it).
- Therefore cycle7 patch aliases `NPC_CELL_M :=
  ELYRA_DISPLAY_CELL_M`: one const is the whole scale source,
  A/B lock flips it once. (Const-alias parse verified in
  Blazium 0.9.149 headless stub, cycle7.)
- Cast idle8dir tres refreshed for alba/maren/nia; still no talk
  anim — do not repoint SPECS (cycle5 note stands).

## Preconditions (all must hold, else stop — do not improvise)

1. `merge-patch-cycle7.patch` applied per its header (layer copied
   to `scripts/world/npc_sprite_layer.gd`, detailed assets copied,
   no sed), headless import + run 180 + Autowork green.
2. Bind log at apply: 9 bound (alba/nia/maren + 6 detailed),
   5 `kit_fallback:no_detailed_sprite`. Any other status = fix
   bind first; capture of a fallback town judges nothing.
3. `hd2d_status == "bound"` in the capture log. Script aborts
   (exit 2) otherwise — a 3D-fallback Elyra contaminates scale.
4. VM idle enough for llvmpipe. 1280×720, ortho 9 locked, HUD on,
   real Blazium renderer only — never mock/PIL/concept substitutes
   (master ruling 1). Screenshots to Neonyne only on ask; internal
   inspection always.

## Run (one command, all three cells + as-shipped)

```sh
cp your_files/npc-integration-prep/capture_npc_ab_cycle7.gd \
   Eclipsia-Godot/tools/
xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path Eclipsia-Godot --resolution 1280x720 \
  -s tools/capture_npc_ab_cycle7.gd -- /tmp/npc_ab_cycle7
```

Output: 25 PNGs — `/tmp/npc_ab_cycle7_cell{180,207,290}_<shot>.png`
(8 framings × 3 cells, cycle6 shot list unchanged: plaza,
cast_door, inn_well, e_road, shrine_lane, smith_west,
messenger_s, talk_cast) + `..._as_shipped_plaza.png`. A/B is
runtime rebind (`unbind_all` → `bind(cell)`) plus Elyra display
retune, so no const is edited for capture; provisional 2.07
bind and Elyra pin are restored before quit.

Elyra parity is **canvas-adaptive**, derived at runtime from
display/pixel_size (duck-typed Sprite3D/AnimatedSprite3D):
256×384 cell (today) → display = cell, same pixel_size as NPCs,
feet-pivot offset untouched, shard layer follows via the
controller's live-rescale setter; 640×1024 canvas (revert guard
only) → display 1.687 / 1.940 / 2.717; any other canvas →
abort, re-derive. Script also aborts if ortho ≠ 9 or
layer/staging missing, fails if any cell binds ≠ 9 or a shot
fails to save.

## Judge (cycle6 checklist, plus)

1. **As-shipped = parity**: `as_shipped_plaza` and
   `cell207_plaza` must read identical scale (both cell 2.07,
   Elyra figure 1.88 m). Any difference = pin/alias/setter
   drift — stop and re-derive, do not judge cells.
2. Scale vs kit neighbours, feet planted, no double body,
   double-shadow, facing, lane/door crowding, phone-size read,
   talk variant: cycle6 checklist items 1–8 unchanged. Elyra
   shard layer must rescale with her body at every cell
   (12 crystals, no giant/tiny shards at 1.8/2.9).

## Lock procedure (after Neonyne verdict on the A/B)

Flip `ELYRA_DISPLAY_CELL_M` only — `NPC_CELL_M` aliases it.
Update AB pack verdict line, re-run `test_cycle7_elyra.py` +
`test_cycle5_ab.py` (its controller-canvas asserts will need
the cycle7 re-derivation if they fire — do not edit asserts to
pass without re-deriving). If 1.8 wins, it is a world-scale
change (kit BODY_SPECS, door/awning, fence rescale), not a
const flip alone. Device/touch/FPS/playtest: NOT RUN,
unchanged by capture.
