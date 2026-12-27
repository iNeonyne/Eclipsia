# Eclipsia performance and packages (detail)

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

**Contents**

- Optimization: 120 FPS target
- Free addon/plugin policy (Blazium native first)
- Perf triage, shader admission, build-size discipline (selective graft)
- Build speed (pointer)
- Systems batch residuals (2026-12-26 selective merge)
- Mobile sustained-performance merge (2026-12-26, gaps only)
- Batch 5 gaps: battery/thermal, compression, atlasing (2026-12-26)

Open with `muse.read` before optimization, profiling, build, updater
or addon/plugin tickets.

## Optimization: 120 FPS target

**Target: 120 FPS render + 60 Hz combat simulation** (Neonyne decision,
2026-12-26; supersedes the earlier 120 Hz simulation target). current test-device panel
is 120 Hz, so presentation gets an 8.33 ms frame budget while combat/world
simulation ticks fixed at 60 Hz (dt 16.667 ms, normally every other rendered
frame). Presentation interpolates transforms/shard orbit/VFX between the
previous and current sim states; simulation alone decides hits, cooldowns,
AI, gauges, and telegraph timers. Input is timestamped at touch/poll rate,
buffered 200 ms, and consumed on the next sim tick, so buffering — not a
faster tick — absorbs the ≤16.7 ms quantization. This is the design target,
not a burst number: judge after 15–20 min thermal soak in representative
combat. Dynamic resolution/quality protects the render target; fairness
systems and the 60 Hz sim never degrade.

### Budgets (prove by profiling, not promises)

| Area | Budget |
|---|---:|
| Frame (120 FPS) | 8.33 ms total; aim 6–7 ms cold for thermal headroom |
| Combat tick (60 Hz) | ≤2.5 ms typical, ≤3.5 ms p95; tick frame (tick + render/UI) still inside 8.33 ms |
| Main thread render+UI | ≤4 ms typical inside frame |
| Draw calls combat | ≤100 preferred, ≤120 hard; audit in Blazium profiler/Performance monitors (`render/total_draw_calls_in_frame`) and on-device frame data |
| Live enemies | ≤6 normal + boss/adds per encounter caps; AI staggered |
| Particles (canonical cap) | ≤300 live normal, **≤500 live absolute worst case incl. ult/boss peak** (supersedes earlier higher peak allowance); ≤~100/emitter, ≤12 additive glows; ambient/weather inside the same cap, first suppressed |
| Telegraph fill coverage | ≤25% screen; damage numbers ≤24 live; afterimages ≤5 |
| GC alloc combat | ~0 B/frame steady state; spikes are bugs |
| Texture memory | per-region/encounter atlases resident only |
| Base APK | ≤150 MB early; region pack ≤50–100 MB; data pack ≤1 MB |

If 120 FPS cannot sustain after soak on a build, that is a gate failure to
fix (resolution/VFX/overdraw), not a silent retarget. Battery saver may use
a divisor cap from the ladder below only as explicit user setting.

### How to hit 8.33 ms

- Blazium Compatibility renderer; quality tiers chosen by device profiling,
  dynamic resolution as first lever:
  render scale 0.75–0.85 default dynamic (floor ~0.65, ceiling 1.0),
  scale steps 0.05. Render scale scales game view, UI stays native.
  HDR/post/MSAA only where a named effect proves need and the frame
  budget survives; blob/fake shadows default, post minimal (cheap
  bloom/vignette only), 1 camera, 1–2 fullscreen passes max.
- Overdraw is #1 GPU killer: opaque/alpha-clipped pixel sprites, small
  additive sparks, capped glow area, no large soft transparent stacks,
  no fullscreen UI transparency layers. QA overdraw/fill on device and with Blazium profiler views where available.
- Atlases by co-use: `atlas_hero_core`, `atlas_hero_ult`, `atlas_enemies_<region>`,
  `atlas_boss_<id>`, `atlas_world_<region>`, `atlas_ui_core`,
  `atlas_vfx_combat`, `atlas_portraits`. Page ≤2048×2048, padding ≥4 px,
  verify identity colours on device; pixel sprites/tiles stay
  uncompressed, mipmaps off for pixel sprites/tiles/UI. Pixel
  crispness: nearest filtering, 256 PPU world-art scale,
  integer scaling, render-scale shimmer test on device per character.
