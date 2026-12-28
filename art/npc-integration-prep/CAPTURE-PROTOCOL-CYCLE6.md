# Capture protocol — NPC integration + cell-height A/B (cycle6, ready)

Disjoint prep, nothing applied, capture **NOT RUN**. This turns the
cycle5 A/B sketch (`AB-CELL-HEIGHT-CYCLE5.md`) into a one-command,
ready-to-run pack for the integrator after apply. Script:
`capture_npc_ab_cycle6.gd` (this folder). Machine-checked:
`test_cycle6_capture.py`.

## Preconditions (all must hold, else stop — do not improvise)

1. `merge-patch-cycle5.patch` applied per its header (layer copied
   to `scripts/world/npc_sprite_layer.gd`, detailed assets copied,
   no sed), headless import + run 180 + Autowork green.
2. Bind log at apply: 9 bound (alba/nia/maren + 6 detailed),
   5 `kit_fallback:no_detailed_sprite`. Any other status = fix
   bind first; capture of a fallback town judges nothing.
3. VM idle enough for llvmpipe (cycle2 town capture timed out at
   load ~11.6, passed in 35 s at 720p when leaner). 1280×720,
   ortho 9 locked, HUD on, real Blazium renderer only — never
   mock/PIL/concept substitutes (master ruling 1). Screenshots to
   Neonyne only on ask; internal inspection always.

## Run (one command, all three cells)

```sh
cp your_files/npc-integration-prep/capture_npc_ab_cycle6.gd \
   Eclipsia-Godot/tools/
xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path Eclipsia-Godot --resolution 1280x720 \
  -s tools/capture_npc_ab_cycle6.gd -- /tmp/npc_ab_cycle6
```

Output: 24 PNGs `/tmp/npc_ab_cycle6_cell{180,207,290}_<shot>.png`
+ log. A/B is runtime rebind (`unbind_all` → `bind(cell)`), so
`NPC_CELL_M` in main is never edited for capture; Elyra is retuned
per cell to parity display 1.687 / 1.940 / 2.717 (349px figure,
640×1024 canvas) — without that she towers at every cell and NPC
judgement is contaminated (cycle5 pack). Script aborts (exit 2)
if ortho ≠ 9 or layer/staging missing (patch not applied), fails
(exit 1) if any cell binds ≠ 9, Elyra parity cannot apply, or a
shot fails to save. It restores the provisional 2.07 bind at end.

## Shot list (8 framings × 3 cells, rig XZ, ortho 9, home facing)

| shot | rig | must read |
|---|---|---|
| plaza | (0, 2) | bound vs kit woman/child/man heights, plates vs roofline |
| cast_door | (0, −4) | alba/nia/maren vs 1.7 m greybox door, feet planted |
| inn_well | (3.4, 1.7) | innkeeper vs re-staged well kits, inn-front crowding |
| e_road | (10.9, 6.5) | guard/scout pair, cell width in lane, signpost scale |
| shrine_lane | (−9, −4) | keeper clear of 1.8 m ramp corridor, shrine scale |
| smith_west | (−6.2, 0.5) | smith vs kit villager_man, bench adjacency |
| messenger_s | (2.2, 7.5) | messenger child read vs table/street, spawn lane clear |
| talk_cast | (0, −4) | `set_talking("nia")`: nia talk anim, alba/maren idle |

Home facing is forced (`manual_mode` + `tick(null)`), so sector8
home targets and flip `ART_FACES_RIGHT` are what is judged — not
face-player chase. Face-player ≤6 m, flip hysteresis, Alba door
prompt ≤2.6 m and dialogue talk-flip in live play remain
integrator playthrough asserts (README test plan 4–5), not shots.

## Judge checklist (per cell, same order; record PASS/FAIL each)

1. **Scale vs kit neighbours** — bound adults vs remaining kit
   bodies (woman 1.62, man 1.76): 1.8 reads child-like (−13–15%),
   2.07 parity, 2.9 giant (+37–40%). This is the lock decision.
2. **Feet planted** — no float/sink at y368 baseline, all 9;
   sink/float of exactly 10·pixel_size = ground_y/art mismatch
   (route A/B double-apply), not a cell problem.
3. **No double body** — 3 cast kits hidden, 5 kit-only visible,
   detailed standalone; plates clear of heads (figure + 0.28 m),
   no plate on detailed (unnamed, by design).
4. **Double-shadow read** — baked AO + contact disc + cast shadow
   on sprited ids: keep discs or drop via MultiMesh rebuild in
   npc_staging (point 6 decision; capture decides, patch doesn't).
5. **Facing** — sector8 home dirs face their vignette targets
   (keeper→ramp, guard→ford, smith→bench…); cast flip not
   mirrored (Maren staff side vs kit; if mirrored, flip the one
   `ART_FACES_RIGHT` const and re-shoot cast_door only).
6. **Lane/door crowding** — cell width 1.20 / 1.38 / 1.93 m in
   2.2 m lanes; guard/maren vs door (greybox-short door is env
   lane's to raise — do not shrink characters to fit it).
7. **Phone-size read** — downscale plaza to ~390 px wide: faces/
   roles still distinct, HUD does not bury plates/heads.
8. **Talk** — talk_cast differs from cast_door only in Nia's anim.

## Lock procedure (after Neonyne verdict on the A/B)

Set `NPC_CELL_M` + Elyra display (parity table) in the same
commit, update `AB-CELL-HEIGHT-CYCLE5.md` verdict line, re-run
`test_cycle5_ab.py` (drift alarms) + this protocol's plaza shot
only as regression. If 1.8 wins, it is a world-scale change
(kit BODY_SPECS, door/awning, fence rescale) — cost it as such,
not as an NPC const flip. Device/touch/FPS/playtest: NOT RUN,
unchanged by capture.
