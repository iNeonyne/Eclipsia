# Tool Playbook — Material Maker 1.8 (procedural PBR)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> **Scope:** operating Material Maker for Eclipsia (3D isometric,
> pixel-style textures, mobile-only Android, headless agents):
> procedural PBR node graphs (`.ptex`), CLI export to Godot/Blazium
> maps, and the unresolved headless/Vulkan question on this VM.
> Texture design lives in [`../04-pixel-textures-3d.md`](../04-pixel-textures-3d.md)
> and [`../24-shader-lighting-3d-iso.md`](../24-shader-lighting-3d-iso.md);
> engine import in [`blazium.md`](blazium.md) §6.4.
>
> **Headline caveat:** CLI export exists and is documented, but
> headless export on this no-GPU VM is **UNVERIFIED** — the app is a
> Godot 4.7.2 build that renders graphs with GPU/compute shaders and
> needs a Vulkan device even in export mode. APPS.md records
> `--help` exit 0 only. Treat every pipeline claim below as
> `[verify]` until the §5 smoke test passes here.
>
> **Labels:** `[local]` verified on this VM 2026-12-27 · `[docs]`
> bundled/official documentation · `[verify]` must prove before use.

## 1. Version / path / licence

| Item | Value |
|---|---|
| Version | Material Maker **1.8** (built on Godot 4.7.2 `[local: --help banner]`) |
| Binary | `tools/material-maker/material_maker_1_8_linux/material_maker.x86_64 (machine-local, wiped)` (~167 MB tree with `doc/ examples/ export/ library/ nodes/`) |
| Provenance | RodZill4 release tarball kept at `tools/blender-addons/material_maker_1_8_linux.tar.gz`, SHA-256 `8e8eb705…13b3` (APPS.md) |
| Licence | MIT. Exported maps/materials are ours; example graphs' licence = MIT upstream, still record provenance per asset |
| Project format | `.ptex` — JSON node graph (agent-editable text) `[docs]`; material node inputs: albedo, metallic, roughness, emission, normal, AO, depth/height, opacity, SSS |
| Export targets | Godot (PNG maps + `.tres`), Blender, Unity, Unreal, glTF profiles under `export/` `[local tree]` |
| GPU need | Vulkan rendering/compute for graph evaluation — **unverified on this VM** (no GPU; Xvfb software Vulkan unproven for this app) |

## 2. What it's for in Eclipsia

- **Procedural tileable base materials** for the modular kit: stone
  wall, plaster, roof shingle, wood planks, dirt/grass ground,
  crystal — generated once, exported as maps, then **pixel-styled**
  (downsampled/quantised/nearest-filtered per playbook 04) so they
  sit inside the pixel-texture look instead of fighting it.
- **PBR companion maps** that are tedious to hand-paint: normal,
  roughness, AO, height, emission masks derived from the same graph
  as the albedo, guaranteeing registration between maps.
- **Variants by parameter:** one graph, seed/colour/wear parameters
  → house plaster variants, roof tones per district, corruption-
  tinged versions — consistency with variation, which hand-painting
  every variant cannot match for speed.
- **3D painting** exists in-app; agent use is graph+CLI only (GUI
  painting under Xvfb is judgement work with no pipeline advantage
  over Krita/Blender routes already recorded).

## 3. When NOT to use it

- **Not until headless export is proven here** (§5). Building a
  material library on an exporter that segfaults/no-ops on the VM
  wastes the library. Smoke test first, library second.
- **Not raw PBR realism.** Unprocessed Material Maker output
  (smooth gradients, photographic noise, 2048² detail) will clash
  with pixel textures and blow mobile texture budgets. Export small
  (256/512 `[Eclipsia start]`), pixel-style in post, judge in-engine
  at iso distance — never in the Material Maker preview alone.
- **Not hero character textures.** Elyra's face/cloak/armour are
  authored pixel art with identity detail (playbooks 02/04/31);
  procedural noise on a hero reads as dirt, not design. At most:
  subtle roughness/normal companions under authored albedo.
- **Not a shader system.** Dynamic/animated material exports
  (shader-based) couple the game to generated shader code; Eclipsia
  shaders are hand-owned GDShader (playbook 24). Export baked maps.
- **Not online libraries without provenance.** Shared materials from
  materialmaker.org etc. need licence check + recording like any
  external asset; no signup/spend routes.
- **Not a replacement for authored ground/terrain work** (playbook
  06/21): procedural tileables are ingredients, macro variation and
  blending are level-design work in-engine.

