# Elyra cycle16 lane A — colour/identity fix (CANDIDATE)

Date: 2026-12-28. Status: **candidate, maker conformance only — user
look/identity verdict owed (NOT RUN).** Nothing integrated; no git/commit/
push; `workflows/` untouched. Rebuild: `python3 build_colour_cycle16.py`
(reads cycle15 masters in `studio/evidence/elyra-final-cycle15/layers/`,
writes only this folder).

## Artist FAIL → fix

| FAIL | Fix |
|---|---|
| Crimson eyes read magenta | Iris px (front 98, side 29) recoloured to crimson ramp `#7a0a16/#a81220/#cd1e2c` (reserved palette slots so quantization can't merge them to brown). Survives cell downscale: 26 crimson px front cell, 8 side. |
| Purple over-saturated | Hue 255–335 px desaturated ~48% toward luminance, value ×0.94, red pulled down (magenta→violet). Mean saturation 170/194/180 → 114/144/128; mean hue 284/278/289 → 268/269/272; purple share 11.5/18.5/14.2% → 7.2/10.1/11.2%. |
| Scarf too long/dominant | Tails shortened with V-point tips: front end y472→~408, back y604→~474, side tip (450,494)→~(410,440); white side tip dropped as detached. Removed 2,697/6,234/3,890 px; enclosed holes filled (24/159/32 px), no transparent-through-body. |
| Black sinks into dark | Dark px value-lifted `V' = 19 + 0.78V` (cap 80), violet blacks neutralised to cool black; 1px cool rim `#505a6e` on black-mass silhouette only (not around skin/hair): 3,186/2,475/2,796 px. Near-black (max<45) share 45.9/50.2/52.4% → 25.9/41.6/33.4%. Back stays darkest — rim/spine/scarf carry separation there. |
| Gold legs dominate | Gold below y445 desaturated/darkened to antique bronze and thinned (interior gold → dark armour, outline ring kept: 177/404/385 px). Halo/dress gold untouched. |
| Spine dotted | Old orb frame/panel erased (4,113 px); one continuous segmented channel y172–326, 15px wide, dark housing + antique frame line, blue core `#8ec8f0/#3c80c0/#1c5094`, dark separators every 18px (9 segments), unbroken centre line per segment, inside existing torso alpha only. |

Shared palette: masters snapped to one 124-colour union palette
(`palette_cycle16.json`, ≤128; crimson/spine/rim slots reserved).
Cells: premultiplied BOX 0.5×, binary alpha, snapped to same palette
(97/120/109 colours).

## Deliverables

- `elyra_{front,back,side}_master_512x768.png`, `elyra_{front,back,side}_cell_256x384.png`
- `preview_darktown_truescale_cell1x.png` — **true scale**: 256×384 runtime
  cell at 1× on 1280×720 dark-graded town, feet aligned, soft contact
  shadow (preview-only). `..._2xNEAREST.png` is an inspection upscale, not
  true scale. Town grade = daylight capture ×(0.30,0.34,0.48)+vignette,
  not an in-game night capture.
- `preview_before_after_dark.png`, `preview_crops_before_after_2x.png`
  (head/legs/spine before|after)
- `palette_cycle16.json`, `metrics.json`, `build_colour_cycle16.py`

## Validator

`tools/studio/sprite_validator.py --tier elyra --master --no-directions`
on masters: **PASS**; on cells: **PASS**. WARNs inherited from cycle15
geometry (body height 730–738 vs 600–728, bbox bottom vs feet line) —
not rescaled to hide them.

## Caveats for look verdict

- Eye crimson is deliberately saturated to read at cell scale; may read
  hot/glowing at master size — user call.
- Scarf shortening is a geometry edit (pointed tips), not just colour;
  back tail now ends at hip, side tail no longer streams past the skirt.
- Spine channel is straighter/more mechanical than the old orbs; width
  and segment count are candidate choices.
- Layer split (body/scarf/halo/core) not re-exported this lane; masters
  are composites. Re-splitting owed if this look is approved.
