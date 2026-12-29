# Cycle 2 Independent QC — lanes A–G (candidates only)

QC agent made none of A–G; read-only on maker work. Method:
`independent-qc` + `tileset-style-matching` skills. Maker scores not used
as evidence; claims rerun/measured/inspected below. Sendable = overall
≥90 on measured axes AND no measured axis FAIL AND no Blocker.
User look/story/listening verdict, device/FPS/touch, fresh-player
playtest: **NOT RUN for every lane** — nothing here is done/final.
Chapter 1 NOT READY, Gate 1A unchanged, strictly-final art 0.

## Summary

| Lane | Claim | Overall (measured) | Sendable for verdict? |
|---|---|---:|---|
| A town/districts | 8 districts, golden/loops, defect fixes | 78 | **NO — redo art axes** (layout questions may go) |
| B combat surface | touch/viewport/live Area2D/delta fixes | 90 | **YES** (function/feel; art is placeholder) |
| C story runner | guards/retry/readers, 120-check sim | 88 | **NO as integrated**; story text may go for verdict |
| D characters ×9 | Cainos-fit cast+mobs | 72 | **NO — redo** |
| E environment ×14 | missing pieces fit Cainos | 74 | **NO — redo** |
| F UI/icons ×10 | HUD 720/1080 + missing icons | 91 | **YES** (device NOT RUN) |
| G audio ×17+4 | procedural SFX/loops, measured | 93 technical | **YES for listening verdict only** |

## Lane A — Briarford districts (`cycle2-laneA`, `maps/briarford_cainos_proof.gd`)

Rerun by QC: `blazium --headless --path arena-blazium
res://maps/briarford_cainos_proof.tscn -- --selftest` → **14/14 PASS**,
exit 0 (2040 ground cells, 8 districts/10 houses, 97 shadows, window
kinds shuttered/warm only, golden+loops+west BFS, east gate blocks,
physics walk to (1297,1664), collision house/tree/gate, zoom 1, Y-sort).
Maker log reproduced exactly.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Spec/layout (8 districts, both shrines, loops) | 92 | PASS | BFS + physics rerun above |
| Walk/collision/Y-sort/camera | 92 | PASS | rerun 14/14 |
| Checker/cyan/shadow defects | 90 | PASS | image 01: flat stone plaza, no cyan, shadows present |
| Roof/window/plaza look at game size | 62 | **FAIL** | image 01 inspected: roof reads as log wall, windows shelf-like, plaza bare flat grey, banner = flat purple rectangle, stalls = rugs/bench. Maker PARTIAL confirmed, understated |
| Licence/containment | — | **BLOCKER (push)** | raw sheets correctly gitignored (`local_assets/.gitignore:3:*`, verified `git check-ignore`), BUT proof PNGs `01/02_*.png` containing real Cainos/Modular art are **staged in repo** (`git status` A). Do not push to public repo without licence decision; keep local like Lane E DO-NOT-COMMIT |
| Interiors/NPC/quest wiring, device | — | NOT RUN | maker-declared, confirmed absent from scene claim |

Defects: Major A1 roof/window/plaza/banner art (owner A); Blocker A2
staged store-art screenshots (owner integrator, unstage/keep local —
QC did not edit). Layout conflict resolutions (both shrines, inn merged)
are coherent and may go to user as questions; art may not go as ≥90.

## Lane B — combat playable surface (`cycle2-laneB`, `combat_candidate/`)

Rerun by QC, all exit 0: cycle2 `test_cycle2_laneB.gd` **39/39**
(incl. LIVE Area2D blade→dummy hp 90, telegraph→player hp 88),
regression combat **38/38**, blade **61/61** — counts unchanged.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Spec A-114 (one blade, shards on attack) | 92 | PASS | proof shows dispersing shards post-hit, no idle crystals |
| Correctness/delta/try_hit | 93 | PASS | 39/39 + 38/38 + 61/61 rerun |
| Live wiring (Area2D both ways) | 92 | PASS | hp 90/88 in headless physics |
| Touch draw + viewport sync | 90 | PASS | proof 1280×720 joystick/ATK/DODGE/USE drawn; 960×540 proof exists |
| Visual proof quality | 82 | PASS (minor) | placeholder shapes crude; **no RED telegraph visible in still** (recovery frame) — GIF claimed, still alone does not prove telegraph read |
| Device/touch feel/FPS/playtest | — | NOT RUN | — |

