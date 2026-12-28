# Q-4 CAST — audit, canvas-cap split plan, QC rubric, Tomas wiring plan
Date: 2026-12-27 · Maker only, live project NOT edited · Status: **all CANDIDATE, 0 cast final**

Skills: eclipsia-autonomous-studio, eclipsia_game_dev, game_making_workflow.
Evidence: contact-white/dark/marble/field.png in this folder (S-idle, common foot line, authored WorldH, NEAREST). Label: contact sheet, not in-game screenshot.

## 1. Honest status
| Asset | State | Integrated? | Final? |
|---|---|---|---|
| Elyra C hood-off `CHAR_ElyraCHoodOff_Sheet_256` 3072×6144, 6 cols | candidate, identity APPROVED (Neonyne 2026-12-26) | yes, `ElyraSprite.cs` | NO — independent QC/playtest/device owed |
| White shards `CRY_ElyraWhiteShards_Sheet_256` 3072×6144 | candidate, separate layer (canon §26) | yes | NO |
| Nia/Maren/Alba 3584×6144, 7 cols | candidate | yes, `ProductionArt.CharacterFrame` | NO |
| 6 enemies + BossRemnant 4608×6144, 9 cols + 7 FX sheets same size | candidate | yes | NO |
| Tomas `tomas_hd(_idle)` 200×324 @128PPU, Vey `vey_hd(_idle)` 198×324 @128PPU | **legacy HD single-pose, marker-only, no interaction, no 256 sheet** | yes as `cast_tomas/cast_vey` legacy path | NO |
| Elyra human-look / low-health robot reveal | concept candidate, NOT canon, NOT integrated, awaits Neonyne canon/identity decision | no | NO — do not build on it |

Strictly-final remains the 10 HD props only. Nothing in Q-4 may enter Final Assets Space.

## 2. Measured audit (PIL/numpy, alpha>10)
Cell 512×768 @256PPU, foot pivot (0.5,128/768), rows S,SE,E,NE,N,NW,W,SW.
- Elyra C: S-idle bbox 174×352px, foot y=639 in every cell (perfect), cell-h 351–352, opaque 9.9%, magenta-ish 0.001% of opaque (despill claim holds on this measure).
- Nia: 185×288, foot 632–639, opaque 8.6%. Maren: 220×368, foot 632–639, opaque 13.5%. Alba: 188×336, opaque 10.7%.
- Frontline S-idle 254×368 (cell-h range 155–368 = death/hurt poses, expected). Boss 405×448.
- Shards: opaque **0.5%** of an 18 MiB sheet — worst residency waste in cast.
- Tomas/Vey bbox h=304px @128PPU; authored WorldH 1.55u via scale 0.657.
- Authored WorldH: Elyra 1.375 (no CharacterScale — raw sheet), Nia 1.30, Alba 1.45, Maren/Tomas/Vey 1.55, boss 3.10. Elyra reads shortest adult on the contact sheet; confirm intentional (android slightness) vs raise to ~1.45 — identity/scale call for integrator+QC, not silent change.
- Style family (visual, contact sheet): Nia/Maren/Alba/Tomas/Vey = warm chibi-painterly, large heads; Elyra = darker, finer detail, smaller head ratio, black/purple. She *should* stand apart (protagonist/android), but pixel-cluster size differs visibly — QC must judge same-family vs alien. Tomas/Vey pixels are visibly coarser (128PPU legacy) beside 256 cast — the clearest same-scale failure today.

## 3. Canvas-cap split plan (the core defect)
Android importer cap maxTextureSize=3072 (ASTC). Every unsplit sheet is 6144 tall → Unity caps largest dimension → imports at half size = **~128 effective PPU**, not 256. Loader math preserves world size/pivot, so it *looks* right-sized but at half density. Only Nia is split (`Split=true`, 3 parts ≤3072², self-test asserts 512×768@256PPU per cell). Elyra's loader (`ElyraSprite.TryBuildFrames`) is **not split-aware at all** — protagonist is currently the blurriest cast member on Android, while Nia is sharpest. That inversion is the #1 fix.

