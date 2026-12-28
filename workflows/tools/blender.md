# Tool Playbook — Blender 5.2.4 LTS (tool-operation reference)

> **Installed locally (2026-12-28), machine-local** (outside this repo; paths below are this machine's, not repo paths). Direction: HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, mobile-only Android, Blazium 0.9.149.

> **Scope:** how agents *operate* Blender headlessly on this VM —
> background Python (`bpy`), procedural modelling, cleanup, UV/bake
> automation, GLB export to Blazium, and its traps.
> **Not** art direction or modelling design: that lives in
> [`../02-blender-character.md`](../02-blender-character.md) (Elyra),
> [`../03-prop-modeling.md`](../03-prop-modeling.md) (props/kit),
> [`../05-rig-animation.md`](../05-rig-animation.md) (rig/animation),
> [`../12-blender-3d-modeling-deep.md`](../12-blender-3d-modeling-deep.md)
> (deep modelling), [`../04-pixel-textures-3d.md`](../04-pixel-textures-3d.md)
> (pixel textures). Addons: [`blender-addons.md`](blender-addons.md).
> Canon / master directive win on conflict.
>
> **Project lock (2026-12-27):** Eclipsia = 3D isometric, pixel-style
> textures on 3D meshes, mobile-only Android, Blazium/GDScript, agents
> headless. This supersedes the old APPS.md "Blender = spatial reference
> only, never production" rule from the pure-2D era: Blender is now the
> **production modelling/rig/export tool**. What still holds: Blender
> renders are not the game; visual proof is the real Blazium renderer
> ([`blazium.md`](blazium.md) §6.5), sent to Neonyne only on ask.
>
> **Labels:** `[local]` verified on this VM 2026-12-27 · `[docs]`
> official Blender manual/API · `[verify]` smoke-test in the pinned
> build before relying on it.

## 1. Version / path / licence

| Item | Value |
|---|---|
| Version | Blender **5.2.4 LTS** portable Linux x64, build 2026-11-10, hash `cd5dc428cce1` `[local: --version]` |
| Binary | `~/workspace/tools/blender/blender` (~1.2 GB extracted tree) |
| Provenance | Official mirror tarball, SHA-256 verified against `blender-5.2.4.sha256` (kept in `tools/blender/`), archive deleted after extract (APPS.md) |
| Config/addons | Portable config: `BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config`, `BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts` — always set both, or addons/preferences silently differ per run |
| Bundled addons verified headless | Rigify, Node Wrangler, glTF exporter (`io_scene_gltf2`) `[local via APPS.md]` |
| Installed extra addons | TexTools 1.6.2, PolyQuilt Fork 1.46.8, Mio3 UV 2.2.0, 3D Print Toolbox 1.5.0 — see [`blender-addons.md`](blender-addons.md) |
| Licence | GPL (Blender + bundled addons). Output assets (GLB/textures) are ours; GPL does not infect game assets. Addon licences checked per addon |
| GPU | None on this VM. Cycles = CPU only, slow; Eevee/viewport rendering needs a display (Xvfb + software GL) and proves little. Plan bakes/renders accordingly |

Environment prefix used in every command below:

```bash
export BLENDER=~/workspace/tools/blender/blender
export BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config
export BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts
```

## 2. What it's for in Eclipsia

- **Production meshes:** Elyra + cast, enemies, modular town kit
  (walls/roofs/doors), props, crystal-shard weapon forms, terrain
  pieces — modelled to the scale/grid contract in playbook 01
  (1 unit = 1 m, 2 m planning module `[Eclipsia start]`).
- **Retopology, UVs, texel-density control** for pixel textures: UVs
  must give crisp, even pixel density at iso distance (playbook 04).
- **Rigging + animation authoring** (Rigify or hand rig per playbook
  05), exported as skinned GLB with actions.
- **Baking:** AO/normal/ID/emissive masks where a ticket calls for them;
  CPU Cycles bakes are budgeted, small, and scripted.
- **The GLB export boundary** to Blazium: one `.glb` per asset/kit
  piece, embedded PNG textures, correct axes/scale/names (§6).
- **Scripted batch work:** procedural variants (fences, stalls, roof
  pieces), cleanup passes, validation reports (tri counts, UV checks,
  non-manifold scan) across a whole kit in one headless run.

## 3. When NOT to use it

- **Not the game renderer / visual proof.** A Blender viewport or
  Eevee/Cycles render never substitutes for a Blazium capture; lighting,
  filtering and occlusion differ. Blender previews are for the maker.
- **Not a texture painter of record for pixel art.** Pixel textures are
  authored as pixel art (LibreSprite/Krita concept rules in APPS.md,
  playbook 04); Blender texture paint is for masks/roughness touch-ups
  at most. Procedural PBR candidate: [`material-maker.md`](material-maker.md).
- **Not for hero sculpting by script.** Agents have no hands: sculpt/
  retopo judgement calls (Elyra face, cloak flow) go through the
  routes in playbook 02 (direct modelling, sculpt→retopo with GUI
  tools under Xvfb where an operator truly needs a viewport), never
  "generate a blob and ship it". Sculta output is blockout only
  ([`sculta.md`](sculta.md)).
- **Not a level editor.** Town layout, placement, collision/nav and
  occlusion live in Blazium scenes (playbooks 01/06/43). Blender makes
  the kit pieces; it does not assemble Briarford.
- **Not FBX/USD/.blend-as-deliverable.** Deliverable is GLB. Direct
  `.blend` import into the engine couples every machine to Blender and
  imports slower (playbook 01); FBX is a Unity-era habit with worse
  material/animation fidelity here.
- **Not heavy simulation.** Cloth/fluid/particles baking on a no-GPU VM
  for a mobile iso game is almost always the wrong spend; fake it with
  bones/shaders/VFX in-engine (playbooks 15/25).

## 4. Mental model agents must hold

1. **Background mode is a different Blender.** `-b` = no window, no
   viewport, no GPU drawing. Operators that need a viewport, mouse
   position, or GPU shaders fail or silently no-op. Everything an agent
   does must be expressible as data manipulation via `bpy.data` /
   context-safe `bpy.ops` with explicit overrides. (PolyQuilt needed a
   local patch just to *import* headless — see blender-addons.md.)
2. **Arguments execute in order** `[docs]`. `blender -b file.blend -P
   script.py` loads then scripts; `blender -b -P script.py -- args`
   scripts with factory/empty scene; everything after `--` is yours
   via `sys.argv`. Order bugs look like "script ran on empty scene".
3. **Exit code lies by default.** A Python exception in `-P` does not
   reliably fail the process unless `--python-exit-code 1` is passed
   `[docs]`. Every agent invocation uses it, and scripts print a final
   `OK <summary>` line that the caller greps for.
4. **Data-blocks, not files, are the unit.** Meshes/materials/actions
   with zero users get purged on save unless fake-user is set. "My
   action vanished" = orphan purge, not corruption.
5. **Modifiers are a promise, export is the truth.** What exports is
   the evaluated depsgraph if `export_apply=True`; viewport-only
   settings (subdiv levels differing render vs viewport) bite here.
   Decide per asset: apply in Blender, or export evaluated — never
   ship un-applied mirror/array surprises.
6. **Axes/units convert at export.** Blender Z-up, model front −Y;
   glTF/Blazium Y-up, front +Z; exporter rotates for you `[docs]`.
   Model facing −Y, 1 unit = 1 m, apply rotation/scale before export,
   and verify in-engine — a character walking sideways is an axis bug,
   not an animation bug.
7. **Materials export only what glTF understands.** Principled BSDF +
   image textures (PNG/JPEG) survive; procedural node graphs (Noise,
   Voronoi, ramps, mixes) do not — bake to images first, then rebuild
   a clean Principled material `[docs]`. Pixel look = texture + nearest
   filtering in-engine, not shader cleverness in Blender.

## 5. Standard agent workflow (one asset, end to end)

```text
1. Brief      ticket + playbook 02/03/12 section: silhouette, dimensions
              (metres, module grid), tri budget, texture size/density,
              origin/pivot rule, naming. No brief = no modelling.
2. Blockout   scripted primitives or Sculta reference; proportions
              checked against Elyra scale figure + iso camera framing.
3. Model      bpy script (versioned .py beside the .blend) and/or GUI
              session under Xvfb for judgement-heavy shaping. Save
              .blend source — GLB is never the only copy.
4. Clean      merge-by-distance, recalc normals, delete loose, apply
              transforms; non-manifold / n-gon / tri-count report.
5. UV         seams + unwrap (scripted where deterministic; Mio3/
              TexTools assists), texel density set to kit standard,
              checker preview.
6. Texture    pixel texture assigned via Principled BSDF; bake AO/
              normal/emissive only if ticketed; PNG, power-of-two.
7. Rig/anim   characters only, playbook 05; weights normalised,
              ≤4 influences/vertex for mobile skinning sanity [verify].
8. Export     headless GLB export script (§6.3), fixed settings.
9. Validate   re-import GLB in Blender (round-trip) + import in
              Blazium headless; capture in-engine at iso angle.
10. Report    tri/vert counts, texture sizes, GLB bytes, PASS/FAIL/
              NOT RUN per gate; independent QC promotes to final —
              maker never self-QCs (master directive).
```

Scripts are source: keep the `.py` that built an asset next to the
`.blend`/`.glb` so another agent can regenerate or tweak it. A mesh
that exists only as an unrepeatable GUI session is a liability.

## 6. Headless / agent commands (exact)

### 6.1 Version, addons, sanity

```bash
$BLENDER --version
# Blender 5.2.4 LTS / build date: 2026-11-10  [local]

# enable-check the addon set headless (factory startup, no file)
$BLENDER -b --factory-startup --python-exit-code 1 --python-expr "
import bpy, addon_utils
for m in ('rigify','node_wrangler','io_scene_gltf2','textools',
          'PolyQuilt_Fork','mio3_uv','print3d_toolbox'):
    bpy.ops.preferences.addon_enable(module=m)
    print('ADDON_OK', m)
print('ALL_OK')"
```

Saved preferences already enable textools/PolyQuilt/mio3/print3d
(APPS.md); `--factory-startup` ignores them, which is why the check
above enables explicitly. For production runs, prefer saved prefs
(no `--factory-startup`) *or* explicit enables in-script — never rely
on "it was enabled in my GUI session".

### 6.2 Run a build/cleanup script

```bash
# from empty scene, args after --
$BLENDER -b --factory-startup --python-exit-code 1 \
  -P tools/scripts/ (machine-local, wiped) build_cottage.py -- \
  --out assets_src/ (machine-local, wiped) cottage.blend

# operate on an existing file (file BEFORE -P: argument order matters)
$BLENDER -b assets_src/ (machine-local, wiped) cottage.blend \
  --python-exit-code 1 -P tools/scripts/ (machine-local, wiped) cleanup.py -- \
  --report /tmp/cottage_report.json
```

Script skeleton every agent script follows:

```python
import bpy, sys, json
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
# ... do work via bpy.data / context-safe ops ...
bpy.ops.wm.save_as_mainfile(filepath=out_path)
print('OK', json.dumps({'objects': len(bpy.data.objects)}))
```

Caller asserts: exit 0 **and** `OK ` line present **and** output file
fresh. Any one missing = FAIL.

### 6.3 GLB export (the deliverable)

```bash
$BLENDER -b assets_src/ (machine-local, wiped) cottage.blend \
  --python-exit-code 1 --python-expr "
import bpy
bpy.ops.export_scene.gltf(
    filepath='/home/hatch/workspace/Eclipsia-Godot/assets/world/west/cottage.glb',
    export_format='GLB',
    export_apply=True,            # evaluated modifiers, not promises
    export_yup=True,              # glTF/Blazium Y-up
    export_image_format='AUTO',   # PNG stays PNG (pixel art!)
    export_materials='EXPORT',
    export_animations=True,
    export_skins=True,
)
print('OK exported')"
```

Settings discipline:

- `export_apply=True` unless a ticket explicitly wants live modifiers
  (rare; Blazium won't evaluate Blender modifiers anyway).
- Animations: exporter writes actions that are active or stashed in
  NLA `[docs]` — "animation missing in engine" is usually an unstashed
  action. Name actions for the game (`idle`, `walk`, `dash`), one
  character rig per GLB.
- Do **not** enable Draco/meshopt compression in the exporter by
  default; compression is a separate, verified step (gltfpack exists
  locally, APPS.md) only after Blazium+Android import proof for that
  extension. Unverified compression = unimportable asset.
- Textures: PNG only for pixel art (JPEG artefacts destroy pixels);
  power-of-two sizes; sRGB albedo, linear data maps.
- Selection: export whole file by convention (one asset per .blend);
  `use_selection=True` only in batch scripts that set selection
  explicitly and print what was exported.

### 6.4 Batch export / validation across a kit

```python
# batch_export.py — run: blender -b --factory-startup \
#   --python-exit-code 1 -P batch_export.py -- <src_dir> <out_dir>
import bpy, sys, os, json
src, out = sys.argv[sys.argv.index('--') + 1:][:2]
report = []
for name in sorted(os.listdir(src)):
    if not name.endswith('.blend'):
        continue
    bpy.ops.wm.open_mainfile(filepath=os.path.join(src, name))
    tris = 0
    for ob in bpy.data.objects:
        if ob.type == 'MESH':
            ob.data.calc_loop_triangles()
            tris += len(ob.data.loop_triangles)
    dst = os.path.join(out, name[:-6] + '.glb')
    bpy.ops.export_scene.gltf(filepath=dst, export_format='GLB',
                              export_apply=True, export_yup=True)
    report.append({'file': name, 'tris': tris,
                   'glb_bytes': os.path.getsize(dst)})
print('OK', json.dumps(report))
```

Validation variants of the same loop: non-manifold edge count via
`bmesh`, UV layer presence, material count, texture sizes, object
scale ≠ (1,1,1) or rotation ≠ 0 flags, bone count, action list.
Print JSON; the ticket gate reads numbers, not prose.

### 6.5 Baking (CPU Cycles, budgeted)

```python
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 64          # bake-appropriate, not beauty
scene.render.bake.use_pass_direct = False
scene.render.bake.use_pass_indirect = False
# select target image node active in each material, then:
bpy.ops.object.bake(type='AO')     # or 'NORMAL', 'EMIT', 'DIFFUSE'
```

Rules: bake at final texture size (pixel textures: small — 256/512
typical `[Eclipsia start]`, playbook 04), one asset per run, timeout
generous, save baked PNGs as source assets. A bake that needs
>1024² or hundreds of samples to look right is the wrong technique
for this game — flag it instead of burning VM hours.

### 6.6 GUI under Xvfb (only when an operator truly needs a viewport)

```bash
timeout 600 xvfb-run -a $BLENDER assets_src/ (machine-local, wiped) elyra.blend
```

GUI sessions are for judgement work (sculpt, retopo drawing, weight
paint checks) and addon verification. Anything repeatable discovered
in GUI gets turned into a script afterwards. Software-GL viewport
shading is not colour/lighting proof for the game.

### 6.7 Round-trip check

```bash
$BLENDER -b --factory-startup --python-exit-code 1 --python-expr "
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/path/to/cottage.glb')
for ob in bpy.data.objects:
    print('OBJ', ob.name, ob.type, tuple(round(v,3) for v in ob.dimensions))
print('OK roundtrip')"
```

Then the real gate: Blazium headless import + in-engine capture
([`blazium.md`](blazium.md) §6.2/§6.5). Blender round-trip passing
proves the GLB is well-formed; only Blazium proves it works in game.

## 7. Modelling conventions for agents

- **Units/scale:** metric, 1 unit = 1 m; kit pieces on the 2 m module
  (playbook 01); character height/scale figure locked in playbook 02.
- **Origin/pivot:** ground-contact centre for props/buildings (Y=0 at
  floor in-engine), character origin at feet centre. Record exceptions
  in the ticket; wrong pivot = floating/sunken placement everywhere.
- **Naming:** `west_cottage_wall_a`, `elyra_body`, `shard_blade_l` —
  lowercase, area/type first, no `Cube.003` in a deliverable. Material
  names likewise (`mat_west_plaster`).
- **Topology:** quads where deformation/UV flow matters, tris fine on
  static kit; no n-gons on deforming meshes; no interior faces;
  bevel/chamfer silhouette edges instead of razor 90° (iso camera +
  pixel texture needs an edge to catch light).
- **Budgets:** tri/texture/bone budgets come from playbooks 01/08 per
  asset class — quote the budget in the report next to the actual.
  Mobile-only means budgets are hard, not aspirational.
- **Pixel-texture UVs:** even texel density across a kit, islands
  snapped/aligned where possible (Mio3/TexTools), padding between
  islands so mip bleeding doesn't smear colours at iso distance.
- **Shard forms:** Elyra's weapons are assembled crystal shards, kept
  as separate objects/bones, never merged into the body mesh
  (canon/playbook 02).

## 8. Gotchas / failure modes

1. **Python error, exit 0.** Missing `--python-exit-code 1` (or missing
   `OK` grep) turns failures into silent no-ops. Non-negotiable flags.
2. **Argument order.** `-P` before the `.blend` runs the script on the
   factory scene, then loads the file over it. File first, script after.
3. **Viewport operators headless.** `bpy.ops` needing context (mode,
   area, mouse) fail in `-b`. Use `bpy.data` manipulation, `bmesh`,
   or `bpy.context.temp_override(...)` with explicit object/mode.
4. **Addon not enabled in background.** GUI-enabled ≠ background-enabled
   unless prefs saved under the portable config env vars (§1). Enable
   explicitly in-script for reproducibility.
5. **Orphan purge eats actions/materials.** Set fake user on anything
   that must survive save/export without a current user.
6. **Unapplied scale/rotation.** Non-uniform scale on a rigged mesh
   shears deformation in-engine. Apply transforms before rig/export;
   validation script flags scale ≠ 1.
7. **Procedural material vanishes on export.** Noise/ramp graphs are
   not glTF. Bake → image → Principled, or the asset arrives grey.
8. **Animation missing.** Action not active/NLA-stashed, or
   `export_animations` off, or bone names changed after weight paint.
   Check action list in round-trip (§6.7).
9. **Texture path breakage.** External textures with relative paths
   moved without the .blend = magenta/missing in GLB. Pack or embed:
   GLB embeds images; verify GLB byte size jumps when textures added.
10. **Normal-map convention.** Blender/glTF/Blazium = OpenGL Y+.
    DirectX Y− maps (some external sources) light inside-out. Flip
    green channel on import of foreign maps.
11. **Cycles CPU bake timeouts.** No GPU: big bakes crawl and starve
    parallel agents (shared VM). Small sizes, low samples, one bake
    at a time, timeout + report instead of silent hang.
12. **Version drift.** Opening a 5.2.4 file in another Blender (or
    vice versa) can silently change node/modifier behaviour. Pinned
    binary only; upgrades are tickets with re-export of the kit.
13. **Auto-save / recovery confusion.** Headless runs don't autosave;
    a crashed GUI session's recovery file is not source. The saved
    `.blend` + build script are source.
14. **Subdiv viewport≠render levels.** Export uses evaluated mesh;
    mismatched levels export a different density than previewed.
    Set both, or apply deliberately.

## 9. QC checklist (per asset; PASS / FAIL / NOT RUN)

- [ ] Brief obeyed: dimensions/module, pivot, naming, budget quoted.
      PASS/FAIL
- [ ] Source saved: `.blend` + build script (if scripted) in repo
      paths; GLB is not the only copy. PASS/FAIL
- [ ] Cleanup report: tris/verts, non-manifold = 0 (or ticketed),
      loose geometry = 0, transforms applied. PASS/FAIL
- [ ] UVs present, texel density at kit standard, checker inspected.
      PASS/FAIL/NOT RUN (untextured blockout, labelled as such)
- [ ] Materials Principled+image only; textures PNG, PoT, correct
      colour space; normal maps OpenGL Y+. PASS/FAIL
- [ ] Rig/anim (if any): weights normalised, actions named + exported,
      round-trip lists them. PASS/FAIL/NOT RUN
- [ ] GLB exported headless with §6.3 settings; size recorded;
      Blender round-trip clean. PASS/FAIL
- [ ] Blazium headless import clean; in-engine iso capture inspected
      (silhouette, pixel readability, occlusion). PASS/FAIL
- [ ] Independent QC verdict (not the maker) before "final" is claimed.
      PASS/FAIL/NOT RUN
- [ ] Device look/performance on POCO. **NOT RUN** unless actually run.

## 10. Verdict

**KEEP — production modelling/rig/export tool, pinned 5.2.4 LTS.**
Headless `bpy` + GLB export is the proven agent route on this VM
(version/addons verified `[local]`); GUI-under-Xvfb is the exception
for judgement work. Demote trigger: none realistic — the risk is not
Blender, it is unscripted, unvalidated, budget-free modelling. The
controls are briefs, scripts-as-source, validation reports and
in-engine proof.

## 11. Sources

- Local: `tools/APPS.md` (machine-local record, wiped/not in repo) (5.2.4 provenance, portable
  config env vars, bundled/extra addon verification); pinned binary
  `--version`, 2026-12-27.
- Blender manual — command line arguments, glTF 2.0 import/export,
  Rigify, Node Wrangler (docs.blender.org, 5.2 LTS line) `[docs]`.
- Design companions: [`../02-blender-character.md`](../02-blender-character.md),
  [`../03-prop-modeling.md`](../03-prop-modeling.md),
  [`../05-rig-animation.md`](../05-rig-animation.md),
  [`../12-blender-3d-modeling-deep.md`](../12-blender-3d-modeling-deep.md),
  [`../04-pixel-textures-3d.md`](../04-pixel-textures-3d.md),
  [`blender-addons.md`](blender-addons.md), [`blazium.md`](blazium.md)
