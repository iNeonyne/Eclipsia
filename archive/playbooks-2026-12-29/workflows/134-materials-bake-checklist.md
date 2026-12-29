# 134 — Materials-to-Game Bake Checklist (3D Town Props)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: materials-to-game bake checklist for 3D town props — high→low, UV/channels/padding, AO/normal/roughness bake, export + in-engine proof. Look/palette/density = 04, modelling/export craft = 12, manifest = 129, character texture = 141, verdict = 126/58. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 134 maker; unblock = body evidence (§9).

One prop, one pass, in order. This file sequences checks owned
elsewhere; it sets no new look, size, palette, or budget. On any
conflict the owner file / BOUNDARIES wins. Default Eclipsia town
material is **albedo-only** (`04`): every extra map below must be
justified in the brief, or it is bloat that embeds in the GLB.
**Never Elyra/cast:** 3D town props only — no PBR/normal/
roughness bake, material swap, or emissive-crystal treatment
is routed onto the 2D sprite cast (121/133); town emissive
crystal ≠ Elyra's Dual daggers and never implies floating
idle crystals (0, D24).

## 1. Route pick — bake only what the prop needs

| Route | Use | Maps shipped |
|---|---|---|
| A. Flat / palette-swatch | Clutter, trim, kit pieces sharing a sheet | Shared atlas/palette albedo only |
| B. Painted/procedural albedo | Standard + hero props (well, shrine, gate) | Albedo (+ emissive if lit: lamp/window/crystal) |
| C. High→low bake | Sculpt detail must survive on low-poly (statue, hero rock) | Albedo + normal and/or AO; roughness only §4.3 |

- [ ] Route + brief recorded: footprint/pivot, reference prop
  (well/stairs), day/night role, emissive yes/no.
- [ ] No route C by habit: if silhouette + albedo clusters read at
  gameplay zoom, stop at B — normal maps fight flat texels (`12`).

## 2. High → low (route C; skip A/B except §2.2)

### 2.1 High-poly source
- [ ] High in `HIGH` collection, never exported; pair named
  `<prop>_high` / `<prop>_low` so Selected-to-Active is unambiguous.
- [ ] Detail finer than the final texel (128 px/m, §5) removed or
  exaggerated — sub-texel sculpt bakes to noise/shimmer.
- [ ] High and low aligned in world space, same scale/pivot;
  transforms applied on both (scale 1,1,1; rotation 0) before bake.

### 2.2 Low-poly target
- [ ] Silhouette reads flat-black at gameplay size; footprint honest
  for collision; bevels on hero edges, support loops where the bake
  would skew on long thin triangles (`12`).
- [ ] Zero n-gons in export copy; quad master kept, triangulate the
  export copy so the quad split is chosen, not exporter-guessed.
- [ ] Mirrored shells: one side offset +1 U outside 0–1 for the
  bake, moved back after (§3) — overlapping islands bake garbage.

## 3. UV, channels, padding

- [ ] One UV set by default. UV2 only if lightmap baking is adopted
  by recorded decision — never reserved "just in case" (`12`).
- [ ] Seams hidden (underside/back/under eave/inside well), on hard
  edges and material borders; sharp edge = split normals = split UVs.
- [ ] Texel density = locked **128 px/m town** (`04`/BOUNDARIES),
  checked per island (`island_px / island_world_m`), spread ≤ ±10%
  on kit pieces sharing a sheet; exceptions written in the brief.
  Checker squares square and same size beside the well/stairs.
- [ ] Padding ≥4 px at 256 (scale with size) between islands and
  atlas cells, **plus edge dilation** into the margin, so mip
  levels pull edge colour, not neighbour/background (`04`/`12`).
- [ ] Tiling material in its own texture — never inside an atlas
  cell (repeat wraps the whole atlas). Trim strips tile along U.
- [ ] Channel plan written before baking, no orphan maps:

| Channel | Colour space | Packing / note |
|---|---|---|
| Albedo (base colour) | sRGB | Palette-locked PNG (§5); AO may multiply in here |
| Normal (tangent, OpenGL +Y) | Non-Color | Route C only; verify swizzle on test cube first |
| Roughness / metallic | Non-Color | glTF metallic-roughness: G=roughness, B=metallic |
| AO (if separate) | Non-Color | R channel; subtle — day/night lighting still runs |
| Emissive | sRGB | Separate small map/atlas; judged at night (§7) |
| Alpha | — | Cutout preferred over blend (sorting/overdraw) |

## 4. Bake — AO / normal / roughness (Cycles, Selected-to-Active)

