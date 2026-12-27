# Eclipsia — Improvement Backlog

> Created 2026-12-27 under §10 of the canonical master directive
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript).
> Companion docs: `IMPROVEMENT_LOG.md`, `RESEARCH_LIBRARY.md`,
> `TECHNICAL_DEBT.md`, `KNOWN_ISSUES.md` (same folder). Roadmap and
> acceptance queue remain in handoff
> `docs/06_ROADMAP_AND_ACCEPTANCE.md` — this backlog does not renumber
> or replace that queue; it tracks improvement work by master §16
> priority order. Story/design facts: `~/workspace/ruinlight-design/gdd-canon.md`
> wins on conflict (incl. canon §32 shard-identity law over master §7
> generalities).
>
> **Priority order (master §16):** 1 Foundation > 2 Core gameplay >
> 3 World construction > 4 Chapter 1 > 5 Polish. Critical defects
> elsewhere may take precedence.
>
> **Honesty labels:** every validation claim is `PASS` / `FAIL` /
> `NOT RUN` / `BLOCKED`. Never claim a test, visual check, or device
> check passed unless it actually ran. Internal screenshot capture in
> the real Blazium renderer is mandatory for visual work; screenshots
> go to Neonyne only when Neonyne asks. GitHub push/PR/merge/release/
> APK upload needs explicit Neonyne approval every time. Makers never
> self-QC code/proof claims; for art, Neonyne 2026-12-27 ("No need
> for qc for art") retired the independent art-QC / asset-final gate
> — candidate art passing maker quality/consistency/cut/fringe
> checks is usable/production-usable, Neonyne identity/look verdict
> still wins. Playthrough/device/listening/publish gates unchanged.
>
> **Seeded state (2026-12-27, truthful baseline — not progress):**
> Gate 1A 0/2, Chapter 1 not ready, device and visual validation
> `NOT RUN`.
>
> **Art pause update (Neonyne, 2026-12-27):** art production paused
> until style fixed; Chapter 1 continues WITHOUT ART (no
> placeholders/art assets/images). 494 placeholder files reported
> deleted (relayed count). `_draw_placeholder_body` fallbacks in
> `scripts/elyra.gd` / `scripts/corrupted_remnant.gd` remain until
> final sprites — `BLOCKED`-by-art-pause, do not delete. Former
> strictly-final 10 HD props demoted for style mismatch;
> strictly-final treated as 0 pending independent re-QC (not a
> re-QC verdict by this doc). Current baseline 2026-12-27
> (QC-reproduced; supersedes stale Scope-D 107-test `FAIL`):
> import `PASS`, Autowork 163 tests / 3956 passing / 0 failing
> asserts, `scripts/autotest.gd` 32/32 checks `PASS`,
> BUILT/DEVICE `NOT RUN`; shipped-set residency 21.91 MiB RGBA /
> 75 textures (raised by separate authorized benchmark-art team). Benchmark gates:
> `BLOCKED` pending merge-team sync (see B-14).

## Backlog

| ID | Priority | Item | Known state / evidence | Next step | Validation required |
|---|---|---|---|---|---|
| B-01 | 1 Foundation | Earn Gate 1A (Greybox → Production) | Gate 1A 0/2; Chapter 1 not ready. No gate claimed passed. | Work the roadmap queue in doc 06 in order; do not build later chapters ahead of Chapter 1. | Gate criteria in doc 06 + independent QC; visual capture in real renderer; device proof before any "ready" claim. Currently `NOT RUN` / not passed. |
| B-02 | 1 Foundation | Repeatable validation pipeline (import, parse, Autowork tests, smoke, runtime errors, rendered capture, Android export) | Device validation `NOT RUN`; visual validation `NOT RUN`. Current baseline 2026-12-27 recorded in header above (Autowork 163/3956/0, autotest 32/32, import `PASS`, QC-reproduced). A headless import is not proof of rendering; desktop is not proof of Android. | Record command + environment + result (`PASS`/`FAIL`/`NOT RUN`/`BLOCKED`) for each rung actually run; leave unrun rungs `NOT RUN`. | Each rung evidenced separately; physical-device result named as such (POCO X6 Pro is a test device, not the supported-hardware limit). |
| B-03 | 1 Foundation | Evaluate/adopt native Blazium systems not yet in the slice: TileMapLayer, particles, 2D lights, shaders, streaming | TileMapLayer ADOPTED 2026-12-27 (ground maker): West/Briarford isometric TileMapLayer+TileSet live in Main (ground 1456 cells, overlay 267, 16 materials, top share 15%); particles/lights/shaders in Briarford scripts (candidate); streaming decision logic in `scripts/world/resource_streaming.gd` but unwired/logic-only — not a game system, Q-12 `FAIL` (KI-13). Streaming is a core design system for the open world, not an optional extra. | Verify actual Blazium 0.9.149 APIs first; prototype the smallest bounded use; adopt only where it fits project + version. Do not assume Godot docs/plugins are compatible untested. | Prototype evidence + tests + rendered capture + Android cost check before adoption. |
| B-04 | 1 Foundation | Extract responsibilities from `scripts/main.gd` incrementally | `main.gd` 1551 lines at PERF/DOCS check 2026-12-27 (brief said ~974 — tree moved; Combat/Writer editing concurrently, so plan only, no extraction this pass). Sections: save/dialogue/HUD wiring (~240-578), world construction (~579-921), runtime/telegraph pool/combat mediation (~922-1082), sanctuary/quest interact (~1083-1335), ground `_draw` (~1336-1474), greybox check (~1475-end). | Extraction order after tree freezes, one bounded slice per ticket, behaviour-preserving: (1) dead polygon ground helpers/`_draw` road/arena/pools/borders once integrator confirms TileMapLayer replaces them; (2) greybox check to `tools/`/test script; (3) sanctuary+second-bowl interact coordinator; (4) dialogue/save wiring coordinator; (5) world-construction builder. Combat mediation last (collides with Combat lead). No massive rewrite. | Autowork+autotest before/after each slice on frozen tree; independent review. Currently `NOT RUN`. |
| B-05 | 2 Core gameplay | Fix Dawnbrand unlock timing | FIXED candidate 2026-12-27 (KI-05): locked by default, sanctuary-resonance unlock; autotest dawnbrand locked/unlocked checks `PASS` in scope-D baseline. Independent QC pending. | Independent QC, then close. | Automated test `PASS` (recorded); in-game/QC `NOT RUN`. |
| B-06 | 2 Core gameplay | Shard 12-pool canon-decision legitimacy (Neonyne gate) | Canon §32.7 (line 3225) states exactly 12 (4L/5M/3S), recorded 2026-12-27 explicitly matching `scripts/shard_forms.gd` `SHARD_COUNT = 12`, which cited §32 — circular citation, agent-recorded provenance, no Neonyne approval shown; `shard_forms.gd` disavows 12 as a Neonyne canon decision. §32 identity law stands (flying white shards visibly assembling, never solid/conventional, no hilt, freeze-frame countable-shards test; forms Dual Blades / Sword / Scythe, 3 skills + ultimate enhancing the form). | **Neonyne gate:** Neonyne confirms/changes 12 as a canon decision; until then cite 12 as implementation truth only. Canon not agent-edited to settle this. | Neonyne decision recorded; freeze-frame countable-shards check in real renderer (internal capture); independent QC. Visual currently `NOT RUN`. |
| B-07 | 2 Core gameplay / 4 Chapter 1 | Chapter 1 story wiring — independent QC/playthrough | FIXED candidate 2026-12-27 (KI-03/KI-04): all 15 main sequences have gated call sites in `scripts/main.gd`, `flag_first_meal_done` set on `ch1_briarford` finish (west opens only after it, legacy-save soft-lock fixed candidate); autotest meal/west-open + call-site checks `PASS`. Independent QC + playthrough pending — not closed. | Independent QC + smoke/playthrough of each beat; dialogue is text only, Chapter 1 dialogue only until later chapters are authorised. | Playthrough/smoke test of each beat + flag state assertions, independently QC'd. Currently candidate only. |
| B-08 | 3 World | World/ground construction quality (macro/medium/micro, organic transitions, terrain-integrated roads, object–ground contact) | TileMapLayer ground integrated 2026-12-27 as production CANDIDATE (not final): noise material fields, wobbled zone seams, Catmull-Rom road + worn ecotone, plaza/sanctuary/arena ellipses, corruption pools with ash ecotone, 73 grass tufts, foot-box props/houses, barrier. Defects: visible diamond lattice, whole-diamond transitions, flat polygon houses, road value close to battlefield stone. Strictly-final now 0 pending re-QC (KI-09); ground art work `BLOCKED`-by-art-pause (KI-11) — code/layout only this phase. | Design spatial identity, focal point, circulation and transitions before placing assets; never prefabricated assets on a flat grid; decorations do not count as fixing ground. | Capture inspection PASS (internal, 6 anchors + before/after spawn, `~/workspace/your_files/blazium-cycle-ground/`); world-check/greybox/autotest/Autowork PASS; walk-test/device/independent QC `NOT RUN` — no final claim. |
| B-09 | 4 Chapter 1 | Finish Chapter 1 fully (western region, main quest, cast/dialogue, encounters) before later chapters | Chapter 1 not ready; Gate 1A 0/2. | Complete Chapter 1 to good quality WITHOUT ART this phase (art paused, KI-11): code/story/tests only, no placeholders/art assets; final art after Neonyne lifts the pause. | Gate + independent QC + playtest + device proof; only then tell Neonyne Chapter 1 is truly ready. |
| B-10 | 5 Polish | Promote candidate assets to final via independent QC only — **SUPERSEDED / CLOSED 2026-12-27** | **No QC for art (Neonyne, 2026-12-27, "No need for qc for art"):** art does not wait for an independent art-QC verdict to be used/promoted; candidate art that passes maker quality/consistency/cut/fringe checks is **usable / production-usable**. Neonyne's identity/look verdict still wins and can reject/reopen any asset. This supersedes the independent art-QC / strictly-final art gate for **art only**; code review, playthrough, device and listening proof gates, and publish/send/spend, canon/identity and resume-after-stop gates, remain unchanged. Gate 1A still 0/2, Chapter 1 not ready. Current Chapter 1 manifest art promoted to `usable` 2026-12-27. Historical: former strictly-final 10 HD props demoted for style mismatch, strictly-final = 0 pending independent re-QC (no longer a gate). | None for art QC. Maker checks on new art; Neonyne identity/look verdict can reject/reopen. Listening/device verdicts still owed where relevant (audio/device, not art QC). | No art-QC verdict required. Gate 1A still 0/2; playthrough/device/listening/publish gates remain. |
| B-11 | Cross-cutting | Close doc-alignment defects D1 / D7 / D8 / D14 | Writer/doc alignment defects D1, D7, D8, D14 are open at seeding (see `KNOWN_ISSUES.md`). | Fix each at its source doc/code, then re-check alignment; do not paper over with a new duplicate doc. | Alignment re-check recorded in `IMPROVEMENT_LOG.md`. |

| B-12 | 1 Foundation / 5 Polish | Asset-making optimization (atlas/SpriteFrames/import/dedupe/naming/catalog) | Research+validator done 2026-12-27: `docs/ASSET_OPTIMIZATION.md`, `tools/asset_validator.py` (mutation self-test PASS), catalog 234 assets/150 used/84 unused/3 dupe groups/5 FAIL/118 WARN. Asset-touching steps `BLOCKED`-by-art-pause (KI-11); catalog numbers pre-date the reported 494 placeholder deletions and need a recount after the pause. | After art pause lifts: recount catalog, delete portrait dupes, rename dash sheets, atlas-pack cast/VFX/UI, split dash 2048x3072, HD palette decision, wire/delete unused. | Validator PASS + headless import + internal capture + independent QC; device NOT RUN. Currently `BLOCKED`. |

| B-13 | 1 Foundation / 2 Core gameplay | Autowork NPC-prompt failure — QC on frozen tree | FIXED candidate 2026-12-27 (KI-12): test-context bug (`meet_nia_maren` correctly gated on `flag_ch1_first_fight_done`); current Autowork 163 tests / 3956 passing / 0 failing, autotest 32/32, import `PASS` (QC-reproduced; stale 107-test `FAIL` superseded). Counts point-in-time on parallel-edited tree. | Independent QC rerun on a frozen tree, then close. | Frozen-tree Autowork green + proof ladder recorded; device `NOT RUN`. |
| B-14 | Cross-cutting | Benchmark gates (≥3 reference games for substantial work) | `BLOCKED` pending merge-team sync of benchmark/PR material (relayed 2026-12-27; contents not verified by scope D). `RESEARCH_LIBRARY.md` entries remain TO STUDY — no findings claimed. | After merge lands: record studies once per RESEARCH_LIBRARY no-duplication rule, then gate substantial work on them. | Dated study entries with sources/evidence; until then `BLOCKED`, not `PASS`. |
| B-15 | 5 Polish | Replace code placeholder-body fallbacks with final sprites | `BLOCKED`-by-art-pause (KI-11): `_draw_placeholder_body` in `scripts/elyra.gd:516`, `scripts/corrupted_remnant.gd:445`; kept deliberately, do not delete fallbacks before final sprites exist. | After Neonyne lifts art pause: final sprites in consistent style, remove fallbacks, independent QC. | Rendered capture + independent QC + device proof; currently `BLOCKED` / `NOT RUN`. |

| B-16 | 1 Foundation | No-duplicate / hash-check gate before creating any asset | Catalog `~/workspace/your_files/asset-catalog/` (259 project files, 192 used/67 unused at catalog time; 1403 duplicate groups across packs incl. cycle evidence) + `docs/ASSET_OPTIMIZATION.md` rule 1 (same SHA-256 twice in `assets/` = FAIL) + `tools/asset_validator.py --hash-check/--dedupe` (self-test mutation `PASS` 2026-12-27). Asset creation itself `BLOCKED`-by-art-pause. | Standing rule (text only this pass, no deletions): before creating/copying any asset, run `python3 tools/asset_validator.py --hash-check <file...>`; FAIL = reuse canonical file, never copy. Candidate→integrated = move, not copy. Regenerate catalog per asset ticket. | Validator hash-check exit 0 recorded in ticket; duplicate in `assets/` = FAIL. |

## Rules for this backlog

- Add items with evidence, not vibes: what was observed, where, and
  what validation would prove a fix.
- Move completed items to `IMPROVEMENT_LOG.md` with their validation
  results; do not delete the record of failed/rejected attempts.
- Do not repeatedly re-report the same problem as new; update the
  existing item.
- Research-driven items cite `RESEARCH_LIBRARY.md`; a to-study entry
  is not a finding and does not justify implementation by itself.