- Sorting layers: canonical list in `isometric-merge.md` (Depth
  sorting and occlusion) — do not restate a second list here.
  Stable depth-band formula with a deterministic tie-breaker;
  debug sorting visualiser mandatory. Rare variants palette/part swaps from
  same atlas, never double memory for 5%.
- Pool everything spawned in combat (shards, forms, sparks, telegraphs,
  damage numbers, pickups, enemies, audio one-shots, UI rows): prewarm at
  load/sanctuary/transition, reset on get, caps = budgets, cull cosmetics
  before gameplay-critical telegraphs/feedback. No scene
  instantiation/freeing, string formatting, node-tree searches, or
  avoidable allocations in tick steady state; cache node references,
  reuse arrays/buffers, and keep hot GDScript allocation-light.
- CPU: AI staggered by distance, off-screen sleep, steering/path budgets;
  deterministic 2D/isometric hit shapes preferred over physics; no per-enemy
  per-frame physics queries. UI: split static/dynamic Control trees,
  update on change, pool rows, hide inactive panels.
- Streaming: Blazium scenes/resources via threaded `ResourceLoader`
  and PCK content packs by region/chapter/dungeon where needed;
  saved content-state per
  release for small updates, strict load/unload lifetime, profile
  memory on unload cycles.
- Build/updater: Blazium Android export (ARM64, pinned editor +
  matching Blazium templates), audit shaders/import settings, no
  duplicate pack assets. Manifest: version,
  versionCode, buildId, pack hashes/sizes, min app version, save compat.
  Order: data/content pack → delta patch → full APK only with explicit
  consent + exact size; never merge "Pack update"/"App update" wording.
  Updater never deletes saves; migration tested from previous public version.

### Dynamic quality / thermal ladder (in order)

1. Render scale −0.05 steps to floor.
2. Cosmetic VFX/particle caps, damage-number frequency.
3. Shadow resolution/distance → blob shadows.
4. Post-processing/bloom.
5. VFX density tier; glow count.
6. FPS cap, panel-divisor ladder only, as last-resort thermal
   protection or explicit battery mode; recover upward when cool,
   log every step: 120 Hz panel 120 → 60 → 40; 90 Hz panel
   90 → 45 → 30; 60 Hz panel 60 → 30. **Never 90 FPS on a 120 Hz
   panel** (non-divisor, uneven presentation). Sim stays 60 Hz at
   every step; interpolation absorbs the render cadence.

Never reduce: 60 Hz sim tick, input polling/timestamping/buffering, interpolation, telegraph clarity/
duration, enemy fairness, hit feedback minimums. Expose settings: quality,
FPS cap, render scale auto/manual, VFX density, damage numbers, shake,
reduce motion, high-contrast telegraphs, left-handed, UI scale.
Menus/sanctuary/dialogue may cap 60 FPS (static UI at 120 wastes heat);
combat/exploration target 120.

### Thermal gate (every playable slice)

Cool device, battery >50%, brightness fixed, Game Turbo state recorded.
Route: sanctuary → exploration → multi-enemy combat → combo/ultimate →
boss → bestiary/tree UI → sanctuary, soak 15–20 min. Record median/p95/worst
frame, tick ms, draw calls, allocations/GC, memory, render scale, quality-ladder steps,
temperature/battery drain. Fail if: sustained <120 FPS target in combat
(after ladder), tick over budget, allocation spikes, unexplained draw calls,
sorting errors, unreadable telegraphs, identity drift, update size over budget.
Change one variable at a time; compare before/after.

## Free addon/plugin policy (Blazium native first)

- Free only. Blazium native first: `TileMapLayer`/`TileSet`,
  `SpriteFrames`/`AnimatedSprite2D`, `AnimationPlayer`, InputMap,
  `Camera2D`, threaded `ResourceLoader`, `AudioStreamInteractive`,
  Autowork tests. No addon/plugin (including Blazium-only MCP/remote/
  Hub/store modules) without a tool-evaluation ticket + Neonyne go;
  superseded-engine packages are not dependencies and their licences
  do not carry over.
