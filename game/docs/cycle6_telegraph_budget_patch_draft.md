# Cycle6 gameplay prep — telegraph token budget on main path (PATCH DRAFT, not applied)

Playbooks: 07 combat (§2.4 budget), 17 enemy-ai (§8.1 grant spacing),
18 boss. Role: 04-gameplay-combat.
Status: **draft only — `scripts/main_3d.gd` NOT edited**
(md5 `f374f2c932a101009c0252ead8a1e820` at draft + final re-check,
2026-12-28; re-verify before applying, main is moving).
Apply: `git apply docs/cycle6_telegraph_budget_main.patch`
(integrator, **after** `docs/cycle5_enemy_lane_main.patch` — validated
stacked in that order; reverse order fails on the renamed
`_tick_one_enemy` parameter, by design).

## Gap (verified in tree)

Arena enforces the locked budget as **tokens**: ≤3 simultaneous
telegraph tokens, bruiser/boss windups cost 2
(`Combat3DArena.tokens_used()`, `attack_params()["token_cost"]`),
plus 0.3 s grant spacing (`GRANT_SPACING`) so impacts answer
sequentially. Main path (`_tick_enemy`/`_tick_one_enemy`) breaks
all three parts:

1. Counts **heads**, not tokens — boss + bruiser + fodder can
   co-windup in the real game (5 tokens of a 3-token budget).
2. Same-tick recount is `windups = maxi(windups, 1)` after each
   entry, so with 0–2 live windups **every** eligible aggroed
   enemy (up to `MAX_AGGRO` = 6) passes
   `active_windups < MAX_TELEGRAPHS` and grants on one frame —
   six markers, six impacts stacking, the exact unreadable
   overlap 07 §2.4 locks against.
3. No grant spacing at all.

## Draft change (64-line patch, 4 hunks, main_3d.gd only)

1. New `_telegraph_grant_left` timer beside the telegraph mirrors.
2. `_tick_enemy` counts live **tokens** once, then keeps the
   running total exact per entry: grant adds that archetype's
   `token_cost` and sets spacing to `Combat3DArena.GRANT_SPACING`
   (single source, no new tuning); resolve/cancel/death frees it
   the same tick, arena parity. Token cost is phase-invariant
   (boss = 2 in P1/P2/P3), so a mid-windup phase swap cannot
   corrupt the recount.
3. `_tick_one_enemy` gate: spacing expired **and**
   `active_tokens + token_cost <= RegionAuthoring.MAX_TELEGRAPHS`
   (parameter renamed `active_windups` → `active_tokens`).

Behaviour after patch: at most 3 tokens of windups ever (boss +
one fodder, or three fodder; boss + bruiser never together),
grants ≥0.3 s apart in roster order, waiting enemies keep
chasing/idling per existing branches and grant when tokens free.
No damage/telegraph/cooldown numbers change.

## Proof in this lane

`tests/gdscript/test_gameplay_cycle6_lane.gd` — 5 tests /
5,787 asserts PASS (Autowork single-file, 2026-12-28):

- constants parity main↔arena (3 tokens, 6 aggro, 0.3 s spacing
  shorter than every windup);
- token costs per archetype + boss phase-invariance;
- exhaustive 6-roster subsets: budget admits exactly token sums
  ≤3 (boss+bruiser refused at 2 heads, three fodder admitted);
- draft grant accounting simulated exactly as patched on real
  `attack_params`, 3 roster orders × 30 s all-eligible: tokens
  never >3, spacing held, every slot grants ≥3 (no starvation);
- live arena sequence boss(2) → fodder(1) fills budget, second
  fodder waits while full, grants after a strike frees tokens.

Patch validation: `git apply --check` clean vs live main
(md5 above) and stacked after cycle5 patch in a sandbox;
patched main (cycle6 alone and cycle5+cycle6) parses clean
under Blazium 0.9.149 `--check-only` (class_name stripped in
sandbox only). Main itself untouched by this lane.

NOT RUN until integrator applies: main-path in-game budget under
a real 6-aggro pocket, capture, device/touch/FPS, Neonyne look
verdict. After applying, add a main-integration assert (6
eligible enemies, one tick → exactly 1 grant; boss+fodder live
→ third refused) — cannot pass before the patch lands.
