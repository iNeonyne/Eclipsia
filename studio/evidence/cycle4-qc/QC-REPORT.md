# Cycle 4 (video-apply) Independent QC — Docs/Skills, Char fix, Env/Town fix, Integration

QC agent made none of these lanes; read-only on maker work (only this
report + logs written). Maker scores not used; claims rerun/measured/
inspected. **Sendable = overall >=90 AND no axis FAIL (<80) AND no
Blocker; unmeasured axis caps overall at 89 (independent-qc skill).**
All candidates only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0, nothing 100% done. User look/story/listening verdict,
device/FPS/touch/thermal, fresh-player playtest: **NOT RUN every lane.**

Lanes identified by mtime 2026-12-29 21:59–22:05: docs/skills
(6 video-lessons addenda + 9 new skills + Azgaar/Watabou map plan),
`your_files/char-fix-cycle3`, `your_files/env-town-fix-cycle3`,
`cycle4-integration` (code in `arena-blazium/maps/story_world.gd`,
`briarford_cainos_proof.gd`, `tests/test_cycle4_integration.gd`).

## Summary

| Lane | Prior QC | Cycle-4 overall | Sendable for verdict? |
|---|---:|---:|---|
| Docs/skills | — | **86** | **NO** — SVG invalid + boilerplate overrides FAIL axes; content strong, fix is small |
| Char fix x9 | 82 | **85** | **NO** — palette/48px fixed; proportion/family axis still FAIL, post/device NOT RUN caps <90 |
| Env/town fix x14 | 80 (env) / 78 (town) | **82** | **NO** — angle/speckle/shadow fixed; scale-vs-150px-Elyra axis still FAIL |
| Integration | 93 function / visual FAIL | **88 (function 94)** | **NO as visual packet; YES function/feel leg only** — Remnant still invisible in shot 05 |

## Rerun / measured by QC (logs/ in this folder)

- `blazium --headless --path arena-blazium --script
  res://tests/test_cycle4_integration.gd` → **16/16 PASS, exit 0**
  (`logs/01_cycle4_test.log`), exact maker reproduction.
- `test_cycle3_integration.gd` → **34/34 PASS, exit 0**
  (`logs/02_cycle3_test.log`). Diff vs HEAD is position-only
  (pocket 760,1408→420,1650; 760,1318→420,1560) — justified by the
  roof-occlusion defect, no assertion weakened.
- Town selftest `-- --selftest` → **15/15 PASS** (2040 cells, 8
  districts/10 houses, golden/loops/west BFS, collision, Y-sort)
  (`logs/03_town_selftest.log`); town proof test → **9/9 PASS**
  (`logs/04_town_proof_test.log`). Full game suite (746/46,220/0)
  NOT rerun by QC — maker log only, spot scope.
