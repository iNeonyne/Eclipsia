# Eclipsia variations + unified manifest system

Deterministic variant generation from any cut asset + one manifest schema
merging every team's format. Candidate tooling only — nothing here is final
(independent QC decides final, master ruling 5), nothing published.

## Run
```
python3 variations.py self-test
python3 variations.py all            # merge all ch1-assets team manifests,
                                     # generate batch10 variant pack + masks,
                                     # validate, contact sheet -> out/
python3 variations.py all --normal-mode regen   # re-run spritefusion normals
python3 variations.py merge --manifests <paths...> --src <asset dir>
```
Deterministic: seed = sha256(name|variant|transform); same input → same
pixels, placements, masks, hashes. No timestamps in outputs.

## Variants (per cut asset: diffuse + optional `_n`/`_e`)
- `flip` — mirror; pivot mirrored; normal R-channel inverted.
- `palette` — hue-isolated swap: one hue band (cosine falloff) shifts;
  **palette semantics protected** — white crystal (V>.82,S<.18), purple
  corruption/scarf (255–330°), red (<14°/>346°), navy (205–262°, dark,
  B>R+20) pixels are byte-identical after, verified per asset
  (`quality.palette_protection.protected_changed_px == 0`), and the chosen
  delta must create ~0 new semantic entrants. Auto band = dominant
  non-protected saturated hue; delta preference +35/−35/+60/−60/+25/−25.
- `scale_down2` — integer scale only (non-integer refused): upscale nearest,
  downscale area-average + alpha threshold, recorded lossy.
- `cluster` — seeded arrangement (veg/props): base/flip/palette/scale copies
  at iso offsets, foot-Y painter order, `cluster_placements` in manifest.
- `fence_run|fence_corner|fence_end` — fence/wall tiling pieces with
  `tiling` metadata: axis, `step_px` (default 2:1 up-right, +0.85W/−0.425W),
  `join_overlap_px`, sockets, polyline collision. Corner = NE+NW arms.
- Ground transition masks `ground_transition_{edge_ne,edge_se,edge_sw,
  edge_nw,corner_n,corner_e,corner_s,corner_w}.png` — 512×256 diamond,
  seeded organic wobble, binary alpha, inside-diamond only.
  `ground_composite(A,B,mask)` applies them.

Normal/emissive regenerated per variant by exact transform of source `_n/_e`
(palette leaves geometry → normal carried; emissive hues shift with diffuse;
emissive alpha normalised to diffuse — some team files ship opaque alpha).
`--normal-mode regen` re-runs `spritefusion-sprite-normals` instead.

## Unified manifest (`manifest_schema.json`, out/manifest_unified.json)
Every entry: `name, variant, team, status, key_colour{name,hex}, cut_route,
files{diffuse,normal,emissive}, size_px, pivot{x,y,anchor}, collision
(ellipse_footprint derived+needs_review | polyline), sort{foot_y},
hash{sha256,pixel_sha256,source_sha256}, source{prompt,source_file},
lossy_steps[], light_direction, ground_shadow_baked, provenance{parent,
transform,params,seed}, quality{...}, consistency{...}`.
Merge absorbs team dialects: assets list/dict/bare strings,
`normal|normal_file`, `key|key_colour|key_color|key_hex`, team-level
defaults, `final.size`. Missing facts stay `null` + listed in
`quality.missing_fields` — never invented. Night/emissive later = new
`variant` rows, no restructure.

## Validation (out/validation_report.json)
Duplicate file+pixel hash groups (one-canonical-copy rule), binary alpha,
size ≤4096, fringe==0 + interior key (magenta metric `min(R,B)-G` with
hue 285–330°/s>0.45 guard so purple corruption can't false-positive),
transparent corners, normal/emissive size+alpha match, protected-pixel
invariance, missing source prompts. FAIL list is explicit, never hidden.

Palette entrant rule: pixels that would newly enter a protected class (or
purple-look hue 245-330) are reverted to the original colour, so
`semantic_entrants_px == 0` by construction; reverted count is recorded.
Auto band/delta scoring minimises reverted + sickly yellow-green landing.
