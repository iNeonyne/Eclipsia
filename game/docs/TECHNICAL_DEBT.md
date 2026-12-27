# Eclipsia — Technical Debt

> Created 2026-12-27 under §10 of the canonical master directive
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript).
> Companion docs: `IMPROVEMENT_BACKLOG.md`, `IMPROVEMENT_LOG.md`,
> `RESEARCH_LIBRARY.md`, `KNOWN_ISSUES.md` (same folder).
> Story/design facts: `~/workspace/ruinlight-design/gdd-canon.md`
> wins on conflict (incl. canon §32 shard-identity law).
>
> Debt here means known structural cost or divergence that will
> slow or mislead future work — not a wish list. Validation is
> stated as `PASS` / `FAIL` / `NOT RUN` / `BLOCKED`; unrun checks
> stay `NOT RUN`. Priority order (master §16): Foundation > Core
> gameplay > World > Chapter 1 > Polish.
>
> **Art pause (Neonyne, 2026-12-27):** art paused until style fixed;
> no placeholders/art assets/images this phase; former strictly-final
> 10 HD props demoted for style mismatch (strictly-final = 0 pending
> independent re-QC, KI-09). Gate 1A 0/2, Chapter 1 not ready,
> device `NOT RUN`.

## Debt register (seeded 2026-12-27 from known state)

| ID | Debt | Evidence / known state | Risk if left | Pay-down plan | Status |
|---|---|---|---|---|---|
| TD-01 | `scripts/main.gd` carries too many responsibilities | Named extraction candidate in master §8; no extraction claimed done. | Every change touches one central file; regressions hard to isolate; parallel work conflicts. | Incremental extraction only: map responsibilities/dependencies → one bounded extraction → preserve behaviour → tests → validate → repeat. No massive rewrite. | Open — backlog B-04 (1551 lines 2026-12-27; extraction plan recorded there, plan only while Combat/Writer edit concurrently). Validation: `NOT RUN`. |
| TD-02 | Native systems not yet in the slice: particles, 2D lights, shaders, streaming | TileMapLayer adopted 2026-12-27 (backlog B-03, candidate); particles/lights/shaders present in Briarford scripts; streaming decision logic now in `scripts/world/resource_streaming.gd` but unwired/logic-only (no ResourceLoader/nodes; threaded adapter still export-excluded `tools/resource_streamer.gd`, nothing in the game references it) — not a shipped game system, Q-12 `FAIL` (KI-13). Streaming is a core design system for the one connected continent. | World built on ad-hoc placement will need rework; ground/atmosphere quality ceiling; open-world loading unproven. | Verify Blazium 0.9.149 APIs (do not assume Godot compatibility), prototype smallest bounded use, measure Android cost, adopt only where it fits. | Open — backlog B-03. Prototype/adoption: `NOT RUN`. |
| TD-03 | Shard 12-pool canon-decision legitimacy | Canon §32.7 (line 3225) states exactly 12 (4L/5M/3S), recorded 2026-12-27 explicitly matching `scripts/shard_forms.gd` `SHARD_COUNT = 12`, which cited §32 — circular citation, agent-recorded provenance, no Neonyne approval shown; `shard_forms.gd` disavows 12 as a Neonyne canon decision. §32 identity law stands (flying white shards visibly assembling, never solid/conventional, no hilt, countable-shards freeze-frame test; Dual Blades / Sword / Scythe, 3 skills + ultimate). | An agent-recorded number hardens into "canon" by repetition; art/combat built on a pool Neonyne never decided. | **Neonyne gate:** Neonyne confirms/changes 12 as a canon decision; until then document 12 as implementation truth only, never as Neonyne-approved canon. Canon not agent-edited to settle this. | Open — backlog B-06; also `KNOWN_ISSUES.md` KI-06. Visual proof `NOT RUN`. |
| TD-04 | Story wiring — candidate, QC/playthrough owed | FIXED candidate 2026-12-27 (KI-03–KI-05): all 15 main sequences gated in `scripts/main.gd`, `flag_first_meal_done` set on `ch1_briarford` finish, Dawnbrand locked until sanctuary resonance; autotest checks `PASS`. Independent QC + playthrough pending — not closed. | Candidate wiring mistaken for proven story flow; soft-locks found late. | Independent QC + playthrough with flag set/consume assertions, then close. | Open — backlog B-05/B-07; `KNOWN_ISSUES.md` KI-03–KI-05. |
| TD-05 | Doc-alignment defects D1 / D7 / D8 / D14 | Four named alignment defects open at seeding (writer/doc audit labels; detail lives with that audit, not restated/invented here). | Agents build from misaligned docs; repeated fix cycles. | Fix each at source, re-check alignment, log result in `IMPROVEMENT_LOG.md`. No duplicate doc as a workaround. | Open — backlog B-11; `KNOWN_ISSUES.md` KI-07. |
| TD-06 | Validation debt: device + visual proof missing | Gate 1A 0/2; Chapter 1 not ready; device validation `NOT RUN`; visual validation `NOT RUN`; strictly-final = 0 pending re-QC (KI-09), rest candidate. Current baseline 2026-12-27 (QC-reproduced; supersedes stale Scope-D 107-test `FAIL`): import `PASS`, Autowork 163 tests / 3956 passing / 0 failing asserts, autotest harness 32/32 `PASS`, BUILT/DEVICE `NOT RUN`; shipped-set residency 21.91 MiB RGBA / 75 textures (raised by separate authorized benchmark-art team). | Desktop/headless success mistaken for Android/rendered proof; "ready" claimed on internal checks. | Earn proof rung by rung (import → tests → runtime → rendered capture → built → device), recording `PASS`/`FAIL`/`NOT RUN`/`BLOCKED` per rung. Internal capture mandatory for visual work; screenshots to Neonyne only on ask. | Open — backlog B-01/B-02/B-10. |
| TD-07 | Legacy engine references in older docs | Handoff docs still contain Unity/stock-Godot-era material and a `05_TECHNICAL_DESIGN_UNITY.md` filename; master §14: no contradictory Unity/old-Godot instructions presented as current. | An agent follows a superseded instruction as if active. | Keep historical material labelled historical/superseded (master pointer banners added 2026-12-27); delete non-needed material hash/reference-verified and reported, keep licence-provenance/canon-history records labelled. Canon/unique source never deleted unless Neonyne names it. | Mitigated by labelling 2026-12-27; ongoing hygiene. |