No Blocker. Sendable as playable-surface candidate for feel verdict;
not integrated, not final art. Minor: capture a windup still with RED
wedge+ring for the verdict packet.

## Lane C — story runner (`cycle2-laneC`, dialogue/quest data+runner)

Rerun by QC: `validate_story.py` → PASS (27 seqs/rules, writers 28,
readers 26); headless `simulate_playthrough.gd` → **checks=120 fails=0**.
Full autotest NOT rerun by QC (maker log: 746 tests, 46,146 passing,
**55 failing asserts**, claimed world/cast/integrator only; spot-grep
shows cast/world script failures, zero-story-failure claim not fully
independently proven).

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Spec/canon (no canon text changed, staging fix) | 90 | PASS | validator + sim rerun; shrine/graves require found_done |
| Guards/retry/readers/softlock | 93 | PASS | 120/120 incl. corruption lose→retry, skip-retry, corrupt-save negatives |
| Flag writer/reader matrix | 90 | PASS | 28 writers/26 readers, validator enforces |
| Regression suite | 70 | **FAIL** | 55 failing asserts overall; baseline/integrator confirmation owed |
| World wiring (gate hard-require, triggers, HUD objective) | — | NOT RUN | declared pending; boss gate not hard-required (anti-softlock, honest) |
| Playtest/device/listening | — | NOT RUN | — |

Major C1: suite not clean — integrator must confirm 55 are pre-existing
parallel-lane breakage before merge. Story beats may go for user story
verdict; lane is not sendable as integrated ≥90.

## Lane D — characters ×9 (`your_files/cycle2-characters`, evidence `cycle2-laneD`)