- Addons are implementation help only: no addon owns canon, story
  branching, combat timing/rules, save format, progression, or
  gates. InputMap feeds the 200 ms buffer/60 Hz sim; `Camera2D`
  follow stays isometric with manual view clamp; pixel presentation
  revalidated for 256 PPU world sprites and white/light readability;
  PCK content packs are for later phases, not a Gate 1A blocker; Ink
  is dialogue text, while JSON quest/encounter packs and flags remain
  authority unless deliberately migrated.
- Pin versions, update `THIRD_PARTY.md`, keep restricted files out of
  the public repo/mirror, audit telemetry/ads/IAP/permissions/
  network/native code, measure APK size, and upgrade one addon at a
  time with headless import/Autowork/capture/device regression.

## Perf triage, shader admission, build-size discipline (selective graft)

> Distilled and rewritten in our own words for Eclipsia from `awesome-gamedev-agent-skills`
> (performance-optimization, shader-programming and build-size skills), commit
> `2edd54a2af7234030770e862b155057df79988be`, Apache-2.0, Copyright 2026 Abhishek Barali and contributors.
> Eclipsia budgets above win on any conflict.

### Triage: CPU-bound or GPU-bound, by measurement

- Turn the symptom into milliseconds: 120 FPS render is an 8.33 ms frame, the 60 Hz sim tick has its own
  budget above. A fixed FPS reading hides change, so record frame time, tick time and p95/p99 slow frames on
  a repeatable worst-case route (multi-enemy combat, ultimate, boss telegraphs), saved as a test scene or
  input trace.
- Profile a release-like export with the Blazium profiler / Performance
  monitors on the current test device, never editor or headless numbers
  as results. Separate working from waiting: CPU main thread, render thread, GPU frame time
  and present/sync stalls. The slower side sets the rate; fixing the other side changes nothing.
- Diagnostic runs may lift caps/VSync for headroom; restore player settings and verify at the real cap.
  Android defaults to 30 FPS if the target frame rate is unset; set it deliberately.
- Fix the single biggest cost, preferring doing less work (cache, partition, run less often, cull cosmetics)
  over polishing a hot line. Change one variable at a time, re-measure the same route at least three runs,
  and keep or revert on the numbers; a change smaller than run-to-run spread is noise.
- Periodic hitches: inspect allocation/refcount churn across the
  preceding frames (GDScript Variant allocations, node instantiate/free,
  string formatting). Steady-state combat stays allocation-light;
  reusable buffers and pools are the fix. A spike with no allocation
  activity is not an allocation problem; look at shader first use,
  streaming or sync.
- Report hardware, build, route, before/after typical and p95 frame time, bottleneck and fix; label
  Editor/headless-only numbers as still needing the device soak.

### First-use shader hitch and shader admission

- First use of an effect, enemy or material can hitch while shader variants/pipelines compile, then vanish
  on the second run because the driver cached them. Test cold: fresh install or cleared cache, first cast of
  each skill, first ultimate, first boss telegraph.
- Warm what combat will need during load/sanctuary behind the loading screen: instantiate pooled effects
  once, render each admitted material/variant combination off-screen or hidden, and preload the region's
  atlases. Experimental pipeline-state tracing/warming APIs are not adopted without a ticket, device evidence
  and Neonyne's approval.
- Admission rule for any new shader/effect: named gameplay or identity need, fragment cost argued in texture
  samples and screen coverage, device frame-time delta measured in the busy route, and a cheaper fallback
  tier. Few samples, prefer `mix`/`step`/`smoothstep`/`clamp` over per-pixel branches, and remember
  `discard`/alpha-test can cost more on tiled mobile GPUs and disables early depth rejection, so keep cutout
  area small.
- Precision: coordinates and time need high precision on mobile or they shimmer and step; wrap time before
  it grows large. Drive scroll and pulse from absolute time, not per-frame accumulators, so 120 Hz
  presentation and 60 Hz sim agree. Check parameter endpoints numerically (dissolve at 0 shows no edge
  colour, at 1 hides all) and give outlines a transparent margin plus atlas UV clamping so neighbours don't
  bleed.
- Compile-check every shader, then inspect in motion on light and dark backgrounds at phone size; a desktop
  capture cannot establish device GPU behaviour or pixel readability.

