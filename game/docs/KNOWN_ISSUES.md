# Eclipsia — Known Issues

> Created 2026-12-27 under §10 of the canonical master directive
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript).
> Companion docs: `IMPROVEMENT_BACKLOG.md`, `IMPROVEMENT_LOG.md`,
> `RESEARCH_LIBRARY.md`, `TECHNICAL_DEBT.md` (same folder).
> Story/design facts: `~/workspace/ruinlight-design/gdd-canon.md`
> wins on conflict (incl. canon §32 shard-identity law).
>
> Seeded truthfully from known state at 2026-12-27. An issue stays
> listed until a fix is validated; validation is `PASS` / `FAIL` /
> `NOT RUN` / `BLOCKED` and unrun checks are never upgraded by
> optimism. Internal screenshot capture in the real Blazium
> renderer is mandatory for visual work; screenshots go to Neonyne
> only when Neonyne asks.
>
> **Art pause (Neonyne, 2026-12-27):** art production is paused until
> the style is fixed. No placeholders / art assets / images are to be
> made in this phase; Chapter 1 work continues WITHOUT ART (code,
> tests, docs). 494 placeholder files were reported deleted by the
> studio (relayed count, not re-counted here). Code-drawn
> `_draw_placeholder_body` fallbacks remain in `scripts/elyra.gd` and
> `scripts/corrupted_remnant.gd` until final sprites exist —
> `BLOCKED`-by-art-pause, do not delete the fallbacks. The former
> strictly-final 10 HD props are demoted for style mismatch;
> strictly-final is treated as **0 pending independent re-QC** in a
> consistent style (this doc does not itself re-QC them; makers never
> self-QC). Gate 1A 0/2, Chapter 1 not ready, device `NOT RUN`.

## Open issues

