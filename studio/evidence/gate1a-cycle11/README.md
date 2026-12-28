# Gate 1A cycle 11 — G5 + G11 closable lane (2026-12-28, maker)

> **Gate 1A: still 0/2. G5 NOT PASS, G11 NOT PASS. Chapter 1 NOT READY.**
> Headless sub-legs below PASS as labelled; neither criterion closes
> this cycle — remaining blockers are named per item, not hidden.
> Device / playtest / listening / Neonyne verdicts: **NOT RUN**.
> No git add/commit/push; `workflows/` untouched; no asset edits.
> **Blue allowed (D21)** — no blue/navy FAIL counted anywhere.
> **Independent QC owed** — this lane made the code fixes below and
> cannot QC them (makers never self-QC).

Tree: HEAD `6dff073a…`, dirty 560 → 568 entries during run (parallel
lanes; **not frozen**), Blazium 0.9.149.release. `logs/00-env.txt`,
`logs/05-env-after.txt`, pre-edit hashes `logs/00-pre-edit-sha256.txt`.

## Proof run

| Proof | Verdict | Evidence |
|---|---|---|
| New cycle11 suite (G5 gaps + Q-14 corpus + Q-9) | **PASS headless** 10 tests / 323 asserts / 0 failing | `logs/01-g5-g11-test.log` |
| Regression targeted (12 files) | **PASS headless** all exit 0: save01 8/104, save02 3/34, save_corpus 21/47, save_game 14/79, combat01 8/1380, enemy01 10/5810, gate1a_blockers 9/826, ui_front_end 5/24, systems_cycle2 8/90, audio_vfx 11/164, combat_vfx 6/74, narrative_slots 6/89 | `logs/02-regress-*.log` |
| Full autowork suite | **NOT RUN** by this lane (cycle10: 602/44,157/1 pre-fix; frozen rerun + QC owed) | — |

One regression pin updated for the new contract:
`test_enemy01_remnant_boss` boss token after phase-3 entry is now
Signature token 3 (was 2 for all phases); normal phase params still
token 2, asserted in the same test.

## G5 — save/sanctuary §8 enumeration (doc06 §8 + G5 checklist + §6.6)

§8 Save acceptance, 1:1. "Existing" = pre-cycle11 tests in the
regression run above; "cycle11" = new asserts this lane.

| ID | §8 bullet | Verdict | Evidence |
|---|---|---|---|
| S-1 | Fresh profile | PASS headless | corpus 01_fresh; save_game default/fresh tests |
| S-2 | Overwrite asks first | PASS headless (state machine; live viewport/device NOT RUN) | cycle11: occupied **and corrupt** slots route to overwrite confirm, nothing emitted; empty slot immediate. FrontEndFlow off-tree stub — `_ready`/layout need live viewport |
| S-3 | Interrupted mid-save leaves old or new intact | PASS headless | cycle11: truncated stale `.tmp` beside valid primary → primary loads whole, tmp never applied; next save lands whole, no tmp left; tmp-only first save = "no save". Atomic tmp→verify→.bak-rotate→rename in `save_state` |
| S-4 | Interrupted mid-load / missing file = "no save" | PASS headless | corpus 08 + cycle11 missing-primary→backup; save_corpus no-save default. Load is read-only, cannot half-apply |
| S-5 | Old schema migrates or refused clearly | PASS headless | corpus 06 v0 flags→quest_flags + form default; corpus 09 v2 refused, file byte-identical, save-over refused |
| S-6 | Unknown IDs preserved/set aside safely | PASS headless | corpus 07/10/11; save_corpus verbatim sanctuary pin; respawn fallback to known sanctuary, never alias `millow_shrine` |
| S-7 | Corrupt detected, player told, backup actually restores | PASS headless sub-leg; on-device telling NOT RUN | corpus 08 truncated primary → backup hp=42; errors surfaced (`recovered`, slot status corrupt≠empty, front-end damaged warning, main load refusal). Player-facing copy on device NOT RUN |
| S-8 | Story/crystal/bestiary progress through death holds after recovery | PASS headless sub-leg | save02 death preserves story, clears ult debt; save01 death respawn; codex/journal lists persist in schema + corpus 04. No separate bestiary system exists — codex is the artefact; if bestiary ≠ codex, that leg is NOT RUN |
| S-9 | Q-14 corpus through migration chain in CI (Save row) | PASS headless sub-leg | seeded corpus below runs in Autowork; "CI" = autowork rung only, no CI pipeline evidenced |
| S-10 | Autosave never clobbers manual saves (Save row) | **FAIL / undecided shape** | No autosave-vs-manual distinction exists: `_persist()` auto-writes the *current* slot; other slots are byte-isolated (save01), but a manual save in the current slot is overwritten by design. Needs a design ruling (separate autosave slot vs slot=profile semantics) — not invented here |
| S-11 | Discover/rest/save-point/respawn-anchor on stable IDs | PASS headless | ledger + main rest path; save01 sanctuary restore/shrine; D1 flask refill at sanctuary (cycle9) |
| S-12 | Repair + skill-reset sanctuary services (G5 checklist, §6.6) | **FAIL — not implemented** | Closed service list is `activate/rest_heal/save_point/respawn_anchor/fast_travel/cleanse_beat`; no repair or skill-reset service, no respec/refund code found. Repair *energy* converter exists (elyra.gd) but is not a sanctuary service |
| S-13 | Fast travel sanctuary-to-sanctuary, free, never in combat/boss room | PASS headless **after cycle11 fix** (was FAIL: map path unguarded) | See fix below; ledger/main/map asserts |
| S-14 | Death-return on stable IDs | PASS headless | save02 + respawn fallback (S-6) |

