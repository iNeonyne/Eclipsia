# Tool Playbook — Sculta 0.5.1 (CLI primitive modelling)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> **Scope:** operating Sculta as an agent tool for Eclipsia (3D
> isometric, pixel textures, mobile-only Android, headless agents):
> declarative primitive/CSG modelling, previews, GLB export, limits.
> **MCP is OFF** — CLI only, per APPS.md and the master directive
> (MCP/network services need security review + explicit Neonyne go).
> Modelling design: [`../03-prop-modeling.md`](../03-prop-modeling.md),
> [`../12-blender-3d-modeling-deep.md`](../12-blender-3d-modeling-deep.md);
> production modelling: [`blender.md`](blender.md).
>
> **Labels:** `[local]` verified on this VM 2026-12-27 · `[docs]`
> upstream README/help · `[verify]` smoke-test before relying on it.

## 1. Version / path / licence

| Item | Value |
|---|---|
| Version | Sculta **0.5.1** `[local: --help / doctor]` |
| Binary | `tools/sculta/sculta (machine-local, wiped)` (~7.3 MB); `sculta-mcp` sits beside it — **do not run it** (MCP off) |
| Provenance | Official wrong-nebula/sculta release v0.5.1 linux-x86_64-musl, SHA-256 verified vs release digest (APPS.md) |
| Licence | GPL-3.0-or-later. Output meshes are ours to use in the game |
| Runtime | Pure Rust, no GPU, no GUI, deterministic CLI; `sculta doctor --json` reports `ok:true` locally `[local]` |
| Language | Sculta-Pipe declarative scripts (`.sculta`): primitives chained with operations, semantic edge/face selectors, strict manifold CSG booleans by default `[docs]` |
| Maturity | Pre-1.0, young project: expect breaking changes between versions; pin 0.5.1, upgrade only by ticket with re-validation |

## 2. What it's for in Eclipsia

- **Fast blockouts / proportion references:** cottage massing, stall,
  gate, well, shrine silhouettes at correct metre scale before
  Blender production modelling. A blockout answers "does it read at
  iso angle, does Elyra fit through the door" in minutes.
- **Hard-surface primitive props** where CSG is genuinely the shape:
  crates, barrels (lathe/cylinder), fences, posts, simple stone
  blocks, mechanical bits — candidates for direct use *only* after
  the §5 round-trip proof (scale/UV/material in Blazium), otherwise
  reference for Blender rebuild.
- **Parametric variants:** one script, parameterised dimensions →
  fence lengths, wall segments, roof pitches. Scripts are text:
  diffable, reviewable, regenerable — good agent ergonomics.
- **Mesh inspection/conversion utility:** `inspect`/`convert` for
  GLB/OBJ/STL etc. (bounds, counts, unit/up-axis conversion) in
  validation pipelines.
- **Studio previews:** zero-GPU PNG renders + SVG blueprints for
  maker/QC inspection of a blockout (never game visual proof).

## 3. When NOT to use it

- **Never Elyra/cast/enemy final meshes.** Primitive/CSG topology
  will not deform, UV or shade as a hero mesh; no sculpting, no
  retopology, no rigging/animation, no weight painting. Playbook 02
  route C: blockout reference only, shipping it = rework at rigging.
- **Not organic anything:** trees/foliage, cloth/cloak, hair, terrain
  with natural variation. CSG primitives read as primitives.
- **Not the UV/texture pipeline.** Even where Sculta emits UVs
  (`spec --topic uv` exists `[local help]`), pixel-texture UV quality
  (texel density, island padding, seam placement) is Blender work
  ([`blender-addons.md`](blender-addons.md) Mio3/TexTools). A Sculta
  GLB with default UVs + pixel texture will look wrong in-engine.
- **Not a Blender replacement** despite upstream positioning: no
  sculpt, rig, animation, material graph, baking. It covers one
  slice — solid forms + booleans + export — well.
- **Not via MCP, npm, WASM or HTTP server.** Local pinned CLI binary
  only. `sculta-mcp`, `npx sculta-3d`, agent-setup runbooks and
  skill installs from the web are out of scope without explicit
  approval (security review + Neonyne go).