Use existing `Tools/split_cast256_sheet.py` (row-major repack, 6×4 cells/part, byte-verified `--verify`, source retained until delete gate). Order:
1. Elyra C (6 cols → 2 parts) + Shards (2 parts) — requires ElyraSprite split path mirroring `ProductionArt.SplitSheetCell` (part stem `_P<n>_256`, index=row*cols+col). Shards alternative: trim cell to shard bbox (~210×171) → ~1/6 residency; needs pivot re-derivation, do only with QC.
2. Maren, Alba (7 cols → 3 parts each, 24/24/8), flip `Split=true`.
3. 6 enemies + boss + 7 FX sheets (9 cols → 3 parts each, 24/24/24), flip `Split=true` incl. `CharacterFxFrame` (currently never passes split flag — bug to fix in same ticket).
4. Extend `Cast256SelfTests` to assert every key incl. Elyra/shards/FX: rect 512×768, PPU 256, part canvas ≤3072. Currently only Nia is asserted — others would pass at 128PPU silently.
Do NOT raise cap to 6144/8192 (many GPUs cap 4096; doubles residency, no device proof) — tool doc already rejected this, agree.

## 4. Density / residency numbers (ASTC 4×4 ≈1 byte/px, all parts loaded)
- Elyra 18.0 MiB, Shards 18.0, Nia/Maren/Alba 21.0 each (split parts 22.5 with padding), each enemy/boss 27.0, each FX sheet 27.0.
- Cast sheets total **288 MiB**; +7 FX = **477 MiB** if everything resident. Unsplit-on-Android today: quarter of that (~119 MiB) at 128PPU — the split *quadruples* resident cast memory to buy true 256 density. That trade needs a budget + streaming rule, not blind splitting:
  - Resident-now set (Elyra+shards+Nia+Maren+Alba+Tomas/Vey legacy ≈0.13 MiB) split = **~103 MiB**. Acceptable only if enemy/FX sheets load per-encounter and unload (DontUnloadUnusedAsset flags in loader currently fight unloading — audit before split rollout).
  - Per-encounter: ≤6 enemies but typically 2–3 families + FX = 108–162 MiB transient. Cap: max 3 enemy families + boss XOR, FX sheet only for families present.
  - Effective on-screen density after WorldH scale: Nia 221, Maren 237, Alba 232, Elyra capped 128 (256 after split), Tomas/Vey ~195 px/world-unit. Target band 220–256; Tomas/Vey below band until re-authored at 256.
- APK size: PNGs 2.4–4.6 MiB/sheet; split parts ≈ same total + padding. Source sheets retained in Resources would double-ship — integrator must move sources out of Resources (not delete; delete is Neonyne gate) once parts verified, or APK carries both.

## 5. Same-scale consistency QC rubric (independent checker, maker ≠ QC)
Pass = all rows; any FAIL = stays candidate. Evidence: contact sheets (white/marble/dark/field) at authored WorldH + real Unity captures at phone resolution + POCO where marked.
1. Scale: foot line ±4px (256-grid) across idle cells; WorldH within ±0.03u of authored; head-height ratio within cast band declared per character (Elyra exception documented, not accidental).
2. Density: every cell 512×768@256PPU on Android import (self-test + imported-size check); no 128PPU legacy beside 256 cast in same scene (Tomas/Vey fail today).
3. Silhouette: identifiable in solid-black at phone size, S/E/N/W; signature prop readable (Maren staff, Alba lantern, Nia basket, Elyra halo+cloak).
4. Palette/identity anchors: Elyra purple=scarf/lining only, red=eyes/gems only, crystals white, hood OFF, no blue outfit; magenta 0%; cast colours distinct from corruption purple and from each other.
5. Outline/light: same outline weight & light direction across cast; presents on white/light (not only battlefield).
6. Animation: idle breath + walk cols 2–5, no foot-slide >8px, direction rows match movement (8-dir), back view no face.
7. In-engine: sorting vs props/doorways, collision foot-box, no clipping, dialogue portrait/name match. [device: POCO thermal/touch for Gate 1A-Production, not per-NPC]
8. Residency: split parts ≤3072, loaded-set within §4 budget, unload verified on zone exit.

