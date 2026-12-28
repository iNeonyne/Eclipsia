# Elyra — 16-direction candidate set (NOT final)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Status: **candidate, pending independent QC + playtest/device proof. Not final.**
Identity C hood-off locked from the approved reference + 16-dir test sheet
(`33710e3c`): short white bob, red eyes/gems, thin gold halo, round gold ear
units, hood-down tattered black cloak, purple scarf/lining ONLY, black armour
dress, mechanical gloves/boots, no blue outfit. White crystal shards are a
**separate layer, never baked into the body sheets**.

## Layout
- Cell 160×168, body height 148 px, foot row y=160, pivot (80,160) foot-centre.
  Display at 112 px tall (scale 0.7568) per Ch.1 scale anchor.
- Sheets: rows = 16 directions in rig order
  `E,ESE,SE,SSE,S,SSW,SW,WSW,W,WNW,NW,NNW,N,NNE,NE,ENE`, cols = frames.
- Actions: idle 4f@6fps, walk 6f@10, run 6f@12, dash 4f@16, attack 6f@14, hurt 3f@12.
- Per action: `elyra_<action>.png` (body), `_normal`, `_emissive`
  (red eyes/gems + gold halo/ear units only), `elyra_shards_<action>.png`
  + shard `_normal`/`_emissive`, `elyra_<action>_labelled.png` (QC grid, foot line).
- `elyra_16dir_base.png`, `elyra_shard_0..4.png` (+normal/emissive in project),
  `elyra_atlas0.png`+`elyra_atlas.json` (spright, 464 body frames),
  `elyra_spriteframes.tres` + `elyra_shards_spriteframes.tres`
  (96 animations each: `<action>_<dir>`), `elyra_manifest.json`,
  `frames/` individual body frames, `build_elyra.py`/`make_tres.py` (rebuildable).
- Project copy: `Eclipsia-Godot/assets/characters/elyra/` incl.
  `elyra_test.tscn/.gd` AnimatedSprite2D proof + `elyra_engine_capture.png`
  (internal real-Blazium-renderer capture, xvfb; not for chat/publish).
  Autowork: `tests/gdscript/test_elyra_spriteframes.gd`.

## Cut route
Per-asset key **green #00FF00** (absent from Elyra; magenta rejected — purple
scarf; white rejected — white hair/crystal). Source bases flood-cut, composited
on green, `pixfix --chroma-key 00FF00 --chroma-tolerance 0.25 --no-quantize
--grid-size 2`, then despill/choke, binary alpha.
Validation (all 6 body sheets): green fringe 0 px, semi-alpha 0 px,
pixels below foot row 0.

## Direction sources / mirror audit
The 16-dir test sheet duplicates SSE/N and lacks SSW/SW/WSW/ENE. WSW+WNW came
from a new green-key generation (its SSW/SW figures came back SE-facing and
were rejected). SSW←mirror(SSE), SW←mirror(SE), ENE←mirror(WNW): halo/ear
units/armour are symmetric; thigh strap repainted to skin; scarf tail reads as
trailing cloth on the other side; cloak tear pattern mirrors (visible on close
turn inspection). All other 13 directions are unmirrored source art.

## Honest animation limits
Frames are integer band transforms (bob/lean/lunge/cloak sway/leg-band swing)
of the locked directional bases — identity/scale/foot registration are exact,
but there is **no redrawn limb articulation**: arms don't swing, walk/run legs
move as a lower band under the cloak (some sliding), attack is a body lunge +
separate shard arc, hurt is recoil + red flash frame. Normal maps are
luminance-gradient derived, not hand-authored. Shard layer shows 5 countable
shards (2 extracted from hero reference + flip/scale variants), not the full
12-shard pool. Final quality needs hand/redrawn keyframes per direction,
independent QC, in-game playtest and device proof.

## Proof run 2026-12-27
Blazium 0.9.149 headless import PASS; Autowork full suite 200 tests /
4590 passing asserts / 0 failing (incl. both Elyra SpriteFrames tests);
xvfb real-renderer capture saved and inspected internally (16-dir row +
6 actions, shards separate, feet on shadow line).
