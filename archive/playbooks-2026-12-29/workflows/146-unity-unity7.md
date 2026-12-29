# 146 — Unity & Unity 7: Evaluation, URP Mobile Iso, Humanoid, Addressables, Android, MCP & Godot Migration

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D/toon; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, Chapter 1 grey/no textures, only-3D placeholders, 2D UI/portraits/textures, no mob/character models until user says, RED telegraphs, Android-only. Data as of 2026-12-29, official Unity/Adobe/VRM sources; re-verify before use (136).
> Owner: Unity evaluation/migration knowledge only; migration plan/gates = `../studio/UNITY-MIGRATION-PLAN.md`, rigs = 144, animation = 145, mesh = 138/140, texture = 141, mobile = 08/29, save/streaming = 20. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Docs only, no migration execution. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** Unity 7 beta download ordered by user 2026-12-29; install/login/size/run result must be verified separately, never assumed from this Playbook. Map deleted by explicit user choice 2026-12-29, assets kept; Unity layout rebuild is fresh/simple, not old-map copy.

Unity is a character-pipeline and tooling bet, not a quality
spell. It does not fix Elyra's mesh, Chapter 1 layout, combat
feel, or proof debt. Any Unity claim is candidate until a
device proof slice + user look/feel verdict + updater parity
pass (migration plan G0–G5).

## 1. Version choice: 6.7 LTS vs 7 beta (hard)

| | Unity 6.7 LTS | Unity 7 beta |
|---|---|---|
| Status 2026-12-29 | LTS, available 2026-12-09, stable foundation for shipping/live ops; bridge to 7 | Public beta/preview opened 2026-12-14, weekly builds aimed not guaranteed, full release planned Q1 2027 |
| Core | Unity 6 line, fast Enter Play Mode, Project Auditor flags Mono-specific behaviour before CoreCLR move; experimental CoreCLR players limited (desktop/IL2CPP iOS per Unity discussion) | CoreCLR foundation, .NET 10, C# 14, MSBuild/official .NET debugger, near-instant Play Mode/dynamic reload direction, free MCP/CLI/API direction |
| Promise | Smoothest path to 7; foundations already in 6.x | Direct continuation of 6, no major breaking changes promised, Unity 6 work moves to 7 |
| Risk | Older editor, some 7 features absent | Beta churn: weekly API/behaviour changes, editor crashes, Android template/package bugs, proof may not transfer to GA/LTS, support answers thinner |
| Eclipsia rule | **Proof slice reproducible here** for trustworthy phone APK | **Evaluation only by default; a Unity 7 feature may be used when proven better** (user 2026-12-29: "if using a Unity 7 feature is better, do it") — proven = beats 6.7 LTS in a recorded test/device proof, not merely newer; label beta-risk, keep a 6.7 fallback path, re-prove on LTS/GA before migration decision |

Sources: Unity 6.7 LTS blog/discussion, Unity 7 release page,
Unite Seoul roadmap/keynote, Unity 7 beta discussion (see §10).
Unity's own keynote disclaimer: features/timing in development,
actual results/availability may differ and change without notice.
Treat marketing pillars (single renderer, neural upscaling,
commerce) as roadmap, not Eclipsia dependencies.

**CoreCLR caution:** Unity 6.7 docs call CoreCLR scripting
backend experimental, macOS/Windows/Linux build profiles,
technical preview, not suitable for production. Unity 7 docs
list CoreCLR platforms Windows/macOS/Linux and warn scripting
backend support can change between releases; check target
Player settings for exact version. Android shipping assumption
remains **IL2CPP + ARM64** until device proof says otherwise.
Do not design save/plugin/native code around CoreCLR Android.

## 2. URP mobile isometric

- Pipeline: **URP only** for Eclipsia mobile. HDRP does not
  support Android in Unity comparison; Built-in is legacy path.
  URP settings live in URP Asset, not scattered Quality/Graphics
  settings — compare like-for-like before claiming speed.
- Camera: orthographic isometric, fixed yaw/pitch per lock,
  Cinemachine optional. Sort transparency deliberately;
  telegraphs RED, readable at game size, never hidden by fog/
  post. Depth texture, opaque texture, HDR, MSAA, shadows,
  additional lights, post volumes are budget items, not defaults.
- Mobile cost drivers (Unity URP performance docs): CPU passes,
  memory/texture size, render-target copies to/from memory,
  pass count, draw calls, rendered pixels/render scale.
  Profile with Unity Profiler + device GPU tools; editor FPS
  is not proof.
