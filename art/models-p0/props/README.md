# Eclipsia P0 street prop kit — batch B (candidates, not final)

P0 item 9 from `~/workspace/studio/p0/MODELS-NEEDED-CH1.md`. 9 files covering
the 8 entries (fence run P14 and gate P15 shipped as separate instancable
models). No characters. House (`house-blender-no-textures`, 7.4×6.2 m, 5.5 m
ridge) and trees (`tree-3agents`, A 5.2 m / B 6.2 m / C 4.8 m) used as
style/palette/scale anchors only — not remade, not included.

## Contract per prop
- `<name>.blend` + `<name>.glb` (glTF Y-up export, metres, scale 1).
- Origin at ground centre; geometry sits on z=0 (moss/stone blobs sink
  ≤0.02 m for ground contact).
- One joined visual mesh + one `COL_<name>` box collision proxy
  (semi-transparent green in .blend; strip/convert to collision shape on
  Blazium import — it is a proxy node, not a physics body).
- Shared palette: single 256×256 pixel atlas `prop_atlas_256.png`
  (4×4 cells: wood, dark wood, stone, dark stone, cream, rust, navy banner,
  iron, amber, moss, clay, straw, water, food, gold, terracotta shingle),
  Closest interpolation. One material `prop_atlas` (+ `prop_atlas_emissive`
  for lamp/stall lantern glass, same atlas). No purple anywhere.
- Heraldry: exactly one banner (banner pole), navy with one small red cross
  painted in the atlas cell. Route-marker band and table runner sample a
  plain-navy sub-rect of that cell — no cross, no emblem.
- Rebuild: `python3 make_atlas.py` then Blender headless
  `--python build_props.py`; contact sheet `--python render_contact.py`
  (renders the exported GLBs, COL hidden). Numbers in `build_report.json`.

## Measured (visual tris, COL excluded)
See `build_report.json`. All inside the 100–900 budget.

## Verdict log (maker visual passes, max 3 — not independent QC)
- Pass 1 (contact sheet from GLBs): FAIL items found and fixed —
  banner cross smeared into red/navy stripes and red patches leaked onto
  table runner + route-marker band (Blender cube cross-UV layout; fixed by
  per-face UV normalisation + plain-navy sub-rect); well rim was a solid
  disc hiding water/bucket (→ torus rim, bucket raised); gate arch floated
  above pickets (lowered); straw cones read as party hats (→ flattened
  mounds); labels white-on-pale/clipped (→ dark, wider ortho); shingle cell
  brown → house-anchor terracotta; material names carried `.00x` suffixes
  (orphan purge added).
- Pass 2: banner navy + one small red cross reads correctly; runner/marker
  band plain navy, no emblem leak; gate arch connected; terracotta well
  roof matches house anchor; scale vs anchors sane (banner 3.94 m and lamp
  3.13 m under the 5.5 m house ridge and 4.8–6.2 m trees; stall/well
  ≈2.7 m). Remaining nits fixed for pass 3: well water disc sat under the
  ring's stone cap (raised into the rim), contact-sheet edge labels clipped
  (wider ortho). Stall sacks read as pale rocks at distance — accepted
  candidate nit, not a blocker.
- Pass 3: PASS (maker check) — well water reads, banner cross correct, labels legible; no blocker. Stopped at 3 passes.

## Limits / not done
- Candidates only: no independent QC, no Blazium import proof, no device
  FPS/touch, no LOD1 (stall/well LOD1 still owed per P0 table), no
  day/night emissive proof in engine.
- Flat-shaded chunky forms + pixel atlas; texel density is per-face cell
  mapping, not a locked 64 px/m unwrap — density varies with part size.
- COL proxies are axis-aligned boxes (lamp/banner COL is a slim box around
  pole+base; lantern/arm overhang has no collision).
- Fence gate leaf is modelled ajar as one joined mesh — not hinged/animated.
- Stall goods are low-detail clusters; no alpha cards anywhere.
