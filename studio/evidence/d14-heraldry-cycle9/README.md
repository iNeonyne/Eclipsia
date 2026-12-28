# D14 navy heraldry replacement — cycle 9 (maker lane)

Date: 2026-12-28 · User approved choosing approved ink/heraldry internally;
navy stays a violation; no asset deletion. No git add/commit/push;
`workflows/` untouched. **Maker only — independent code QC owed;
look/identity verdict is Neonyne's (NOT RUN here).**

## Chosen replacement (D14)
**Warm ink-black field + red cross/accents + gold trim.**
Reserved meanings unchanged: white = crystal, purple = corruption/Elyra
lining, red = eyes/gems/telegraph/heraldic cross.
- Field base: existing `UiKit.INK` `#262018` (Color 0.15, 0.125, 0.094).
- Cloth/panel ramp from recolour: panel centre `#211C15`, banner mid
  `#31291E`, highlights warm-dark; shading preserved (see mapping).
- Red cross and gold trim/fittings: existing pixels, untouched.

## Previews (for Neonyne look verdict)
- `preview_banner_before_after.png` — banner navy → ink-black, red cross + gold finial kept.
- `preview_panel_before_after.png` — HUD panel navy → ink-black, gold border kept.
- `panel_before.png` / `panel_after.png`, `banner_before.png` / `banner_after.png` (native size).

## Assets recoloured (filenames kept — legacy names, documented)
Keeping filenames avoids breaking theme/UiKit/test/manifest/import refs;
names are now inventory/legacy only, pixels are ink. Rename is a later
integrator call with all refs updated.
- `game/assets/ui/panels/panel_navy.png` (theme `eclipsia_ui_theme.tres` +
  `UiKit.PANEL_PATHS["hud"]` unchanged, still resolve).
- `game/assets/world/west/props/west_prop_banner_navy.png`.
- `west_prop_banner_navy_e.png` / `_n.png` **not recoloured, deliberately**:
  `_e` is emissive (all black where unlit, 0 navy), `_n` is a normal map
  (RGB encodes surface direction; its blue is +Z, not colour). Recolouring
  either would corrupt lighting. Validator navy counts on `_n` are a
  false positive for colour law.
- Method: `recolour_navy_to_ink.py` in this dir (PIL). Blue-dominant field
  pixels (B>R+15, B≥G, R≤G+10 — covers validator navy+blue, excludes
  purple/red/gold) → `(0.45B, 0.38B, 0.28B)` warm ink ramp. Alpha and all
  non-field pixels byte-identical in value; sizes unchanged.

## Navy pixel counts (sprite_validator, alpha>16; --no-directions)
Validator JSON: `validator-{panel,banner}-{before,after}.json` in this dir.
(Tier/cell/feet fails in JSON are character-sprite checks, not applicable
to a panel/prop; navy/blue counts are the D14 metric.)
| Asset | Before navy | Before blue | After navy | After blue | Red px (kept) |
|---|---:|---:|---:|---:|---:|
| panel_navy.png 256×256 | 57,296 | 20 | **0** | **0** | 0 |
| west_prop_banner_navy.png 276×671 | 48,065 | 17,408 | **0** | **0** | 2,358 → 2,358 |
Unique navy-or-blue before: panel 57,316/62,408 (91.84%),
banner 48,065/82,802 (58.05%). Field px recoloured: panel 57,352,
banner 51,617 (includes near-navy fringe). Alpha channel identical
before/after (checked pixel-wise).

## Code
- `game/scripts/world/greybox_briarford.gd`: `C_NAVY Color(0.12,0.16,0.38)`
  → `C_INK Color(0.19,0.16,0.12)` (warm ink-black cloth mid-tone), plaza
  banner use + comments updated. `grep C_NAVY game/**/*.gd` = 0 hits.
- `game/tests/gdscript/test_town_cycle2_lane.gd`: asserts `C_AWNING != C_INK`.
- `game/scripts/ui/ui_kit.gd`, `dialogue.gd`, `hud.gd`, `compact_hud.gd`,
  `front_end_flow.gd`, `briarford_models.gd`, `test_ui_kit.gd`: navy/gold
  surface comments → ink/gold (D14), legacy filename + residual-kit note.
- Maker check only: `gdparse` on all 9 edited .gd files OK. Engine/headless
  test NOT RUN (independent QC owed).

## Canon/docs text updated (studio/story/docs; not workflows/)
Heraldry descriptions navy→ink-black/red/gold and D14 decision recorded in:
`docs/docs/{00,01,02,04,07}`, `story/{ART_AND_LEVEL_DESIGN_BENCHMARK,
DECISIONS_NEEDED,PIXEL_ART_PRODUCTION_BIBLE,framework,gdd-canon,plan,
story-asset-list}.md`, `story/chapter1-assets/{SPEC,QC-RUBRIC}.md`
(signal row, hex `#1E2A5A`→`#262018` ramp, §3.1 navy=0 + ink limits),
`story/content/*`, `story/first-area/PIXEL-ART-PILOT.md`,
`studio/{CREATIVE-DIRECTION…,MODELS-WHOLE-GAME,06-VERTICAL-SLICE-PREP,
LEDGER,CURRENT,STATUS,GATE-MAP,03-ROADMAP-P0-P1}.md`,
`studio/p0/MODELS-NEEDED-CH1.md`. Plus kit/asset READMEs and the
`west_prop_banner_navy` heraldry note in props `manifest.json`.
Retained as history/inventory (not rewritten): evidence/, tickets,
CHANGELOG, dated decision proposals, QC-ENVIRONMENT/QC-SHRINE/QC-UI-AUDIO
records, historical measured rows in QC-RUBRIC/SPEC, manifest filenames,
`var_stall_canopy-navy` registry entries. Remaining "navy" in canon =
violation statements.

## Residual navy — overall still FAIL (honest)
This lane applied the named panel + banner + code token + canon. Still navy,
purge owed in follow-up asset pass(es): rest of UI kit by construction
(buttons/bars/panels/nameplate/quest/settings/title/atlas/splash/portrait
backgrounds etc. — pre-recolour scan found ~130 UI files with navy/blue
mass, e.g. inventory/settings/skilltree panels 182,244 px each),
`west_prop_banner{,_flip}.png` 171,577 px each, `west_prop_banner_broken.png`
48,037 px, character navy on record (shrine_keeper 27.83%, remnant banner
15.96%, messenger 8.53%, remnant_soldier 5.08%), `var_stall_canopy-navy.glb`
(not placed). No assets deleted.

## Verdict
D14 heraldry chosen + applied to named code/assets/canon: **done (maker)**.
Navy removal overall: **FAIL** until residual asset passes above.
Code QC: **owed (independent)**. Look verdict: **Neonyne's, NOT RUN**.
