# 154 — Chibi Pixel Character: Sprite Sheet, Directions, Animation, Consistency & Game Size

> Locks: BOUNDARIES PB-D1–PB-D15 (fluid pixel three-quarter top-down, ~150px at 720p, RED telegraphs only, Android-only, Pixel Snapper banned).
> Owner: chibi pixel character production as whole-sprite sheets — proportions/simplification, transparent cells/pivots, direction sets, animation rows, consistency QC and game-size proof. Rigged parts = 149/153, Pixelorama sheet route = 127, cleanup conformance = 120, identity = 31, concept/keyframe = 147, review packet = 126, combat timing/VFX = 151/07/25, camera/sorting/device proof = 152. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** A concept sheet, a 4-direction sheet or a generated direction row is not final until cleanup + animation + integration + independent QC + user look verdict (PB-D14).

## 0. Route decision: whole chibi sprite, no parts (current)

- Current user direction (2026-12-29): make the character **chibi, whole sprite, no rig parts** for this route; **8 directions first**. This supersedes the part-making attempt for the chibi character test; 153 remains the method if parts return.
- Pushback kept on record: 16/32 directions multiply every animation row. 8 played directions + continuous movement angle, lean, squash, dash stretch and VFX read fluid at ~150px; expand only after the 8-direction arena proof and a fresh user decision. Do not silently promise 16/32.
- Concept art ≠ sprite sheet. Concept = look reference (front/sides/back, cape variants). Sprite sheet = transparent, registered cells with pivots, baseline, manifest and animation rows (§4–§6). Never present concept as ready to use.
- Reference vs source rule (153 §0) still applies: a reference image guides look; cut/build only from material the user says to use.

## 1. Chibi proportions and simplification

Reference-video traits (checked 2026-12-29): very small super-deformed hero, roughly **2–2.5 heads tall**, head/hair about **40–50% of total height**, compact flared body, stubby limbs, one conspicuous accessory, tiny face marks, outfit reads as one dark block + accent trim + pale focal detail, weapon identity carried by oversized VFX rather than held-weapon detail.

- Design at gameplay read first: three large masses only — hair silhouette, compact garment/cape shape, one signature accessory (Elyra: halo + purple scarf). Fingers, jewellery, chains, lace and fine gold vanish at 150px; chunk them up or delete them.
- Palette: 3–5 flat colour families, chunky pixel clusters, dark outer silhouette against the pretty bright environment (150), one saturated accent. Elyra identity kept: white bob, crimson eyes, purple scarf kept purple, black dress/cape, purple cape lining, gold halo/trim, arms visible outside cape (bare upper arms, long black gloves), thigh boots, one waist gem, no floating crystals/weapon in idle.
- Age/read warning: chibi reads younger/cuter and conflicts the tall adult design. Treat chibi as gameplay canon candidate; tall design may remain portraits/dialogue/key art. Lock amendment needs explicit user verdict — do not silently replace identity locks (31/149).
- Cape: no wide bell cape (user rejected it). Current reference cape = narrow split panels with purple flame/tatter lining, arms and legs visible. Chained-ribbon cape was explored as a variant; whichever cape the user picks must be the same construction in every direction (§7). Scarf stays purple even if lining colour is tested.
- Current candidate sheet proportions are ~3 heads (slimmer than the video hero). Record actual head:body ratio in the manifest; if the user wants true video proportions, redraw toward 2–2.5 heads before multiplying animation rows.

## 2. Pixel craft rules

- Chunky clusters, limited ramps, dark outline where it separates from environment; avoid single-pixel detail, dither noise and thin chains at game size — they shimmer or vanish.
- Master cell: **512×768** per frame for Elyra-class hero (matches existing candidate sheet), ground pivot **(256,744)**, fixed baseline, generous margin so cape/halo/VFX-adjacent poses never clip cell edges. Smaller mobs may use smaller cells; record cell/pivot per character, never mix cells inside one sheet.
- Transparent RGBA only for delivery. Binary-ish alpha: opaque core, transparent background, ≤2px antialiased edge. Dark-background keying eats black cape/gloves and leaves fringe/holes; white-background keying eats white hair. Manual alpha cleanup in Krita/Pixelorama/LibreSprite (BOUNDARIES Tool Status); scripted keying is candidate-grade and its fringe must be listed as a flaw.
- Proof alpha on dark, bright field and checker backgrounds. Holes/fringe on any = FAIL.
- Pixel Snapper banned (PB-D13); Unfaker allowed for fake-pixel cleanup (120). Generated sheets are candidate anchors, never final pixels without cleanup.

## 3. Directions: 8 played, authored set first

- Played set: **S, SE, E, NE, N, NW, W, SW**. Author S/SE/E/NE/N and mirror SE/E/NE → SW/W/NW only if the design is symmetric or every asymmetric element (scarf-tail side, hairpin, cape train, gem/chain anchors) has a written mirror rule. Otherwise author all 8.
- Order of work: front/sides/back concept check → **8-direction idle/standing sheet** → one-direction run proof → full animation rows. Do not build 16 directions or full combat rows on an unapproved direction set.
- Direction swap in engine: movement angle is continuous; sprite direction quantizes to 8 sectors with hysteresis (no flicker on sector boundaries), plus lean into movement, bob, squash/stretch and cape/scarf lag faked by frame choice + transform. Facing for attacks/VFX stays continuous (151).
- Each direction: same total height, head width/height %, shoulder width, boot-top height, baseline and ground pivot. Turning must not grow/shrink the character.

