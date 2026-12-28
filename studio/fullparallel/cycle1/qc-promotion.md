# Lane 7 — Independent QC: candidate→final promotion contract + claim audit (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Verifier made none of this. Read-only audit; no gate/final status upgraded.
Sources: studio CURRENT/LEDGER/GATE-MAP/04/07, Playbooks 39 §19, 41 §11–12,
58 §11A, 27 (proof ladder). State: Ch1 NOT ready, Gate 1A 0/2
(G1A-G 0/11, G1A-P 0/7), strictly-final art 0, device/playtest/listening NOT RUN.

## 1. Promotion contract (all classes)

Vocabulary: `spike → candidate → production (usable) → final`.
Nothing reaches production/final on maker word alone (39 §19.1, 04 §5, §8).

Common spine — every promotion requires ALL of:
1. **Spec first**: ticket with design-doc pointer (canon §/Playbook §),
   requirement IDs R1..Rn each mapped to a test/capture/evidence line,
   touch/don't-touch map, lane label (Vibe Spike vs Studio Production).
2. **Reuse/duplicate check** stated ("exists / gap") before building.
3. **Frozen tree**: verdict names tree identity (file-hash manifest — project
   is not a git checkout, so hash manifest is the identity), Blazium 0.9.149,
   exact commands. Count drift or shared-surface edits during proof
   invalidate the verdict; rerun, never argue. PASS expires when tree changes.
4. **Proof ladder, rung by rung** (04 §4): import → parse/static → Autowork →
   smoke → scene/world checks → real-renderer capture inspection → agent
   playthrough → fresh-player playtest → BUILT (export read-back) → DEVICE
   (named phone) → Neonyne verdict. No rung implies the next; headless ≠
   pixels/audio/touch; editor/emulator ≠ device; agent ≠ fresh player ≠ Neonyne.
5. **Senses packet** per gameplay ticket (39 §19.2): deterministic input
   replay/walked route, real Blazium capture contact sheet, state/flag dump,
   draw calls/primitives/frame time, log scan (any SCRIPT ERROR = FAIL even
   at exit 0), PASS/FAIL/NOT RUN summary. NOTE: packet machinery is not built
   yet (LEDGER §3) — until it exists, packet assembled by hand or rung = NOT RUN.
6. **Independent QC** for code/proof: oracle written from ticket+canon before
   reading maker code; try to break it (boundary, legacy save, death mid-quest,
   form-switch mid-skill, dialogue re-entry); tests checked (removing core
   logic must turn them red); QC files bugs, never fixes while testing.
   Core systems (save/quest/combat/streaming/dialogue): acceptance tests
   reviewer-written/approved; makers never weaken tests/goldens.
7. **CHANGELOG line** same change (07 §3): date · ticket · system ·
   before → after · proof PASS/FAIL/NOT RUN · rollback. No line = QC FAIL.
8. **Named rollback**: prior hash/manifest + exact revert step, verified
   reference-safe before any delete. Canon/unique source never deleted
   unless Neonyne names it.
9. **NOT RUN honesty**: dated, owned, aged (04 §4); gate NOT RUN >1 cycle or
   any >3 cycles escalates to cut/re-scope/Neonyne packet. NOT RUN on a
   required rung = promotion blocked, however green the rest.
10. **Neonyne gates** (04 §2, each go covers that action only): publish/send/
    APK, every GitHub push/PR/merge/release, spend/signup, canon/identity/
    look, listening verdict, device verdict, resume-after-stop.

### Per class

**A. Code system** (combat/save/quest/streaming/dialogue/UI logic)
- candidate→production: spine 1–9 + canon oracles pinned in tests (shards
  assemble, never solid weapon; 3 skills + ultimate/form; ult self-damage
  floor; telegraph ≥0.45 s; ≤6 enemies/≤3 telegraphs; unlock order;
  sanctuary respawn; save round-trip + legacy path) + walked route in real
  game (docs/model-count never closes a gameplay ticket, 07 §2).
- production→final: + fresh-player playtest rung + BUILT read-back + DEVICE
  rung on named phone + relevant Neonyne verdict (device/listening).
