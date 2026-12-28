# 22 — Tools Needed: HD-2D Cast + 3D Isometric Town (free stack)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: tool index + install policy (installed-status truth = BOUNDARIES Tool Status, not this file). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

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

## Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — routing a job to the stack
- A ticket needs a sprite atlas cleaned and packed: it names
  only installed rows above (Unfaker for fake-pixel cleanup,
  the listed packer/optimisers), records command + version
  output, and never reaches for a NOT-installed editor.
- A ticket needs a 3D town prop optimised: Blender authors
  it, gltfpack applies only the §-listed engine-GLB flags
  (41), and inspection precedes optimisation (Rule 3).
- A ticket needs a capability with no installed row (e.g. a
  gaps-table row): it raises an install ticket instead of
  writing commands — free, licence-checked, official source,
  headless smoke test, recorded in `../tools/APPS.md`
  (Rule 5) before any production use.
- Identity art is not routed from this file while the
  D24/D25-vs-PB-D conflict flag above is unresolved; that
  reconciliation stays owed (123-Q1), DEFERRED to
  integrator/Neonyne.

### Failure modes [Proposal]
- Phantom tool: a command names a NOT-installed or banned
  tool (Pixel Snapper above all). Catch: the gate below —
  that is a FAIL, not a style issue.
- Template mixing: non-matching engine/Android templates, or
  a second texture encoder creeping in. Catch: installed-
  truth table check in independent code QC.
- Quantized engine GLB or uninspected optimisation breaking
  import (41). Catch: Rule 3 inspection record + flag audit.
- Install without smoke proof, or a paid/signup/network tool
  adopted without the Rule 5 checks and explicit go. Catch:
  NOT RUN verdict until smoke evidence exists; spend/signup
  stays DEFERRED pending user approval.
- Stale truth: this file claiming installed status that
  BOUNDARIES Tool Status does not. Catch: BOUNDARIES wins;
  fix this index in the same change.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To pass the gate above, attach per
ticket: the command, the installed tool it names, and its
version/smoke output; for any new install, the Rule 5 record
in `../tools/APPS.md`. Gaps-table candidates and device
profiling remain DEFERRED until their ticket/device stage
arrives. No tool, asset, or figure is approved or claimed by
this section; PB-D1–PB-D15 locks apply.
