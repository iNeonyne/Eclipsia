# Eclipsia Chapter 1 — single asset-status ledger (refreshed 2026-12-27 Agent B; tree unfrozen, ground overhaul running)

One place for candidate/final/missing. Machine copy:
`asset-status-ledger-ch1.json` (same folder). Status words per
eclipsia_game_dev: **final** = independent QC pass (checker≠maker:
consistency + measured rubric + in-engine playtest, device where
applicable); **candidate** = integrated/staged, QC pending or FAIL-final;
**missing** = not yet made/wired. Tree is moving under parallel teams —
counts are a stamped snapshot, re-derive before quoting at a gate.
Maker teams own status changes; QA/release owns this ledger's check.

## Headline reconciliation
- **Strictly-final: 10** (HD props only). Everything else candidate/missing.
- Registry candidates: **141** city-world (`asset-registry.json`, 10
  categories, staging `your_files/city-world-assets/`, QC 0 fail/0 warn
  after fix) — of which **16 integrated** as `CityWorld256` (+2 art-team
  houses reused; 44 placements), rest staged/unplaced candidates.
- Production256: **35** top-level PNG sheets (38 recursive under
  `Resources/Production256` in the Q-11 denominator — different
  denominators, S4) (16 env/tile + 17 cast/FX +
  Elyra C body + white shards), all registered in `manifest_256.json`
  2026-12-27. Cast sheets exceed Android cap (6144 vs 3072, ~128
  effective PPU) — density decision owed, validator fails truthfully.
- Next dressing batch: **18** candidates in `Ch1Next256` (8 base + 10
  variants/states, palette-quantized ≤160 colours), 0 integrated.
- Brief said "141+16+12": no 12-count family exists on disk/docs; the
  third batch on disk is the 18 above. Flagged, not invented.

## Ledger by family
| Family | Count | Status | Evidence / owed |
|---|---|---|---|
| HD props (shrine states, house, tree, wagon, crystal, dead tree/grave, signpost, stall, bush, well) | 10 kinds (11 PNGs incl. sheet) | **FINAL** | 10/10 re-QC PASS, sorting walk-test 10/10, Unity screenshots; no POCO claim (static props owe none per-asset) |
| Elyra C hood-off body + white shards (256 PPU sheets) | 2 sheets | candidate | Identity approved by Neonyne; independent QC/playtest/device owed; full action set (combat/dash/hurt) missing |
| Cast HD (Nia/Maren/Alba/enemies/boss etc.) | 41 PNGs | candidate, FAIL-final | Single south pose, no 8-dir sheets; cast side-by-side + density gate owed |
| Cast256 8-dir sheets (`Production256/CHAR_*_Sheet_256`) | 17 PNGs (10 characters incl. Caster/Bruiser + 7 FX) | candidate, FAIL-final | Registered + integrated; independent QC/playtest/device owed; Tomas/Vey 256 missing; **Android canvas-cap fail**: 6144-high canvas vs 3072 cap = ~128 effective PPU until split/cap decision |
| City-world registry pack | 141 (10 cats: variants 28, interiors 16, world-nature 16, city-dressing 14, shops 14, terrain 13, city-arch 12, arch-modules 10, settlement-props 10, houses 8) | candidate | Smooth-shading colour counts (34k–154k) block final; quantize/re-author + re-QC per batch |
| CityWorld256 integrated subset | 16 | candidate | In-engine placement/sorting/walk-test done; palette + lit-window/daytime fixes owed |
| Production256 env/tiles | 16 | candidate | Validator-clean; placement anchors for 13 unplaced; integration + QC owed |
| Ch1Next256 dressing | 18 | candidate | Quantized, alpha/dims asserted 18/18; 0 integrated, placement+QC owed |
| Legacy Production env (PPU48/128 mixed) | 78 PNGs | candidate/rejected mix | PPU48 env rejected by Neonyne where still rendering; HD tiles FAIL 12/12 earlier — superseded by 256 sets, do not promote |
| Sanctuary shrine legacy states | 15 PNGs | replaced/candidate | HD shrine (in Final-10) is current; v3 sheets history |
| UI sprites | 114 PNGs (113 cited in docs) | candidate | Device touch/HUD proof owed; OnGUI layout still code-drawn |
| VFX (4 sets V-01..V-04) | 7–8 sheets | candidate, **FAIL-final all 4** | Re-QC + telegraph measurement + POCO FPS owed |
| Audio (music stems/ambience/SFX) | 123 clips, **116 wired**, 7 unwired (no owner systems) | candidate, 0 final | LUFS −18±2 ✓; listening + POCO speaker/headphone mix owed |
| Crystal forms (Dual Blades/Sword/Scythe art) | placeholder only | **missing** (production) | Gate 1A = Dual Blades + Dawnbrand only; form art after basics |
| App icon / splash | Icon B crystal eclipse picked by Neonyne 2026-12-27; integrated `Assets/AppIcon/` (legacy/round full art + adaptive bg/fg/monochrome) | integrated candidate | All 18 Android slots filled in ProjectSettings; on-device launcher mask check owed; splash still owed |
| Ground overhaul pack (Production256/Ground + GroundAtlas) | 317 pack candidates represented, 380 integrated files, 1 atlas page 8192² | candidate, 0 final | Integrated 2026-12-27, Docs/GROUND-OVERHAUL.md; independent QC/playtest/POCO owed; animated water + field/graves families owed |
| Map (West, Tiled `Maps/west.tmx` → generated `TiledWestMap.cs`) | 128×128 iso, 495 props at last layout snapshot (ground overhaul in flight) | candidate | Greybox-proven routes; dressing/QC/device owed; Aldenmere later gate |
| Dialogue Ch.1 (Ink, 9 triggers) | 104 lines | candidate | Validator 14/14; in-game feel/device owed. Later chapters: not authorised |
| Placeholder set on disk | unreachable remnants cited in QA audit | retired | Must stay unwired; removal is a Neonyne delete gate — not done here |

## Missing before Gate 1A-Production (not exhaustive design list)
Elyra full actions + cast/enemy/boss 8-dir sheets; VFX final pass;
256 tile transition pieces (20/pair cited); UI/audio device proof;
splash integration + on-device launcher-mask check (Icon B already
integrated candidate, all 18 slots filled — S8); credits/privacy/
changelog artefacts (drafted in
`RELEASE-PLAN-CH1.md`); POCO install/touch/120 FPS thermal verdict;
fresh packaging proof on a frozen tree. Gate 1A (both sub-gates):
**not passed**.