- Neonyne gate: only if canon/identity behaviour changes, or publish/device
  verdict claimed. Internal otherwise.

**B. Town / level** (Briarford etc.)
- candidate→production: spine + spatial identity designed before placement
  (focal point, circulation, transitions, ground contact — decoration ≠
  ground fix) + collision/camera walk-test every prop, all directions,
  seams (G3) + route walk no-teleport + occlusion/roof checks + worst-view
  budgets (culled draws ≤180, residency ≤64 target/80 hard) measured by
  perf role, verified by QC + real-renderer captures at gameplay camera,
  phone aspect, day/night where in scope.
- production→final: + placeholder-zero inventory (G9/G1A-P1) + fresh-player
  marker-off navigation (G2, POI p90 ≤45 s) + device rung + Neonyne look
  verdict for whole-area identity.
- Neonyne gate: whole-area look/identity; device verdict for final.

**C. Elyra MC** (identity-bearing)
- candidate→production (usable): maker conformance vs approved identity
  (hood off, short white bob, red eyes/gems, gold halo+ear units, black
  cloak purple scarf/lining only, skin hands full health (historical cycle-1 wording, superseded 2026-12-28 by black cloth gloves with gold trim kept, LEDGER D15) / robotic when
  damaged, 12 white shards separate — count itself is implementation truth,
  KI-06, not Neonyne canon) + 41 Layers A/B/C (source/GLB/import audits,
  budgets, naming, pivot/scale/facing, no banned extensions) independently
  re-run as proof claim + in-engine capture beside cast line-up, light+dark
  bg, gameplay zoom. NO art-QC gate (58 §11A): maker checks + Neonyne verdict.
- production→final: + Neonyne identity/look pick (LEDGER D3) — final for
  Elyra means look-approved, never QC-approved — + integrated as in-game
  body with animation/combat code QC'd (class A/E) + device readability.
- Neonyne gate: YES, mandatory — candidate pick + look verdict. No final
  without it; Neonyne may reject/reopen any time.

**D. Environment model** (props/buildings/kits)
- candidate→production: 41 G0–G6: brief/budget/pivot/density/collision/LOD
  decided; maker checklist 12.1; Layers A/B/C rerun independently (proof
  claim); capture day/night/phone aspect + line-up vs gold standard;
  collision walked; scene-budget counters; manifest row with actuals +
  provenance/licence. Batch rule: per-asset gates, one green ≠ batch green.
- production→final: + shipped-set listing, placeholder-zero, worst-view
  device proof on frozen tree (41 §12.4), Neonyne look verdict where
  identity/appeal in question. Optimisation changing look needs maker +
  Neonyne where identity affected.
- Neonyne gate: look only where identity-bearing; otherwise internal.

**E. Animation**
- candidate→production: clip inventory vs spec (idle/walk/dash/combat…),
  loop flags/lengths asserted in import walk (41 §8.3), deformation review
  captures (real renderer, gameplay camera), root-motion/feet-slide and
  transition checks, shard-assembly readability freeze-frames; code that
  triggers/blends anim is class A (independent QC). Maker conformance for
  look; no art-QC gate.
- production→final: + in-game integration on frozen tree + fresh-player/
  device readability (telegraph timing on phone) + Neonyne look verdict
  for Elyra/cast identity motion.
- Neonyne gate: Elyra/cast identity motion; device verdict for final.

## 2. Claim audit vs disk (2026-12-28, this lane)

