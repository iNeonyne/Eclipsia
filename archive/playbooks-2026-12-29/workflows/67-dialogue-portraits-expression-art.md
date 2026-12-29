# 67 — Dialogue Portraits & Expression Art (2D portraits LOCKED)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Dialogue portraits & expression art: 2D portraits LOCKED, expression counts, consistency, pipeline/atlas/import, cost. 31 look, 30 palette, 13 words, 55 staging, 16 layout. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**67 resolution:** **2D portraits LOCKED** — detailed 2D dialogue portraits matching the 2D cast; **no 3D-render portraits**, no decision-blocked options. Elyra: black cloth gloves with gold trim, damage robotics LOCKED, white crystals never purple, **no floating crystals/shards in idle or portrait (ditched, D24), dual blades only in combat (Sword/Scythe paused, 123)**; **normal palette, blue/navy allowed**; purple only scarf + inside lining (<15%); **no ear units, no chest core — blue segmented spine core is back-only and never shows in a front dialogue bust** (PB-D4). **Elyra portraits are android-flat early and soften human later** with the halo arc H0–H4 (full → cracked → broken/absent, story-permanent, never heal-repaired); **crimson ring irises readable at portrait close-up**; **halo interior transparent**. Production with installed tools only (Python+Pillow/ImageMagick/Unfaker/Blazium import); Krita/Inkscape NOT installed, never prescribed; **Pixel Snapper banned** (PB-D13).

**100% done candidate packet (126 §7.3; all three legs, no exceptions):** an Elyra/MC asset or set is a **100% done candidate packet — shown to Neonyne only then — only when (1) validator PASS on the exact files, (2) artist review PASS (production axis; maker conformance + artist critique, no standing artist FAIL / uncleared LOCK defect — PB-D14, no independent art-QC gate), and (3) integrated in-engine in the real scene/dialogue (not an evidence folder, contact sheet or offline composite).** Any missing leg = <100% candidate, not shown as a verdict ask; report which leg is missing (PASS/FAIL/NOT RUN per leg). **100% done ≠ final/approved: final = user (Neonyne) verdict PASS on that shown integrated packet.** Validator PASS alone, artist PASS alone, integration alone, or an earlier direction approval never equals 100% or final. Cycle-20 Elyra candidates are validator-PASS candidates, look/integration NOT RUN, not final (`studio/CURRENT.md`).

**User decisions recorded (2026-12-28):** Elyra's portrait is
Neonyne-approved ("Elyra approve") — Elyra only, as shown for that
verdict; changed pixels are a new candidate needing a new verdict
(`126` §9.4), and no other cast portrait is approved by this record.
Trader/Millow portrait design work is authorised **if relevant** —
i.e. if their speaking role/class (§1, §5, §11) actually calls for a
portrait rather than nameplate/functional treatment. That conditional
authorisation invents no design (no look is specified or approved
here), does not by itself add a production set or expression count,
and any resulting candidate still needs evidence (parade/in-context
capture, §7.2/§13) as a 100% done candidate packet
(validator + artist + integrated, header / 126 §7.3), shown to
Neonyne then; her look verdict PASS on that packet is what makes
it final/approved. No independent art-QC gate (PB-D14).

## 0. Decision — RESOLVED: 2D portraits LOCKED

Detailed **2D dialogue portraits** matching the 2D cast (256×384 sprite family) for named speakers; nameplate + in-world staging (`55`) remain the fallback for crowd/system text and any missing frame. **No 3D-render portraits, no painted-bust second family, no hero-only set.** Chapter 1 proof set first: Elyra + Nia + Maren + Alba (the four named Ch.1 speakers), 4 expressions each, at real phone dialogue size, then Neonyne look verdict (no art-QC gate), then section 5 counted sets.

## 1. Where Eclipsia actually is [Verify before building]

