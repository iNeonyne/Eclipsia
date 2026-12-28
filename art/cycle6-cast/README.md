# Cycle 6 — Cast/Audio/UI (candidate prep only)
Status: candidate/prep. No live edits, nothing final (strictly-final=10,
Gate0/2 licence BLOCKED unchanged). Listening Neonyne-gated NOT RUN;
compile/device/playtest/screenshots NOT RUN/OFF.

## 1. Mutation harness shipped (QC recommendation)
`mutation_harness.py` — reusable, temp-copy only (live + cycle5 src
untouched): clean control must exit 0; 7 mutations (Cycle5's 6 + QC's
close-width 112→40) must each exit 1 AND name the expected FAIL check
(survivor or wrong-check = harness FAIL; missing anchor = loud FAIL
for src drift). Defaults to `../cycle5-cast/` validator+src;
`--validator/--src` override. Runs validator `--fast --skip-patch`
(src-geometry; cast/audio NOT RUN in that mode). Evidence:
`mutation-harness-run.txt` exit 0, 7/7 killed + control PASS.

## 2. Portrait integration prep (exact paths, 0 exist today)
Verified: `find Assets -iname '*portrait*'` = 0; DialogueBox draws
name plate only (`Assets/Presentation/Dialogue/DialogueBox.cs`,
plate 360x44 ref at box+28,+16; body box+36,+74 w-72). Speakers
(`Assets/Gameplay/Dialogue/DialogueSession.cs`): elyra|nia|maren|
alba|stage (stage = no portrait). GAME-FORMAT reserves right zone
for portrait "later, if approved" — approval still owed, do not wire
silently. Proposed exact deliverables (pure 2D, face-module swaps,
same construction/palette as CHAR sheets; Maren must read male):
- `Assets/Resources/Production256/PORT_Elyra_Sheet_256.png`
- `Assets/Resources/Production256/PORT_Nia_Sheet_256.png`
- `Assets/Resources/Production256/PORT_Maren_Sheet_256.png`
- `Assets/Resources/Production256/PORT_Alba_Sheet_256.png`
  (+ `.meta` each, spritePixelsToUnits=256, Point filter, ASTC 6x6
  per Docs/PERFORMANCE-BUDGETS UI/faces rule; Presentation pair +
  manifest_256.json entry + asset_naming_manifest registration,
  mirroring CHAR_* convention)
- Sheet contract: 512x512 cells, cols neutral|smile|hurt|determined
  (2048x512), transparent, magenta=0, identity anchors locked to
  CHAR sheet (Elyra: white bob/red eyes/gold halo+ear units/purple
  scarf only). Loader prep: `ProductionArt.UiTexture` loads
  `Resources/Production/UI/<name>` — portraits are NOT UI-plate
  sized, so add `ProductionArt.PortraitTexture(speakerId)` loading
  `Production256/PORT_<Name>_Sheet_256` (integrator, not done here);
  DialogueBox draws it in right zone only if non-null, body width
  shrinks accordingly (re-run choice-stack geometry validator).
- QC owed: side-by-side vs CHAR S-idle white/dark/phone-size,
  expression = face swap only, in-engine dialogue screenshot.

## 3. Dash integration prep (exact paths)
Verified absent: Elyra sheet `CHAR_ElyraCHoodOff_Sheet_256.png`
3072x6144 = 6 cols (idle0,idle1,walk0-3) x 8 rows; `ElyraSprite.cs`
Cols=6, moving=walk only — no dash/attack/hurt state read (dash
logic exists: ElyraController/DashRules 3.6u/0.32s, i-frames
0-0.26s). Trail VFX exists separately (below) ≠ body frames.
Proposed exact deliverables (extend, don't replace idle/walk):
- `Assets/Resources/Production256/CHAR_ElyraCHoodOff_Action_Sheet_256.png`
  512x768 cells, 8 rows S..SW, cols dash0|dash1|attack0|attack1|
  attack2|hurt (3072x6144, same pivot 128/768, foot y=640)
- `Assets/Resources/Production256/CRY_ElyraWhiteShards_Action_Sheet_256.png`
  same grid (shards separate layer, canon §26, never baked in)
  (+ .meta/manifest/naming pair as above; canvas-cap split owed —
  6144 > 3072 Android cap, same residency debt as existing sheets)
- Integrator prep in `Assets/Presentation/ElyraSprite.cs`: load
  action sheets beside Preferred/Shard paths; state priority
  hurt>dash>attack>walk>idle from controller/CombatLoop dash state;
  dash frames span 0.32s (2 frames @0.16s), hurt flash already 70ms.
  Missing action sheet = loud error, no silent walk substitution
  (existing no-fallback rule).
- QC owed: dash read at phone size, foot-pivot/no-slide, sorting,
  device touch-dash. NOT RUN.

## 4. Shard-weapon art delta (measured)
- Wired: `CRY_ElyraWhiteShards_Sheet_256.png` 3072x6144, opaque
  0.5%, magenta 0, near-white 38.2% of opaque; loaded by
  ElyraSprite as separate layer synced row/col with body. Idle/walk
  only — no dash/attack shard poses (delta = §3 action sheet).
- Unwired: `Assets/Presentation/Production/VFX/CrystalDualBlades/
  vfx_shard_blades_states_sheet.png` 384x288, opaque 11.9%,
  magenta 0, near-white 30.6% — zero .cs references, no Resources
  copy, legacy small canvas (not 256 PPU contract). Delta: either
  re-author at 256 (512x768-cell weapon layer synced to attack
  cols) + Resources copy + registry entry, or retire it; do not
  upscale/wire as-is.
- Form icons wired via ProductionArt.cs:1043-45:
  `form_dual_blades_hd.png` 261x264, `form_sword_hd.png` 223x304,
  `form_scythe_hd.png` 293x324 (CastHD, legacy HD, candidate).
  Sword/Scythe are Ch2/Ch4 forms — Gate 1A = Dual Blades only;
  no new form art owed this cycle.
- Dash trail (not weapon): `vfx_dash_trail_sheet.png` 480x64
  unwired-by-name; wired trail is `VFX_Q5DashTrail_Sheet.png`
  2304x192 via VfxRegistry/EnvVfx256, magenta 0.
- Audio twin exists: sfx_dual_blades_assembly (DialogueBox
  ch1_sanc_009), sfx_crystal_morph, sfx_dash_1/2 — listening
  Neonyne-gated NOT RUN.

## Still open
Portrait approval + art, dash/attack/hurt art, shard-blades
re-author/retire decision, canvas-cap split, cycle5 patch still
unapplied live, listening/compile/device/playtest NOT RUN.
