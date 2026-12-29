# Gate 1A route proof — boss in-route / fresh-save / branch any-order (2026-12-29, maker, QC owed)

Non-art code proof only. No art edited, no push, no APK.
Gate counts unchanged by this lane: **Gate 1A 0/2 (0/11 G1A-G,
0/7 G1A-P), Chapter 1 NOT READY** until a gate verdict is taken.
Human fresh-save playthrough, device, listening, look: **NOT RUN**.

## What was added

- `game/tools/gate1a_route_proof.gd` — one fresh-save route on real
  Main3D closing the baseline walk's three caveats (scripted boss
  death, HP topped, persist off, deliveries in-order):
  1. **Boss in-route**: walked to the ford pocket, killed through
     the real Input path only (move/attack/dash, Dual, story
     gating intact). No direct damage, no HP top-up anywhere, no
     teleport staging.
  2. **Fresh-save**: persist ON in an isolated slot
     (`ECLIPSIA_SAVE_SLOT_PREFIX` required, fail-closed); slot
     proved empty, claimed by New Game, autosave checked after
     the boss outro, final state reloaded into a second Main3D
     via `load_requested`.
  3. **Branch any-order**: Second Bowl walked in the reverse
     branch (Ford before Millow; baseline walks Millow first),
     cart probed early (must refuse) then after both deliveries.
  Dialogue is still finished programmatically (reading NOT proven).
- `game/tools/run_blazium.sh gate1a` — import first (enforced),
  per-run isolated save prefix, 600 s timeout. (File already had
  uncommitted import-before-autotest changes from another lane;
  this lane added only the `gate1a` mode.)
- `test_gate1a_proof_has_no_cheat_legs` in
  `game/tests/gdscript/test_ch1_playthrough.gd` — pins no direct
  damage / HP top-up / teleport / persist-off / debug-unlock and
  the Ford-before-Millow branch order.

## Results (moving tree, HEAD `1feeca80` + uncommitted lanes)

- Import first: **PASS** (exit 0, warm ~8 s).
- Baseline `playthrough`: **PASS 35/35**, max_step_m=0.397
  (`baseline-playthrough.log`).
- `gate1a` run 6: **PASS, 46/46 checks, exit 0, 0 SCRIPT ERROR**
  (`gate1a-run6.log`). Boss: TTK 22.8 s sim, 42 hits, phases
  [1,2,3], player HP 100 → 34 (min/end 34, no top-up),
  max_walk_step_m=0.275 (<0.5), max_step_m=0.537 (dash/knockback,
  <1.0). Fresh-save claim/autosave/reload PASS; Ford-first branch
  + cart-early refusal + cart-after-both PASS; chapter 2 reached.
- Targeted Autowork `test_ch1_playthrough.gd`: **PASS 3 tests /
  41 asserts / 0 failing** (`aw-targeted.log`). Full suite NOT RUN.

## Iteration history (honest FAILs fixed in the proof, not the game)

- Run 1 FAIL: walker wedged at (13.5,-2.9) at time_scale 2 —
  escape timing was tuned for time_scale 3; sim-time scaled.
- Run 2 FAIL: boss 0 hits/150 s stalemate — intro fires <9 m off
  the wadeable ford lane; proof now walks the lane into the
  pocket before fighting.
- Run 3 FAIL: only max_step 0.537 > 0.5 (dash step); split into
  walk <0.5 m / overall <1.0 m bounds.
- Run 4 FAIL: cart interact flake (walk tolerance vs 2.6 m
  story-point range); cart target moved inside range and
  interact helpers finish interrupting dialogue first.
- Runs 1/5 logged a boss-attack SpriteFrames parse error at exit;
  run 6 loads it synchronously in-proof
  (`boss_attack_spriteframes_load PASS`) and logs none — quit-race,
  resource itself loads. No art edited.

## Still NOT RUN / owed

Human fresh-save playthrough (G1), marker-off/any-order human
(G2/G10), device/FPS/touch, listening, look verdict, frozen-tree
rerun, full Autowork suite, independent QC of this lane.