- **Not the only copy of an asset.** `.sculta` script + exported GLB
  are kept; if it graduates to production, the Blender `.blend`
  becomes source of truth.

## 4. Mental model agents must hold

1. **Declarative pipe, strict solids.** You describe primitives and
   operations; `--strict` (default) enforces watertight manifold
   geometry and rejects perturbed booleans. Exit code 3 = strict
   manifold/invariant failure — a modelling error to fix, not a flag
   to silence with `--no-strict` (that ships broken geometry).
2. **Last-part trap:** without `--scene`, export/render/draw use
   **only the last-modified part** `[local help]`. Multi-part assets
   (house = walls+roof+door) exported without `--scene` arrive in
   Blazium as a lone roof. Always `--scene` for assemblies, and
   verify part count in `inspect`.
3. **Units/axes are explicit.** Default unit metres (`-u m`), pivot
   modes `origin|center|base`; glTF node origin per part follows
   `--pivot`. Eclipsia convention: metres, ground-contact origin —
   `--pivot base` or scripted origin, verified in-engine.
4. **Previews are not proof.** `--render` studio PNG / `--draw` SVG
   blueprint prove proportions/silhouette to the maker. Game proof
   is Blazium import + iso capture ([`blazium.md`](blazium.md)).
5. **Spec is built in.** `sculta spec --topic <t>` prints language
   reference (patterns, deform, curves, uv, remesh, scene, stdlib,
   limits `[local help]`). Agents read spec from the pinned binary,
   not from web pages that may describe another version.

## 5. Step workflow

```text
1. Brief     dimensions in metres, module grid, pivot, part list,
             purpose: blockout-only or candidate-prop (ticket says).
2. Spec      sculta spec --topic <needed> before writing syntax
             from memory.
3. Script    write .sculta beside outputs; named parts; parameters
             at top; comments cite brief dimensions.
4. Lint      sculta lint --strict --critique --json script.sculta
5. Eval      sculta eval --scene --strict --critique \
               --out asset.glb --render preview.png script.sculta
6. Inspect   sculta inspect --json asset.glb  (bounds/counts/parts)
7. Engine    Blazium headless import; wrapper scene; iso capture;
             check scale, pivot (sits on ground), silhouette, door
             clearance vs Elyra.
8. Decide    blockout → Blender production rebuild (script kept as
             reference); candidate prop → UV/material pass in
             Blender, then independent QC. Never straight to final.
9. Report    script path, GLB bytes, tri count, bounds, PASS/FAIL/
             NOT RUN per gate.
```

## 6. Headless / agent commands (exact)

```bash
SCULTA=tools/sculta/sculta (machine-local, wiped)

$SCULTA --version                 # sculta 0.5.1
$SCULTA doctor --json             # environment self-check
$SCULTA spec --topic patterns     # also: deform curves uv remesh
                                  # scene stdlib limits
$SCULTA help eval                 # per-subcommand help

# lint + critique without exporting
$SCULTA lint --strict --critique --json path/to/asset.sculta

# build assembly GLB + studio preview (note --scene, §4.2)
$SCULTA eval --scene --strict --critique --json \
  --out path/to/asset.glb --render path/to/preview.png \
  --view iso --size 768 path/to/asset.sculta

# blueprint SVG for dimension review
$SCULTA draw --scene --out path/to/asset.svg path/to/asset.sculta

# inspect any mesh (bounds, counts) / convert units & up-axis
$SCULTA inspect --json path/to/asset.glb
$SCULTA convert --from-unit cm --to-unit m --to-up y in.obj -o out.glb
```

Exit codes `[local help]`: 0 success · 1 script/IO/export error ·
2 invalid CLI usage · 3 strict manifold/invariant failure. Agents
assert exit 0 **and** output file fresh **and** `inspect` bounds
match the brief — a GLB at 100× scale exits 0 happily.

