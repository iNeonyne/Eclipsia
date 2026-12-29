# Cycle 3 Independent QC — Town / Characters / Environment / Integration / Stale

QC agent made none of these lanes; read-only on maker work (only this
report written). Maker scores not used; claims rerun/measured/inspected.
**Sendable = overall >=90 AND no measured axis FAIL (<80) AND no Blocker.**
All candidates only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0, nothing 100% done. User look/story/listening verdict,
device/FPS/touch/thermal, fresh-player playtest: **NOT RUN every lane.**

## Summary

| Lane | Cycle-2 QC | Cycle-3 overall | Sendable for verdict? |
|---|---:|---:|---|
| Town art (`cycle3-laneA`) | 78 (art axis 62) | **78** | **NO** — angle/value axes FAIL; direction question only |
| Characters x9 (`your_files/cycle3-characters`) | 72 | **82** | **NO** — palette/proportion axes FAIL; close, fix not full redo |
| Environment x14 (`your_files/cycle3-environment`) | 74 | **80** | **NO** — scale/ground-tile axes FAIL |
| Integration (story+combat in town) | story 88 / combat 90 | **93 function, visual axis FAIL** | **NO as visual packet; YES function/feel leg only** |
| Stale audit (`cycle3-stale`) | — | **91 audit quality** (repo state ~65) | **YES as audit report**; fixes owed, none done |

## Rerun by QC (exact reproduction)

- `blazium --headless --path arena-blazium --script
  res://tests/test_cycle3_integration.gd` → **34/34 PASS, exit 0**
  (guards/staging/choices, pocket mark/engage/loss/cleanse by live
  blade, gate crank→BFS open, boss quiet auto-enter, RED telegraph
  hp 88→76, blade boss kill, meal+readers ordered, Second Bowl
  unstaged-refusal→complete+table, rest, touch, A-114 idle no shards).
- Town selftest `-- --selftest` → **14/14 PASS, exit 0** (2040 cells,
  8 districts/10 houses, golden/loops/west BFS, collision, Y-sort).
- Full game suite `game/tools/run_blazium.sh autotest` (import
  enforced) → **746 tests / 46,220 passing asserts / 0 failing,
  exit 0**, Orphaned Objects 499 — identical to maker log; cycle-2
  baseline 55 failing asserts is genuinely cleared, not hidden.
- `validate_story.py` → PASS (27 seqs/rules, writers 28, readers 26;
  boss-gate hard-require pending note stands for `game/` data).
- Image census by QC (PIL) for town/characters/environment below.
- Containment: raw Cainos in `arena-blazium/local_assets/` correctly
  gitignored (`*` rule verified); private beside-Cainos proofs are in
  `~/workspace/your_files/` only, not in repo. No store-art Blocker
  this cycle. Working tree at QC: `story_world.gd` +
  `briarford_cainos_proof.gd` modified uncommitted,
  `cycle3-integration/` untracked — integration candidate is not yet
  in HEAD; do not claim it shipped.

## Town — 78, NOT sendable

Inspected `02_numbered_candidate_game_size.png` (1280x720) + private
beside-real-Cainos proof (local only, not reproduced here).

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Cycle-2 defect fixes (roof/wall/window/plaza/banner) | 88 | PASS | shingle roof+ridge+chimney distinct from plaster/timber wall, recessed 4-pane shuttered windows, dressed plaza (stalls/well/crates/lanterns), folded purple banner gold diamond — all read at game size |
| Palette exactness | 90 | PASS | QC census: native 427x240, 27 colours, 0 black/white/saturated-red/cyan, matches maker census exactly |
| Value/ground match vs Cainos | 72 | **FAIL** | L mean 85, p5 42/p95 128 vs Cainos grass L110 / stone L133; grass base `#72751B` only 3.4% of px (Cainos: 95% of green) — ground is dark plant greens `#6B6D17/#606215/#575112` (30%+), reads darker/browner/denser than Cainos flat grounds |
| Camera angle | 70 | **FAIL** | diagonal isometric read, huge roof plane; Cainos is high top-down. Maker PARTIAL confirmed, understated |
| Usability as town/tileset | — | NOT RUN | single painted scene, not tiles/autotile; no collision/Y-sort/districts, no character for scale, well interior reads green-filled |
| Beside-Cainos proof quality | 68 | **FAIL** | private proof: candidate full-frame, real Cainos crops tiny/cut off in a bottom strip with cropped caption — not a same-scale side-by-side; cannot judge fit from it |

Defects: Major T1 angle+value (owner A: re-render/repaint high
top-down, lift ground to Cainos base dominance); Major T2 proof
packet redo at matched scale with a 150px character. Pretty image,
wrong camera — sending it as "Cainos-fit town" would mislead.

## Characters x9 — 82, NOT sendable (close)