## 6. Tomas Millow wiring plan (integrator ticket, no live edit here)
Current: `marker_tomas` prop at (-39.5,-28.5) Millow (well/Tomas yard, house_millow_d east), `VisualKeyMap` → `cast_tomas`, legacy HD, **no interaction, no dialogue** (chapter1.json has only early-Millow stage lines; Tomas/Vey named markers-only in WestMapLevel). Vey same pattern at Veywatch.
Plan: (a) re-author Tomas+Vey as 256 sheets (7 cols, identity sheet first: Tomas Reed miller — cap, green tunic, patched trousers, grain scoop; keep silhouette anchors from HD, never upscale); split from birth (3 parts), `CharSpec{Sheet=...,Split=true,DeclaredH≈1.4375,WorldH=1.55}` replacing File/AbovePx. (b) Interaction mirroring `AlbaInteraction`: proximity prompt at marker, flag-gated so early-Millow (pre-Dawnbrand) stays non-story (wide-linear branch rule — no story flags from Millow), repeat-talk bark set, face-Elyra row on talk (CastIdleView row override), nameplate "Tomas Reed". (c) Dialogue: Ch.1-authorised scope only, small bark/branch knot, no canon reveals (he knows grain/herbs/mending, not Elyra's nature). (d) Self-tests: VisualKeySelfTests marker expectation stays, Cast256SelfTests gains cast_tomas/cast_vey, dialogue knot id test. (e) QC per §5 + walk-test Millow yard/well lane sorting.

## 7. Benchmark ≥3 pixel RPG cast readability
- CrossCode (~32×48 sprites): identity via hair silhouette + saturated accent colour per character; readable in fast combat because outline/value separation beats detail. Lesson: Elyra's white bob+gold halo is her CrossCode-style anchor — protect it at phone size, detail elsewhere can drop.
- Sea of Stars (larger Chrono-style sprites): personality through pose, saturated palettes, consistent head ratio across party. Lesson: cast head-ratio band (§5.1) is what makes a party read as one family — Elyra exception must be deliberate and bounded.
- Eastward (48-class, warm painterly): characters pop via value contrast against detailed environments, stoic-vs-expressive pairing. Lesson: Nia/Maren/Alba already sit in this family; Elyra dark-on-dark battlefield is the risk — check dark/field contact sheets, consider rim/value lift, never blue.
- Octopath (small sprites, HD lighting): faces minimal, silhouette+costume colour carry identity. Lesson: at phone scale Tomas/Vey need costume-colour identity (green miller / navy cloak+red cross) more than facial detail — supports 256 re-author focused on silhouette, not detail inflation.
Sources: freegamesprites.com tile-size guide; sprite-ai.art anime pixel art; gridsprite.com canvas sizes (search results 2026-12-27).

## 8. Integration steps (one integrator, frozen revision)
1. Split Elyra+shards, ElyraSprite split path, self-test extension → verify byte-identity + Android import size.
2. Split Maren/Alba/enemies/boss/FX, flip Split flags incl. FX path; audit DontUnloadUnusedAsset vs streaming budget.
3. Move source sheets out of Resources (retain in Presentation/authoring; no deletion).
4. Tomas/Vey 256 re-author + wiring (§6).
5. Independent QC (§5) on contact sheets + Unity captures; POCO proof at Gate 1A gate.
6. Only then: candidate→final promotion by QC, Final Assets Space entry, Docs Space update.
NOT RUN: Unity compile/self-tests, Android import, device — maker audit only, no live-project edits made.