## 4. Mental model agents must hold

1. **Graph → GLSL → GPU.** Nodes compile to shaders evaluated on a
   Vulkan device; resolution-independent in principle, GPU-bound in
   practice. No GPU = the whole question. `--headless` (dummy
   display) removes the very device the exporter needs; Xvfb +
   software Vulkan (lavapipe) is the candidate route `[verify]`.
2. **`.ptex` is JSON, parameters must match node definitions.**
   Agents can generate/edit graphs as text, but parameter names/
   ports must match the node's `.mmg` definition in the install
   tree — read the definition before setting values, start from a
   bundled example graph, never from a blank invented schema.
3. **Export writes maps + engine material.** Godot target: PNG maps
   (albedo, ORM-packed, normal, height, emission for connected
   inputs) + `.tres`. ORM packing = R:AO, G:roughness, B:metallic
   `[docs]`; normal maps OpenGL Y+ for Godot/glTF. The `.tres` is a
   starting point — final material is owned in Blazium (wrapper,
   pixel filtering, compression per blazium.md §6.4), and its format
   version must be checked against Blazium 0.9.149 import.
4. **Size is a budget decision.** CLI `--size` overrides graph size
   `[docs]`; default exports can be 2048². For Eclipsia, export at
   final pixel-texture size or one step above for post-processing,
   never "biggest available".
5. **Determinism:** same graph + seed + size + version = same maps.
   Record all four in the asset manifest; a map without its `.ptex`
   source is un-editable and fails source-of-truth rules.

## 5. Step workflow (smoke test first)

```text
0. SMOKE TEST (once, ticketed): export a bundled example headless
   under Xvfb; success = exit 0 AND PNG maps + .tres on disk AND
   maps open/import in Blazium. Failure = record exact error,
   verdict stays DEMOTED, pipeline does not depend on this tool.
1. Brief     material role, tile size in metres, texture px size,
             pixel-style post steps, maps needed (albedo only?
             +normal/rough/AO/emission?).
2. Graph     start from examples/*.ptex nearest the target; edit
             JSON parameters (seed, colours from palette, scale);
             keep graph + parameter record as source.
3. Export    CLI Godot target at brief size into asset folder.
4. Pixel     downsample/quantise/palette-nudge per playbook 04;
             verify tiling seams after post (post can break tiling).
5. Import    Blazium import settings (nearest, mipmaps, compression,
             linear data maps); wrapper material; apply to kit piece.
6. Judge     in-engine iso capture at gameplay distance, day lighting;
             compare against neighbouring materials for style clash.
7. Report    graph path, seed, size, map list/bytes, PASS/FAIL/
             NOT RUN; independent QC before final.
```

## 6. Headless / agent commands (exact; `[verify]` on this VM)

```bash
MM=tools/material-maker/material_maker_1_8_linux/material_maker.x86_64 (machine-local, wiped)

$MM --help        # verified exit 0 [local]; Godot 4.7.2 banner
ls tools/material-maker/material_maker_1_8_linux/examples/ (machine-local, wiped)
ls tools/material-maker/material_maker_1_8_linux/doc/ (machine-local, wiped)
# bundled docs: doc/command_line.html, doc/export.html [local tree]

# SMOKE TEST — candidate headless export route (UNVERIFIED here):
mkdir -p /tmp/mm_smoke
timeout 300 xvfb-run -a $MM --export-material \
  --target "Godot/Godot 4 ORM" -o /tmp/mm_smoke \
  --size 512 \
  tools/material-maker/material_maker_1_8_linux/examples/ (machine-local, wiped)<example>.ptex
echo "exit=$?"; ls -lh /tmp/mm_smoke
```

Documented CLI form `[docs]`: `material_maker --export-material
--target <engine> -o <output_path> <input_files…>` (wildcards
accepted; `-t` short form; `--size` override). Exact target-profile
names must be read from the bundled `export/` profiles / docs in
the install tree before use — profile naming differs between doc
generations ("Godot" vs "Godot/Godot 4 ORM"), and a near-miss
target may silently pick a closest match `[verify]`. Use absolute
paths for inputs/outputs; the app may resolve relative paths from
its own folder `[verify]`. Create the output directory first.

Failure handling: segfault/Vulkan errors/no output with exit 0 are
all FAIL — record stderr verbatim in the ticket, mark headless
export NOT RUN/FAIL honestly, and fall back to Blender-baked or
authored textures. Do not retry-loop a GPU-less exporter hoping
for a different result; one Xvfb attempt + one `--headless`
attempt is the test matrix, then verdict.