Measured all 9 + inspected numbered sheet (native 2x, 96/64/48px).

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Detail density / role silhouette | 90 | PASS | painterly shading now; innkeeper/merchant/guard/elder/smith/Remnant/husk/crawler all read at 96px; big step from cycle-2 flat 65 |
| Technical (alpha/orphans/fringe) | 95 | PASS | binary alpha all 9, 47–56 colours, 0 pure black, outline `#311512` dominant; QC census matches maker qc.json |
| Palette Cainos-fit | 74 | **FAIL** | not hex-locked (maker admits); innkeeper 1,783 saturated-red px, guard blue-grey armour `#565D60`, merchant teal `#3B4F4C` — blue-grey/teal neutrals clash Cainos warm neutrals; skin highlights p95 L192–221 far above Cainos accent ceiling |
| Proportion consistency | 76 | **FAIL** | ~4 heads adults vs Elyra ~3.5; innkeeper/child chibi vs guard/elder tall-anime on same sheet; Elyra reference rendered tiny, unusable for scale judgement; crawler side-profile vs all-front cast |
| Small-size readability | 78 | **FAIL** | cast OK at 64px; Remnant (L mean 52) / husk / crawler go near-silhouette at 48px |
| Directions/animation/integration | — | NOT RUN | single front pose (crawler side), no 8-dir, not in engine |

Defects: Major D1 palette-lock pass (mute reds to rust, warm the
armour/teal); Major D2 one proportion target + Elyra at true 150px
beside cast; Minor D3 lift mob values for 48px. Fix pass, not redo.

## Environment x14 — 80, NOT sendable

Measured all 14 + inspected numbered proof, 1x scene mock beside real
Cainos (private, DO-NOT-COMMIT, correctly local), repeat proof.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Palette/alpha/seams technical | 92 | PASS | binary alpha, sizes exact, 0 red/black; tiles 01/10 seam diff 0.0 both axes (QC-measured) |
| Detail vs Cainos props | 84 | PASS | gate/lamp/tree/crystals modelled, no cycle-2 checker grain |
| Scale beside Cainos/characters | 74 | **FAIL** | in 1x mock pieces read small beside Cainos fountain/tree; gate 96x64 and lamp 32x64 and stall 64 are shorter than a 150px adult — gate/lamp/stall cannot serve at character scale as-is |
| Ground tiles 01/10 | 68 | **FAIL** | seamless only because near-flat single colour (01: 99.8% `#7B766E`, 2 colours; 10: 99.4% `#8A6A4A` extension, not Cainos path ramp) — no Cainos speckle; will read as flat slabs repeated |
| Angle (stall/shrine) | 76 | **FAIL** | shrine diamond-isometric, stall awning strongest contrast in scene; crack decal 02 faint at 1x; 03 overlay FAIL as full tile (maker honest, decal only) |
| Integration/device/verdict | — | NOT RUN | not in engine |

Defects: Major E1 rescale gate/lamp/stall/shrine to character scale
or declare them background-tier; Major E2 speckle pass on 01/10
within Cainos ramps. Crystals/tree/bridge/boulder are nearest-ready.

## Integration — 93 function / visual FAIL, NOT sendable as packet

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Story wiring (8 triggers, guards, staging honesty, choices, readers) | 94 | PASS | 34/34 rerun; no teleporting speakers, pending choice lands nothing, exclusive pairs clear |
| Combat in town (A-114 blade, pocket, boss, RED telegraph live) | 93 | PASS | live Area2D both ways in town scene, hp evidence in rerun |
| Regression suite | 95 | PASS | 746/46,220/0 rerun exact; 55-assert baseline cleared at root, Gate1A legs honestly NOT RUN not upgraded |
| Visual proof packet | 72 | **FAIL** | shot is cycle-2 town art (log/straw roofs), not cycle-3 town; Remnant claimed "right edge" is offscreen/invisible; debug objective text clutter, oversized touch buttons, stray grey circle + unexplained pillars; Elyra scale vs town unjudgeable |
| Completeness | 82 | PASS (minor) | no canon dialogue playback, no save persistence, placeholder staging markers, `game/` landing + main gate trigger owed, code uncommitted |
| Device/touch feel/playtest/verdict | — | NOT RUN | — |

Function/feel leg may go for verdict; do not send the screenshot as
look proof. Minor I1: recapture with Remnant visible, debug text off.

## Stale audit — 91 as audit; repo state FAIL axes stand

Spot-verified: scan.json present (40,750 files / 2.45 GB, 2,588 dup
groups / 16,107 files / 166.7 MB), `studio/manifests/assets.jsonl`
0 bytes, `GLB-CATALOG.md` exists unreferenced, 01-ORG/LEDGER have no
truth banner in first 400 chars, evidence = 2.4 GB / 39,944 tracked
files. No deletions performed — correct.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Audit method/coverage/honesty | 92 | PASS | read-only, authority order stated, NOT RUN declared (content-level claim check, outside `studio/`) |
| Findings actionable/prioritised | 90 | PASS | 8 unbannered docs, 44 broken + 700 ambiguous refs, 65/76 skill mirrors folder-incomplete, tgz/evidence upload risk |
| Accuracy nits | 84 | PASS (minor) | report says 1,139 refs / 744 broken+ambiguous, scan.json says 1,140 / 745 (off by one); "empty dir cycle3-laneA" already filled at QC time — scan-time truth, now stale in its own report |
| Repo state: references/orphans/mirrors/duplicates | — | **FAIL** (subject, not audit) | as maker axes state; fixes owed: banners, ref fixes, mirror decision, evidence index, tgz untrack (user approval for deletions/untrack) |

## Gate / honesty

No lane moves Gate 1A (0/18) or Chapter 1 readiness. Nothing is
final/done; every art lane still owes user look verdict, integration
and device proof. Next cheapest wins: character palette/proportion
fix pass, environment rescale+speckle, town high-top-down repaint
with matched-scale proof, integration recapture + commit, stale
banner/ref fixes.