- **Portrait overlay UI code exists and was kept** through the 2D deletion reuse [Canon per brief]: `scripts/ui/portrait_dialogue_overlay.gd` and a portrait slot in `scripts/dialogue.gd`, shown only if a portrait resolves — no placeholder box; staging/dialogue must work portrait-less, and currently does (`55` §1, §11).
- **Dialogue layout already reserves the question** [Sourced from `16` §6]: bottom dark panel, max ~28% screen height, gold name plate, "portrait frame left (portrait art optional per scene; layout must work with no portrait)", 45–70 chars/line, max 3 lines, typewriter with tap-to-complete.
- **Face detail budget is currently near zero by design** (`31` §4.2): at iso gameplay zoom faces are Read 3 only; eyes are colour/value accents; budget goes to hair, shoulders, scarf/gown panels, gloved hands (black cloth, gold trim)/armoured thigh boots (D25).
- **Chapter 1 speakers are canon-counted** `[Canon §31.2]`: Elyra, Nia, Maren and Sister Alba, plus two unnamed role figures (Millow Repairer, ford Trader) who fill the newly-speaking ledger 2/2 — quest-scene only, no repeat-bark arc, no separate art batch by default. Trader/Millow portrait *design* work is authorised if relevant (user decision 2026-12-28, header) — conditional on role/class need, with no design invented here and no production set implied. Tomas Reed and Captain Vey do not speak in Ch.1. Verify line counts from data before a production ticket, but do not budget seven named Ch.1 portrait sets.
- **Elyra's portrait is Neonyne-look-approved (2026-12-28, header); no other portrait is approved by that verdict.** Other portrait art status remains `blockout / candidate / production` only (58 §11A.1; `production` = maker conformance + technical validation, not look approval); cast sheets are governed by `31`/`30` and Neonyne's look verdict per character (PB-D14, no independent art-QC gate); nothing in this file promotes any other existing file, and changed Elyra pixels need a new verdict.

## 2. What portraits actually buy (and what they don't)

Portraits do four jobs. Price each option against these, not against "looks nice":

1. **Speaker identification** — who is talking, especially with 3–4 speakers, off-screen speakers, or similar silhouettes. Nameplate + staging already does most of this (§9); portraits make it instant and pre-literate (face before name is read).
2. **Emotion/performance** — the turn inside a line: hurt, resolve, warmth. With no voice acting [Canon], this is the job only portraits (or body emotes, `55` §11) can do at phone size. Iso bodies cannot show a face; a nameplate cannot show a flinch.
3. **Identity/attachment** — the cast becomes people with faces, remembered between sessions and chapters; Elyra's locked identity (white bob, red eyes, halo) is *seen*, not just described. This compounds over 12 chapters and is the strongest long-term argument.
4. **Tone signalling** — divine vs villager vs corrupted register at a glance, before a word is read (colour/shape law, `30`/`31`).
Portraits do **not** fix: weak writing (voice collapse is `13`'s cover-the-names test), unclear staging (who stands where is `55`), unreadable text (`16`), or an unrecognised cast in the world (silhouette is `31`). A portrait of a character the player cannot find in the crowd is a label on a stranger.

## 3. Reference games — take / adapt / reject

- Take/adapt/reject verdicts retained as headings; research essay trimmed: 3.1 Hades (Supergiant) — painted busts over a live iso world → option C; 3.2 CrossCode (Radical Fish) — pixel portraits, text-only → option B; 3.3 Stardew Valley — counted pixel expression sets → option B, cost model; 3.4 Death's Door / Octopath — none/nameplate, and its failure mode → options A/E; 3.5 Fire Emblem: Three Houses — 2D portrait beside 3D model → warning for B/C/D.
- Sources: 0 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).

## 4. Route decision (record)

| Route | Verdict |
|---|---|
| **2D portrait busts (detailed, cast-matched)** | **LOCKED - build this** (sections 5-8, 10-11 counts/cost) |
| Nameplate + staging only | Fallback for crowd/system/missing frame (section 9) |
| Painted busts (second family) | Rejected: family clash + 3-5x cost |
| 3D-render portraits | **BANNED** - cast is 2D; never render portraits from models |
| Hero-only portraits | Rejected; tier by class (section 5) |

