# Eclipsia Ch2+Ch3 systems/code readiness (no models)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Date: 2026-12-27. Scope: quest/dialogue/save/trigger code grep only.
Authority: roadmap doc06 §2/§7/§8 — C2/C3 are **OUTLINE-ONLY, prep only**;
Gate 1A (0/2) first, Ch2 dialogue **not authorised**, no %/date claims,
caps C2/C3 each: assets ≤80, enemy families ≤2, side quest ≤1, speaking ≤2.

## Verdict: PREP-PARTIAL / NOT READY to build or integrate

| System | State | Evidence |
|---|---|---|
| Save | Strongest. Schema v1, atomic+.bak, migration, sanitised caps; generic `chapter`, bool `quest_flags`, unknown quests preserved plain, `seen_dialogue`/journal/codex/`world_deltas`/discovered sanctuaries, `advance_chapter()` one-way | `scripts/save_game.gd` |
| Ch2 quest proto | Landed parallel: ordered/idempotent flag machine (Millow→ruin→masonry→protect Nia→Cinder Halo→Gate-Widow→close), chapter==2 gate, objectives; data JSON mirrors it. **Not wired** in `main_3d.gd`, no test found | `scripts/quest_ch2_cinder_halo.gd`, `data/quests/ch2_cinder_halo.json` |
| Ch3 quest proto | Ordered chain scouts→Severance limit→sanctuary cleansed (+`world_deltas` persist)→arena→Nia death→entity→Ashwing survived→close; greybox+test exist. **Not wired** in main; close sets `chapter=4` directly (vs Ch2 integrator-advance pattern — unify at integration) | `scripts/quest_chapter3.gd`, `scripts/world/greybox_ch3.gd`, `tests/gdscript/test_chapter3_greybox.gd` |
| Dialogue | **Ch1-hardcoded**: only `dialogue_ch1_main.json`+Second Bowl loaded, speaker ledger fixed (Elyra/Nia/Maren/Alba/repairer/trader/stage — Tomas/Vey/new speakers fail validation), conditional bundles + reward-kind rules Ch1-specific, barks/journal from side file only. No Ch2/Ch3 dialogue data (correct per doc06: unauthorised) | `scripts/dialogue.gd:37-53,226-287` |
| Triggers | **Ch1-hardcoded**: data paths, `triggers_ch1.json` rules, one-shot list, Second-Bowl flag/quest-state special-casing in `can_fire()`; no play-window/chapter gate, no generic quest-state map. NPC trigger node itself is reusable (npc_id/trigger_id exports) | `scripts/ui/dialogue_trigger_registry.gd`, `scripts/ui/npc_dialogue_trigger.gd` |
| Quest engine | No generic engine: Second Bowl bespoke + two proto flag machines with divergent APIs (`on_event` vs `advance`, objectives only in Ch2). Tomas side quest (West Ch2+ slot, doc06 §6) absent — correctly, prep only | `scripts/quest_*.gd` |
| Journal/codex | Read-only builder preserves unknown future ids, but `main_quest()` guidance is Ch1-flag-only; Ch2/Ch3 place/person/reason absent | `scripts/ui/journal_codex.gd:75-95` |
| Unlock persistence | **Gap**: Sword/Cinder Halo (C2) and Severance (C3) have no save fields; `shard_forms.gd` unlocks are in-memory vars, save stores only current `form`. Flags could carry it (`flag_ch2_cinder_halo_unlocked` exists) but nothing rehydrates forms/skills/abilities from flags on load | `scripts/save_game.gd:76-105`, `scripts/shard_forms.gd:192-204` |
| Main integration | `main_3d.gd` instantiates save/dialogue/Second Bowl, debug-starts `ch1_wake`; no `dialogue_finished`/`choice_made` wiring, no Ch2/Ch3 trigger→quest→persist path | `scripts/main_3d.gd` |

## Doc06 acceptance alignment

- **C2** (Aldenmere diegetic lock, protect Nia, Gate-Widow, Sword+Cinder
  Halo readable brief/local limit, settlement morphology QC, streaming/
  scaling re-proven): flag order covers protect→Halo→boss; **missing**
  Aldenmere lock flag/state, Sword unlock persistence, trigger/dialogue
  plumbing, streaming proof. NOT RUN.
- **C3** (church scouts, cleanse sanctuary persisting through streaming/
  save, survive Ashwing, Severance limit playable before death, Vey never
  confirms creator, Maren silent, West POI 32–47 by close): flag order +
  world-delta cover sequence/persistence shape; **missing** Severance
  ability+persistence, dialogue/staging enforcement (only "no creator
  flag" by construction), POI count, streaming proof. NOT RUN.

## Fixes applied (small, disjoint, `scripts/save_game.gd` only)

1. `set_quest_state()`: non-Second-Bowl quests were mangled into Second
   Bowl shape; now stored as sanitised plain data matching `validate()`'s
   unknown-quest path, with empty/oversized-id and `MAX_QUESTS` guards.
2. Close-flag chapter backfill generalised: `flag_ch2_close_done`→ch3,
   `flag_ch3_close_done`→ch4 (was ch1→2 only), constants pinned in
   `PINNED_IDS` matching proto quest strings verbatim.

No dialogue drafted, no canon/flag invention beyond pinning existing
proto strings, nothing published.

## Proof / NOT RUN

- PASS: all `data/**/*.json` parse (`python3 -m json.tool`), incl. new
  `data/quests/ch2_cinder_halo.json`.
- PASS: Blazium 0.9.149 `--headless --check-only` on dialogue, save,
  Second Bowl, trigger registry, NPC trigger, journal, Ch2/Ch3 quest
  protos (gdparse/gdtoolkit not installed; engine check used instead).
- NOT RUN: Autowork suite, autotest/playthrough, in-scene trigger→quest→
  save round-trip, streaming/scaling, device, independent QC. Parallel
  teams were landing files during inspection; re-grep before integration.

## Blockers (in order)

1. Gate 1A / Ch1 not passed — doc06 forbids Ch2 building ahead of it.
2. Dialogue+trigger loaders must become chapter/data-driven (paths,
   speaker ledger, conditional bundles, play-window) before authorised
   Ch2 dialogue can land.
3. Unlock rehydration (forms/skills/Severance) + Aldenmere lock state.
4. Unify quest API + journal guidance per chapter; wire main integrator.
