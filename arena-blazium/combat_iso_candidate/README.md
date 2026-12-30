# Iso combat pack — candidate (maker lane A code, 2026-12-30)

Chapter 1 NOT READY, Gate 1A 0/18, device NOT RUN, candidate only.
Pure logic, no rendering deps, no art. Independent QC scored the pack
78 total / style-fit 72 FAIL (proof telegraph shape/scale + combat-layer
style are the blockers; those are proof/art lanes, not this code lane).
The QC code defects are fixed here (see "QC code fixes" below); re-QC and
the user look verdict are still owed. Nothing here is 100% done.

## Locks
- Blazium GDScript, Android target. True 2:1 iso 64x32; **all gameplay in
  grid space** (x east, y south, z elevation level), screen only via
  `iso_candidate/iso_math.gd` polygons.
- A-114: one crystal blade in Chapter 1. Shards exist on attack only
  (`shards` event at slash start, 3/3/5 per slash); never idle crystals,
  no later weapon forms.
- Timings are not re-invented: `combat_candidate/frame_data.gd` rows
  `blade_slash_1..3`, `dash`, `enemy_swipe` drive startup/active/recovery,
  cancel windows, buffers, cooldown anchors, hitstop, telegraph time.

## `combat_iso.gd` (class `CombatIso`, RefCounted)
Deterministic `tick(dt, input) -> events`: fixed-step accumulator at
exactly 1/120 s substeps (remainder carried between calls), no
rand/wall-clock. Same total sim time + same inputs at the same sim times
= same result at any frame-rate partition (tested 30/60/144 Hz +
irregular); input is sampled per `tick()` call, so press timing is
quantized to call boundaries. Input: `{move: Vector2 grid-space, attack: bool pressed,
dash: bool pressed}` (scene converts stick via
`IsoMath.screen_dir_to_grid_dir`). `press_attack()/press_dash()` also work
directly. Events queue until returned by `tick()` or `drain_events()`
(external `apply_hit_*` calls queue the same way).

- **Elyra combo**: slash 1->2->3 through frame-data cancel windows;
  input buffer 0.10 s (attack) / 0.12 s (dash) so early presses chain and
  stale presses expire; dash-cancel from any slash (dash wins over combo
  continue); slash-3 cooldown 0.45 s anchored to the would-be recovery
  end however slash 3 ends (natural, dash-cancel, or hurt interrupt —
  cancelling is an escape, never a combo shortcut); soft aim assist
  (snap facing to husk within 2.1 tiles / 60 deg, toggle `aim_assist`);
  drift per `move_speed_mult` (slash 1 = 40%, 2/3 rooted).
- **Dash**: 2.2 tiles over active phase, i-frames = active phase
  (0.03 startup, then 0.22 s), cooldown 0.45 s **from start** (frame-data
  anchor; a buffered press fires when cooldown ends), `afterimage` spawn
  events every 0.04 s with pos/z/facing for the renderer.
- **Husk AI**: `idle -> approach -> windup -> active -> recover`, plus
  `stagger` (poise break interrupts windup/active/recover, kills the
  telegraph) and `dead`. Attack token (`combat_candidate/
  attack_token_pool.gd`): 1 attacker at a time + 0.30 s gap; token freed
  on recover end, stagger, or death. Stagger respects the enemy
  cooldown: interrupting active/recover preserves the canon schedule
  (projected recovery end + 1.20 s), interrupting windup adds none, and
  a poise break during stagger does not reset the stagger timer (no
  chain-stunlock). Elevation stalemate: a husk at attack range but >0.6
  levels from Elyra orbits her tangentially for up to 4.0 s searching
  for a stair/terrace route (integrator updates its z via the resolver /
  `set_husk_z`; windup resumes the moment dz is in tolerance), then
  disengages (`husk_disengage`, 2.0 s aggro pause) and retries. Husks
  never chase a dead Elyra. Simple husk separation; real
  navigation/collision stays with IsoWorld (see hook below).
- **Hurt invulnerability**: a landed hit makes Elyra invulnerable for
  0.60 s (0.30 s hurt + grace; candidate tuning, no frame-data row).
  Hits inside the window are ignored entirely — no damage, no hurt-timer
  reset — so traps/projectiles cannot stunlock. Dash i-frames stay a
  separate concept (`is_elyra_iframe()` dash-only, drives `elyra_evaded`;
  `is_elyra_invulnerable()` is the union). A husk swing into hurt
  invulnerability whiffs outright.
- **RED telegraphs, contains == damage volume**: wedge (enemy_swipe
  `red_wedge`, default), diamond (slam variant), lane (charge variant).
  `make_telegraph / telegraph_contains / telegraph_polygon` statics;
  husk damage calls `would_damage()` which *is* `telegraph_contains()`,
  so the drawn RED shape is exactly what can hurt. Diamond/lane delegate
  to `iso_candidate/iso_telegraph.gd`; wedge arc polygon is sampled,
  `contains()` is authoritative. Telegraph origin/dir/z snapshot at
  windup start — stepping out during the 0.65 s windup (>= 0.35 s floor)
  is a real dodge; dashing through i-frames emits `elyra_evaded` (hit
  still lands if i-frames end inside the volume while active).
