# Tool Playbooks — installed tools + deleted-tool records

Researched 2026-12-27 (Neonyne: "Research all of them"), one Playbook per
tool, for Eclipsia: **3D isometric, pixel-texture, mobile-only Android,
Blazium/Godot, agents headless**. Local versions/paths/gotchas grounded in
`~/workspace/tools/APPS.md` + live `--version`/`--help` checks; upstream
behaviour verified against official docs. Nothing installed for this
research; no signup/spend.

Each file: version/path/licence, Eclipsia use, when NOT to use, step
workflow, exact headless/agent commands, gotchas, QC checklist
PASS/FAIL/NOT RUN, keep/demote verdict, sources. Read the tool's Playbook
before running it; name it in the agent brief. Canon/master directive win
on conflict; publish/spend/identity/device/listening gates unchanged.

## Engine + 3D

| Tool | Playbook | Verdict |
|---|---|---|
| Blazium 0.9.149 | [blazium.md](blazium.md) | KEEP pinned, extras/MCP off; 0.9.83–142 launch-crash trap |
| Blender 5.2.4 LTS | [blender.md](blender.md) | KEEP production modelling/rig/GLB export |
| Blender addons (Rigify, Node Wrangler, glTF exporter, TexTools, PolyQuilt, Mio3 UV, 3D Print Toolbox) | [blender-addons.md](blender-addons.md) | KEEP all, roles fenced; PolyQuilt GUI-only + headless patch |
| Sculta 0.5.1 | [sculta.md](sculta.md) | KEEP demoted scope: blockout/primitive/reference only, MCP off |
| Material Maker 1.8 | [material-maker.md](material-maker.md) | DEMOTE candidate until headless/Vulkan smoke proof (no GPU) |

## 2D art / texture

| Tool | Playbook | Verdict |
|---|---|---|
| Krita 5.3.5 | [krita.md](krita.md) | KEEP concept/texture-paint only (xvfb) |
| LibreSprite 1.3 | [libresprite.md](libresprite.md) | **REVIVED 2026-12-28 HD-2D** — indexed/palette/tag sprite authoring + batch CLI (Playbook 22) |
| Inkscape 1.4.3 | [inkscape.md](inkscape.md) | KEEP icons/vector masters, ship PNG |
| Tiled 1.12.2 | [tiled.md](tiled.md) | **DELETED 2026-12-27 — historical, do not run** |
| pixfix 0.2.0 | [pixfix.md](pixfix.md) | **DELETED 2026-12-27 — historical, do not run** |
| spritefusion normals + Pixel Snapper | [spritefusion-normals.md](spritefusion-normals.md) | **DELETED 2026-12-27 — historical, do not run** |
| Laigter 1.13.1 | [laigter.md](laigter.md) | **REVIVED 2026-12-28 HD-2D** — hero-exception sprite normals only, never mixed generators (Playbook 22/04) |
| PixelLight 2D 1.1.0 | [pixellight-2d.md](pixellight-2d.md) | **zip DELETED 2026-12-27**; project addon copy only, verify before use |
| SpriteTerrain 0.4.0 | [spriteterrain.md](spriteterrain.md) | **DELETED 2026-12-27 — historical, do not run** |

## Optimize / pack / validate

| Tool | Playbook | Verdict |
|---|---|---|
| gltfpack 1.3 | [gltfpack.md](gltfpack.md) | KEEP restricted `-noq -kn -km`; no Draco/meshopt/quantize |
| glTF Transform 4.5.1 | [gltf-transform.md](gltf-transform.md) | KEEP primary inspector/validator, restricted cleanup |
| spright 4.0.0 | [spright.md](spright.md) | **DELETED 2026-12-27 — historical, do not run** |
| oxipng + pngquant | [oxipng-pngquant.md](oxipng-pngquant.md) | oxipng DEMOTE repo/web only; **pngquant DELETED 2026-12-27** |
| astcenc 5.7.1 | [astcenc.md](astcenc.md) | DEMOTE QA/budget vs engine VRAM import |
| PIL + fontTools | [pil-fonttools.md](pil-fonttools.md) | KEEP validator/packer + font inspect/subset |

## Audio / video

| Tool | Playbook | Verdict |
|---|---|---|
| LMMS 1.2.2 | [lmms.md](lmms.md) | KEEP compose + headless stem/loop render |
| Audacity 4.0.2 | [audacity.md](audacity.md) | KEEP surgical edit only — **no macros/scripting in 4.0** |
| SoX 14.4.2 | [sox.md](sox.md) | KEEP batch trim/convert/stat; no MP3 loops |
| jsfxr 1.4.1 | [jsfxr.md](jsfxr.md) | KEEP SFX seed synth; freeze params for determinism |
| ffmpeg 9.1 | [ffmpeg.md](ffmpeg.md) | KEEP encode/loudness/capture/trailer |

## Device / release / utility

| Tool | Playbook | Verdict |
|---|---|---|
| scrcpy 5.2 + adb | [scrcpy-adb.md](scrcpy-adb.md) | KEEP device-proof route (evidence, not verdict) |
| Android toolchain (JDK 17 + SDK) | [android-toolchain.md](android-toolchain.md) | KEEP pinned; AAB/APK, 16 KB pages, keystore gate |
| inklecate 1.2.1 | [inklecate.md](inklecate.md) | KEEP Ink compile gate only |
| gitleaks 8.30.1 | [gitleaks.md](gitleaks.md) | KEEP mandatory pre-push secret audit |
| Git LFS 3.8.1 | [git-lfs.md](git-lfs.md) | Installed, NOT adopted — adopt on trigger |
| uv/uvx 0.14.0 | [uv.md](uv.md) | KEEP default agent Python runner, pinned |

## Deleted / not tools we have (no Playbook, do not revive without Neonyne)

OpenCode, cosprite, sprite-gen (deleted 2026-12-27 unneeded),
rembg/BiRefNet (deleted, OOM), LDtk (deleted, cut), Godot editor (deleted
after Blazium proof), Unity (retired). PixelLab is a held external service
(balance 15/40, do not spend without explicit go), not a local tool.
Installed 2026-12-28 with no per-tool file (owner: Playbook 22, record
`tools/APPS.md`; tool-file count stays 31): Pixelorama 1.2.5 MIT
(frame/tag authoring), COA Tools 2 2.2.1 (Blender authoring only),
Importality 0.4.0 (editor-only, NOT integrated), rectpack 0.2.2,
free-tex-packer-core 0.5.0, colorgram.py 1.2.0. BLOCKED clones
Unfaker + spritefusion-pixel-snapper (`tools/hd2d/`, execution-risk
check failed) — do not build/run without explicit Neonyne go.
Rust toolchain: deleted 2026-12-27, present again on disk 2026-12-28
unrecorded — not an approved route, see BOUNDARIES rule 7.

## Cross-links

Stack/gaps/install policy: [../22-tools-needed-3d-iso.md](../22-tools-needed-3d-iso.md) ·
Asset route: [../41-asset-pipeline-import-validation.md](../41-asset-pipeline-import-validation.md) ·
Engine deep: [../28-engine-blazium-godot-deep.md](../28-engine-blazium-godot-deep.md) ·
Find any Playbook: `../ROUTER.md` or `python3 ../find_playbook.py "<task>"`.

## Repository workflow automation

Repository-local studio automation lives in `tools/studio/` (not in this reference index): `validate_studio.py` validates the operating contract and playbook finder targets; `new_ticket.py` creates a complete ticket skeleton without overwriting existing files. See `studio/OPERATING-CONTRACT.md`.