Useful flags `[local help]`: `--unit/-u`, `--pivot origin|center|base`,
`--smooth DEG` (auto-smooth angle; 0 = flat — flat suits low-poly
pixel-texture look, verify normals in-engine), `--profile
general|mechanical|print|visual` for critique, `--report-disjoint`
(assembly contact check), `--camera FILE` for a framed preview,
`--no-fs` / `--allow-import-dir` to fence script file access in
batch runs. Keep scripts self-contained; imports widen the trust
surface for no Eclipsia benefit.

## 7. Gotchas / failure modes

1. **Missing `--scene`** → only last part exports (§4.2). The single
   most likely Sculta bug in this pipeline.
2. **`--no-strict` as a fix.** It converts a loud modelling error
   into silent non-manifold geometry that breaks normals/collision
   downstream. Fix the script; ticket any exception.
3. **Scale/unit slips.** Script in cm, engine in m: asset 100× off,
   camera inside a crate. `inspect` bounds vs brief, every time.
4. **Pivot at centre** → prop half-buried in ground. `--pivot base`
   or wrapper-scene offset; verify in capture, not by assumption.
5. **Default UVs + pixel texture** → smeared/stretched pixels.
   Production props get Blender UVs; blockouts stay untextured or
   flat-coloured and labelled blockout.
6. **CSG seam shading.** Boolean intersections can shade with hard
   seams/extra edges; `--smooth` tuning helps, Blender cleanup
   fixes. Check in-engine, studio preview flatters it.
7. **Tri-count surprise.** Curved primitives at fine chord tolerance
   (`--chord-tol`) explode tris for a mobile budget. Set tolerance
   for iso distance; report tris vs playbook 08 budget.
8. **Version churn.** Pre-1.0 language/flags may change; scripts
   record `sculta 0.5.1` in a header comment; upgrades re-run lint+
   eval+inspect on the script library before use.
9. **MCP temptation.** `sculta-mcp` is present on disk; running it
   (or any MCP/network service) without security review + explicit
   go violates the master directive. CLI does everything we need.
10. **Blockout drift.** A blockout left in a scene "temporarily"
    becomes the shipped asset. Label blockouts in scene/node names
    (`BLOCKOUT_cottage`) and track replacement in the ticket.

## 8. QC checklist (per asset; PASS / FAIL / NOT RUN)

- [ ] Script saved with version header; dimensions cite brief.
      PASS/FAIL
- [ ] `lint --strict --critique` clean or findings ticketed.
      PASS/FAIL
- [ ] `eval --scene --strict` exit 0; GLB + preview fresh. PASS/FAIL
- [ ] `inspect --json`: bounds = brief metres, part count correct,
      tris within budget. PASS/FAIL
- [ ] Blazium headless import clean; pivot sits on ground; iso
      capture inspected vs Elyra scale. PASS/FAIL
- [ ] Status labelled blockout vs candidate-prop; production path
      (Blender rebuild/UV) ticketed if candidate. PASS/FAIL
- [ ] Independent QC before any "final" claim. PASS/FAIL/NOT RUN
- [ ] MCP/server/npm routes unused. PASS/FAIL

## 9. Verdict

~~**KEEP — demoted scope: blockout/primitive-prop/reference tool.**~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
Fast, deterministic, scriptable, zero-GPU: ideal for agent massing
and hard-surface candidates. Never hero/organic/rig/texture work,
never MCP. Demote-to-delete trigger: Blender scripted blockouts
proving equally fast in practice, or a 0.5.1 breakage with no fix —
then scripts remain as dimension records and the binary goes,
reported per delete rules.

## 10. Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (0.5.1 provenance, CLI-only/
  MCP-off rule); pinned binary `--help`, `doctor --json`, 2026-12-27.
- Sculta upstream README (pipe language, strict CSG, exports):
  https://raw.githubusercontent.com/wrong-nebula/sculta/main/README.md
- Companions: [`blender.md`](blender.md), [`blazium.md`](blazium.md),
  [`../03-prop-modeling.md`](../03-prop-modeling.md),
  [`../01-godot-3d-isometric.md`](../01-godot-3d-isometric.md)