Measured by QC: 9 sprites, dims as claimed (adults 72–76×104–108,
child 56×76, Remnant 88×132, husk 72×92, crawler 92×60), 0 red px,
outline #311512 present in all, 41–80 colours/sprite. Numbered cast
sheet inspected at 96/64/48px. Search/licence honesty PASS (nothing
downloaded, paid packs rejected with reasons).

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Role silhouette at 48–96px | 84 | PASS | innkeeper/merchant/guard/elder/smith/boss/husk/crawler all read |
| Palette exactness | 78 | **FAIL** | "Cainos exact hexes" overstated: 56–80 colours each, top colours include unstated extensions (#8A4B32, #4E6B62, #AAA79D…); no measured ramp table |
| Detail density vs Elyra variant3/Cainos | 65 | **FAIL** | flat fills, minimal faces, long-leg proportions (~4–5 heads, not ~3.5 chibi); beside Elyra ref on same sheet the density gap is obvious |
| Scale/footprint | 88 | PASS | ~96px body column as claimed |
| Animation/directions/integration | — | NOT RUN | single front pose only |
| Licence/provenance | 95 | PASS | original procedural, no downloads |

Redo before send: painterly shading/detail pass + measured palette
ramps, or user explicitly accepts flat NPC tier vs detailed Elyra.
Maker's own "flatter/simpler" caveat confirmed.

## Lane E — environment ×14 (`your_files/cycle2-environment`)

Measured by QC: 14 pieces, dims as claimed (32 grid, whole/half tiles),
0 red px. Seam edge-diff: 01 ash LR 11.3/TB 8.1, 10 dirt 6.5/5.5
(visible grain step, not seamless-flat), 03 overlay 0.0 (but maker
correctly FAILs it as full tile — repeating blobs). Scene mock 1x +
numbered proof inspected beside real Cainos tree/fountain/statue.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Palette/extension ramp | 85 | PASS | stone/wood/purple hexes match stated ramps; unstated extras present (#4A3A30, lamp #E8C88A) |
| Detail density vs Cainos | 68 | **FAIL** | grainier/checkered vs Cainos smooth props; ash ground reads noisy, stall canopy checkerboard, bridge flat planks |
| Scale/angle/shadow | 72 | **FAIL** | in 1x mock pieces read small/flat beside Cainos fountain/tree; gate lamps float; weak contact shadows |
| Repeat/seamless | 75 | **FAIL** | 01/10 edge diffs above; 03 decal-only (maker FAIL agreed) |
| Proof quality | 70 | **FAIL** | numbered labels overlap/truncate; sheet says "3x" vs filename "2x"; scene-mock caption truncated |
| Licence/containment | 95 | PASS | DO-NOT-COMMIT proofs only in `your_files`, pieces original, nothing in repo |
| In-engine/device/verdict | — | NOT RUN | — |

Strongest: crystals 04/05, dead tree 06, gate 07 structure. Weakest:
stall 08, shrine 11, bridge 12, ash 01. Redo density/shadow/scale
pass before send; do not repeat C1/C2 pattern.

## Lane F — UI/HUD/icons (`your_files/cycle2-ui`, evidence `cycle2-laneF`)

Measured by QC: 10 icons all 32×32, white sticker outline, 0 red px;
HUD proofs 1280×720 + 1920×1080 + panels exist; HUD inspected —
layout clean, quest/vitals/action cluster readable, RED only on
telegraph ellipse (+ muted HP-bar red, maker-flagged). Cainos icon
pack on disk: **108 PNGs vs claimed 107** (minor count discrepancy,
likely preview sheet — recount owed).

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Spec A-114/ult-locked/RED-only | 93 | PASS | one crystal blade icon, ULT LOCK greyed |
| Icon fit vs Cainos sticker style | 88 | PASS | outline/palette close; blade guard chunky, leaf ambiguous (maker-flagged) |
| HUD layout/touch sizes | 92 | PASS | measured px targets ≥72px except interact (maker-flagged, hitbox ≥96 owed) |
| Palette exactness | 86 | PASS | mostly stated hexes; unstated #EEDDBD/#957D5D/#575112 present |
| Licence/containment | 93 | PASS | repo evidence is `*_noraw`; Cainos-icon mock only in `your_files` |
| Device/notch/colourblind/integration/font | — | NOT RUN | DejaVu placeholder, punch-hole mirror owed |

Sendable for look verdict. Minor F1 icon count 107 vs 108; F2 HP-red
decision for user.

## Lane G — audio (`your_files/cycle2-audio`, evidence `cycle2-laneG`)

Measured by QC: 17 WAV + 4 OGG + 3 listen MP3s as claimed; ffprobe
48kHz, SFX mono/loops stereo, durations match table (loops 16s/32s,
montage 11.99s); volumedetect spot-checks match maker (telegraph max
−3.0dB, mean −11.6; crater music OGG max −4.5, mean −14.6);
`sha256sum -c` all OK. Original procedural, no samples — licence clean.
Kenney CC0 download FAIL (403) honestly declared, nothing taken.

| Axis | Score | Verdict | Evidence |
|---|---:|---|---|
| Counts/format/duration | 96 | PASS | ffprobe above |
| Peaks/loudness/seams (measured) | 93 | PASS | spot-checks + measurements.json + hashes |
| Licence/provenance | 96 | PASS | synth only; external list CC0-first, rejected paid/NC |
| Listening/phone-speaker/mix | — | **NOT RUN** | maker cannot hear; user verdict is the gate |
| Integration/registry wiring | — | NOT RUN | out of lane ownership |

Sendable **only** as listening packet (3 MP3s). No quality claim until
user hears it; do not integrate before verdict.

## Cross-lane blockers / owed

1. **Blocker (push):** Lane A staged screenshots contain store art —
   unstage/keep local before any public push (integrator). Lanes E/F
   containment done correctly; A must match.
2. **Major:** A/D/E art axes FAIL — redo loops (max 2 fix/re-QC per
   skill, then method/user decision). C suite 55 fails — integrator
   baseline. C world wiring + gate hard-require after trigger lands.
3. NOT RUN everywhere: user verdicts, POCO device/FPS/touch/thermal,
   listening, fresh-player playtest, integration of B/D/E/F/G into
   main scene. Gate 1A still 0/18; strictly-final art 0.
4. Regression: B counts unchanged (38/61), C canon lines unchanged per
   validator; no test-weakening found in rerun lanes. A/C full-suite
   and GIF/telegraph-still not independently rerun — named, not hidden.

QC verdict: **B, F sendable for verdict; G sendable for listening;
A, C, D, E redo/confirm before send.** Candidates only.
