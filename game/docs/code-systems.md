# Code systems — progression / economy / recovery / QA

Disjoint pure-logic layer in `scripts/systems/**` (Playbooks 76, 78,
82, 93, 96). No main/combat/UI/dialogue/world files touched; the
integrator wires these in. All numbers are **[Proposal]** starting
points in one data file, not canon.

| File | Owns |
|---|---|
| `balance_tables.gd` (`SysBalance`) | Data-driven tables + `validate_all()`: items, vendors, heal sources, meal buffs, cooking/craft recipes, statuses, progression curve, perf budgets |
| `progression.gd` (`SysProgression`) | Levels (XP curve, capped stat growth), crystal resonance tiers → unlock contract ids for `shard_forms`, regional-band enemy scaling. **No gear** — no gear category exists in the taxonomy |
| `inventory.gd` (`SysInventory`) | Closed item list, stack caps, coin, vendor buy/sell/services, staple stock never runs out, sell-back at a loss, gift/key/quest unsellable |
| `recovery.gd` (`SysRecovery`) | Closed heal sources (sanctuary/meal/field consumable/healer), no telegraph erase, ultimate self-damage debt field heals can't repay, `anti_softlock_audit()` 1-HP route check |
| `cooking_rest.gd` (`SysCooking`) | Hearth-only cooking, learned-from-people recipes (≤3 ingredients), one meal buff (replaces), rest = heal + buff clear + vendor restock. No hunger/failure/skill level |
| `crafting.gd` (`SysCrafting`) | Care-not-grind: taught recipes, consumable/material/gift outputs only, make-max, bench undo, alchemy gated Ch2+ |
| `status_effects.gd` (`SysStatus`) | Buildup→trigger, declared stack rule + hard cap, cleanse separate from HP |
| `perf_budget.gd` (`SysPerfBudget`) | Headless scene audit: draw calls (surfaces), triangles, lights/shadow lights, particles, nodes vs budgets; `format_report()` |

## ⚠ Open decision — consumable model (96 HL5)

`SysBalance.CONSUMABLE_MODEL = "undecided"`. The field-consumable
heal is a **data contract only**: `SysRecovery.heal("field_consumable", …)`
returns `{ok:false, reason:"consumable_model_undecided"}` until
Neonyne decides charges/items/none. Vendor staple stock and crafting
outputs already survive either answer (82). No placeholder heal ships.

## Integration contract (integrator, later)

- Persist via each system's `to_dict()/from_dict()` into save state.
- Combat calls `SysRecovery.note_ultimate_self_damage()` and
  `SysStatus.apply_buildup()`; HUD reads `SysCooking.active_buff`.
- Crystal unlock ids are strings `shard_forms` maps to real skills.
- Perf audit any scene headlessly: `SysPerfBudget.audit(root)`.

## Tests

`tests/gdscript/test_systems_progression.gd` +
`test_systems_perf_budget.gd` (Autowork, pure logic + synthetic
scene). Device FPS / playtest feel: **NOT RUN** — budgets are
estimates until POCO proof.