### Build-size discipline, with the pixel exemption

- Pin what is actually limited first (APK download, installed size, region pack, patch size) and record its
  current size as the baseline. Measure what ships from the Build Report: categories say what kind of data
  dominates, the asset list says which files; those sizes are uncompressed and are not the download size, so
  always compare against the limited file itself. PCK pack contents
  are measured from the pack file, not the base APK report.
- Cross-check the export against the project: an asset no shipped
  scene/resource references should not ship — verify export filters/
  feature tags actually excluded it, including stale leftovers in
  included folders.
- Fix the biggest category first, one category at a time, smallest
  change first, so the next measurement shows what each fix bought:
  audio (OGG Vorbis music/ambience, WAV+QOA short SFX, mono where
  stereo adds nothing), oversized non-pixel textures (import
  `compress/mode` + size limit), duplicated pack assets, debug folders.
  Note: source PNG optimisation (oxipng/pngquant) does not shrink the
  APK — Blazium re-encodes to `.ctex` on import.
- Pixel exemption: hero/cast sprites, tiles, UI pixel art and telegraph shapes are never shrunk, resampled
  or block-compressed to chase size. New world-space sprites are
  authored at 256 PPU, nearest-filtered, lossless import, mipmaps off,
  packed in co-use atlases at or under 2048x2048. Size wins come from atlas discipline (only resident
  region/encounter atlases, no duplicate frames, palette/part swaps for variants), audio and pack layout,
  not from degrading pixels.
- Prove it: rebuild into an empty output folder, re-read the report, report before/after as numbers for the
  limited file, then launch the build as players get it, reach gameplay and inspect anything that was
  shrunk.

## Build speed

Headless route owned by `../blazium_android_game_builds/SKILL.md`:
batch all fixes before one headless parse/import + Autowork run, one
full export per milestone (plus an early packaging smoke only when
packaging changed), screenshot once in one labelled pass. Pin the
Blazium editor + matching Blazium templates (never another engine's
templates); delete any in-project `android/build` after an engine
version change and reinstall the Android build template. No engine
account/licence gate exists — a failed export is diagnosed from the
headless log, never worked around by switching engines.

## Systems batch residuals (2026-12-26 selective merge)

Distilled own wording from awesome-gamedev performance-optimization
and audio-design (Apache-2.0, commit 2edd54a); the bulk was already
grafted above.

- Per-asset ceilings beside subsystem budgets: max atlas/texture/
  particle/VFX cost per enemy, boss and region pack, checked at
  import/merge so regressions surface before the thermal route.
- Automated frame-time regression gate: repeatable worst-case route
  reporting typical + p95/p99 ms, failing only on large regressions,
  explicitly unable to prove GPU time, first-use hitches or pacing;
  the device soak remains the verdict.
- Pooled objects still cost while idle: pools retain memory, so cap
  by budget and fully disable physics, callbacks, timers and
  coroutines when idle; never pool speculatively without measured
  allocation/destruction cost.
- Cheapening an effect keeps the look: before/after captures at phone
  size in the busy moment, comparing brightest accent, Elyra's
  outline and motion readability — not only ms saved.
- Loudness is measured on a capture, not editor meters (peaks only):
  record a busy combat stretch plus a quiet transition, measure
  integrated loudness/true peak offline (EBU R128-style), target in
  `ui-systems-specs.md` Audio. Anything the agent could not hear is labelled
  as needing Neonyne/device judgement.

## Mobile sustained-performance merge (2026-12-26, gaps only)

Operational detail behind the already-merged ~65% sustained
headline; budgets, thermal ladder, pooling and device gate above
stand. Check current building state in roadmap/status before running.

- Sustained vs cold budget, reconciled: 6-7 ms is a cold/peak
  allowance inside the 8.33 ms refresh; sustained planning
  target is ~5.4 ms CPU+GPU work (65% of 8.33) so the frame
  fits after thermal clock drop. At 60 FPS fallback the same
  rule gives ~10.8 ms sustained, sim tick unchanged. Judge
  work-time, not presented interval (vsync quantises); a missed
  120 Hz refresh presents at 60, so count missed-refresh frames
  beside median/p95/worst. Separate short-burst captures from
  the 15-20 min soak, allow 10-15 min cooldown between device
  captures, test ladder logic with synthetic thermal events,
  not only a hot phone.