| Claim | Evidence on disk | Verdict |
|---|---|---|
| Cycle6 QC: Autowork 296/11,124/0; draws plaza 164/spawn 61/ford 30/alba 141 vs 180; residency 74.9 MiB (≤80 hard, >64 target); playthrough 25/25 teleports | CURRENT, LEDGER, GATE1A-AUDIT, CHANGELOG, KNOWN_ISSUES KI-02 all agree; `.qc/cycle6/` captures exist (3 png). No primary run log/tree hash retained | PASS as recorded history; NOT current proof (tree moved, no frozen identity) — stale for gate use |
| Cycle7 maker: route no-teleport PASS; 37.15 MiB; 291/11,054; worst culled 82 draws | Primary log `Eclipsia-Godot/docs/IMPROVEMENT_LOG.md` ~L511–522 with method detail (real Input+move_and_slide, max step 0.397 m, dialogue/boss programmatic, HP topped); `.qc/cycle7/` captures exist | Maker claim verified as logged; independent QC NOT RUN — numbers unverified, 296→291 suite drift unexplained (TRUTH-01 owed) |
| Elyra v10 candidates | `your_files/vroid-elyra-base/elyra_v10_{dialogue 11.6MB,gameplay 9.6MB}.glb`, blends, previews, contact sheet, README §v10: dialogue 100,642 tris, gameplay decimated (count unstated), shape defects declared, import/device/look NOT RUN | PASS files exist as candidate; FAIL any final/integrated reading — look verdict + import + budget count NOT RUN |
| Town captures | `briarford_town_whole.png` (1.17MB), `_plaza.png`, `briarford_occlusion_proof.png` on disk; audit: 127 placements, candidate only | PASS exist; candidate only, Neonyne look NOT RUN |
| BUILT/APK, device, listening, playtest | No .apk in project root; all docs agree NOT RUN; Q-13 BLOCKED | NOT RUN / BLOCKED — correctly reported, not upgraded |
| Senses packets / state.json / JSONL trace | LEDGER §3: described, not built | FAIL if claimed as machinery; proposal only |

Flags: (a) cycle6 numbers are second-hand (docs citing docs, primary log not
retained) — future QC must retain log + hash manifest; (b) 74.9→37.15 MiB and
164→82 draws are maker-logged improvements on a moving tree, not QC'd;
(c) residency method changed in cycle7 (now counts GLB uri textures) — 74.9
vs 37.15 not like-for-like until rerun under one method on frozen tree.

## 3. Cycle1 lanes — QC checklist + status at audit time

Outputs present now: `fullparallel/cycle1/route01-playthrough-before.log`
(engine banner only, 162 B — incomplete/truncated evidence, FAIL as proof);
`your_files/elyra-merged-cycle1/` = `build_merged.py` only, no model output
yet; `your_files/elyra-anim-cycle1/elyra_anim_cycle1.blend` is byte-identical
to `vroid-elyra-base/elyra_v10_gameplay.blend` (SHA-256 a782de10…c51, same
6,529,575 B) — a copy, no new animation evidence yet. Nothing QC-passable yet;
run checklist on landing, on frozen tree, maker ≠ checker:

- **truth**: frozen hash manifest named; Autowork rerun resolves 296-vs-291
  (which tests added/removed, why); exit-leak count; SCRIPT ERROR scan;
  counts with denominators; CHANGELOG line; rollback named.
- **perf**: one residency method, stated; worst-view culled draws/primitives
  per named view vs 180; residency vs 64/80; duplicate-waste figure;
  capture inspected; device rung stays NOT RUN (no laundering).
- **route**: no-teleport walk, max step, stuck escapes counted; dialogue/
  boss programmatic + HP topping declared; state/flag dump; before/after
  logs complete (banner-only log = FAIL); fresh-player rung NOT RUN named.
- **elyra-merge**: output GLB exists + hash; tri counts (dialogue/gameplay)
  vs budget; 12 shards separate; Layers A/B/C rerun; import in Blazium;
  captures light/dark + line-up; identity checklist vs §C; Neonyne pick
  packet prepared, verdict NOT RUN until Neonyne gives it.
- **anim**: diff vs v10 source proven (identical file = no delivery);
  clip list/loop/length; deformation + transition captures; in-engine
  trigger code QC'd separately; look verdict NOT RUN.
- **ui**: HUD fits phone aspect/safe area, no touch overlap in capture;
  touch-layout law unchanged or escalated; mouse ≠ touch — touch rung
  NOT RUN until device; listening NOT RUN.

## 4. What blocks final today (per class)
Code: frozen rerun + fresh-player + BUILT + device. Town: G2/G3/G9 matrix,
placeholder inventory, device, look verdict. Elyra: Neonyne pick (D3),
import/budget proof, integration. Env models: per-asset 41 gates + shipped
set + device worst-view. Animation: actual new clips + deformation/in-engine
proof. All: Gate 1A 0/2 stands; nothing promoted by this report.
