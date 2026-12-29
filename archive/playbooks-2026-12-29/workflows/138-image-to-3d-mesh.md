# 138 — Image-to-3D Mesh: Refs, Routes, Costs, Cleanup, Rig & QC

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only). Data as of 2026-12-29, live-verified; re-verify prices/free tiers before every spend (136).
> Owner: image→3D route choice, ref prep, generated-mesh cleanup/QC; Blender craft = 12, rig = 05, import = 41, bake = 134, texture = 141, hair = 142, face = 143, art review = 126, Elyra identity = 30/31. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN as a full pipeline; individual route proofs noted §3.

Generated mesh is a **candidate**, never a finished asset. Done =
validator PASS + artist review PASS + integrated + user's look
verdict. Free-tier output is test-only where licence says so (§3) —
never ship it as final commercial art without a licence check.

## 1. Reference prep (do this before any credits)

1. **One clean front view beats four dirty views.** Symmetrical
   **45° A-pose** (arms angled down/out, clear background gap between
   arms/torso and between legs — touching parts fuse in generation),
   open relaxed hands, feet shoulder-width, plain mid-grey
   background, flat shadowless light (hard light bakes into diffuse),
   whole figure in frame (~80–85% canvas height), feet on a shared
   baseline, no labels/grid/UI. 1024×1024 per view. A-pose sits
   halfway between idle and arms-raised, halving shoulder stretch
   vs T-pose; convert to T-pose later only if a tool demands it
   (Unity Humanoid/VRM).
1b. **Weapons/props separate, always.** Strip handheld weapons,
   shields, trailing cloaks/scarves from the base character ref;
   generate rigid gear as its own mesh (Sculta/TRELLIS/Tripo prop)
   and socket it to the hand bone. Fused weapons read as extra
   limbs to auto-riggers and cannot be swapped/hidden. Elyra dual
   crystal daggers = separate objects, grip anchor defined.
2. Multi-view order when supported: front → left → back → right,
   same scale/baseline/pose in every view, or the model fuses
   mismatched proportions.
3. **Fix lock conflicts in the ref first** — the generator copies
   what it sees. Elyra example (2026-12-29): turnaround ref carried a
   centre front panel (lock: none), long scarf tails, heeled boots;
   all three came back in the mesh.
4. Upscaled soft refs (source figure ~632px → 1024) give soft
   faces. Face detail is the first casualty of every route; plan a
   Blender face pass (§5) or accept candidate-only.
5. Keep refs + README (source, edits, known lock conflicts) beside
   the output: `art/<name>-ref/`. Proven set:
   `art/elyra-tripo-ref/` (front/left/back/right + contact sheet).

## 2. Elyra locks the mesh must be checked against

Adult woman, short white bob, hood down, crimson almond eyes (small,
calm/flat early — android), full thin **gold** halo (damages over
story), no ear units, purple only scarf + dress/cloak lining (never
outlines/trim), black fighting gown, minimal gold, skirt panels
sides/back only (**no centre panel between legs**), black hems, bare
upper arms with subtle seams, black gloves gold trim, armoured thigh
boots, no chest core, **3 short blue spine cores back-only** (user 2026-12-29;
supersedes D25 8 orbs upper-back→waist), no floating crystals in idle, short dual
crystal daggers (separate layer/object, never fused to hands in the
base mesh), normal palette, blue allowed.

## 3. Routes — verified 2026-12-29