Setup, every map: low UVs final + padding set; target image at
final pixel size (or 2× supersample, then palette-careful downscale,
§5); image node **active** in the low material (active node = bake
target); high selected, low active; cage/extrusion ~0.5–2% of asset
height to start, tuned per prop; bake margin = dilation (§3).

### 4.1 Normal
- [ ] Tangent space, +X/+Y/+Z (OpenGL) — the convention Godot
  expects; a DirectX-flipped bake lights from the wrong side.
- [ ] Inspect at 100%: seams, skew/waviness on long triangles
  (fix: even triangulation → support loops → paint over, in order),
  black spots (ray misses), halos (cage too large), tears (too small).

### 4.2 AO
- [ ] Contact grounding only: under eaves, well interior, crevices,
  base of prop. Subtle multiplier, never a painted light direction —
  full directional shading does not survive day/night (`04`).
- [ ] Prefer multiplied into albedo (one less map/draw state);
  separate AO map only if the same albedo is reused under different
  occlusion. Vertex-colour AO/tint is the cheaper alternative (`12`).

### 4.3 Roughness / metallic
- [ ] Flat Principled values by default (roughness 0.8–1.0 stone/
  wood/cloth; metallic 0 except true metal/crystal). Bake a
  roughness map only for real material variety on one surface
  (wet stone + dry timber + metal band); pack G/B per §3, no
  standalone metallic map.
- [ ] Curvature/position masks are painting aids — never shipped.

## 5. Pixel texture size + palette (`04` owns; check, don't restate)

- [ ] Size by use at locked density, power-of-two, PNG never JPEG:
  hero prop 256×256; standard/clutter = 64–128 px cell in shared
  256×256 prop atlas; trim sheet 256×256 (or 256×128 strips);
  tiling wall/ground 256×256 tileable (= 2 m at 128 px/m);
  palette-swatch 16×16–64×64. Bigger needs proof, not preference.
- [ ] Palette-locked: Briarford ~32 colours, material ramps of
  3–5 hue-shifted steps, accents (banner red, crystal) reserved
  before locking. Colour count checked; stray colours forced back
  via palette-quantize + hand-clean. No soft brush/AA/gradient
  leftovers; integer-multiple scaling only, Nearest Neighbour.
- [ ] Clusters, not per-texel noise; value read checked at 25%
  shrink; generator script + seed / layered source saved beside
  the PNG (`tex_briarford_<surface>_256.png` naming, `04`).
- [ ] Compression per class (`04`/BOUNDARIES): lossless atlases/
  hero/UI/alpha; ASTC only large tiling via engine import. No
  per-prop compression improvisation.

## 6. glTF export checks (`12` owns; export-copy only)

- [ ] Principled BSDF + image textures only — procedural nodes,
  Geometry Nodes, curves/text do not survive glTF; bake/realize
  first. Unused/disconnected texture nodes deleted (they can
  still embed and bloat the GLB).
- [ ] Only `EXPORT` collection selected (`REF`/`HIGH`/cutters
  excluded); glTF Binary (.glb), +Y Up, Apply Modifiers ON,
  Materials Export, **Draco OFF**; facing −Y Blender → +Z Godot.
- [ ] Backface culling ON per material (double-sided only where
  designed: foliage cards, lining) or engine renders backfaces.
- [ ] One material per logical surface; shared atlas/trim material
  across the kit (each slot ≈ a draw call). No unique material
  per prop without a recorded reason.
- [ ] Re-import the GLB (not the .blend): size/pivot/facing within
  brief, no stray maps, material count as planned, textures at
  final size. Source .blend + textures + README beside the GLB.
- [ ] Optimisation, if any, exactly as BOUNDARIES allows: tool
  status and the single permitted `gltfpack` invocation live in
  BOUNDARIES (GLB optimisation row) — check there before running
  anything. **KTX/KTX2 and WebP are not a route until Blazium
  smoke proof** (BOUNDARIES), however installed the tools are;
  no Draco/meshopt/quantization. Re-import + §7 proof rerun on
  the optimised bytes, not the pre-optimisation ones.

## 7. In-engine proof — sampling, day/night

- [ ] Blender preview: Image Texture Interpolation **Closest**.
  Engine: material `texture_filter` = locked **Nearest-with-
  mipmaps** + mipmaps on import (`04`) — plain Nearest is a
  historical control only, never a per-prop choice; mixing
  filters breaks texel consistency. Confirm the importer did not
  default to Linear; check the material itself, not canvas/UI
  defaults. Verify setting names in the installed Blazium build.