- **Hit resolution**: grid-space facing wedge + range + elevation
  tolerance 0.6 levels (stair-interpolated z hittable, full cliff level
  blocked, both directions). Damage/poise/knockback per slash
  (12/14/22 dmg), knockback impulse along grid facing with decay,
  hitstop freezes sim time (buffers hold) per frame data.
- **Events**: `slash_start, shards, dash_start, afterimage, husk_aggro,
  husk_disengage, husk_shape_fallback, telegraph_start, husk_active,
  husk_hit, husk_stagger, husk_dead, elyra_hit, elyra_evaded,
  elyra_dead` — each with `at` sim time.
- **Integration hooks**: `active_telegraphs()` for the renderer (draw
  `telegraph_polygon(t)` in `t.color`, pulse via `IsoTelegraph.pulse`) —
  returns **copies**, as do `husk_state(id)["telegraph"]` and telegraph
  event payloads, so mutating a returned dict cannot rewrite the live
  damage volume; `elyra_state()/husk_state(id)` snapshots (incl.
  `combo_ready_at`, `invulnerable`, `cooldown_remaining`, `shape`);
  `set_actor_z(id, z) / set_elyra_z(z) / set_husk_z(id, z)` to move
  actors between terraces after spawn (actor_id 0 = Elyra; unknown id /
  non-finite z rejected with `push_error`; an already-snapshotted
  telegraph keeps its snapshot z); `move_resolver` Callable
  `(actor_id, from, to, z) -> Vector2` to clamp displacement through
  `IsoWorld.move_actor`, or return `Vector3(x, y, z)` to step onto a
  terrace/stair elevation atomically (legacy 2-arg `(from, to)` and
  3-arg `(from, to, z)` resolvers still work); `apply_hit_to_husk/elyra`
  for traps/projectiles through the same damage path. Unknown husk /
  telegraph shapes `push_error` and fall back to wedge (plus a
  `husk_shape_fallback` event) — never a silent undrawable volume.
  Actors are points; body radius is folded into range constants.

## QC code fixes (2026-12-30, from QC-REPORT total 78 / style 72 FAIL)
1. Actor z update API + `move_resolver` receives actor_id/z (Vector3
   terrace return). 2. Slash-3 cooldown on dash-cancel/hurt. 3. Hurt
   invulnerability anti-stunlock. 4. Husk elevation orbit/disengage +
   no chasing dead Elyra. 5. Stagger respects enemy cooldown, no
   chain-stagger. 6. `active_telegraphs()`/`husk_state()` copies.
   7. Unknown shape errors + wedge fallback. 8. Fixed-step accumulator
   determinism + variable-dt test. A-114, contains==damage, and canon
   frame data unchanged. Proof/style blockers B1/B2 and user verdict
   remain open outside this lane.

## Tests
`tests/test_combat_iso.gd` — **93/93 PASS** headless (3 `ERROR:` lines
in stderr are the intentional `push_error` tests: non-finite z and two
unknown shapes):
```
cd ~/workspace/Eclipsia/arena-blazium
~/workspace/tools/bin/blazium --headless --path . --script res://combat_iso_candidate/tests/test_combat_iso.gd
```
Covers combo chain/order, buffer chain + expiry, dash cancel, dash
i-frames through a live telegraph (+ standing control takes damage),
cooldown block/release, afterimages, husk state cycle + telegraph
>=0.35 s measured, contains==damage sampling (3 shapes x grid x dz),
elevation block, wedge behind/range misses, stagger interrupt, death +
token release, token single-attacker + gap, knockback iso direction
(grid SE = screen down), hitstop, no idle shards, move-resolver hook,
determinism (same inputs, same state) — plus one test group per QC fix:
z API + resolver actor/z + Vector3 terrace step, slash-3 cooldown after
dash-cancel and after hurt, hurt invulnerability/no timer reset/expiry,
elevation orbit + resolve + disengage + dead-Elyra, stagger cooldown
schedule + no chain-stagger, telegraph copy mutation, unknown-shape
fallback, variable-dt determinism (30/60/144/irregular partitions).

## Honest defects / not done
- No scene integration yet: slice does not call this pack; no sprite,
  arc, afterimage, or telegraph rendering wired (art lanes own visuals,
  image-gen only). Numbers are candidate tuning, device feel NOT RUN.
- Elyra hurt/death exist but no respawn/game-over flow; husk variants
  (diamond slam / lane charge) share enemy_swipe timings until frame
  data grows rows for them. No projectiles, no friendly fire, one token
  pool per sim. Knockback can push actors across elevation edges unless
  the integrator's `move_resolver` clamps it (it now receives actor/z
  and can return a terrace Vector3, but IsoWorld must still supply the
  height map).