- Ladder step must match the bound: render scale only helps a
  GPU-bound frame; if CPU-bound (tick/UI/submission, plausible
  at 1804 renderers pre-SpriteAtlas), skip resolution and cut
  draw submission, UI updates, VFX simulation, AI. Name the
  bound from the soak trace before choosing the step. Editor
  timings are relative evidence only; draw/SetPass counts are
  the stable Editor numbers.
- Audit effective imported format, not editor intent: check each
  texture's `.import` settings and shipped `.ctex` — pixel sprites/
  tiles/UI/telegraphs are lossless (`compress/mode` lossless),
  nearest-filtered, mipmaps off; non-pixel art may use VRAM
  compression (ETC2/ASTC where the pinned export supports it) with a
  named whitelist. Audit passes whitelisted lossless pixel pages,
  fails silent lossy fallback on pixel art. Audio buckets likewise:
  mono SFX, short clips WAV+QOA, music/ambience OGG Vorbis streaming.
- ANR/backgrounding: nothing heavy on pause notification — no
  synchronous save flush, no SDK work; checkpoint earlier, auto-pause
  only. Stagger init to after first interactive frame/milestones,
  never all in the main scene `_ready`. Main-thread blockage ~5 s is
  the ANR tripwire. On next launch, read/log previous exit reason
  into diagnostics so a backgrounding kill is distinguishable from a
  crash.
- Splash/startup budget: boot scene minimal, defer first content
  load async (threaded `ResourceLoader`) after first frame, measure
  cold-start-to-interactive on the current test device as a gated
  number.
- Reproducible release / keystore: passwords from Secure Vault /
  secret store at build time only — never repo or GUI-only state;
  release export fails closed if signing absent, never falls back to
  debug keystore. Verify the built artefact, not settings: not
  debuggable, signer fingerprint matches expected, native symbols
  archived from the first upload. Measure shipped size from the
  artefact itself.
- Version checks vs the pinned Blazium editor + matching Blazium
  templates: verify in the exported project, don't assume — JDK 17,
  Android SDK paths, min/target API, package id `com.eclipsia.game`,
  APK-vs-AAB preset. Target API 36 is a Play requirement from
  2026-08-31, re-date-check at release and only if Play is chosen.
  Check every native .so for 16 KB alignment (p_align 0x4000).
  Reinstall the Android build template and delete `android/build`
  after any engine version change; never ship an APK from the
  0.9.83–0.9.142 launch-trap range (fixed 0.9.149).
- Renderer trap: record/assert the active renderer (Compatibility),
  quality tier and export preset in every audit/capture; advice for
  other renderers/engines does not apply — do not import it. One
  camera (each extra enabled camera costs CPU on low-end mobile),
  HDR/post off unless a named effect proves need, soft shadows
  off/blob shadows. Custom thermal ladder stands; no adaptive-
  performance package without a ticket.
- Reject: store/IAP/ads/double-charge machinery, MCP/install/scripts,
  iOS/Xcode, emulator as proof (device gate governs), safe-area/touch
  detail already held.

## Batch 5 gaps: battery/thermal, compression, atlasing (2026-12-26)

Own wording, gaps only; sustained budget, thermal ladder/gate,
effective-format audit and pixel exemption above stand.

- **Refresh-rate arithmetic before battery claims:** a target rate
  that does not divide the panel refresh presents unevenly; caps
  follow the canonical panel-divisor ladder above (120 Hz current test device:
  120/60/40, never 90 — verify presented cadence on device),
  record presented cadence, not just `Engine.max_fps`. Menus/dialogue/bestiary: lower cap or
  on-demand rendering while input stays responsive; restore full
  rate before combat/exploration and prove the restore in the route.
  Never change screen brightness for the player.
- **Battery is a route measurement:** report drain per 15–20 min
  soak route at fixed brightness/refresh alongside frame data;
  a cooler ladder step that costs telegraph clarity is a fail, and
  backgrounded/paused states must stop render/sim work (checkpoint
  earlier, nothing heavy on pause — ANR rule above).