- Starting profile to prove on POCO X6 Pro 5G class: Forward
  path first, depth priming disabled on mobile, MSAA low/off
  vs FXAA test, shadow distance/cascades minimal, baked/simple
  lit where look allows, probe blending/box projection off if
  probes used, HDR off unless look verdict demands, post only
  mobile-friendly bloom/colour/vignette/chromatic/LDR grading.
  Fog: built-in simple fog first; volumetric only with device
  budget proof.
- Grey Chapter 1 parity first: one grey candidate material,
  M2 meshes + placeholders, no textures until user restarts
  textures. Detailed-anime look later = materials/lighting/
  hair/face (141–143), not URP feature bingo.
- Batching: static batching/SRP Batcher/GPU instancing tested
  with real town counts; material variants break batching.
  LOD + occlusion/culling measured in far town view, not plaza
  close-up. Target stable 30 floor, 60 aim, memory reported,
  no hard RAM cap lock still applies: optimise/stream.

## 3. Humanoid, Mixamo, VRM/VRoid

- Unity Humanoid: Avatar maps model bones to simplified humanoid
  structure; retargeting only for humanoid models with configured
  Avatar. Recommended hierarchy: gameplay root GameObject with
  controller/scripts, model+Animator as child, scripts use
  GetComponentInChildren<Animator>(). Reuse = swap model child,
  same Animator Controller, retune controller/transform.
- Mint bases are **unrigged, all-triangle, ~19k tris, ~1.90 m**
  incl. child/girl. Unity does not rig them by import. Order:
  scale/proportion fix → retopo/decimate → rig/weights (144) →
  Humanoid Avatar configure → bend test → retarget idle/walk →
  game-size verdict. Child/teen proportion retarget proven
  separately; adult clip on chibi body is a test, not assumption.
- Mixamo: free with Adobe ID, no Creative Cloud subscription;
  characters/animations royalty-free personal/commercial/
  non-profit incl. video games/DLC per Adobe FAQ/community FAQ.
  Limits: bipedal humanoids only, no raw-file redistribution/
  asset packs/templates, no AI/ML training, account restrictions.
  Ship inside game only; record source/date/terms per clip;
  re-check Adobe terms before commercial ship. Mixamo auto-rig
  upload of Elyra/Mint mesh = external upload, needs explicit
  user approval for that file/service.
- VRM: UniVRM is standard Unity implementation, MIT/free,
  VRM 1.0 packages `com.vrmc.gltf` + `com.vrmc.vrm`, VRM 0.x
  `com.vrmc.gltf` + `com.vrmc.univrm` (verify current release).
  VRM 1.0 MToon supports URP; VRM 0.x MToon lacks equivalent
  URP support/fallback risk — prefer VRM 1.0 for URP.
  VRoid Studio free but **not CC0**; preset/Hub model terms
  per item. VRM licence metadata embedded must match creator
  permission. Elyra locks still rule: white bob, detailed
  broken segmented halo, purple scarf only, 3 short blue spine
  cores upper-back/back only, robo subtle, no floating crystals
  idle, no weapons current presentation.
- glTF/GLB: M2 59 + Mint + old variants via glTFast/UniGLTF,
  candidate status carries. FBX often smoother for Humanoid/
  Mixamo; keep source GLB/Blend beside Unity import, pin
  importer/package versions in manifest.

## 4. Addressables small updates (PCK parity)

Blazium proof to match: ~162 MiB debug APK, 276 KB test patch
vs ~130 MB full pack, GitHub Releases, hash/base gates, device
NOT RUN. Unity equivalent is planned content, not path override.

- Enable **Build Remote Catalog before first player build** or
  installed app never checks updates. Remote catalog load path
  cannot change after ship — choose stable HTTPS URL/channel.
- Preserve `addressables_content_state.bin` for every published
  full build/platform; content-update build needs it to identify
  changed assets. Losing it = full redownload risk.
- Groups: `Cannot Change Post Release` large/static shipped or
  fast-follow; `Can Change Post Release` small/frequent remote
  bundles. Run Check for Content Update Restrictions, then
  Update a Previous Build; upload catalog + hash + bundles.
- Runtime: check catalog, show size, download staging, verify
  hash/size/signature manifest (our layer), apply on restart/
  safe scene boundary, rollback to previous catalog/bundle set,
  protect save snapshot/schema. Addressables alone is not
  signing, rollback policy, or Play policy compliance.
- Code/native/engine/permission/updater-bootstrap changes still
  need new APK/AAB. Addressables updates content/assets; do not
  promise script hotfix unless architecture proves it safely.