| Route | Free download | Cost observed | MCP here | Use for |
|---|---|---|---|---|
| **Tripo Studio** | Yes: 15 exports/mo, H2.5 textured only, public + non-commercial | 200 credits/mo free. H2.5 single image 15 + texture 10 = **25** (proven, GLB exported). Web HD multi-view H2.5 40, H3.0 40, H3.1 55, H3.5 70 | **Connected** (`custom.tripo`, 40 tools) | Default character/prop generator |
| **Meshy** | 10/mo, **untextured** Lite only, CC BY 4.0 | 100 credits/mo; image-to-3D 20 (Lite 10, Ultra 25). **Remesh + rigging + stock animation = 0 credits in web app** (API differs: rig ~5, anim ~3 — verify surface) | Blocked: redirect allowlist rejects Muse callback; do not mimic another client. Site route only, when user asks | Best rig/animation pipeline: humanoid + quadruped auto-rig <30s, 600+ presets, A/T-pose setting at generation; rig needs remeshed textured humanoid ≤300k faces facing +Z |
| **TRELLIS.2** (Microsoft, **MIT code + weights, commercial use allowed**) | Official HF Space: free textured PBR GLB, no login, ZeroGPU quota | Free hosted; local needs Linux + NVIDIA ≥24GB VRAM — this VM has no GPU, local NOT RUN. Gated deps (DINOv3/RMBG) + nvdiffrast terms: check before commercial ship | None native | Free textured props/weapons; small holes + opaque-alpha export need Blender fix |
| **Depth3D** | 1 Fast model/day, no sign-up, textured GLB, no watermark | Free daily | None | Quick prop test |
| **Hyper3D Rodin** | No for current models (preview free, legacy/low export only) | Credits to keep results | DCR-connectable, not connected | Quality preview before paying |
| **Hi3D** | **No free download** (paid) | 100 lifetime credits | DCR-connectable | Excluded unless paying |
| **Sculta** (Rust, MIT, installed `~/workspace/tools/bin/sculta` 0.6.0) | Unlimited local | Free | Yes (`sculta-mcp`) | Hard-surface props, weapons, town pieces, fast blockouts. **Not a character sculptor** |
| **Blender** (installed 5.2.4) | Unlimited local | Free | Installed, rarely used — headless CLI scripts preferred | Cleanup, face fix, retopo, rig, final |

Traps proven 2026-12-29:

- **Tripo multi-view is members-only on Free**, HD and Smart Mesh
  alike; uploads accept, Generate blocks. Single front only on free.
- **Smart Mesh P2 trial is web-only** (0 credits, ×2). Via MCP it is
  100 credits, paid plans. Never assume web trial = MCP price.
- **Browser and MCP workspaces differ**: a model generated in Tripo
  web was invisible to MCP asset/task lists. Pick one surface per
  model; export from where you generated.
- Every generation/texture/rig/export spend needs explicit user
  approval with exact credit cost stated first. Quote → approve →
  generate once → verify balance/status → export.
- Free Tripo = public + non-commercial. Candidate/test only.

## 4. Generation procedure (Tripo MCP default)

1. Reread connector doc + Skill (`custom.tripo/CONNECTOR.md`,
   `custom-skills/tripo-studio-mcp/SKILL.md`); allowlist only the
   tools this run needs. Generation tools stay blocked until quoted.
2. State exact cost + export eligibility + licence to user; get go.
3. Generate **once** from the single front ref (H2.5 + texture =
   25 credits proven). No silent retries — a retry is a new spend.
4. Download preview + GLB immediately (free exports are capped);
   save under `art/<name>-<route>/` with README: ref used, route,
   model version, credits spent, licence, date.
5. Render mesh-only (grey solid + wireframe, front/3-4/back) before
   judging texture. Proven: Elyra H2.5 = 112,933 verts / 200,772
   polys — far too dense for mobile as-is (§5).

## 5. Cleanup (Blender CLI scripts, not MCP)

MCP vs CLI = same Blender, same quality; scripts are faster and
repeatable. Primitive head test 2026-12-29: CLI ~66s / ~10k tokens;
detailed base-mesh head ~40min / 8 iterations, still not 1:1.
Sculta blockout: <1min, render ~50ms — use it for props/blockouts,
never expect sculpted faces from it.

1. **Blender sanitizer pass (headless script, every generated mesh,
   before rigging)**: merge-by-distance 0.0005m, delete loose,
   recalculate normals outside, fill holes, remove internal shells/
   floaters, apply all transforms, feet on Z=0, scale ~1.6m, origin
   at feet, symmetrize if asymmetric. Target **<25k faces** for
   rigging (shoulders/elbows/knees need bendable geometry, not
   180k tri soup); gameplay LOD ≤5k, close-up ≤8–15k; props to
   catalogue median (~840 tri). Draw calls merge to 1–3, one
   512–1024 atlas.