- **Thermal sensors are candidates, not policy:** Android thermal
  status APIs may feed the custom ladder only via a ticket proving
  their signals beat the ladder's synthetic-event tests on the
  current test device. Until then, no sensor package fights the
  ladder.
- **Compress once, at the atlas:** source sprites keep the pixel
  whitelist; non-pixel pages take their ASTC format on the atlas,
  not per-sprite double compression. Audit atlas occupancy and
  resident-but-unused sprites (analyzer-style report): low occupancy
  or many unused residents = regroup by co-use, not bigger pages.
  Variant (lower-res) atlases only for a named lower tier, never
  as a silent device downgrade.
- **Packing settings are pixel risks:** rotation and tight packing
  can break whole-pixel alignment/pivots and alpha dilation can
  fringe outlines — default off for pixel pages unless a capture
  at native size on light/dark proves no bleed, shimmer or pivot
  shift. Padding ≥4 px stands. Atlas residency is checked in the
  exported player, not assumed from the editor.
- Reject: 30 FPS battery defaults, iOS/PVRTC tables, other-renderer
  settings, draw-call promises from atlasing alone (atlases cut
  texture binds; batches judged by measurement).
- Measured atlas/PPU proof (SkillMD vet 2026-12-27, generic
  ideas only, own wording): judge an atlas by bound textures,
  resident memory and unused-resident waste in the player, not
  by batch counts it may not move; grouping by co-use
  is the human/agent decision no packer makes. One PPU chain
  art→import→camera with whole-pixel foot pivots; shimmer is
  judged in motion (slow sub-pixel camera pan at phone size),
  never from a still. GUI-only editor state (TileSet editor,
  SpriteFrames editor, import dock) is authored through serialized
  files/APIs where possible and always read back — an un-read-back
  editor setting is unproven. Upstream numbers from other
  renderers/platforms are re-measured on Blazium Compatibility +
  Android before use as an Eclipsia threshold.


## Graphics API, target API 36, low memory, PCK updates, manifest, pooling/profiling (final-gap/plugin/top-shortlist fold 2026-12-26)

Nothing here alone authorises a build, package, SDK or migration.
Unapproved addons/plugins (including Blazium MCP/remote/Hub/store
modules and any native plugin) need a tool-evaluation ticket +
Neonyne go, free-only; paid ones out.

### Vulkan/GLES decision (record, don't inherit)
- Eclipsia uses Blazium's GL Compatibility renderer (OpenGL ES 3 on
  Android). Record renderer + graphics API in the build checklist and
  verify what the pinned Blazium export actually ships before
  claiming either; a renderer/API change is a decision ticket with
  device evidence, never a patch bump.
- Acceptance: device soak on the API the current test device
  actually selects (log it from the running build); frame p95,
  missed-refresh, first-ultimate hitch compared. Silent fallback
  reported as the API it is, not the intended one.
- Perf residuals: 256 PPU, nearest filtering, lossless pixel pages
  (VRAM compression non-pixel only), whole-pixel foot pivot, judge
  shimmer in motion, A/B pixel-snap vs 120 FPS interpolation; name
  bound first, device verdict, allocation-light tick, hitch markers,
  shader warmup, one camera; safe-area, ANR/startup budget. Reject
  MCP/platformer/IAP/ads/iOS. Profiling via Blazium profiler /
  Performance monitors + memory snapshot pairs.
  Unresolved conflicts flagged (UI scale, landscape match, headroom):
  existing Eclipsia wins until tested — values unchanged here.

### Target API 36 behaviour (re-date-check at release)
- Edge-to-edge mandatory (opt-out removed): proof every screen
  landscape with cutout + gesture bar (dialogue/pause/save slots,
  not just HUD) behind safe-area anchors.
- Predictive back default: `onBackPressed` not called, `KEYCODE_BACK`
  not dispatched targeting API 36 on Android 16 — re-prove "Back
  escapes menus" via InputMap/`ui_cancel` on Android 16 device/emulator;
  manifest opt-out (`enableOnBackInvokedCallback=false`) is expiring
  bridge, not fix.
- Large screens: orientation/resizability locks ignored ≥600 dp
  smallest-width, games exempt via `android:appCategory` — verify
  merged manifest declares it; still screenshot tablet/foldable aspect.