- [ ] At gameplay camera (ortho ~9 m, yaw 45°, pitch −35.264°):
  texel size matches well/stairs and the 2D cast reads in the
  same world; no shimmer/crawl on camera move, no mip bleed at
  distance, seams invisible from playable angles.
- [ ] **Day:** value/palette family matches neighbours; AO grounds
  without double-shadowing the real directional light.
- [ ] **Night:** prop still readable, emissive (lamp/window/crystal)
  glows without blowing out palette or hiding RED telegraphs;
  albedo not so dark it vanishes, AO not crushing it to black.
- [ ] Collision/LOD as briefed; draw calls/material count noted.
  Editor proof ≠ device proof — FPS/memory stay NOT RUN (§9).

## 8. Manifest row + handoff (`129` owns schema)

- [ ] Every created/modified asset (GLB + each shipped texture;
  source .blend classified by integrator, default hold) proposed
  as a `129` §3.1 row in the handoff — integrator merges, lanes
  never edit the registry: `path` (repo-relative), `bytes`,
  `sha256` (recomputed, lowercase hex), `source` (tool+version+
  settings pointer / provenance), `status`
  (`blockout`/`candidate`/`production`), `user_verdict`
  (`NOT RUN` until Neonyne rules, PB-D14), `licence`
  (`unknown` blocks `production`), `recorded` (date + handoff).
- [ ] Changed bytes = new hash + verdict resets to `NOT RUN`;
  mismatch investigated as changed asset, never hash-edited away.
- [ ] Manifest ≠ push approval: zero-asset rule unchanged, asset
  push needs Neonyne's explicit approval (`129` §3.3).
- [ ] Handoff carries: route (§1), bake settings, §7 day/night
  captures, known compromises, proposed rows. Maker conformance
  + agent review prepare the packet; Neonyne's look verdict
  decides (`126`) — checklist-clean is not "approved".

## 9. Failure modes + gates

| Failure | Symptom | Fix / owner |
|---|---|---|
| Density drift | Texels bigger/smaller than neighbours | Re-scale islands to 128 px/m; checker proof (`04`) |
| Padding too small / no dilation | Wrong-colour fringes at distance | ≥4 px at 256 + dilate; retest far (§3) |
| Normal as sRGB / flipped Y | Lighting inverted, seams glow | Non-Color + OpenGL +Y; test cube (§4.1) |
| Cage wrong | Halos (big) / tears, black spots (small) | Retune extrusion; inspect 100% (§4) |
| Mirrored islands baked overlapped | Smeared AO/normal on one side | +1 U offset bake, move back (§2.2) |
| Procedural material exported | Grey/flat in engine, nodes dropped | Bake to image; Principled only (§6) |
| Linear filter default | Blurry texels, palette mush | Closest → Nearest-with-mipmaps (§7) |
| AO/light baked too strong | Black at night, double shadow by day | Subtle AO; day+night proof (§4.2/§7) |
| Off-palette / downscale mush | Colours nobody chose, noisy read | Quantize to ramps, hand-clean clusters (§5) |
| KTX2/Draco "optimisation" | Import refusal / silent breakage | BOUNDARIES route only (§6) |
| Manifest as approval | Asset pushed on a hash row | `129` §3.3; explicit Neonyne go |

| Gate | Proof required | Status |
|---|---|---|
| MB1 Bake integrity | Route-C fixture prop: normal/AO bake, seam/skew inspection at 100% + in-engine, settings recorded | NOT RUN 2026-12-28; owner = 134 maker |
| MB2 Sampling lock | Same prop Closest (Blender) + Nearest-with-mipmaps (Blazium), move-camera capture, no shimmer/bleed vs Linear control | NOT RUN 2026-12-28; owner = 134 maker |
| MB3 Day/night read | Paired day + night captures at gameplay camera beside well/stairs + cast sprite; emissive/RED check | NOT RUN 2026-12-28; owner = 134 maker |
| MB4 Export + manifest | GLB re-import diff (size/pivot/materials/maps) + `129` §3.2 verify on proposed rows; independent QC ≠ maker | NOT RUN 2026-12-28; owner = integrator + role 11 |
| MB5 Look verdict | Neonyne verdict packet per `126` on the exact manifest bytes | NOT RUN 2026-12-28; owner = Neonyne |

No gate is passed by this file existing. `production` status
needs MB1–MB4 evidence + MB5 PASS + known licence (`129` §3.1);
device/FPS proof is a separate gate, never claimed from editor.