GUI route (only if a ticket justifies it): `xvfb-run -a $MM
graph.ptex` for graph judgement; exports still via CLI for
repeatability.

## 7. Gotchas / failure modes

1. **Vulkan/headless unverified** — the defining risk (§5 step 0).
   Known upstream behaviour: exporter still starts the renderer and
   needs GPU + display session; other no-GPU environments have
   segfaulted in Vulkan setup. Assume broken until proven here.
2. **Target profile name drift** between docs versions; wrong/closest
   profile = wrong packing (ORM vs separate maps) discovered only
   in-engine. Read profiles from the install tree, verify map list.
3. **`.tres` format mismatch:** exported material may target a
   Godot version whose resource format Blazium 0.9.149 reads
   differently. Import-test the `.tres`; if suspect, rebuild the
   material in Blazium from the PNG maps (maps are the value).
4. **ORM channel confusion:** R=AO, G=roughness, B=metallic. Wiring
   it as albedo-ish RGB or splitting channels wrong gives shiny
   stone / matte metal. Verify in-engine under moving light.
5. **Normal convention:** OpenGL Y+ expected; if lighting looks
   inverted, check green channel before touching the graph.
6. **Pixel-style clash:** smooth procedural detail + nearest
   filtering = noisy shimmer at iso distance. Downsample +
   quantise + mipmap policy (playbook 04) or don't ship it.
7. **Tiling broken by post-processing:** palette quantise/dither
   must wrap; test 2×2 tiling preview after every post step.
8. **Texture budget creep:** albedo+normal+ORM+height+emission at
   1024² per material × kit variety = mobile memory blowout.
   Brief decides maps; height/SSS usually cut for iso mobile.
9. **Graph JSON rot:** hand-edited `.ptex` with renamed parameters
   loads as defaults silently. Diff exported maps after edits;
   keep example-derived graphs minimally edited.
10. **Seed/variant sprawl:** variants without manifest records
    (graph+seed+size+version) cannot be regenerated. Manifest or
    it didn't happen.

## 8. QC checklist (per material; PASS / FAIL / NOT RUN)

- [ ] Headless smoke test status known and cited (PASS here, or
      tool demoted and fallback used). PASS/FAIL/NOT RUN
- [ ] `.ptex` source + seed + size + MM version in manifest.
      PASS/FAIL
- [ ] Export exit 0 **and** expected map files fresh on disk;
      profile/packing verified. PASS/FAIL
- [ ] Pixel-style post applied; 2×2 tiling seamless; palette/style
      fits neighbours. PASS/FAIL
- [ ] Blazium import: nearest/mipmaps/compression/linear-data
      correct; `.tres` accepted or rebuilt in-engine. PASS/FAIL
- [ ] In-engine iso capture at gameplay distance inspected.
      PASS/FAIL
- [ ] Texture memory vs playbook 08 budget recorded. PASS/FAIL
- [ ] Independent QC before final. PASS/FAIL/NOT RUN
- [ ] Device look on POCO. **NOT RUN** unless actually run.

## 9. Verdict

~~**DEMOTE — candidate, pending headless proof.** The value case is~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
real (tileable kit materials + registered PBR companions, JSON
graphs agents can edit, MIT), but on this VM the exporter is
unproven where it matters: no GPU, Vulkan unverified, only
`--help` verified. Run the §5 smoke test as a small ticket; PASS
promotes it to KEEP for kit materials with pixel-style post, FAIL
keeps it demoted (Blender bake/authored routes carry textures) and
the install is a delete candidate under delete-non-needed rules,
reported either way. Do not build dependencies on it before that
result.

## 10. Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (1.8 provenance, `--help`
  verified, Vulkan headless unverified); install tree `doc/`
  (`command_line.html`, `export.html`), `examples/`, `export/`
  profiles — listed 2026-12-27; binary `--help` banner (Godot
  4.7.2).
- Material Maker upstream (MIT, RodZill4): CLI export form
  `--export-material --target <engine> -o <path> <inputs>`, Godot
  target writes PNG maps + `.tres` — bundled docs in install tree.
- Companions: [`../04-pixel-textures-3d.md`](../04-pixel-textures-3d.md),
  [`../24-shader-lighting-3d-iso.md`](../24-shader-lighting-3d-iso.md),
  [`blazium.md`](blazium.md), [`blender.md`](blender.md)