### Low memory + runtime-object ownership
- Handle the engine low-memory notification once, with a pre-written
  shed order: distant-cell decoration → cached portraits/bestiary
  art → pooled cosmetic VFX → non-resident atlases. Never
  telegraphs, hero/enemy atlases, save data. Checkpoint first if a
  safe boundary is near.
- Freeing streamed scenes/resources is a hitch risk: sanctuary/
  loading boundaries only, never combat or mid-frame; queue for the
  next safe boundary, log it ran.
- Runtime ownership: every instantiated node, duplicated material/
  resource and loaded PCK content has a named owner + free/release
  on pool/scene teardown; refcounted Resources are released by
  dropping references deliberately, nodes by `queue_free`. Resource
  ledger in QA builds (load site, path, release site); non-zero
  after cell eviction = leak.

### PCK content updates + distribution authority
- Archive the pack manifest (pack hashes/sizes, version/versionCode,
  save compat) with every player build reaching anyone, joining
  symbols/mapping in the per-release archive; losing it makes every
  fix a full package update.
- Group by change frequency: static (cannot-change, few large,
  in-package) vs dynamic (can-change, small, remote PCK); pack mode
  is an update-size decision, belongs in the two-version updater
  test. Verify pack hash before applying; interrupted download
  retries cleanly.
- Remote pack path effectively immutable once shipped: version per
  client version, keep previous packs for rollback-by-pointer,
  hashed pack names vs CDN stale cache; rollback rehearsed.
- Audit duplicated dependencies across packs pre-release; remote
  content only uses code/shaders already in the shipped player; test
  updates against the actual release build, never an editor session.
- One distribution authority per channel: Play Asset Delivery (AAB
  packs) only on the Play route; GitHub/APK route can't use it;
  custom updater (data pack → delta → full APK) is the third model.
  Pick before pack layout hardens; never PAD + custom updater for
  the same content.

### Manifest / IPC surface (audit merged artefact, not source XML)
- Allow-list exported components: explicit `android:exported`,
  `false` unless intended (launcher usual only `true`); new exported
  component from plugin = finding until justified in writing.
- Deep links/share intents if added: parameters untrusted — validate
  scheme/host/path, typed ID parse, never file path/reflection from
  URI segment, never forward received Intent; malformed → safe screen.
- Save export/import narrowest route: SAF picker preferred;
  FileProvider path limited to export subdir, read grant only,
  revoked after transfer; never share save directory.
- No WebView default (adding = security ticket); `PendingIntent`s
  immutable unless mutation proven; cleartext off, HTTPS endpoints
  with privacy inventory updated same change. Backup/data-extraction
  rules explicit: include saves+settings, exclude caches/device IDs/
  tokens, verified in artefact.

### Object pooling + profiler/frame-timing evidence
- Pool combat-frequency spawns (projectiles/shard VFX, damage
  numbers, telegraph decals, audio one-shots, enemy shells);
  instantiate/free in the 60 Hz sim path is a hitch. Plain GDScript
  pools (prewarm at sanctuary/region load to encounter budget: ≤6
  enemies, ≤3 telegraphs), cap max, free overflow; pools counted in
  memory.
- Reset contract on release: clear status/timers/target refs/signal
  connections/velocity/scale/alpha — indistinguishable from fresh;
  spawn→release→spawn state-equality fixture. Collection pools for
  per-tick queries: get/clear/release, never retain across ticks.
- Stable profiler marker/zone names per hot system (combat tick,
  enemy loop, streaming residency, HUD) where the pinned build
  supports custom zones; names are stable IDs (rename breaks
  cross-build comparison).
- Frame-timing evidence: CPU main/render + GPU + present-wait
  separately where the device/trace provides it (present-wait high =
  vsync/thermal, not code); p50/p95/worst not averages vs 120 FPS/
  60 Hz budgets; absent timings are "unproven", never zero. Hitch
  census frames over 2× budget with worst-frame stamp, separate from
  FPS verdict runs (capture perturbs thermals).
- Rejected: other-renderer perf claims, player-data SDKs, PAD
  without tickets, installers/MCP/editor-control, pentest tooling as
  workflow, Play Integrity/anti-cheat/obfuscation theatre for an
  offline single-player game, iOS material, 30 FPS defaults.