## 5. Expression sets, counted per character class [Proposal]

Adapted from Stardew's fixed-order grammar (§3.3), renamed for Eclipsia's register. **Neutral is the default for every line**; writers tag a non-neutral expression only where the turn matters (`13` owns the words; the tag vocabulary below is this file's proposed interface).

**Core vocabulary (closed set — adding a term is a decision, not a ticket):** `neutral` · `warm` · `hurt` · `determined` · `afraid` · `sad` · `angry` · `unique`/`unique-2` (per-class sets below).

| Class | Who | Set | Frames | Rationale |
|---|---|---|---|---|
| Hero | Elyra | neutral, warm, hurt, determined, afraid, sad, unique, unique-2 | **8** | Most lines, arc carrier. No corrupted Elyra expression: absorption in Ch.12 consumes her power, it does not corrupt her — a corrupted variant needs a canon decision (§14) |
| Companion / major named | Nia, Maren, Alba, Selene-class | neutral, warm, hurt, determined, angry, sad, unique | **7** | Recurring across chapters; one slot below hero. State variants are separate: Maren is a man, and his Ch.9+ corrupted arm/hand is a canon state layer, never a cure-state swap; Nia's set retires at her Ch.3 death and must never be reused for entity mimicry (voice Ch.8, shape Ch.10) |
| Chapter named | Named, mainly one chapter | neutral, warm, determined/angry, sad/hurt, unique | **5** | Turns covered, no full vocabulary |
| Boss / god / antagonist | Bosses, lesser gods, entity-adjacent | neutral, determined, angry, hurt, unique (+corrupted if canon) | **5–6** | Menace + defeat; warmth usually wrong |
| Functional NPC | Shopkeeper/smith/healer roles (`31` §7.2) | neutral, warm | **2** | Role read; or nameplate-only if lines are pure service |
| Crowd / villager | Modular-kit townsfolk | — | **0** | Nameplate + motif chip (§9); portraits here are pure tax |
| Narrator / system / stage direction | Non-character text | — | **0** | Portrait-free always (`55` §7.3) |

1. **Count frames, not characters, in every ticket.** "Add Selene" means 7 frames + parade + QC. §10 totals the cast this way.
2. **Expression ≠ outfit/state.** Corrupted arm, chapter costume change, injury bandage: each is a *second set* unless drawn as a layer (§6.3). Elyra's hood is off/down and never covers her head/face `[Canon §26]` — there is no hood-up variant. Default: no outfit variants in Chapter 1; story-state variants need canon + identity approval.
3. **Writers spend from the set; they do not invent faces per line.** If a scene needs a face outside the set, either the line is rewritten to a covered turn (`13`) or the set grows by decision with cost recorded. Silent per-line face requests are how 8 becomes 20.
4. **Blink/mouth animation: no** [Proposal]. Still faces, swapped on line change (`55` §11: expression changes on line, not mid-typewriter, except authored shock beat). Animated mouths imply voice timing Eclipsia does not have and multiply frames.
5. **Facing:** all busts three-quarter toward screen centre/text [Proposal]; Elyra and interlocutor mirror by side if layout ever puts portraits on both sides (`16` decides layout). One facing per character; engine-flip only where asymmetry (scarf, corrupted arm; no ear units) survives — otherwise author the second facing.
6. **Chapter growth:** new chapter = new chapter-named sets (5 ea.) + at most 1–2 new expressions for returning majors, by decision. Returning characters do not get a fresh full set per chapter.

## 6. Consistency system across the cast [Proposal]

The hard rule is one style family [Canon]. Portraits pass or fail as a *set* (`30` §9.1 family rule: invariant / variable / exceptional / prohibited stated before production). Elyra's individual approval (2026-12-28) does not approve the set; every other portrait still needs its own Neonyne verdict in parade context.

### 6.1 Invariants (every bust, every expression)

- **Template geometry:** one canvas, one crop (head + shoulders + motif prop edge), eye line at fixed height, head height within a narrow band per class (hero/major slightly larger), chin/shoulder anchors fixed. Expressions move brows/eyes/mouth/head-tilt only — skull, hair mass and costume do not redraw per expression.
- **Face construction:** one eye shape family, one nose/mouth shorthand, one line weight (or pixel cluster size), one shading ramp step count (3–5 values, hue-shifted shadows, per `30` §3.2). Age/character varies *within* the construction, never by changing construction — that is the difference between a cast and a collage.
- **Palette:** colours sampled from the character's `31` cast-matrix slot and `30` colour law; skin/hair ramps shared across cast with per-character hue, not per-character invention. Elyra protection (`31` §6) applies at bust size with extra force: no white bob + purple scarf + red eyes on anyone else; blue spine core (back only, no chest/side core, D25) is Elyra-only; blue/navy otherwise allowed (PB-D4).
- **Light:** one key direction matching world logic (`30` §6), neutral background or transparent over the `16` panel — never baked scene backgrounds, sunset washes, or per-character glow. Background plate/frame is UI (`16`/`51`), identical for all.
- **Silhouette inside the bust:** hair/headwear mass + shoulder/scarf/gown-panel shape must identify the character in black fill at display size (`31` Read 1 applied to the bust). If two busts black-fill to the same shape, redesign hair/shoulders — do not add detail.
### 6.2 Variable / exceptional / prohibited

- **Variable:** hair shape/colour (inside law), skin tone, age marks, motif prop at crop edge, faction trait (`31` §7.1: guard helmet, #14101C field + red cross heraldry, healer soft layers, church structure), expression intensity tuned to personality (CrossCode lesson).
- **Exceptional (named, recorded):** gods/entity-adjacent may break proportion/eye construction for inhuman register; corrupted variants may break symmetry. Each exception is listed on the character sheet (`31` §9) with reason — unlisted exceptions are drift.
- **Prohibited:** smooth airbrush gradients (C-language), photographic detail, per-character outline styles, baked directional sunset, saturated purple/red/white outside law, placeholder/greybox faces shipped as progress [Canon direction].
### 6.3 Production structure that prevents drift

- **Base + face layers (true layers):** each character = one locked base (hair, costume, shoulders) + expression layer(s) (brows/eyes/mouth/tilt marks) + halo H0–H4 layer (Elyra, interior alpha 0) + optional state layer (bandage, corruption veins — never a hood-up variant), each **independently editable/toggleable** with registration anchors (eye line/chin/shoulder) stable across layers/expressions/stages — a flattened bust is not a layered deliverable (cycle-21 MC check; production mechanics in 122). Expressions are drawn *on* the base, never as fresh portraits. This is the single biggest cost/consistency lever in §10: frame 2–8 cost a fraction of frame 1.
- **Cast parade sheet:** all busts at display size, neutral row + expression grid, greyscale + black-fill variants, updated in the same change as any new character (mirrors `31` §5.8 parade and `30` §9.3 line-up). No parade, no verdict request.
- **Reference governance (`30` §8):** portrait reference board = constraints with pictures (template, ramp, do/don't pairs), never "make it like Hades". External faces are never traced/copied; style references inform construction rules only.
- **Versioning:** base locked after identity verdict; expression additions append, never silently redraw approved frames. A redraw of an approved base re-triggers parade + verdict for that character. File naming in §7.3.

## 7. Production pipeline (2D portraits, installed tools only)

Installed: Python+Pillow, ImageMagick, Unfaker (allowed), Blazium import, ripgrep/Node for manifest checks. Krita/Inkscape NOT installed - never prescribe. Pixel Snapper BANNED.

### 7.1 Template + base
1. One template: canvas 128×128 source (display ~192–300 px per §8; 1.5–2.34×, **not** integer scale — [Verify] nearest shimmer on device, or author 256×256), eye line/head band/shoulder/safe-crop guides.
2. Silhouette, colour block, face (`31` order), judged at display size; limited ramp (section 6.1), binary alpha edge, black cloth gloves with gold trim where hands enter crop (torn-glove damage overlays at low HP), damage robotics LOCKED for Elyra damage states.
3. Base lock, then expression layers (section 6.3); export flattened PNG per frame from layered source (Pillow/ImageMagick scripted export); PNGs generated, never hand-edited after export.

### 7.2 Parade + gate
**Gates (2026-12-28): NOT RUN;** owner = 67 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.
- Cast parade sheet (neutral + expression grid, greyscale + black-fill) updated in same change as any character.
- Maker conformance check, then Neonyne look verdict; no independent art-QC gate. Capture in dialogue UI at phone size (section 13) before mass production.

### 7.3 Naming, manifest, atlas, import [Proposal]

- Naming: `portrait_<charid>_<expression>.png` (e.g. `portrait_elyra_neutral.png`); charid = stable dialogue speaker ID (`13` §7 ID law — never rename/reuse). State variants suffix the state: `portrait_maren_neutral_corruptarm.png` only where canon-approved. No `final_v3` names (`51` §8).
- Manifest (data, `56` owns schema generally): speaker ID → expression → atlas region, plus fallback chain (expression → neutral → nameplate-only). Dialogue data tags expression per line optionally; untagged = neutral. Validator must fail on unknown speaker/expression (extends `13` §7 checks).
- Atlas: one portrait atlas per chapter cast slice (load with chapter, unload after — streaming is `20`), padded regions (≥4 px, more if mipmapped/linear — `51` §7.4 lesson), power-of- two pages. Memory maths: 128×128 RGBA frame = 64 KB raw; 160-frame full cast ≈ 10 MB raw before compression/mips; Chapter 1 production slice (§11, 29 frames) ≈ 1.8 MB raw (proof 16 ≈ 1.0 MB).
- Import: lossless for pixel busts, mipmaps off or nearest-mipmap per `30` §3.2 single game-wide choice `[Verify in Blazium]`, fix-alpha-border on, no VRAM compression on small pixel atlases. No ASTC/astcenc (not installed); lossless PNG atlas.
- Runtime: `TextureRect`/`AtlasTexture` quads in the dialogue CanvasLayer (`16` §11.4); swap texture on line change; no per-frame allocation; portrait-less layout is the same scene with the slot hidden and text reflowing (§8).

## 8. Dialogue UI integration (interface to `16`; layout is `16`'s)

This section states portrait-side requirements only. Box geometry, typography, touch targets and scaling are decided in `16`/`29`; staging visibility is `55`. If `16` and this section disagree, `16` wins layout and this file is corrected.

1. **Size [Proposal]:** bust height = dialogue box height (~28% screen height max, `16` §6), roughly square crop, left slot, nameplate above/overlapping box edge per `16`. On a 1920×1080 design frame that is ≈240–300 px tall before safe-area margins; judge all proof art at that size on a phone, never at source size on a monitor.
2. **Text never pays for the face:** line length 45–70 chars, max 3 lines, dialogue body size floor (`16` §6/§9) hold *with* portrait shown. If both cannot fit at narrowest aspect, portrait shrinks or hides for that layout — text does not (`55` §7.3). `[Verify]` at tall-phone ratios and UI scale extremes.
3. **One face at a time** [Proposal]: current speaker only. Two-bust face-off layouts double width cost and split focus (§3.5); previous speaker is remembered via nameplate/log (`16` log is speaker-labelled).
4. **Tier rule [Proposal]:** T0 bark = no portrait (bubble/chip); T1 talk-in-place = portrait optional, default on for named cast; T2/T3/T4 = portrait on for named cast. Crowd/ functional service talk stays nameplate-only (§5). Tier definitions are `55` §2; this file only maps faces onto them.
5. **Transitions:** hard swap or ≤120 ms fade on speaker/expression change [Proposal]; no slide-in theatrics per line, no bounce. Expression change lands with the new line, not mid-typewriter (`55` §11), authored shock beat excepted.
6. **Reuse surfaces:** journal/codex character entries, party/ companion screen, dialogue log thumbnails reuse the neutral bust (Hades one-asset lesson, §3.1). No separate menu faces. Launcher/store identity is `51` §10, not a portrait crop.
7. **D-live warning:** a live `SubViewport` portrait is an extra render pass with its own camera/scene/lighting; update modes (`UPDATE_ONCE`/`WHEN_VISIBLE`/`ALWAYS`) trade freshness against cost, and container visibility switches behaviour [Sourced, §16]. Offline atlas (D-offline/B) costs one quad.

## 9. Speaker identification without portraits [Proposal]

Required as the fallback layer (crowd/system/missing frame + T0/T1) under the LOCKED 2D portraits (§0/§4) — not a competing permanent route. Layers, cheapest first; no single layer carries identity alone, never colour alone:

1. **Nameplate always:** speaker name (+ epithet on first meetings, "Maren Holt, travelling healer") in gold on dark (`16` §6), visible for every box including consecutive same-speaker lines. Unknown speaker = "???"-style honest label per `13` reveal rules, never a guessed name. Reveal guards: no Seraphine nameplate/portrait identifies the secret protector before the Ch.10 recognition; Selene is not shown in person before Ch.9; the Aevon-mimic and real Aevon must not share a nameplate that confirms either before the finale reveal; Nia's nameplate/portrait never labels mimicry.
2. **Motif chip:** small faction/role glyph beside the nameplate (healer bowl, guard red cross on #14101C, sanctuary diamond, corruption shard-break) drawn under `51` icon rules — shape + colour, reads in greyscale, one chip per faction/role, not per person.
3. **Staging agreement (`55` §5):** speaker faces Elyra/camera-cheat, stands in middle band, never behind the box; camera biases to speaker midpoint; Elyra's facing/gaze points her attention at the speaker (no floating shard/crystal pointer — ditched, D24); non-speakers still, dimmed, or cleared.
4. **Bubble/box anchoring for T0:** bark bubble tails/offset toward the speaker's head, surviving iso depth sort, max 2 simultaneous (`55` §4.2) — position identifies where nameplate cannot.
5. **Voice on the page (`13` §3.2):** voice pillars, sentence length, vocabulary in/out; cover-the-names test passes before staging is blamed. Distinct voices are identification that costs no art.
6. **Log/recap:** speaker-labelled dialogue log (`16` §6) and journal recap (`13`) repair any momentary confusion after the fact; missing a line never means missing who said it.
7. **First-meeting discipline:** introduce named speakers on-screen, in T1/T2, with epithet + motif + a line only they could say, before using them in 3–4-speaker scenes. Most "who is talking?" failures are introduction failures, not portrait absence.
If playtest still shows who-is-who confusion *with* all seven layers working, that is measured evidence for adopting B — record it as such (§13 G5) — portraits are LOCKED (PB-D10); this measures scope/tier, not existence.

## 10. Cost per character and per chapter [Proposal estimates]

Agent-studio hours, maker time only; maker conformance + Neonyne look-verdict loops add (no independent art-QC gate, PB-D14; independent QC applies to atlas/data code only) ~30–50% [Proposal]. These are planning estimates to be replaced by timed proof data (§11) — never quote as measured fact. Base+layer structure (§6.3) is assumed for B; freehand-per-frame roughly doubles B and is prohibited by §6 anyway.

| Route | First frame (base+neutral) | Each extra expression | Major set (7–8 fr.) | Chapter-named (5 fr.) |
|---|---|---|---|---|
| B pixel bust | 2–4 h | 0.4–0.8 h | **~5–9 h** | **~3.5–7 h** |
| C painted bust | 6–12 h | 2–4 h | **~18–40 h** | **~14–28 h** |
| A/E nameplate | — | — | **0** (in `16`/`55`) | **0** |


## 11. Chapter 1 minimal scope [Proposal]

Chapter 1 must not wait for portraits. Minimal scope, in order:

1. **Fallback A+E** (§9 layers 1–7) covers crowd/system/missing frames while proof art is made; it is not the chosen presentation — 2D portraits are LOCKED (§0/§4). Dialogue must work portrait-less, but shipping Ch.1 nameplate-only is a scope decision to record, not a silent default.
2. **Count the actual speakers** from dialogue data `[Verify, §1]` and record lines/speaker. If a named speaker has <3 lines in Chapter 1, they are nameplate-only in Chapter 1 whatever is adopted — faces follow line weight.
3. **Proof set (the only portrait art authorised by this file's recommendation):** Elyra, Nia, Maren, Alba × neutral/warm/hurt-or-determined/unique = 16 frames as 2D busts. No 3D-render comparison set — that route is banned (§4).
4. **Verdict ask (one digest, §14 options):** proof scope/timing and expression counts only; portrait existence and the 2D route are resolved. Show proof in real dialogue context (Second Bowl warmth, naming scene, first meal) — internal real-renderer captures; sent to Neonyne because this is an explicit look/identity verdict ask, per master-directive screenshot rules.
5. **Production set:** Chapter 1 named cast only — Elyra 8 + Nia/Maren/Alba 7 each = 29 frames, T2+ first, T1 named second; the unnamed Repairer/Trader are nameplate/functional class, no separate set by default `[Canon §31.2]` — Trader/Millow portrait design is authorised only if relevant (2026-12-28, header), and any candidate still needs evidence + Neonyne verdict before joining a production set. Schedule it *after* Chapter 1 gameplay/world critical path, or explicitly trade scope for it in the roadmap (`10`).
6. **Never in Chapter 1:** painted busts, outfit/seasonal variants, animated mouths/blinks (unless proof demands), crowd portraits, hero-only portraits, D-live SubViewport, portrait-dependent story beats (a reveal that only works if a face is shown).

## 12. Identity gate note [Canon]
**Gates (2026-12-28): NOT RUN;** owner = 67 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Portrait look is identity. Elyra's locked elements [Canon, header] must survive the bust crop recognisably — white bob mass, **crimson ring eyes at close-up**, gold halo at story stage H0–H4 with **transparent interior** (no ear units), purple scarf + inside lining (<15%), black cloak/light armour, gloves where cropped, android-flat early softening human later — and any bust that drifts her (chest/ear core shown in bust — spine core is back-only, absent in front bust — hood up by default, halo stage wrong for the arc point or interior filled, magenta/flat-dot eyes, generic anime face) fails regardless of craft.

## 13. QC gates — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = 67 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

PASS requires evidence (capture/parade/device result) attached to the ticket; maker confidence is not evidence (`58` owns verdict system; this table is the portrait slice).

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G1 Proof parade | Elyra/Nia/Maren/Alba 2D busts, display size, greyscale+black-fill | Parade sheet + timed costs | NOT RUN |
| G2 Identity | Elyra locked elements read in bust (crimson ring eyes, halo H0–H4 transparent interior, no ear/chest core, purple scarf + lining only, android-flat early → softens human later); no protection-rule breach (`31` §6) | Parade + Neonyne verdict | NOT RUN |
| G3 Phone readability | Bust + 3-line box at narrowest aspect, UI scale extremes, text floor held | Device captures | NOT RUN |
| G4 Family | Busts beside iso cast/world capture; one family, no register clash (§3.5) | Line-up capture | NOT RUN |
| G5 Speaker ID | Playtest: who spoke + what turn, with/without portraits (§9) | Playtest record | NOT RUN |
| G6 Expression read | Each expression named correctly at display size, shuffled | Blind-sort record | NOT RUN |
| G7 Atlas/import | Padding bleed, filter choice, memory vs `16` UI budget, fallback chain | Build report | NOT RUN |
| G8 Data validation | Unknown speaker/expression fails; untagged = neutral; reveal timing safe | Validator output | NOT RUN |
| G9 Cost truth | §10 estimates replaced by proof timings; chapter tax re-approved | Timed proof log | NOT RUN |
| G10 Cycle-21 + 100% done | True independently editable layers, halo interior alpha 0, registration stable; 100% done candidate packet only with validator PASS + artist review PASS (no standing artist FAIL) + integrated in dialogue UI, shown to Neonyne then (header / 126 §7.3); final only on Neonyne verdict PASS on that packet | Layer-toggle evidence + in-box capture + verdict record | NOT RUN |

## 14. Open decisions — exact asks for Neonyne

1. **Portraits exist: RESOLVED** (PB-D10 detailed 2D, never 3D-render; §0/§4). **Elyra portrait: Neonyne-approved 2026-12-28** (header; Elyra only, changed pixels = new verdict). **Trader/Millow portrait design: authorised if relevant 2026-12-28** (header; no design specified/approved, evidence + verdict still owed for any candidate). Open only: Ch1 proof-set scope/timing (§11) vs nameplate+staging fallback for crowd/missing frames — proof + Neonyne look verdict decide scope, not existence.
2. Route: RESOLVED 2D portraits (section 4); no open route decision.
3. **Tier scope:** named T2+ only, or named T1+T2+? Recommendation: T2+ first, extend to T1 only if G5 shows confusion there.
4. **Expression counts:** §5 sets (8/7/5/2/0) or smaller (6/5/4/0/0)? Recommendation: §5 for hero/major, smaller is acceptable if proof timings blow §10.
5. **Elyra corrupted variant:** canon has no corrupted Elyra (Ch.12 absorption consumes power, then she loses it); default never. Creating one is a canon + identity decision for Neonyne, not an expression-set option.
6. **Blink/idle motion:** stills only (recommended) or blink overlay if proof feels dead?

## 15. Anti-patterns and checklist

Anti-patterns (review flags):

1. **Portrait as placeholder.** Greybox/silhouette faces shipped "until art lands" — teaches players to ignore the slot; use honest nameplate-only instead [Canon: no placeholders].
2. **Hero-only faces.** §4 hybrid trap; tier by class or not at all.
3. **Freehand expression sets.** Redrawing the whole bust per expression — drift + double cost; base+layers (§6.3) or stop.
4. **Samey cast / different-game cast.** Mirror failures of the family rule; parade test catches both, alone-approval catches neither.
5. **Portrait eats the text.** Big beautiful bust, tiny cramped lines on a phone — shrink/hide portrait first (`55` §7.3).
6. **Face spoils reveal.** Portrait/nameplate reveals identity the story is withholding (`13` ledger) — honest unknown state.
7. **Expression inflation.** Per-line bespoke faces, outfit sets, seasonal variants — closed vocabulary (§5) or cost explodes.
8. **Two registers at full depth.** Animated 3D faces *and* drawn sets (§3.5) — one emotion carrier, bodies do posture.
9. **D-live by default.** SubViewport render pass for still faces (§8.7) — offline atlas unless animation is decided.
10. **Deciding by production.** Making 160 frames then asking — proof (16 frames, §11) → verdict → production, in that order.
- [ ] Speaker counted in dialogue data; class + set size from §5
- [ ] Cast matrix slot checked (`31` §7.3); Elyra protection checked
- [ ] Template/crop/eye-line obeyed; black-fill ID at display size
- [ ] Base locked before expressions; expressions as layers
- [ ] Palette sampled from law/matrix; ramp + light direction shared
- [ ] Parade updated (neutral + grid + greyscale + black-fill)
- [ ] In-box phone capture: text floor held, nameplate visible
- [ ] Naming/manifest/atlas/import per §7.3; fallback verified
- [ ] Maker checks recorded; independent code QC for atlas/data only (PB-D14, no art-QC gate); 100% candidate packet only with validator + artist + integrated, shown to Neonyne then; final only on Neonyne identity/user verdict PASS
- [ ] Timings logged; §10 estimates updated with measured cost

## 16. Sources (verbatim URLs; internal files by number)

- Sources: 14 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).
