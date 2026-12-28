# 22 — Tools Needed: HD-2D Cast + 3D Isometric Town (free stack)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: tool index + install policy (installed-status truth = BOUNDARIES Tool Status, not this file). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

> **⚠️ Identity conflict flag (2026-12-28):** studio LEDGER D24/D25 DECIDED idle 0 crystals, NO ear units, NO chest core (segmented spine core) — conflicts PB-D2/PB-D4/31/121 (12 shards, ear units, chest core). Reconciliation owed (123-Q1); do not draw final identity from this file alone until integrator/Neonyne rules which side wins.

## Installed truth (use these; do not re-litigate)

| Job | Installed | Notes |
|---|---|---|
| Engine | Blazium 0.9.149 + GDScript | gl_compatibility LOCKED; mobile-only Android |
| 3D town/props | Blender (+addons/config) | Environment/props only — cast is 2D sprites, never 3D models |
| Version control | Git LFS 3.8.1 | Large binaries via LFS per 37 |
| Android | JDK 17, Android SDK/adb | Matching Blazium 0.9.149 templates only; never mix Godot templates |
| Images/atlas | ImageMagick, Python+Pillow, Tiled, Pixelorama, Unfaker (allowed), tools/bin: godot_universal_spritepacker, oxipng, pngquant | Fake-pixel cleanup = Unfaker only |
| 3D optimisation | tools/bin: gltfpack, glTF-Transform, KTX | Engine GLBs: gltfpack only `-noq -kn -km` (41); Draco/meshopt/quantize banned for import |
| Code/QA | tools/bin: gdtoolkit (gdlint/gdformat/gdparse), shellcheck, actionlint, pre-commit, gitleaks; Node | Independent code QC runs these; makers never self-QC |
| Audio | ffmpeg, tools/bin: rfxgen | OGG music, WAV SFX |
| Other | ripgrep | Search/audits |

Paths: installed tools live in the machine-local tools dir (its
`ENV.md`; BOUNDARIES Tool Status is the truth table). `tools/bin/...`
in docs means that tree's `bin/`, not a repo `tools/bin`. Real engine entry
points: `game/tools/run_blazium.sh`, `game/tools/proof_ladder.sh`.

## NOT installed — do not write commands for these

Krita, Inkscape, Audacity, LMMS, Material Maker, LibreSprite,
Aseprite (paid), laigter, sox, astcenc, Sculta, pixfix, spright,
jsfxr, scrcpy, inklecate, uv (full truth: BOUNDARIES Tool Status).
Naming one as installed/primary is a defect; route the
job to an installed tool above or raise an install ticket (below).
Pixel Snapper is BANNED outright — no commands, no spikes.

## Rules

1. Native engine first, one tool per job, install on ticket need only.
2. Cast pipeline is 2D: 256×384 sprites, 8-dir guaranteed/16 stretch,
   12 shards as separate sprites, 2D portraits. Blender serves the 3D
   town/props; no rigging/skinning/retarget tooling for cast.
3. Inspect before optimising (meshes/materials/textures/verts);
   merge static props by material; never quantize engine GLBs (41).
4. Draw-call budget: BOUNDARIES pointer only — never restate numbers.
5. Free + licence-checked + official source + hash where published +
   headless smoke test + record in repo-root `../tools/APPS.md`
   (not `workflows/tools/`). Downloaded code
   that fails execution-risk check needs explicit user approval.
   No signup, spend, publish, or external upload without go.
6. Muse handles tool search/install/configure automatically for free
   tools; ask first only for paid or exceptionally large installs.

## Gaps / candidates (not installed; install only on ticket + smoke proof)

| Gap | Candidate class | Gate |
|---|---|---|
| Layered 3D paint / bake automation | Blender addon (free) | Verify Blender compat headless first |
| Level scatter | Engine MultiMesh first | Addon only if profiling proves need |
| Terrain | Defer | GDExtension/Android compat risk |
| Device profiling | Perfetto/Android GPU Inspector | Device stage only |

Skip: paid/signup tools, MCP/network editor services without security
review + explicit go, second texture encoder, any banned tool above.

## Gate (NOT RUN 2026-12-28; owner: 22; unblock: evidence below;
independent code QC; art = Neonyne look verdict)

Owner: 22. PASS = every command in a ticket names an installed tool
above and its smoke output is recorded; FAIL = command names a
NOT-installed/banned tool; NOT RUN = install claimed without smoke
evidence. Evidence: command + version output in the ticket.
