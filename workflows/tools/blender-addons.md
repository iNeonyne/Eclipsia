# Tool Playbook — Blender Addons (Rigify, Node Wrangler, glTF, TexTools, PolyQuilt, Mio3 UV, 3D Print Toolbox)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: Blender Addons (Rigify, Node Wrangler, glTF, TexTools, PolyQuilt, Mio3 UV, 3D Print Toolbox). Status (verified 2026-12-28): INSTALLED. Blender 5.2.4 LTS + addons/config. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: `../BOUNDARIES.md`.

## 1. Version / path / licence

Common environment (see [`blender.md`](blender.md) §1):

```bash
export BLENDER=~/workspace/tools/blender/blender
export BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config
export BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts
```

| Addon | Version | Source / path | Licence | Headless status `[local]` |
|---|---|---|---|---|
| Rigify | bundled with 5.2.4 | Blender built-in (`rigify`) | GPL | enable verified |
| Node Wrangler | bundled with 5.2.4 | Blender built-in (`node_wrangler`) | GPL | enable verified |
| glTF 2.0 exporter/importer | bundled with 5.2.4 | Blender built-in (`io_scene_gltf2`) | GPL / Apache-2.0 parts upstream | enable verified; export route in blender.md §6.3 |
| TexTools | 1.6.2 (`bl_info`) | franMarz/TexTools-Blender master `89cb4cf`; `~/workspace/tools/blender-config/scripts/addons/textools/`, zip kept in `~/workspace/tools/blender-addons/` | GPL | enable verified (`TEXTOOLS_OK`); harmless previews `ResourceWarning` on exit |
| PolyQuilt Fork | 1.46.8, needs Blender ≥4.5 | Dangry98 clone `fe9d9b6`; `~/workspace/tools/blender-config/scripts/addons/PolyQuilt_Fork/` | GPL-3.0-or-later | enable verified **only with local patch** (§6); operators GUI-only |
| Mio3 UV | 2.2.0, needs Blender ≥5.0 | mio3io/mio3_uv `5a1a212`; `~/workspace/tools/blender-config/scripts/addons/mio3_uv/` | GPL-3.0-or-later | enable verified; `uv.mio3_align` operator present |
| 3D Print Toolbox | 1.5.0, needs Blender ≥4.2 | clone `ae8093b`, installed from its source clone; `~/workspace/tools/blender-config/scripts/addons/print3d_toolbox/` | GPL-3.0-or-later | enable verified; `mesh.print3d_check_all` on cube = FINISHED |

Saved preferences (`~/workspace/tools/blender-config/userpref.blend`) enable TexTools,
PolyQuilt Fork, Mio3 UV, 3D Print Toolbox. With `--factory-startup`
nothing is enabled — scripts enable explicitly (§2). Bundled addons
are among the few still shipped/documented in Blender 5.2; most
former bundled addons moved to the extensions platform in 4.2+.

## 2. Enabling (exact, headless)

```bash
$BLENDER -b --factory-startup --python-exit-code 1 --python-expr "
import bpy
for m in ('rigify','node_wrangler','io_scene_gltf2','textools',
          'PolyQuilt_Fork','mio3_uv','print3d_toolbox'):
    bpy.ops.preferences.addon_enable(module=m)
    print('ADDON_OK', m)
print('ALL_OK')"
```

Module names are case-sensitive (`PolyQuilt_Fork`, not `polyquilt`).
In production scripts, enable only what the script uses, at the top,
so a missing addon fails fast and loudly — not halfway through a kit
batch. Never save preferences from an agent script
(`bpy.ops.wm.save_userpref()`) unless the ticket is about prefs:
it mutates shared config for every parallel agent.

## 3. Rigify (bundled) — HISTORICAL for cast (2026-12-28 HD-2D lock)

**Not for the cast:** Elyra/NPCs/enemies are detailed 2D sprites
(121 contract, 05 2D rig) — there is no 3D Elyra/cast/enemy mesh,
control rig, skinning, or skinned-GLB export in Eclipsia. Rigify's
only possible Eclipsia use is an animated town prop whose anatomy
genuinely needs a generated rig (banner/gate class, 12); default
for props/kit is no rig or a simple hand-built bone chain, and
shard forms are separate 2D sprites (70), never bone chains.

**Workflow (HISTORICAL cast route, retained as reference only —
do not execute for Elyra/cast/enemies):** place meta-rig → fit
bones to mesh → generate rig → parent mesh with automatic weights
→ fix weights → pose-test extremes → animate → export GLB with
skins+actions (blender.md §6.3).

**Headless route:** generation is scriptable once the meta-rig exists
in the .blend:

```python
import bpy
bpy.ops.preferences.addon_enable(module='rigify')
meta = bpy.data.objects['metarig']          # fitted beforehand
bpy.context.view_layer.objects.active = meta
bpy.ops.pose.rigify_generate()              # creates 'rig' object
print('OK', [o.name for o in bpy.data.objects if o.type == 'ARMATURE'])
```

`[verify]` operator name/args against the pinned build before first
production use; meta-rig *fitting* remains GUI work — a script cannot
judge whether an elbow bone sits in the elbow.

**Gotchas:** regenerating a rig after animation exists can break
action bone references — generate once, then treat rig as frozen;
bone name changes break weights/actions/GLB skin together; Rigify
control bones exported by accident bloat the GLB and confuse
Blazium — export deform bones only / verify bone list in round-trip;
automatic weights are a draft, never final on a hero mesh.

**QC:** pose extremes without candy-wrapper collapse; weights
normalised, ≤4 influences; GLB round-trip bone/action list; in-engine
capture of idle/walk. PASS/FAIL/NOT RUN per item in the ticket.

## 4. Node Wrangler (bundled)

**For in Eclipsia:** faster *human/GUI* shader-node work — Principled
texture setup from a folder of maps (`Ctrl+Shift+T` in GUI), lazy
connect, node preview. In agent terms: almost nothing. Agents build
materials by script (`bpy.data.materials`, node creation in code),
which is deterministic and reviewable; Node Wrangler is a GUI
accelerator for the rare interactive material session.

**When NOT:** as a pipeline dependency. No build script may require
Node Wrangler operators; material construction in scripts uses plain
`bpy` so any agent can reproduce it headless.

**Headless route:** none needed. Enable-check only (§2). If a GUI
session used it, the resulting node tree must still be a clean
Principled+image material that glTF exports (blender.md §4.7) —
preview/viewer nodes left in the tree are export noise; delete them.

**Gotchas:** `Ctrl+T` texture-coordinate/mapping setups with
non-default transforms export inconsistently to glTF; keep mapping
identity and do tiling in UVs/engine. Colour-space guesses from
filenames can mislabel data maps — verify sRGB vs linear per map.

**QC:** material exports to GLB and looks right in Blazium capture;
no viewer/preview nodes in deliverable materials. PASS/FAIL.

## 5. glTF 2.0 exporter / importer (bundled, `io_scene_gltf2`)

**For in Eclipsia:** the single deliverable boundary Blender→Blazium
(GLB out) and round-trip validation (GLB back in). Full settings
discipline: [`blender.md`](blender.md) §6.3/§6.7 — this section is
the addon-specific delta.

**When NOT:** FBX/USD export "just in case"; Draco/meshopt/
quantization/KTX2/WebP toggles for engine GLBs (BOUNDARIES GLB rule); exporting
the whole multi-asset scene as one GLB (one asset per GLB, kit pieces
separate for placement/culling/LOD in-engine).

**Headless route:**

```python
import bpy
bpy.ops.preferences.addon_enable(module='io_scene_gltf2')
bpy.ops.export_scene.gltf(filepath=dst, export_format='GLB',
    export_apply=True, export_yup=True,
    export_image_format='AUTO', export_materials='EXPORT',
    export_animations=False, export_skins=False)  # animated-prop ticket only
# round-trip:
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=dst)
```

**Gotchas:** unstashed actions don't export; procedural materials
don't export (bake first); JPEG texture re-encode destroys pixel art
(keep PNG/`AUTO`); unapplied transforms and non-deform bones leak
into the GLB; exporter version changes with Blender pin — re-export
kit on pin change, diff GLB sizes/names.

**QC:** round-trip object/bone/action list matches brief; Blazium
headless import clean; in-engine capture. PASS/FAIL/NOT RUN.

## 6. TexTools 1.6.2

**For in Eclipsia:** UV layout/texel-density/bake assistance for the
modular kit — set/check texel density across pieces so pixel textures
stay even at iso distance, UV rectify/align, bake helpers. Complements
Mio3 (§8): TexTools = density/layout/bake, Mio3 = unwrap/align assists.

**When NOT:** as a substitute for seam placement judgement on hero
meshes; baking routes that need GPU Cycles features unavailable here;
any operator requiring interactive UV-editor selection state in a
batch script without a context override proof.

**Headless route:** enable verified `[local]`; individual operators
`[verify]` per use — many assume UV-editor context. Pattern:

```python
import bpy
bpy.ops.preferences.addon_enable(module='textools')
# call only operators proven headless in a smoke test first;
# print result + affected UV stats, save, print OK line
```

Smoke-test each operator on a cube/kit piece before kit-wide use;
record proven operators in the ticket. The exit-time previews
`ResourceWarning` is known-harmless (APPS.md) — do not chase it,
and do not let it mask real tracebacks (grep for `Traceback`).