| ID | Issue | Known state | Impact | Fix / validation needed |
|---|---|---|---|---|
| KI-01 | Gate 1A not passed | Gate 1A 0/2. Chapter 1 is **not ready** and must not be reported ready on internal checks alone. | Chapter 1 cannot be called done; later chapters must not be built ahead of it. | Earn both gate halves per roadmap doc 06 + independent QC + playtest + device proof (backlog B-01/B-09). |
| KI-02 | Device and visual validation missing | Device validation `NOT RUN`; visual validation `NOT RUN` at seeding and still `NOT RUN` for art (art paused, see KI-11). Current baseline 2026-12-27 (QC-reproduced; supersedes the stale Scope-D 107-test `FAIL` baseline): import `PASS`, Autowork 163 tests / 3956 passing / 0 failing asserts, `scripts/autotest.gd` harness 32/32 checks `PASS`; BUILT `NOT RUN`, DEVICE `NOT RUN`. Desktop/headless results are not Android or rendered proof. | Rendering, touch, UI scaling, performance and thermal behaviour on Android are unproven. | Run and record each rung separately; name physical-device results as such (backlog B-02). |
| KI-03 | Only `ch1_wake` story beat wired | FIXED candidate 2026-12-27 (integrator, NO-ART cycle): all 15 main sequences have literal gated call sites in `scripts/main.gd` (autotest `main_dialogue_call_sites_15` `PASS`, dialogue-trigger coverage tests `PASS`); meal/west-open + Second Bowl checks `PASS`. Independent QC + playthrough pending — not closed (maker/integrator ≠ QC). Gate 1A 0/2, Chapter 1 not ready, device `NOT RUN`. | Chapter 1 story cannot play through as authored (until QC/playthrough proves it). | Independent QC + smoke/playthrough checks, then close (backlog B-07). |
| KI-04 | `flag_first_meal_done` never set | FIXED candidate 2026-12-27 (integrator, NO-ART cycle): flag set on `ch1_briarford` finish (sets_on_finish + Second Bowl hook), west opens only after it; autotest `meal_skip_retry_not_seen` / `west_open_not_on_boss` / `west_open_after_meal` `PASS`. Legacy-save soft-lock also fixed candidate: meal-done-but-west-shut saves open the west on load in `_load_save_at_start` (coverage test pins exactly two meal-gated west-open sets). Independent QC pending — not closed. | Any beat gated on the first meal can soft-lock or never trigger (until QC proves set/consume + legacy load). | Independent QC of set/consume + legacy-save load, then close (backlog B-07). |
| KI-05 | Dawnbrand unlocked from spawn | FIXED candidate 2026-12-27: locked by default in ShardForms, unlocked only by sanctuary resonance (Main wiring + save flag); autotest dawnbrand_locked_before_resonance / dawnbrand_unlocked_after_resonance PASS. Independent QC pending. | Progression beat and teaching order were bypassed. | Independent QC, then close (backlog B-05). |
| KI-06 | Shard 12-pool canon-decision legitimacy (Neonyne gate) | Canon `gdd-canon.md` §32.7 (line 3225) DOES state exactly 12 shards (4 large / 5 medium / 3 small), recorded 2026-12-27 explicitly "matching the implementation `scripts/shard_forms.gd` `SHARD_COUNT = 12`, which cites this section" — a circular citation: canon cites the code, the code cited canon. Provenance is agent-recorded; no Neonyne approval of the number 12 is shown. `scripts/shard_forms.gd` itself disavows it ("implementation choice, NOT a Neonyne canon decision… Do not cite §32 for the number 12"). §32 shard-identity law itself stands (flying white shards visibly assembling, never solid/conventional, no hilt, freeze-frame countable-shards test). | Combat/art may be built on a shard count whose canon status rests on an agent-recorded circular citation, not a Neonyne decision. | **Neonyne gate:** Neonyne confirms or changes the 12-pool as a canon decision (canon not edited by agents to settle this); until then cite 12 as implementation truth only. Countable-shards freeze-frame check in real renderer (backlog B-06). Visual: `NOT RUN`. |
| KI-07 | Doc-alignment defects D1, D7, D8, D14 | Four named alignment defects open at seeding; detail lives with the writer/doc audit that labelled them and is not restated or invented here. | Agents may build from misaligned instructions. | Fix each at source and re-check alignment (backlog B-11). |
| KI-08 | Core native systems partly absent | TileMapLayer integrated 2026-12-27 (West ground, candidate); particles, 2D lights, shaders and streaming are not yet in the slice. Main's old polygon `_draw` ground + `_build_borders_and_props/_build_sanctuaries` helpers are dead code pending integrator cleanup (kept for parallel-edit safety). Ground defects: diamond lattice visible, whole-diamond transitions, flat polygon houses. | Ground/atmosphere/world-loading quality and performance are unproven; streaming is a core open-world system. | Verify Blazium 0.9.149 APIs, prototype bounded uses, measure Android cost (backlog B-03). |
| KI-09 | Nothing is strictly-final | Former strictly-final 10 HD props demoted 2026-12-27 for style mismatch (Neonyne direction relayed to studio); strictly-final treated as 0 pending independent re-QC in a consistent style. Everything else remains candidate until independent QC (makers never self-QC; identity/look choices are Neonyne's). This row records the demotion; it is not itself a re-QC verdict. | Candidate work mistaken for finished assets. | Independent QC per set with rendered evidence before any final claim (backlog B-10). |
| KI-10 | Spaces not yet refreshed from current packs | Board/Docs apply packs (`~/workspace/your_files/blazium-rework/board-update.md`, `docs-space-refresh.md`, `rules-summary.md`) were refreshed 2026-12-27 (master pointer, Blazium 0.9.149, Gate 1A 0/2, Chapter 1 not ready, strictly-final wording now superseded by KI-09 demotion) but **not applied** — Docs Space (`eclipsia-docs`), Studio Live (`eclipsia-studio-live`) and Final Assets (`ruinlight-final-assets`) may still show pre-master wording until the parent applies them. | Neonyne-facing surfaces can contradict doc 06/master directive. | Parent applies packs, then verifies Space copy against doc 06 STATE (Gate 1A 0/2, strictly-final 0 pending re-QC per KI-09, art paused per KI-11, Q-10–Q-14 statuses); close this row only after that check. |

| KI-11 | Art paused; placeholder fallbacks remain in code | `BLOCKED`-by-art-pause (Neonyne, 2026-12-27): art paused until style fixed; no placeholders/art assets/images this phase; 494 placeholder files reported deleted (relayed count). `_draw_placeholder_body` fallbacks remain in `scripts/elyra.gd:516` and `scripts/corrupted_remnant.gd:445` until final sprites exist — kept deliberately, do not delete. | Characters/enemies render via code-drawn fallback bodies; visual quality/final-asset claims impossible this phase. | Neonyne lifts art pause with fixed style direction; then final sprites replace fallbacks + independent QC (backlog B-10/B-15). |
| KI-12 | Autowork red: NPC prompt test (code, not art) | FIXED candidate 2026-12-27 (integrator, NO-ART cycle): root cause was the test, not the code — `meet_nia_maren`/`ch1_found` correctly requires `flag_ch1_first_fight_done` (triggers_ch1.json), but `test_cast_catalog.gd` called `try_interact({})`; test now asserts near-but-gated does not fire, then fires with `{"flags": {"flag_ch1_first_fight_done": true}}`. Integrator rerun: Autowork 163 tests, 3956 passing / 0 failing asserts; autotest 32/32 `PASS`; import `PASS`. Independent QC pending — not closed; counts are point-in-time on a parallel-edited tree. | Proof ladder was `FAIL` on a test-context bug; NPC gating now pinned, QC still owed. | Independent QC rerun on a frozen tree, then close (backlog B-13). |

| KI-13 | Proof taken on moving tree; streaming core not shipped; PR #9/#10 not in local docs | PERF/DOCS rerun 2026-12-27: 4 files changed during the 39s ladder (`scripts/dialogue.gd`, `scripts/quest_second_bowl.gd`, `scripts/save_game.gd`, `scripts/ui/dialogue_trigger_registry.gd` — parallel Combat/Writer), so results are point-in-time, not frozen-tree proof; BUILT therefore `NOT RUN` (existing debug APK 44,482,650 B, 2026-12-27 06:07 UTC, predates current tree = stale). Q-12: streaming decision logic now lives in `scripts/world/resource_streaming.gd` (pure logic only — no ResourceLoader, no nodes; threaded adapter still export-excluded `tools/resource_streamer.gd`), but nothing in the game references/wires it — unwired/logic-only, so streaming is still absent as a game system and Q-12 `FAIL` stands. Q-11 shipped-set residency now 21.91 MiB RGBA (75 shipped textures; raised from 14.91 MiB/73 by benchmark art from a separate authorized team) vs 64 target/80 hard `PASS` in residency audit, but all-assets 145.36 MiB and in-memory/device PSS `NOT RUN` — audit pass is not device residency proof. Q-13 floor is DECIDED in roadmap (Helio G99-class); blocked on no device/run, not on decision. Q-14 Blazium corpus slice runs in Autowork; 44-case corpus pin stale (`dawnbrand` vs `dawnbrand_arc`, D4 sanctuary IDs). No `PR #9`/`PR #10` markers in local docs; art-bible files on disk date 2026-12-26 — merge/sync owned by another agent, not done here. Roadmap doc 06 and mirror byte-identical (SHA-256 `07ff4abe…f8b`, 107,006 B) at check. | Gate claims on unfrozen proof would be false; open-world streaming unproven. | Freeze tree, rerun full ladder incl. BUILT read-back; wire `scripts/world/resource_streaming.gd` into Main/the game + device seam proof; merge agent lands PR #9/#10 then re-check doc alignment (B-02/B-14). |

## Rules

- Add an issue when it is observed, with evidence and reproduction
  where possible; do not wait for a fix to record it.
- Close an issue only with the validation that proves the fix,
  recorded in `IMPROVEMENT_LOG.md`; keep the closed entry or a
  pointer to the log so regressions are recognisable.
- `BLOCKED` issues name the blocker and what unblocks them;
  blocked is not done and not skipped-over.