1b. **Quad route**: Tripo Smart Mesh P2 = native quads 500–25,000
   (triangles 500–50,000), 100 credits untextured, texture extra;
   retopology of existing model: standard 10 quad / 5 tri credits,
   P2 retopo 40 quad / 35 tri, texture bake on by default. Meshy
   remesh = quad/tri 100–300k, 0 credits web. Prefer quad/clean
   topology from generator over Blender decimation for characters
   that will bend; decimation is for props/LOD.
2. **Face pass**: smaller crimson almond eyes, brows, fringe lowered
   over forehead, nose/mouth marks, chin softened. Geometry limits
   remain (long/flat mask face) — say so, don't oversell.
3. Weld duplicate verts (merge-by-distance), remove Subsurf-on-tris
   speckle, purge unused textures, verify watertight/manifold,
   re-import exported GLB to prove it loads.
4. Keep pre-fix original untouched beside the fixed file
   (`elyra_h25.glb` + `fixed/elyra_h25_facefixed.glb` pattern).
5. LOD1 for anything placed in town; register in model catalogue
   (41); dynamic paths mean "no refs" ≠ dead.

## 6. Rig & animation

1. **Texture before rigging** — texturing after rig can drop clips.
2. Avoid texture upscale on faces (repaints eyes/lips badly).
3. Humanoid rig + retarget (Mixamo free; Unity route: UniVRM/MToon
   if migration happens — see `studio/UNITY-MIGRATION-PLAN.md`).
   Engine switch does not fix model quality.
4. **Bend test (mandatory before claiming rigged)**: Blender Pose
   Mode — UpperArm raise 90°, thigh swing 110° forward, elbow/knee
   full bend, head turn; inspect armpit pinching, shoulder collapse,
   hip/skirt/scarf drag, finger fusion. Mixamo route: humanoid only,
   neutral symmetric pose, no props/wings/large hair-clothing extras,
   no floating parts, centred at origin, clean mesh; upload FBX/OBJ
   (GLB not accepted — convert in Blender), markers chin/wrists/
   elbows/knees/groin, symmetry on. Skirt/scarf/halo = separate
   bones/objects, never skinned rigid to torso.
5. No armature/shape keys/LOD/device test = NOT game-ready, however
   good the render. Say FAIL/NOT RUN plainly (58).

## 7. QC checklist (per candidate)

- [ ] Ref + route + credits + licence recorded in README
- [ ] Mesh-only grey/wire renders front/3-4/back inspected
- [ ] Elyra locks §2 checked item by item (centre panel, purple
      scope, halo colour, spine core back-only, dagger separation)
- [ ] Poly/vert count, draw calls, atlas size within §5 budgets
- [ ] Watertight, welded, scale/origin correct, GLB re-import PASS
- [ ] Rig deformation tested, or rig NOT RUN stated
- [ ] In-engine (Blazium) import + screenshot, or NOT RUN stated
- [ ] Device (12GB class) test, or NOT RUN stated
- [ ] Artist review (126) + **user look verdict** — final, never
      replaced by agent review
- [ ] Candidate labelled candidate until all of the above pass

## 8. Current Elyra mesh state (2026-12-29)

- Tripo H2.5 single-front: generated + textured + GLB exported
  (~25 credits), face-fixed variant in Blender; candidate only,
  free-plan public/non-commercial, not integrated, look verdict
  pending. `art/elyra-tripo-h25/`
- Tripo Smart Mesh P2 web trial: generated in browser (5,807 quads),
  texture/export not completed, invisible to MCP.
- Sculta Elyra blockout + head: grey wire quad, strict PASS,
  primitive candidate only. `art/elyra-sculta-test/`,
  `art/elyra-sculta-head/`
- Blender base-mesh head v8: candidate, FAIL as 1:1/production
  (fringe, eyes, fin hair, donut scarf). `art/elyra-3d-replica/`
- In-game MC = simple-shape placeholder until a good model is
  approved; characters parked in studio until then.