| TD-08 | Code placeholder-body fallbacks (`_draw_placeholder_body`) | `scripts/elyra.gd:516`, `scripts/corrupted_remnant.gd:445`; 494 placeholder files reported deleted (relayed count) but fallbacks kept deliberately until final sprites exist. `BLOCKED`-by-art-pause (KI-11) — do not delete fallbacks early or bodies vanish. | Fallback bodies mistaken for final art; removal before final sprites breaks rendering. | After art pause lifts: final sprites in consistent style → remove fallbacks → rendered capture + independent QC (backlog B-15). | Open — `BLOCKED`-by-art-pause. Visual/device `NOT RUN`. |
| TD-09 | Demoted final-10 / style inconsistency | Former strictly-final 10 HD props demoted 2026-12-27 for style mismatch; strictly-final treated as 0 pending independent re-QC. Catalog counts in B-12 pre-date placeholder deletions. | Stale "final 10" wording in Spaces/docs misleads agents and Neonyne; mixed-style assets promoted again. | Re-QC demoted set only after style fixed + art pause lifted; recount asset catalog; refresh Spaces (KI-10). | Open — backlog B-10/B-12. Re-QC `BLOCKED`. |
| TD-10 | Benchmark gates unmerged (Autowork red resolved candidate) | Autowork now 163 tests / 3956 passing / 0 failing asserts, autotest 32/32, import `PASS` (QC-reproduced 2026-12-27; stale 107-test `FAIL` baseline superseded, KI-12/B-13 fixed candidate pending independent QC on frozen tree); benchmark gates `BLOCKED` pending merge-team sync (B-14), research entries TO STUDY. | Substantial work proceeds without benchmark evidence; point-in-time green mistaken for frozen-tree proof. | Independent QC rerun on frozen tree; record benchmark studies after merge, once, per RESEARCH_LIBRARY rule. | Open — backlog B-13/B-14. |

## Rules

- New debt is added with evidence and a pay-down plan, or it is a
  backlog idea, not debt.
- Paying debt down is logged in `IMPROVEMENT_LOG.md` with its
  validation results; the register entry is then closed, not erased
  without trace.
- Refactoring preserves behaviour and is validated before the next
  extraction; architectural purity alone never justifies a rewrite.