**G5 verdict: NOT PASS.** Blockers: S-10 design ruling, S-12
repair/reset services unbuilt, frozen-tree rerun, independent QC,
device telling leg NOT RUN. Everything else in §8 is now enumerated
and headless-green.

### Code fix (G5): fast-travel combat/boss guard end-to-end

Was: map list button → `Main3D._on_fast_travel` teleported with no
combat check (registry availability blocked sanctuary *interact* in
combat, but the map path bypassed it). Now:

- `game/scripts/world/sanctuary_ledger.gd`: `can_travel/travel(ctx)`
  refuse `in_combat` / `boss_room` before any anchor move.
- `game/scenes/world/world_systems.gd`: ctx pass-through.
- `game/scripts/main_3d.gd`: `_on_fast_travel` builds ctx from live
  aggro (aggroed boss = boss_room), records
  `last_fast_travel_refusal`, denied cue, no teleport/persist on
  refusal; `_screen_data` marks places `travel_blocked` in combat.
- `game/scripts/ui/map_objective_journal_screen.gd`:
  `can_fast_travel` honours `travel_blocked` (main stays authoritative).

## G11 — Q-14 corpus + Q-9 Signature

### Q-14 seeding + D4

Seeded `game/tests/gdscript/corpus_cycle11/` (12 cases + manifest,
corpusVersion 3, manifest SHA-256
`a61f479a37a30d4991ca03ba8dbf0e2ffa17d6529c4e3513be79fc97a1273fdd`):
fresh / early sanctuary / mid world-deltas (cleared camp, cleansed
pool, opened shortcut) / post-boss / post-chapter-1 / v0 legacy /
unknown IDs / corrupt-primary+backup / newer-schema / D4 legacy
anchor / millow_shrine test-only / dawnbrand_arc pin. All 12 run in
Autowork against live `load_state` primary/.bak logic (cycle11
suite, `Q14_CASE` lines). Seeded from the live schema-v1
`default_state()` shape.

Honest limits: this is **not** the 44-case Unity-era corpus of
record (not in repo; history/candidate per doc06) and does not
replace it by fiat — 12 Blazium-native cases, candidate status,
device leg NOT RUN, independent QC owed. Corpus growth per chapter
remains owed.

**D4:** live code already implements doc06 decision #13's default —
`banner_road` registered `kind=shrine` in the ledger, absent from
`Main3D.SANCTUARY_POS`, shrine refuses discover/rest/travel, legacy
`sanctuary_banner_road` anchor preserved verbatim on load and
respawn-falls-back to a known sanctuary (corpus 10, cycle11
asserts). Seeding used that basis and did not seed the other ID set.
**Formal D4 ruling still owed** by studio/coordinator (implement-#13
vs grandfather); this lane cannot close a decision-queue item.