- `gdlint` (exists at `~/workspace/tools/bin/gdlint`; maker "not
  installed" is wrong) on story_world/briarford/test_cycle4 →
  **7 problems, exit 1** (`logs/07_gdlint.log`): story_world
  max-returns, >1000 lines, 3x class-definitions-order; briarford
  line-length + >1000 lines. Style debt, no functional fail.
- Image census by QC (PIL, `logs/05_image_census.json`): all 9 char
  + all 14 env + 14 shadows + seams + proof sizes, below.
- Docs/skills check (`logs/06_docs_skills_check.txt`): mirror diffs,
  frontmatter/source/licence, script/secret scan, JSON/SVG parse.
- Containment PASS: private beside-Cainos proofs only in
  `~/workspace/your_files/`; repo `char-fix-cycle3/` evidence =
  README + numbered sheet + qc.json (no raw store pixels);
  integration shots in your_files only, repo evidence = README+logs.
  All untracked/uncommitted — nothing shipped, do not claim so.

## 1. Docs/skills — 86, NOT sendable (small fix)

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Video-lessons applied (6 skill addenda) | 92 | PASS | game-feel/independent-qc/level-design/quest-mission-design/story-structure-game/tileset-style-matching each carry `eclipsia-2026-12-30-video-lessons` addendum; custom == `studio/skills/` mirror, diff clean 6/6 |
| 9 new skills provenance/licence/safety | 93 | PASS | 9/9 frontmatter name+description, SOURCE.md with repo+commit, LICENSE-upstream.txt (MIT), references where claimed; 0 non-md/txt files (no scripts), secret scan clean; custom == repo mirror |
| Eclipsia override quality | 74 | **FAIL** | All 9 `ECLIPSIA-OVERRIDE.md` are byte-identical 3-line boilerplate (same md5) — no skill-specific lock (tween rest-values/kill-on-exit, inventory Ch.1 scope, particles RED-only budget, responsive 19.5:9). Generic override = upstream Godot defaults can still leak |
| Cherry-pick / overlap justification | 78 | **FAIL** | inventory/particles/responsive/tween overlap existing blazium-* skills, game-design-loop overlaps game-feel; no gap-audit note in evidence saying why these beat current coverage (user skill rule) |
| Map plan (Azgaar/Watabou) content | 90 | PASS | README + region-data.json parse, spine/branches/river/soft-borders/districts coherent, free-only, reference-only, live exports honestly NOT RUN |
| Map plan artefact validity | 70 | **FAIL** | `region-reference.svg` is not well-formed XML: unescaped `&` in "Orchard & Ford" / "Shrine & Graves Rise" (ParseError line 34) — strict parsers/browsers may refuse it |
| CURRENT/HANDOFF sync | 90 | PASS | Map block in CURRENT + HANDOFF §18 match evidence; Gate 1A 0/18, NOT RUN preserved, no canon/gate inflation |

Defects: Minor D-1 escape `&amp;` in SVG (owner docs lane, 1-line);
Major D-2 skill-specific overrides or explicitly accept boilerplate;
Minor D-3 one-line gap justification per new skill. After D-1/D-2 this
lane is >=90. Live Azgaar/Watabou generation: NOT RUN (declared).

## 2. Char fix x9 — 85, NOT sendable (close; proportion is the blocker)

9-element, QC-measured (`logs/05_image_census.json`):

| # Element | Score | Verdict | Measured evidence |
|---|---:|---|---|
| 1 Perspective | 88 | PASS | High top-down 3/4 front all 9; crawler now front-facing (was side profile) |
| 2 Resolution | 90 | PASS | Adults 150px native exact, child 105, guard 168 w/spear, elder 160 w/staff, Remnant 190, husk 140, crawler 112x96; proof 150/96/64/48 nearest |
| 3 Colour | 86 | PASS | QC census all 9: saturated-red 0, blue-grey 0, teal 0, pure black 0, pure white 0 (cycle3 FAILs cleared); Lmean 73.0–111.7, Lp95 133–188 (maker ≤185, formula diff only); not exact Cainos hex per pixel — admitted, extension hues capped |
| 4 Proportions | 76 | **FAIL** | Heights unified but family read still split: cast heads ~1/3 height, broad bodies (smith 88 wide) vs Elyra ref slim/small-headed at true 150px — maker flags this honestly, QC confirms on sheet; Elyra ref sits in a small separate box, not same panel/baseline as cast, so family judgement is still hard from the packet |
| 5 Light/shadow | 82 | PASS | One warm top light, outline/darks `#311512`, no grey/black shadow; no baked contact shadow (engine layer owed, declared) |
| 6 Texture | 88 | PASS | 52–54 colours/sprite, painterly clusters read at 96px, faces at 64px, mobs lifted (Remnant Lmean 73.0 vs cycle3 52) and read at 48px |
| 7 Line | 90 | PASS | Binary alpha 9/9, `#311512` outline 258–1,182 px/sprite, no pure black |
| 8 Post-processing | — | NOT RUN | Nearest/no-filter proof PASS; device look NOT RUN → caps overall at 89 |
| 9 Review | 84 | PASS | Numbered native-2x + 150/96/64/48 on grass/stone, greyscale sheet, private beside-Cainos (1280x760, local only); no in-town scene mock with cast at game size |

Defects: Major C-1 proportion/family (owner char lane: either slim
cast toward Elyra or get user ruling that cast is broader chibi family
— do not silently average); Minor C-2 Elyra same-baseline panel.
8-dir/animation/integration: NOT RUN. Palette + small-size cycle3
FAILs are genuinely fixed.

## 3. Env/town fix x14 — 82, NOT sendable (scale is the blocker)

9-element, QC-measured:

| # Element | Score | Verdict | Measured evidence |
|---|---:|---|---|
| 1 Perspective | 84 | PASS | Stall roof-plane dominant, shrine rectangular plinth (iso diamond gone), gate top caps/beam plane; bridge still reads fence-like at 1x (maker admits), gate still front-leaning |
| 2 Resolution/scale | 74 | **FAIL** | Pieces exact sizes, but gate 128x96, stall 96x80, lamp 32x64, shrine 64x80, tree 80x112 are all shorter than a 150px Elyra — cycle3 scale FAIL only partly fixed (sized to Cainos 48px player, not 150px Elyra); town vignette Elyra marker is 48px, so town proof does not show game scale |
| 3 Colour | 92 | PASS | 2–22 colours/piece, 0 red/black/blue-grey/teal in QC census, warm ramps; ground 01 `#7E776C` 95.7% + 4.3% speckle, 10 `#7E6647` 95.6% + 4.4% (Cainos ~95% base + sparse speckle — matched); stall cream Lp95 197 is brightest piece, watch value zoning |
| 4 Proportions | 76 | **FAIL** | Same scale axis: props character-relative to 48px Cainos player, not to locked ~150px Elyra; houses in vignette ~2x stall height reads inconsistent beside 48px marker |
| 5 Light/shadow | 90 | PASS | 14/14 shadow sprites exact `#39160A` a77 (30%) + `#38170D` a51 (20%), warm, contact+cast; nit: identical ellipse shadows also under ground/decal tiles 01/02/03/10 where they make no sense |
| 6 Texture | 80 | PASS | Speckle clusters on 01/10 (wrap seam diff dx 0.0–1.28, dy 0.43–0.96 — seamless), despeckled props; still flatter/simpler than Cainos painterly density at 1x (maker admits), plaza joints grid-like |
| 7 Line | 86 | PASS | `#4F2913` family outline present (e.g. lamp 112px, tree 614px), no black |
| 8 Post-processing | — | NOT RUN | Vignette/parallax proof present; RED-telegraph-over-vignette NOT RUN (declared), device NOT RUN → caps <90 |
| 9 Review | 85 | PASS | 6 proofs: numbered beside-Cainos 1x, town 1280x720, districts/loops, depth/Y-sort/parallax/shadow A/B/C, repeat, greyscale; tilemap JSON (40x23, 35 props) + CSV (23 rows) parse; nit: proof_01 shows only 11/14 pieces (02/03/14 missing), 03 overlay still decal-only FAIL as full tile (declared) |

Town vignette itself: districts/landmarks/loops read, picturesque
framing works, Y-sort occlusion + shadow on/off + parallax offsets
demonstrated in proof_04. Defects: Major E-1 decide scale tier —
rescale gate/stall/lamp/shrine/tree to 150px-Elyra world or declare
48px-Cainos tier with Elyra scaled to match (user/director call,
blocks send); Minor E-2 bridge redraw, proof_01 complete 14/14,
drop shadows under decals. In-engine import: NOT RUN.

## 4. Integration — 88 overall (function 94), NOT sendable as packet

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Story consequences visible + persistent | 92 | PASS | 16/16 rerun: banner pennant/marker/toast, grave flowers, pocket mark/engage, gate quiet marker, meal readers=3, shared-table swap; shots 02/03/06 show toast+marker+swap |
| Tween juice / hit formula | 90 | PASS | Hitstop+shake+damage number, time_scale restored 1.0, dash squash + scale restored (1,1), prompt/objective/HP pulse — all asserted headless; feel on device NOT RUN |
| Combat in town (A-114) | 91 | PASS | Shot 04: RED telegraph + one crystal blade mid-swing + damage "10" in town pocket, shards attack-only; pocket moved out of roof rect (real defect found by recapture, fixed) |
| Regression | 95 | PASS | QC rerun 16/16 + 34/34 + 15/15 + 9/9, exit 0, no SCRIPT ERROR; test_cycle3 change position-only, justified |
| Visual proof packet | 76 | **FAIL** | Shot 05: Remnant still invisible/offscreen while objective says "Face the Remnant" (cycle3 defect repeats), "Gate ope…quiet" marker occluded by Elyra, stray grey circle + pillar; shots 02/04/06 staging trapezoids + debug IDs (`ch1_banner_shrine`, `sq_second_bowl_complete`) + duplicate toast/marker text; shot 01 legend panel covers scene; town is cycle2 art, env-fix pieces not integrated |
| Code hygiene / test strength | 82 | PASS | gdlint 7 style problems (above); `player_hurt_juice` passes with hp 88→88 — asserts juice event, not damage, weak oracle; story_world >1000 lines |
| Completeness/honesty | 88 | PASS | NOT RUN list complete (QC/verdict/device/playtest/listening/dialogue text/save persistence/game landing); candidate labelling honest |

Defects: Major I-1 recapture 05 with Remnant visible + marker
unoccluded before any look verdict; Minor I-2 hide debug IDs/staging
labels in proof mode, strengthen hurt assert (hp must drop),
gdlint clean or waive with note. Function/feel leg may go for
verdict; do not send shots as look proof.

## Gate / honesty

No lane moves Gate 1A (0/18) or Chapter 1 readiness. Nothing final/
done; every lane still owes user verdict + device proof, art lanes
owe integration. Cheapest next wins, in order: docs SVG escape +
skill-specific overrides (minutes, lane → >=90); integration shot-05
recapture; director scale-tier ruling for env (48 vs 150) and cast
family ruling (broad chibi vs Elyra-slim) — both are user look calls,
not more maker cycles. Fix loop count: char/env/integration are on
fix cycle 1 after cycle3 QC; one more fix/re-QC cycle max before
escalating method/user decision per independent-qc skill.