- Hosting: GitHub Releases public assets for test channel, no
  token in APK. Play build: AAB + Play Asset Delivery +
  Play In-App Updates, remove GitHub self-updater/APK install.
  Addressables for Android package can init Play Asset Delivery
  schemas; asset packs generated only with AAB + split binary/
  texture targeting conditions, Google pack limit applies.

## 5. Android build

- Test channel: APK, IL2CPP, ARM64, durable keystore chosen
  once and backed up outside repo. Switching signing key =
  uninstall/reinstall + save-loss risk; debug Blazium APK cannot
  upgrade to differently-signed Unity APK.
- Play channel: AAB required for new Play apps, 64-bit ARM64,
  target API per Play current rule, base module/asset pack size
  limits checked at build time. Split Application Binary /
  Play Asset Delivery for large content.
- Permissions minimal: INTERNET only if updater/remote content;
  no install-packages permission in Play flavour. Package id,
  versionCode monotonic, versionName human, contentSeq separate.
- Build proof: clean build from pinned editor/package versions,
  install on POCO, 10-min no crash, FPS/memory/draw calls,
  touch, save/load, update download/rollback, offline start.
  Editor Play Mode, beta editor, or desktop build = NOT RUN
  for Android legs.
- Linux VM reality: Unity Hub/editor/Android modules large,
  account activation may block; user logs in via secure flow,
  never password in chat. Headless/batchmode proof recorded
  with exact editor build, modules, SDK/NDK/JDK versions.

## 6. MCP / AI tools

- Official direction changed: in-editor MCP in
  `com.unity.ai.assistant` deprecated/replaced by **Unity CLI
  built-in MCP (`unity mcp`)** powered by Pipeline package
  (`com.unity.pipeline`, HTTP/REST in Editor). CLI/MCP/plugin
  free, no AI credits; in-editor assistant may need credits/
  subscription. Requires Unity 6+ and package install; verify
  current CLI/Pipeline versions, they were beta/exp in guides.
- Community: IvanMurzak Unity-MCP, CoplayDev MCP for Unity —
  free, broader editor control/screenshots/tests, third-party
  risk. Evaluate local-only, token/auth mode, least privilege,
  project copy first. Any MCP with C# exec/editor rights can
  delete/corrupt project; git checkpoint + allowlist required.
- CLI remains backbone for parallel/headless proof: batchmode
  builds/tests, Profiler captures, screenshots. MCP is live-eye
  extra, like Beckett on Godot side, not replacement.

### 6A. Adapted from Danm72/ai-gamedev-kit (ideas, not code)