### Q-9 drawn = strike measurement (all attacks, grid-sampled)

Decal drawn vs strike, 41×41 grid over 1.15× extent, boundary band
excluded; **0 mismatches on every row**, drawn area = strike area:

| Attack | Shape | Radius m | Telegraph s | Area m² | Token | Recovery s |
|---|---|---|---|---|---|---|
| frontline | circle | 1.7 | 0.65 | 9.08 | 1 | 0.8 |
| rusher | lane | 1.4 | 0.50 | 3.53 | 1 | 0.8 |
| caster | circle | 2.0 | 0.90 | 12.57 | 1 | 0.8 |
| bruiser | circle | 2.4 | 0.85 | 18.10 | 2 | 0.8 |
| boss P1 slam | circle | 2.2 | 0.80 | 15.21 | 2 | 0.8 |
| boss P2 sweep | lane | 2.8 | 0.70 | 14.11 | 2 | 0.8 |
| boss P3 slam | circle | 3.0 | 0.60 | 28.27 | 2 | 0.8 |
| **boss Signature** | **ring** | **3.8** | **1.05** | **31.64** | **3** | **1.2** |

Main-path strike (`Main3D._strike_contains`) annulus asserted
directly: safe centre safe, annulus struck, outside safe. Arena
integration asserted: ring decal live, duration 1.05, tokens ≤3
throughout, fires into recovery.

### Q-9 Signature sheet (Remnant, placeholder-readable form)

Was: no Signature attack existed (boss max telegraph 0.8 s, spec
band 1.05 s unbuilt). Now implemented, maker only:

- **Trigger:** once per phase-3 entry (armed on transition, retries
  if interrupted before recovery; revive/leash reset clears it).
- **Shape:** ring, outer r=3.8 m, inner safe centre r=2.09 m
  (ratio 0.55) — only ring telegraph in the game; drawn annulus =
  struck annulus on both paths (arena decal ArrayMesh annulus;
  main `TelegraphMarker3D` RING). Diameter 7.6 m, largest extent
  and area (31.64 m²) of any telegraph.
- **Timing:** 1.05 s windup (sole band above heavy 0.85; floor 0.45
  untouched), token cost 3 (alone under ≤3 cap), damage 30,
  cooldown 2.6 s, authored recovery 1.2 s (punish window).
- **Colour:** deep magenta-red fill + white rim (rim 0.22 m);
  grayscale rim luminance 1.000 vs normal red rim 0.450
  (separation 0.55) — measured headless. Phone-size readability
  itself **NOT RUN** (needs device/Neonyne look).
- **Pose:** no unique boss pose exists — sprite phase art is
  single-direction recorded-only. **FAIL leg.**
- **Sound:** no unique Signature cue asset; main path reuses boss
  telegraph slam/sweep verbs. **FAIL leg**; listening NOT RUN.
- Files: `remnant_dummy.gd` (params/arming), `telegraph_decal.gd`
  (ring), `arena.gd` (ring centre/recovery), `main_3d.gd` (ring
  strike/spawn/snapshot), `telegraph_marker_3d.gd` +
  `vfx_manager.gd` (signature colours).

**G11 verdict: NOT PASS.** Blockers: unique pose + unique sound cue
missing, phone-size/grayscale readability on device NOT RUN, formal
D4 ruling owed, corpus candidate (12 ≠ 44-case record), independent
QC (Q-9 exit requires it before G1A-P), frozen-tree rerun.

## Owed / next

- Independent QC of all cycle11 code + corpus + this enumeration.
- Studio/coordinator: D4 formal ruling; S-10 autosave/manual ruling;
  S-12 repair/reset scope (build or amend checklist by name).
- Art/audio: Signature pose + unique cue (candidate only; Neonyne
  look/listening verdicts NOT RUN).
- Frozen-tree full suite + route rerun; device legs unchanged NOT RUN.
- Integrator: GATE-MAP/roadmap/CURRENT sync for G5 S-13 fix, Q-9
  Signature existence, corpus seeding (not edited by this lane).