## 4. Sprite sheet contract

- One sheet per character × clip (or one atlas with named rows): rows = clips, columns = frames; direction-major order `s se e ne n nw w sw` inside each clip, frame index ascending. Fixed cell grid, no trimming, no rescaling, no re-centring between frames.
- Naming: `<character>_<clip>_<dir>_<frame>.png` for sliced frames (`elyra_run_se_03.png`); sheet file names carry character + clip + direction count + cell size.
- Manifest required: character, source/reference provenance, cell size, pivot, baseline, direction list + mirror map, clip/frame map with timing (ms per frame, loop/hold markers), palette, alpha-cleanup state, known flaws, maker/date. A sheet without manifest does not hand off.
- Separate layers where the design needs them: body sheet, weapon layer (parked/separate, never baked into idle), crystal/VFX layer (never idle), shadow blob. Halo may be baked only if its bob/tilt is identical every frame; otherwise separate.
- Atlas packing/import budgets = 127/41; authoring sheet ≠ shipping atlas (padding/dilation rules there).

## 5. Animation rows

Minimum proof set before cast scale-up, in this order:

| Clip | Frames/direction (starting budget) | Notes |
|---|---:|---|
| idle | 4–6 | breathing bob, scarf/cape sway, halo bob; no weapon/crystals |
| run | 6–8 | stride must read despite cape; arms swing visible; cape trails behind |
| dash | 3–4 + afterimages | pose snap, stretch, ghost snapshots (151); direction = movement |
| attack combo | 3 hits × 3–4 | anticipation 60–90ms, strike 1–2 frames + smear/arc VFX, recover; weapon/VFX separate |
| hurt | 2–3 | flash + knockback pose, readable at 150px |
| death/down | 4–6 | settle pose held; no gore detail needed at chibi scale |

- Timing is authored in ms with holds (05/25), never flat-fps by accident. Run cycle foot contact must match ground speed or she skates; check in arena, not on the sheet.
- Cape/scarf/hair secondary motion is drawn per frame in whole-sprite route: lag opposite movement, flare on dash/attack, settle on stop. If cape hides legs/arms in run extremes, redraw cape narrower/split — stride readability beats cape drama.
- Attack identity = arc/projectile VFX 2–4× body height, budgeted for readability (151); RED reserved for enemy telegraphs, shape + colour, never hidden by VFX.

## 6. Game-size proof (single size)

- Working scale: **~150px tall at 720p** (copy-reference lock, PB-D7). Proof at that one size in a 1280×720 arena/field frame with environment, dummy mob and telegraph — not isolated on black.
- **Do not show different-size variant sheets** (user, 2026-12-29: stop with the difference sizes showing). One game-size proof; change scale only by user decision after seeing it in arena.
- Read checklist at 150px: hair silhouette, eyes, scarf, halo, cape lining, arms, boots, facing direction unambiguous in all 8 directions, run stride and dash pose readable in motion. Detail that only reads zoomed does not read — simplify, do not enlarge the character to save detail.
- Device proof on POCO (FPS/touch/thermal/screenshot) before scale-up (152). Editor proof is candidate only.

## 7. Consistency QC

Run consistency review (details + art style) before multiplying rows; maker conformance + review packet (126), user look verdict final. Check every direction/frame for:

- Scale/baseline/pivot held; head:body ratio held; no mushroom-head back view vs narrow front.
- Halo: one design, tilt rule per direction written, diamond position rule held under mirroring. (Candidate reference halo diamond reads purple; lock says gold halo — record which the user approves, do not drift between sheets.)
- Scarf: purple kept, wrap volume stable, tail anchor side/length continuous; back view shows tail or deliberate tucked state; tail never jumps sides between directions.
- Cape: same construction every direction (split panels stay split panels; never solid back panel in N while ribbons/panels in S), lining amount and length stable, chains/charms count fixed or removed at game size.
- Arms visible in S/SE/E with bare upper arms + gloves; not reduced to slivers in NE/N without written reason. Boot height/heel/gold motif stable; legs not hidden by cape in run.
- Gem count = lock (Elyra: one waist gem; chest/back gems are defects). Hairpin/asymmetry mirror rule written. Centre panel/cutouts kept only if readable at 150px.
- Palette/style identical across rows; no painterly row beside pixel row; outline weight and cluster size stable.
- Alpha clean on dark/bright/checker; no neighbour slices, holes, fringe, baked shadow/glow/guide lines.

Verdict language: PASS/FAIL candidate, numbered direction sheet + single game-size arena proof, honest flaw list, NOT RUN list (animation/device/integration). 100% done = validator PASS + review PASS + integration + user verdict.

## 8. Deliverable gates and order

1. Concept front/sides/back approved as look reference (candidate).
2. 8-direction standing sheet: transparent cells, pivots, manifest, consistency QC, user look verdict.
3. S-direction run + dash proof in arena at 150px; fix stride/cape/scale before other directions' rows.
4. Full rows (idle/run/dash/attack/hurt/death) × 8 directions, timing table, VFX hooks (151).
5. Arena proof with pretty environment (150), dummy mob/RED telegraph, camera/sorting (152), POCO device proof, independent QC, user look/feel verdict.
6. Only then cast/mobs in the same chibi system (smaller part/frame budgets per mob, 61) and Chapter 1 scale-up. Gate 1A stays 0/18 until its legs pass.