Attribution: ideas in §6A–6F adapted 2026-12-29 from
**Danm72/ai-gamedev-kit** (MIT License, © its author;
https://github.com/Danm72/ai-gamedev-kit) — a Claude Code skills /
engine API lookup / JSON game-bridge kit from a Godot 4.7→Unity 6.7
game. User direction: "use stuff from here too". We adapt the
*ideas* in our own wording/code for Eclipsia's Blazium→Unity move;
no kit code, skills, or text copied blindly. Our implementations:
`tools/bridge_client.py`, `tools/unity_guard.py`,
`tools/engine_slot.sh` (+ `tools/test_unity_tools.py`, PASS
2026-12-29). If kit code is ever copied verbatim, keep its MIT
notice with that code.

**Not adopted:** Claude Code-specific skill/hook formats (we use
Playbooks + Muse lanes, 137), Godot 4.7/Unity 6.7 version pins
(ours: Blazium 0.9.149 now, Unity 6.7 LTS proof / 7 beta
proven-better), Crush Depth paths/examples, skills that assume
scripts the kit does not ship (playtest-bot/asset-forge/steam-deck
backends), macOS focus tools. Kit is young (1 commit, 4 stars at
check) — treat as field notes, not authority; official docs win.

### 6B. JSON game bridge: get_state / real input / screenshot

Agents drive the *running game*, not only the editor. A dev-only
bridge component in the Unity proof project listens on localhost
TCP, one JSON object per line:
`{"id":1,"cmd":"get_state","args":{}}` →
`{"id":1,"ok":true,"result":{...}}` (unknown command = error reply,
never crash). Client: `tools/bridge_client.py` (localhost-only,
refuses other hosts).

- Commands v1: `ping`, `get_state`, `get_value`, `set_value`
  (dev only), `sim_input` (real Input System actions: move/dash/
  attack/interact, not teleport/state cheats for proof),
  `screenshot` (player camera at game size, path returned),
  `window_size`, `quit`. Game systems register their own state
  fields; no single shared file every lane must edit.
- `get_state` returns numbers proof can assert: scene, player
  pos/HP, quest flags, enemy count/aggro, FPS, draw calls,
  contentSeq. A claim like "route works" = bridge walk with real
  input + state asserts + screenshot, same bar as Blazium route
  proof. Editor-only inspection does not count as gameplay proof.
- Determinism: seeded runs where balance is claimed; idle bridge
  game auto-quits (kit uses 60 s) so lanes never leak processes.
- **Security/release:** bridge is a cheat/debug surface. Dev/test
  builds only, localhost bind, token if ever exposed beyond the
  VM, **stripped from Play/release builds** (compile define +
  build check in QC). Never ship `set_value`/`sim_input` to users.
- Same protocol shape could serve Blazium during transition, so
  one Python test style checks both engines; do not build that
  unless a lane needs it — Unity proof first.

### 6C. API lookup: look it up, do not guess

Models write the engine version from training data (Godot 3 in a
Godot 4 project; Unity 2022 API in Unity 6/7). Rule: before using
an unfamiliar/changed API, look it up in the **pinned** version
and cite it in the lane report.

- Pin first: exact editor build (6.7 LTS x.y or 7.0.0bN), package
  versions (URP, Addressables, Input System, UniVRM/glTFast),
  Android SDK/NDK/JDK. "Unity" unpinned is not a source.
- Source order: installed editor XML docs / package source in the
  project → official manual for that version → official blog/
  discussion for beta changes → community last, labelled.
  "No member found" in pinned docs = it does not exist; do not
  invent it, find the current form.
- Check `[Obsolete]` flags and migration guides on every upgrade
  (6.7→7 included); Unity 7 feature use needs the §1 proven-better
  record: what it beats, test/device evidence, fallback.
- Cheat-sheet habit: keep a short "changed since training data"
  note per pinned version in the proof project (API renames,
  settings that moved, URP/mobile gotchas), updated from real
  failures. Each entry names the failure it prevents.

### 6D. Guard hooks

Automated checks after each edit, so outdated API never lands
quietly. Ours: `tools/unity_guard.py` (original rules, tested).

- Errors: obsolete `FindObject(s)OfType`, `Application.LoadLevel`,
  `WWW`, hand-edited Unity YAML (`.unity/.prefab/.meta/.asset` —
  editor-owned, GUIDs break; change via editor/MCP/bridge).
- Warnings: `Rigidbody.velocity`→`linearVelocity` rename, old
  Input Manager API (we are Input System/touch), `?.` on possible
  UnityEngine.Object (fake-null bypass), `Resources.Load`
  (bypasses Addressables), `PlayerPrefs` as save, ungated
  `Debug.Log`. `--strict` makes warnings fail.
- Run in lane QC on changed `.cs`/YAML before claiming PASS;
  guard PASS is necessary, not sufficient (compile + tests +
  bridge proof still owed). New real failure → new guard rule +
  test, same cycle.

### 6E. Proof before done

- Visual claim needs a screenshot from the in-game player camera
  at game size (bridge `screenshot` or device capture), numbered
  when comparing. Editor viewport ≠ proof.
- A test counts only if it failed first (or a fresh independent
  agent/lane tries to break the feature: feature-breaker habit,
  maps to our independent code QC — makers never self-QC).
- Balance/feel claims need numbers: seeded bridge runs, TTK/FPS/
  draw-call bands, confirm batch on new seeds; user look/feel
  verdict still final for art/feel. Candidate never shown done.
- Skill mapping (kit → ours, no import): big-feature → migration
  gates/tickets; feature-breaker → independent QC; game-manager
  → 137 lanes/claim board; look-critic → user verdict + game-size
  sheets; playtest-bot → bridge seeded runs; asset-forge →
  138–143 mesh/hair/face/texture pipeline. Gotchas files = our
  Playbook failure notes; add ours as we hit them.

### 6F. Engine process cap

Parallel lanes each launching Unity/Blazium imports/exports thrash
CPU/RAM and can corrupt import caches. Cap concurrent engine
processes machine-wide: `tools/engine_slot.sh run <lane> -- <cmd>`
(atomic mkdir slots, default max 3, wait timeout, auto-release;
tune `ENGINE_SLOT_MAX` to VM cores/RAM, record value in lane
report). Headless screenshot runs use Xvfb/virtual display so
agents never steal focus. A lane that cannot get a slot reports
BLOCKED with wait time, never launches uncapped "just this once".

### 6G. Easy-life setup before proof slice (user-approved 2026-12-29)

Decide these once, in the proof project, so lanes never invent
five names/values for one thing. All are starting conventions to
prove/tune on device — our chosen limits, not engine facts; raise
or change them with recorded evidence if they hurt look/feel.

**Naming rules (one name per thing, everywhere):**
- Folders/scenes/prefabs: `PascalCase`, area-prefixed:
  `Ch1_Briarford_Grey`, `Ch1_Crater_Grey`, `PF_Prop_Crate`,
  `PF_Npc_Placeholder`, `PF_Enemy_Placeholder`.
- C# types/methods `PascalCase`, fields `_camelCase`, constants
  `PascalCase`; one MonoBehaviour per file, file = type name.
  Data assets `SO_<System>_<Name>`; Addressables groups
  `ch1_core`, `ch1_remote`, `shared_ui`, addresses lowercase
  `ch1/prop/crate` (stable forever once shipped — renaming an
  address breaks updates/saves).
- Materials `MAT_Grey_<Role>`, animations `AN_<Char>_<Clip>`,
  Yarn nodes `ch1_<scene>_<beat>` (see dialogue below).
  No spaces, no `final2`, no version suffixes in names — version
  lives in git/manifest, candidate status in the ledger/report.

**Grey palette (Chapter 1, no textures):** shared URP Lit grey
materials only, one per role so batching/look stay consistent:
ground `#8A8D91`, road/path `#6E7176`, building `#A7A9AC`,
roof `#7C7F84`, prop `#989BA0`, vegetation placeholder `#7E8A7E`
(muted, still grey-reading), rock/cliff `#75787D`, interactable
accent `#C9A227` (sparse, readable), enemy placeholder
`#8A4A4A`, NPC placeholder `#4A6A8A`, MC placeholder distinct
bright, telegraphs **RED** always. No per-object material
variants in grey phase; colour/texture pass later replaces the
palette wholesale after user restarts textures.

**Touch spec (POCO X6 Pro class, proof first):** left virtual
joystick (dynamic origin, dead zone, sprint at full tilt),
right-side buttons: Attack (large), Dash, Skill, Interact
(context, appears near NPC/object), Pause top corner. Minimum
touch target 48dp, buttons clear of joystick thumb arc and
screen edges/notch, HUD readable at arm's length. Input System
actions named once (`Move/Dash/Attack/Skill/Interact/Pause`) so
bridge `sim_input`, gamepad later, and rebinds share one map.
Touch feel is device proof (NOT RUN until POCO test), never
editor-mouse proof.

**Performance budget (starting proof numbers, POCO):** stable
**30 FPS floor**, 60 aim, in plaza + far view, 10 min no thermal
collapse. Starting budgets to measure against, not hard caps:
draw calls ≤150 plaza / ≤300 far view, visible tris ≤750k,
texture memory reported per scene, total app memory (PSS)
reported with a ≤1.5 GB proof target on 12 GB device (optimise/
stream, no hard RAM cap lock). Every proof report states FPS
(min/avg), frame time, draws, tris, memory, device, build —
missing number = NOT RUN for that leg. Budget miss = profile
first (batching/LOD/culling/render scale), never silently lower
the floor.

**Dialogue format (Yarn Spinner):** `.yarn` plain-text scripts in
git, one file per chapter/scene (`ch1_briarford.yarn`), nodes
`ch1_<scene>_<beat>`, speaker names exact from story docs,
localisation line IDs/tags from the first line (no retrofit),
variables/quest flags set only via declared Yarn commands that
map to save schema. Dialogue data separate from C#; Ink only if
branching outgrows Yarn (pick one, never both). Portraits/UI 2D
referenced by stable address, not Resources.Load.

**Licence ledger:** every plugin/asset/clip gets a row before
use in a build: name, version, source URL, licence (CC0/MIT/
paid/EULA), commercial-use yes/no, attribution required,
date checked, where used. Lives with the proof project
(`LICENCES.md`) and is summarised in Playbook/studio docs.
No row = not in build. Known traps already recorded: VRoid/
Hub not CC0 (per-model terms), Mixamo no raw redistribution,
UniVRM/DOTween/Yarn free-core terms, Asset Store EULA per seat.
Paid plugin/purchase still needs user approval.

**Keystore + update-signing backup:** one durable Android
keystore chosen before first Unity APK, plus update-manifest
signing key if/when signed manifests are used. Both backed up
outside the repo in two places, passwords in secure vault only
(never chat/repo/docs), fingerprint + creation date recorded in
licence/build ledger. Losing keystore = cannot upgrade installed
app (uninstall, save-loss risk); losing update key = new APK
with new public key. Test restore/verify fingerprint once
before proof verdict, not after shipping.

**Screenshot comparison (same angles every build):** fixed
bridge/device capture set, same camera transforms, resolution,
grey palette, and scene state each time: 1 far whole-area,
2 plaza/route corner at game size, 3 combat telegraph moment,
4 dialogue/HUD, 5 MC placeholder close. Numbered when shown,
filed by date+build under evidence, compared side-by-side with
previous build. Angle/resolution change = new baseline labelled,
never silently compared. Player-camera game-size shots only;
editor viewport is not proof (§6E).

### 6H. Easy-life setup, second list (user-approved 2026-12-29)

Decide these once in the proof project, alongside §6G, so
testing, updating, and art handoff never depend on memory.
Starting conventions to prove/tune — our chosen limits, not
engine facts.

**Seeded test saves:** one versioned test save per Chapter 1
beat (crater start, sanctuary, gate, Remnant boss, resonance
gate, Briarford arrival, meal/close), generated by a dev tool
from a declared schema version + seed, never hand-edited
binaries. Each save records schema, contentSeq, quest flags,
player pos/HP; bridge/QC loads a named save to test a beat
without replaying the whole chapter. Test saves are dev-only,
excluded from release, and regenerated (not patched) when the
schema changes; a save that will not load after a schema bump
is a FAIL with migration/rollback note, not a silent reset.

**Dev debug menu:** dev/test builds only — teleport to named
beat/area, god mode, spawn enemy/NPC placeholder, grant item,
set quest flag, FPS/draw/memory overlay, load seeded save,
force update check. Same compile-define + build check as the
bridge (§6B): stripped from Play/release builds, QC verifies
absence (menu/bridge symbols and UI), never assumed. Phone
testing uses it; player builds never see it.

**Crash/log capture + rollback:** game keeps a rolling local
log (last session, build/contentSeq, scene, last quest flag,
update state) in persistent storage, size-capped, no personal
data, no network send without user action. On crash/failed
update the next launch detects incomplete apply, restores
previous catalog/bundle set + save snapshot (§4), and surfaces
the log path/version on the title/debug screen for the user to
share. Rollback proof = deliberately bad patch in test channel
recovers without reinstall or save loss; NOT RUN until proven.

**Asset LOD/COL naming:** every imported mesh follows one
scheme from first import, M2 meshes included:
`<Name>_LOD0`, `<Name>_LOD1`, `<Name>_LOD2` (only levels that
exist), `<Name>_COL` collision mesh, prefab `PF_<Area>_<Name>`
(§6G). LOD distances/switch thresholds recorded per prefab,
collision simplified (never LOD0-as-collider by default),
candidate status in ledger/report not in the name. Missing
LOD/COL is a stated gap in QC, not hidden by a pretty render.

**Colour palette lock (for colour pass after grey):** normal
palette, **blue allowed** (no-blue rule removed 2026-12-28).
Elyra: purple only scarf + inside dress/cloak lining, never
purple outlines/trim; black fighting gown, minimal gold, black
hems, crimson eyes, 3 short blue spine cores upper-back/back
only, robo subtle. World: detailed-anime muted dark fantasy,
telegraphs RED always readable, interactable accent sparse.
Palette lives as named swatches/materials in the project;
colour pass replaces grey palette (§6G) wholesale after user
restarts textures — no half-coloured drift before that.

**Audio loudness:** one mixer with buses Music / SFX /
Dialogue / UI, starting targets to prove by listening test:
dialogue clearest (reference), music under dialogue, SFX
present without masking telegraph/combat cues, UI quietest.
Loudness normalised per clip at import (record target in
ledger), user volume sliders per bus, mute on focus loss.
Listening proof on POCO speaker + headphones is NOT RUN until
done; editor levels are not proof.

**Build version screen:** title screen (and debug menu) shows
versionName, versionCode, contentSeq, patch/catalog level,
editor version flavour (6.7 LTS or 7 beta labelled), and save
schema — small, unobtrusive, present in release too. Every
user screenshot then identifies the exact build; bug reports
without it get asked once. Version data comes from build
manifest (§ below), never hand-typed in a scene.

**One-command build:** one script/command produces the whole
test release with no manual steps to forget: clean Addressables
content build/update, APK (test) or AAB (Play), manifest with
version/contentSeq/hashes/signatures, SHA-256 sums, licence
ledger snapshot, changelog stub, and a PASS/FAIL summary
(guard, tests, bridge-strip check, size). Script fails closed:
missing keystore backup record, content-state file, remote
catalog config, or licence row stops the build. Output paths
and exact command recorded in the proof project README; manual
editor builds are exploration, not releases.

### 6I. Free support tools (user-approved 2026-12-29, no CI)

User: get the free tools, no CI one. Installed/verified on VM
2026-12-29, details + hashes in `~/workspace/tools/ENV.md`:

- **RenderDoc 1.47** (MIT, official Linux tarball): frame
  capture/introspection Vulkan/GLES. `renderdoccmd` CLI smoke
  PASS; qrenderdoc GUI missing `libproxy.so.1` + headless VM,
  GUI NOT RUN. Android capture = debuggable build + device.
- **Android GPU Inspector 3.3.3** (Apache-2.0, official
  google/agi Linux zip): system/frame profiling on device.
  `gapit` CLI smoke PASS; GUI needs libwebkit2gtk (missing on
  VM) + JDK/adb (present), GUI NOT RUN. Device must be
  supported Android 11+, debuggable app, adb — POCO NOT RUN.
- **Unity Profiler + Memory Profiler**: editor-side, add Memory
  Profiler package to proof project manifest (pinned, licence
  row §6G); editor FPS alone is never proof (§2).
- **Addressables Analyze**: built into Addressables package
  (Window > Asset Management > Addressables > Analyze); run
  before every content build, fix duplicate-asset/bloat
  findings or record why accepted — update size is a feature.
- **KTX-Software 4.4.2 + astcenc 5.7.1** (already local):
  KTX2/UASTC via toktx smoke PASS; this toktx build cannot
  ASTC-encode, use astcenc for ASTC. Textures still parked
  until user restarts them; Unity imports ASTC natively.
- **ffmpeg 9.1 loudnorm/ebur128**: agent audio loudness
  measure/normalise, smoke PASS. Audacity not installed
  (GUI/large, ffmpeg covers agent path; human editing only).
- **Yarn in VS Code**: no VS Code on VM, agents edit `.yarn`
  plain text in git. Human option: official free extension
  `SecretLab.yarn-spinner` (Marketplace/Open VSX) for syntax,
  graph, preview. Yarn Spinner 3 Unity package needs Unity
  2022.3+; pin exact version in proof manifest.
- **No CI** (user 2026-12-29): no GitHub Actions Unity build;
  one-command local build (§6H) is the release path. Crash
  reporting (Sentry/Unity Diagnostics) deferred post-proof,
  privacy check first. Paid tools still ask-first.

## 7. Migration from Godot/Blazium

Carry: GLB/FBX meshes, textures/portraits/UI 2D, audio,
dialogue/quest/story JSON, design locks, Playbooks, test cases
as spec, Mint/M2 candidate status, Elyra locks.
Rewrite: all GDScript→C#, scenes→prefabs/scenes, shaders→URP/
Shader Graph, UI/touch, save code (schema kept), streaming→
Addressables, updater→Addressables/Play, tests→Unity Test
Framework EditMode/PlayMode, build/signing.
Deleted map: layout rebuilt fresh simple in Unity; do not claim
old connected-route parity from memory/screenshots. Assets kept
does not mean placements/collision/quest wiring kept.

Order (gates in migration plan): G0 editor reality → G1 proof
slice grey town/route corner + placeholders + Mint Humanoid
retarget test + move/dash/attack/enemy/HUD/Android → G2 user
look/feel → G3 Addressables update parity → G4 user migrate/
stay → G5 Chapter 1/Gate 1A re-proof. Fail early = stay
Blazium, sunk cost capped. No dual-track drift; freeze one
engine except critical fixes with user go.

## 8. QC checklist (PASS/FAIL/NOT RUN)

- [ ] Exact editor build (6.7 LTS or 7 beta labelled), modules,
      packages pinned; install/login/size recorded
- [ ] URP mobile profile on device: FPS, frame time, draw calls,
      memory, thermals 10 min, far + plaza views
- [ ] Humanoid Avatar + Mixamo retarget adult and child/teen,
      foot skate/root/loop checked at game size
- [ ] VRM version/package/MToon URP path + licence metadata
- [ ] Addressables remote catalog from first build, content-state
      archived, small update + rollback + save protection proven
- [ ] Android APK/AAB signing, ARM64/IL2CPP, permissions, install
      over previous build or honest uninstall warning
- [ ] MCP/CLI local-only auth, copy-project test, no secrets in repo
- [ ] Bridge dev-only: get_state/sim_input/screenshot proof recorded,
      bridge stripped from release/Play build (checked, not assumed)
- [ ] API claims pinned-version sourced; `tools/unity_guard.py`
      clean on changed C#/YAML; engine processes slot-capped
- [ ] Easy-life setup (§6G): naming rules followed, grey palette
      shared materials, POCO touch spec device-tested, performance
      budget numbers reported (30 FPS floor, draws/tris/memory),
      Yarn dialogue format + localisation IDs, licence ledger row
      per plugin/asset, keystore/update-signing backup verified,
      screenshot comparison same angles numbered
- [ ] Easy-life second list (§6H): seeded test saves per Ch1 beat
      load after schema bump, dev debug menu present in dev /
      stripped from release (checked), crash/log capture +
      bad-patch rollback without reinstall/save loss, asset
      LOD0/1/2 + COL naming with gaps stated, colour palette
      lock (blue allowed, purple scarf/lining only, RED
      telegraphs), audio buses/loudness listening-tested on
      POCO, build version screen matches manifest, one-command
      build produces APK/AAB + Addressables + manifest + hashes
      and fails closed on missing keystore/content-state/licence
- [ ] Free support tools (§6I): Memory Profiler package pinned,
      Addressables Analyze run before content build (duplicates
      fixed/recorded), RenderDoc/AGI device capture when FPS
      fails budget (GUI/device NOT RUN until proven), ffmpeg
      loudnorm numbers per audio bus, no CI
- [ ] Independent QC (maker never self-QC), user look/feel verdict,
      Gate 1A legs re-proven, candidate never shown done

## 9. Honest beta / decision risks

Unity 7 beta can invalidate proof weekly; CoreCLR Android not
production assumption; package ecosystem (UniVRM, glTFast,
Addressables, MCP/Pipeline) may lag beta; Asset Store licence
traps; VRoid not CC0; Mixamo raw redistribution banned;
Addressables retrofit pain; signing/save break; rewrite
regressions; two-engine drift; token/time burn with 10M hard
stop+upload rule. Recommendation remains: 6.7 LTS proof,
7 beta evaluation, decide on device evidence.

## 10. Official sources (checked 2026-12-29)

- Unity 7: https://unity.com/releases/unity-7
- Unity 7 roadmap: https://unity.com/news/unity-7-roadmap-revealed-at-unite-seoul
- Unite Seoul keynote: https://unity.com/blog/unite-seoul-keynote-2026-recap
- Unity 7 beta: https://discussions.unity.com/t/unity-7-beta-preview-is-now-available/1743981
- Unity 6.7 LTS: https://unity.com/blog/unity-6.7-lts-is-now-available
- Unity 6.7 discussion: https://discussions.unity.com/t/unity-6-7-lts-is-now-available/1743329
- CoreCLR 6.7 experimental: https://docs.unity.com/en-us/engine/6000.7/manual/programming-environment/scripting-backends/coreclr
- Scripting backends 7.0: https://docs.unity.com/en-us/engine/7000.0/manual/programming-environment/scripting-backends/intro
- URP performance: https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal%4016.0/manual/understand-performance.html
- URP FAQ: https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal%4016.0/manual/faq.html
- Humanoid retargeting: https://docs.unity3d.com/500/Documentation/Manual/Retargeting.html
- Addressables content updates: https://docs.unity3d.com/Packages/com.unity.addressables@1.21/manual/content-update-builds-overview.html
- Addressables remote distribution: https://docs.unity3d.com/Packages/com.unity.addressables@1.18/manual/RemoteContentDistribution.html
- Addressables catalogs: https://docs.unity3d.com/Packages/com.unity.addressables@1.22/manual/build-content-catalogs.html
- Addressables for Android: https://docs.unity3d.com/Packages/com.unity.addressables.android@1.0/manual/install.html
- Google Play delivery: http://docs.unity3d.com/2021.3/Documentation/Manual/android-distribution-google-play.html
- Unity MCP official: https://unity.com/blog/unity-ai-mcp-how-to-get-started
- Unity AI tools: https://unity.com/features/ai?_rsc=sy3jHYYrgmAksdTX
- Unity CLI/Pipeline guide: https://unity.com/resources/a-beginners-guide-to-unity-cli-and-the-pipeline-package
- Unity CLI Learn: https://learn.unity.com/tutorial/introduction-to-unity-cli
- VRM humanoid conversion: https://vrm.dev/en/vrm/how_to_make_vrm/convert_from_humanoid_model/
- Mixamo licence FAQ: https://community.adobe.com/questions-696/mixamo-faq-licensing-royalties-ownership-eula-and-tos-589400
- Adapted ideas (§6A, MIT): Danm72/ai-gamedev-kit https://github.com/Danm72/ai-gamedev-kit
- RenderDoc downloads: https://renderdoc.org/builds?showall=1
- Android GPU Inspector: https://developer.android.com/agi and https://github.com/google/agi
- Yarn Spinner VS Code extension: https://marketplace.visualstudio.com/items?itemName=SecretLab.yarn-spinner

Re-verify version-specific pages at use; Unity docs URLs above
include older package/manual versions where search returned them,
so pin exact 6.7/7.0 page before implementing a setting.
