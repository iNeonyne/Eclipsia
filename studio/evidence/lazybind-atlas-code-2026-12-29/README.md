# Lazybind + enemy atlas code fails — fix lane 2026-12-29

Non-art lane. Re-read `studio/CURRENT.md`, `studio/STATUS.md`,
roadmap latest cycle update (cycle 20) at start: Gate 1A 0/2
(0/11 G, 0/7 P), Chapter 1 NOT READY, strictly-final art 0.
No art/sprites edited, no push, no APK. Maker lane —
independent code QC owed (makers never self-QC); QC note at
the bottom is a handoff checklist, not a verdict.
Tree: HEAD `1feeca80`, moving tree (parallel art lanes).

## 1. `test_npc_lazybind_cycle4` FAIL — FIXED, PASS

Cycle-20 FAIL (67 passing / 24 failing): far residency
8 pages / 48.0 MiB vs stale pin 6 / 36.0, and
`ford_trader_idle_dirhalf0.png` unloadable (missing
`.godot/imported/*.ctex`, ford kit fallback
`residency_threaded_null`). Owed fix per
`evidence/residency-gate-cycle20/` README: re-import +
named pins to 5 named NPCs. Done here:

- Headless `--import` PASS exit 0 (log 01). 13 split pages
  had no imported `.ctex`: ford idle dirhalf0 + battlefield
  brute / corrupted remnant boss attack/death/hurt dirhalves
  (cycle-19 integration never imported). After import:
  0 missing split `.ctex`. 14 `.import` sidecars updated by
  the engine (uid regeneration only; `.tres` refs are
  path-based, verified). No PNG touched.
- Test pins updated to cycle-19 reality: NAMED =
  alba/nia/maren/millow_repairer/ford_trader,
  NAMED_PAGES 6 -> 10, NAMED_MIB 36.0 -> 60.0.
- Rerun PASS: 4 tests / 83 asserts / 0 failing (log 02).
  Measured: far 60.000 MiB/10 pages -> plaza
  127.500 MiB/184 pages (delta +67.500/+174 detailed,
  unchanged). Hysteresis/unbind/rebind legs PASS.

## 2. Enemy atlas-alpha FAIL — code guard added; art rebuild still owed

Shipped core8dir atlases are palette-quantized (mode P,
alpha 254 outnumbers 255 in all 8 enemy sets; same for
5 named cast8dir + Elyra shard pages — measured this lane).
That is an art-pipeline defect: fixing the pixels is the
art lane's alpha-exact rebuild (cast-cycle20 S2), NOT done
here (no sprites). Code-side fixes so it cannot recur
silently:

- `game/tools/page_split.py`: new `alpha_audit()` —
  quantization signature = alpha254 > alpha255 (genuine
  semi alpha like death fade keeps an opaque 255 body and
  does not trip it). `split()` now refuses quantized-alpha
  sources (split pages paste exact, so they would inherit
  alpha 254/stray semi into shipping pages) unless
  `--allow-quantized-alpha` is passed explicitly.
- Same tool was broken on the real tree: planner parser
  died on D27 alias `MAX_SAFE_MIB := GUIDE_MIB`. Parser now
  resolves alias chains; report wording updated D23
  max-safe -> D27 ~512 MiB guide.
- Proof: `page_split.py split` on the real tree now plans
  (76 groups, S2 163.47 PASS vs D27 guide arithmetic) then
  refuses exit 1 naming all 24 quantized sources, writing
  nothing. Python tests PASS 16/16 (log 05), incl. 3 new
  guard tests + alias test (synthetic fixtures).
- Shipped split pages unchanged: fixed-4 enemy death pages
  hard-alpha, older-4 + named pages still carry inherited
  semi/quantized alpha. **Atlas-alpha verdict stays FAIL**
  until the art lane rebuilds alpha-exact and this guard /
  validator passes on the rebuilt sources.

## 3. Enemy sprite test fail exposed by the import — FIXED, PASS

First post-import run of `test_cast8_01_enemy_sprite`:
15 tests, 459 passing / 2 failing —
`test_boss_phase_recorded_no_fake_swap` pinned the exact
SpriteFrames object across `take_damage`. That only held
while boss attack/hurt split pages failed to load; now the
hit legitimately swaps per-state split pages (idle ->
attack). Test now asserts its actual intent: never the
single-direction phases set, always a boss split set.
Rerun PASS 15 tests / 464 asserts / 0 failing (log 04).

## Regressions (headless, maker)

- `test_npc_lazybind_cycle4` PASS 4/83 (log 02)
- `test_cast8_02_named_npc` PASS 6/351 (log 03)
- `test_residency_adopt_cycle18` PASS 4/38
- `test_residency_dup_cycle20` PASS 3/158
- `test_cast_residency_cycle12` PASS 9/51
- `test_gate_softgate_cycle18` PASS 4/45
- `test_cast8_01_enemy_sprite` PASS 15/464 (log 04)
- `game/tools/tests/test_page_split.py` PASS 16/16 (log 05)
- Full Autowork suite: NOT RUN by this lane (a parallel
  lane's pre-import run measured 672 tests / 33,016 failing
  asserts, ctex cascade; its post-import rerun was in
  flight at handoff — cite that lane's result, not this).
- Device/FPS/listening/playtest/look: NOT RUN.

## Verdicts

- Lazybind: **PASS** (targeted, moving tree).
- Enemy atlas code guard: **PASS** (tool + tests + real-tree
  refusal). Enemy atlas alpha in shipped PNGs: **FAIL**
  (art rebuild owed, unchanged by this lane).
- Gate 1A: still **0/2 NOT PASS**; G6 still NOT PASS
  (Q-1 frozen/FPS/device/QC owed). This lane passes no gate.

## Independent QC handoff note (for Lane B / QC agent)

Maker claims to verify independently, in order:
1. Rerun `test_npc_lazybind_cycle4` + `test_cast8_01_enemy_sprite`
   headless on the current tree; confirm 4/83 and 15/464,
   far/plaza 60.0/10 -> 127.5/184, no `[FAIL]`/load errors.
2. Confirm 0 missing `.ctex` under `game/assets/characters/split`
   and that the 14 changed `.import` files differ only by uid.
3. Challenge the pin change: is 5 always-resident named NPCs
   (60 MiB far) the intended residency design, or should
   Millow/Ford be lazy? Test now pins current SPECS design;
   a design change needs its own ticket, not a pin edit.
4. Challenge the boss-phase assert change: intent preserved
   (no phases-set swap) vs weakened? Check `set_phase` is
   still record-only in `enemy_sprite_layer.gd`.
5. `page_split.py`: rerun python tests (16) and real-tree
   `split --out /tmp/...`; confirm refusal lists quantized
   sources and writes nothing; try `--allow-quantized-alpha`
   only to a scratch dir. Check the alias parser against
   `cast_residency.gd` consts.
6. Confirm no PNG/art file changed in this lane's diff.
   This lane touched only: 14 `.import` sidecars,
   `game/tests/gdscript/test_npc_lazybind_cycle4.gd`,
   `game/tests/gdscript/test_cast8_01_enemy_sprite.gd`,
   `game/tools/page_split.py`, `game/tools/tests/test_page_split.py`,
   and this evidence folder. (Concurrent lanes were editing
   `game/scripts/systems/*` etc. on the same moving tree —
   not this lane.)
QC verdict is Lane B's to give; nothing above is self-QC.
