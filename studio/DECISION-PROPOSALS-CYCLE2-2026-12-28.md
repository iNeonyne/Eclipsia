# Decision proposals — studio cycle 2 (2026-12-28)

> Proposals only. Nothing here is canon, built, or approved. Defaults
> in `LEDGER.md` §2 apply until Neonyne decides. Locks honoured:
> HD-2D detailed 2D cast 256×384 (8-dir guaranteed / 16 stretch), iso
> 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, skin
> hands, navy is a violation (remove from new work) **[SUPERSEDED 2026-12-28 by LEDGER D21: no-blue rule removed, blue/navy allowed, stop navy purges, residual navy no longer FAIL; D14 heraldry stands]**, Pixel Snapper
> banned / Unfaker allowed, no art-QC gate (Neonyne look verdict),
> Gate 1A 0/2, Chapter 1 NOT READY.

## D1 — Healing / consumable model

### Where we are (evidence)
- `CONSUMABLE_MODEL="undecided"`; field healing is refused today, no
  consumable is built (LEDGER D1; QC 2026-12-27). Recovery code has an
  ultimate-debt ceiling fix that is unreachable until this is decided
  (systems evidence 2026-12-28).
- Healing that already exists by design: sanctuary rest, cooking/rest
  loop, death → sanctuary respawn. Ultimate self-damages to a 1 HP
  floor. Boss TTK headless 20.3–33.6 s with 22–66 HP lost
  (teleport-staged) — a fresh player will take more.
- Blocks: SLICE-01, G1 (fresh-save playthrough fairness), P2 slice
  completion. A playtest without a healing model measures the wrong
  difficulty.

### Options
| # | Model | Player loop | Cost / risk |
|---|---|---|---|
| A | No field healing (status quo): sanctuary + cooking only | Every mistake is paid in backtracking or death; boss attempts start from sanctuary state | Zero build cost. Risk: mobile session friction, boss retry tedium, ultimate self-damage feels purely punitive; difficulty tuning has one blunt knob (enemy damage) |
| B | **Capped refillable flask (recommended)**: fixed charges, refilled at sanctuary + cooking rest; no shop, no farming, no inventory stack | Spend a charge mid-route or save it for the boss; refill points pace exploration | Small build: charge state in save, one touch button, drink animation lock, tutorial beat. Risk: needs canon name/flavour + icon (candidate art, Neonyne look verdict) |
| C | Inventory potions (buy/craft/carry stack) | Economy + crafting loop around healing | Largest scope: vendors/crafting/UI stack management, grind incentive, balance surface. Rejected for Ch1; revisit only if a later chapter's economy is approved |

### Recommendation: B, with these starting parameters (tuning, not canon)
- 3 charges in Chapter 1 (capacity upgrades are a later-chapter
  decision, not assumed).
- One charge heals 40% of max HP over 2 s; drinking locks movement/
  attacks for 1.2 s and is interrupted by damage (charge still spent
  — the decision must hurt, or it is free).
- Healing never exceeds the ultimate-debt ceiling: ultimate
  self-damage cannot be flasked away in the same fight phase. This
  keeps the ult floor meaningful and uses the already-built ceiling.
- Refill: sanctuary rest and cooking rest only. Shrine (examine/
  resonance) never refills — preserves the sanctuary/shrine split.
- Save: charges persist in save state; death respawn refills (death
  is already the punishment; respawning empty teaches nothing).
- Touch: one dedicated flask button in the touch cluster, ≥48dp,
  outside the mash arc, charge pips readable at phone size; no
  inventory screen.
- Tutorial: first charge use taught after the first fight, before the
  shrine; no text wall.
- Explicitly out: purchasable/farmable heals, HP regen gear, revive
  items, co-op anything.

### Decision needed from Neonyne
1. Model A / B / C (recommendation B).
2. If B: canon name + flavour source of the flask (what is in it, who
   gives it) — identity/canon gate; studio will not invent it.
3. Charge count / heal % sign-off as tuning start (3 / 40% proposed),
   or delegate tuning to playtest evidence.
Until decided: default holds (field healing refused); ticket
C2-CONSUME-01 stays BLOCKED. Falsifier after build: if fresh testers
finish Ch1 with ≥2 charges unspent on first clear, charges/heal are
too generous; if >50% of boss deaths occur with 0 charges and full
sanctuary backtrack, capacity or refill placement is too tight.

## D12 — S2/S3 crystal-milestone unlock source

### Where we are (evidence)
- Story-unlock derivation landed cycle 1: Dual at spawn, Dawnbrand
  Arc at resonance flag, Sword ch2, Scythe ch4, ultimate ch8.
  **S2/S3 stay locked because crystal-milestone state has no source
  in save state** — gap flagged, not invented (quest + integrator
  evidence 2026-12-28). Enforcement is fail-closed on the 3D path
  (input, HUD, loaded-form restore).
- This is correct behaviour for now: locked-and-honest beats
  unlocked-by-accident. It blocks only S2/S3 availability, not Ch1
  (Ch1 is Dual + Dawnbrand by design).

### Options for the milestone source
| # | Source | Pros | Cons |
|---|---|---|---|
| A | Derive from existing story flags (`flags` set by milestone beats) | No save-schema change; flags already persist; pure derivation like form unlocks | Stringly-typed; a renamed flag silently re-locks a skill; milestone beats must exist as flags first |
| B | **Dedicated versioned save field (recommended)**: `crystal_milestones: []` of stable IDs + schema version, granted only by authored milestone beats | Explicit, lintable, migration-safe; unknown IDs fail closed; testable grant/derive split | Save-schema bump + backfill rule for old saves; ID list is canon-adjacent |
| C | Counter/progression-derived (level, kills, shards collected) | No authoring needed | Turns story unlocks into grind; contradicts story-first pillar; rejected |

### Recommendation: B, engineering shape
- Stable generic IDs until canon names the beats
  (e.g. `milestone_s2`, `milestone_s3` as placeholders in code/tests
  only — never player-facing text).
- Grant path: authored milestone beat → grant API (idempotent,
  once-only, logged) → save field. No other caller may grant.
- Derive path: `can_use_skill` reads the field; missing/unknown/
  corrupt value = locked (fail-closed, matching cycle-1 enforcement).
- Migration: old saves load with empty list; backfill only from
  already-earned story flags if Neonyne approves a mapping table —
  never from chapter number alone (chapter ≠ milestone earned).
- Tests first: grant idempotence, save round-trip, old-save load,
  unknown-ID lock, HUD locked state, loaded-state correction.

### Decision needed from Neonyne
1. Which authored story beats grant S2 and S3 (canon gate — studio
   will not invent beats, chapters, or names).
2. Source A vs B (recommendation B; A acceptable if schema churn is
   the bigger worry).
3. Backfill policy for existing saves (recommendation: none until a
   mapping table is approved).
Until decided: S2/S3 remain locked fail-closed; ticket C2-S23-01
stays BLOCKED on the canon beats, engineering shape above is Ready
to build once beats are named.

## Related queue items surfaced this cycle (see LEDGER §2)
- D13 residency shipping-set / export-exclude / `.import` approval —
  the single biggest blocker to G6; numbers in `CURRENT.md`.
- D14 navy replacement heraldry/palette — **[SUPERSEDED by D21]** D14 ink-black/red/gold heraldry was decided/applied and stands (not reverted); blue/navy is now allowed, navy removal is no longer locked or owed, residual navy is not FAIL.
- D2 CF-1 is now enforced in code (Ch1 Dual-only); coordinator to
  confirm closure — G4 then hinges on phone telegraph readability
  (NOT RUN), not scope.