**Gotchas:** texel-density values are meaningless without stating
texture size + unit scale (px per metre at 512² etc.); density set
per-object but kit judged together — batch-report all pieces;
rectify can distort intentionally-angled UVs (roof shingles).

**QC:** density report across kit within tolerance; checker capture;
no flipped/overlapping islands where tiling matters. PASS/FAIL.

## 7. PolyQuilt Fork 1.46.8

**For in Eclipsia:** manual retopology drawing (quad strips over a
sculpt/blockout) — town/organic-prop retopo where direct
modelling fights the form. Elyra/cast are 2D sprites (121/02); no cast mesh to retopologise. It is a **viewport tool**: drawing
quads needs a GUI session (Xvfb) and judgement.

**When NOT:** headless/batch retopo (it cannot), auto-retopo
substitute, hard-surface kit (direct modelling is faster and exact),
or as a reason to sculpt everything — retopo is mandatory work after
sculpting, so sculpt only what needs it.

**Headless patch (important, local):** upstream creates GPU shaders
at import, which fails in background mode ("GPU functions for drawing
requires the gpu module to be initialized"). The installed copy only
(`~/workspace/tools/blender-config/scripts/addons/PolyQuilt_Fork/utils/draw_util.py`)
is patched to defer shader creation when `bpy.app.background`; GUI
behaviour unchanged, source clone untouched (APPS.md). Consequences:

- Headless enable works (§2) so scripts/prefs don't crash — but no
  PolyQuilt operator is thereby headless-capable.
- **Re-apply the patch after any PolyQuilt update/reinstall**, or
  every background run with saved prefs breaks. Check first:
  `grep -n "bpy.app.background" .../PolyQuilt_Fork/utils/draw_util.py`
- Never "fix" a headless failure by removing PolyQuilt from prefs
  silently; that changes shared config for other agents.

**Workflow:** sculpt/blockout → GUI retopo session → cleanup script
(merge/normals/report, blender.md §5) → UV (rig only for a ticketed animated prop). Save retopo mesh
as its own object/.blend stage so the sculpt remains reference.

**Gotchas:** retopo density must match the prop's silhouette needs
and mobile tri budget; symmetry must be applied/verified before UV;
drawing over a non-manifold sculpt
produces non-manifold retopo — clean the source first.

**QC:** quad flow at silhouette breaks, tri count vs budget, non-manifold = 0
(deformation test only if a ticketed animated prop is rigged). PASS/FAIL/NOT RUN (GUI session not
yet run = NOT RUN, never implied PASS).

## 8. Mio3 UV 2.2.0

**For in Eclipsia:** UV editing assists, especially town/prop UVs:
unwrap preserving position/size/angle where possible, island
align/straighten, seam marking helpers, checker map. Lives in UV
Image Editor sidebar (GUI), with some operators callable headless —
`uv.mio3_align` presence verified `[local]`.

**When NOT:** fully automatic UVs for hero/kit without inspection
(auto-unwrap seams land where they land); replacing texel-density
discipline (that's TexTools + report); Blender <5.0 (2.x needs 5.0+;
1.x was for Blender 4 — version mismatch = broken addon).

**Headless route:** enable + call proven operators with explicit
selection/context; smoke-test each operator on a copy before batch
use, same rule as TexTools (§6). GUI use under Xvfb for seam/align
judgement on town/prop meshes (cast is 2D sprites, 121 — no
Elyra mesh exists).

**Gotchas:** align/straighten can shear pixel-texture UVs if islands
were intentionally rotated for grain direction (wood planks);
checker map scale must match final texture size or density judgement
is fiction; symmetry UV mirroring halves texture cost but mirrors
asymmetric detail (heraldry/signage) — decide per mesh, record it.

**QC:** islands aligned/padded, density even, checker capture at
final texture size, seams hidden from iso camera. PASS/FAIL.

## 9. 3D Print Toolbox 1.5.0

**For in Eclipsia:** mesh hygiene checks borrowed from print prep —
non-manifold edges, intersecting faces, degenerate geometry,
wall-thickness-style checks. For a game, read it as a **validator**,
not a print pipeline: watertightness matters for clean normals,
booleans, collision and shadow behaviour, not for printing.

**When NOT:** enforcing print rules on game meshes (overhangs, drain
holes, minimum wall thickness for FDM) — game kit legitimately has
open shells, single-sided planes (foliage/banner cards), and
intersecting kit pieces. A print-check FAIL is a prompt to look,
not an automatic defect.

**Headless route:** verified `[local]`:

```python
import bpy
bpy.ops.preferences.addon_enable(module='print3d_toolbox')
ob = bpy.data.objects['west_cottage_wall_a']
bpy.context.view_layer.objects.active = ob
result = bpy.ops.mesh.print3d_check_all()   # FINISHED on test cube
print('OK', result)
```

Capture its report output per object in batch validation; combine
with `bmesh` non-manifold counts (blender.md §6.4) rather than
trusting one checker.

**Gotchas:** check-all on a whole kit scene is slow/noisy — per
object, scoped; intersecting-face reports flag deliberate kit
overlaps (roof into wall) — whitelist by design intent in the
ticket; cleanup operators (`print3d_clean_*` family `[verify]`)
mutate geometry: run on copies, diff tri counts, never blind-batch
on source.

**QC:** non-manifold/degenerate report reviewed with design-intent
exceptions listed; no silent auto-clean of source meshes. PASS/FAIL.

## 10. Cross-addon rules

1. **Enable explicitly, save prefs never** (except prefs tickets).
2. **GUI-only means GUI-only.** PolyQuilt drawing, Node Wrangler
   gestures, Mio3/TexTools interactive selection: Xvfb session +
   judgement, then script the repeatable residue. Claiming a GUI
   step was done headless is a false PASS.
3. **Smoke-test operators before batch use.** Enable-verified ≠
   operator-verified. One cube/kit piece first, then the kit.
4. **Patches are recorded.** PolyQuilt headless patch (§7) is the
   only local addon patch; any new patch gets an ENV.md + playbook
   entries and a re-apply note.
5. **No addon creep.** QRemeshify clone was incomplete/do-not-use;
   CloudRig/Sculpt Subtools/Open Painter identified, not installed.
   Other addon dirs present on disk under
   `~/workspace/tools/blender-config/scripts/addons/` (coa_tools2,
   paws_bakery, ucupaint — observed 2026-12-28) are **not adopted**:
   no version/licence/headless verification stands and BOUNDARIES
   lists only "Blender (+addons/config)"; do not enable them in
   production scripts until a ticket verifies + records them here.
   New addon = licence check + ticket + headless smoke test + this
   playbook updated.
6. **Addon output still passes game gates.** Rigify rig, TexTools
   density, Print Toolbox clean — none of it counts until GLB →
   Blazium import → in-engine capture (blazium.md §9).

## 11. QC checklist (per addon-using ticket; PASS / FAIL / NOT RUN)

- [ ] Addons enabled explicitly in-script; module names exact;
      `ADDON_OK` lines present. PASS/FAIL
- [ ] PolyQuilt patch present if background run loads saved prefs.
      PASS/FAIL/NOT RUN (factory startup)
- [ ] GUI-only steps actually run in GUI/Xvfb, labelled as such.
      PASS/FAIL/NOT RUN
- [ ] Operators smoke-tested before batch; batch report printed.
      PASS/FAIL
- [ ] Rigify (only if an animated town-prop rig exists; cast never): deform-bone-only export verified in GLB round-trip.
      PASS/FAIL/NOT RUN
- [ ] UV addons: density/checker evidence at final texture size.
      PASS/FAIL/NOT RUN
- [ ] Print Toolbox findings reviewed with design exceptions, no
      blind auto-clean. PASS/FAIL/NOT RUN
- [ ] Final gate: Blazium import + iso capture (blazium.md §9).
      PASS/FAIL

## 12. Verdict

**KEEP all seven, with roles fenced.** glTF exporter is
production-critical; Rigify is historical/animated-prop-only (cast is 2D sprites, default no rig); Mio3 + TexTools earn their place on UV/density;
3D Print Toolbox as validator-only; PolyQuilt GUI-only with its
recorded headless patch; Node Wrangler GUI convenience, never a
pipeline dependency. Demote trigger per addon: breakage on the
pinned Blender with no patch path, or a scripted `bpy` route proving
equal — then remove from prefs + playbook together, reported.

## 13. Sources

- Local: `~/workspace/tools/ENV.md` (install/enable verification,
  PolyQuilt patch, versions, QRemeshify do-not-use); addon manifests
  in `~/workspace/tools/blender-config/scripts/addons/*/blender_manifest.toml`
  (PolyQuilt 1.46.8, Mio3 2.2.0, Print3D 1.5.0), TexTools `bl_info`
  1.6.2 — read 2026-12-27.
- Blender manual: Rigify, Node Wrangler, glTF 2.0 (docs.blender.org,
  5.2 LTS line; bundled-addon set in 5.2).
- Mio3 UV repository (Blender 5 = v2.x, UV editor sidebar, features):
  https://github.com/mio3io/mio3_uv
- Companions: [`blender.md`](blender.md), [`blazium.md`](blazium.md),
  [`../02-blender-character.md`](../02-blender-character.md),
  [`../05-rig-animation.md`](../05-rig-animation.md),
  [`../12-blender-3d-modeling-deep.md`](../12-blender-3d-modeling-deep.md),
  [`../04-pixel-textures-3d.md`](../04-pixel-textures-3d.md)
