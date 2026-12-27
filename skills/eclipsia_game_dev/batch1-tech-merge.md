# Batch 1 tech merge (2026-12-26) — shaders, VFX timing, telemetry, crash, cloud save, achievements, gamepad

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

Own wording, gaps only. Sources/licences/rejections in `THIRD_PARTY.md`
(batch 1 entry). Existing hitstop/flash tiers, iso VFX layers, performance
budgets, atomic local saves and blind-playtest rules are not repeated here.
No building, no canon change, no renderer migration, no paid services.

## Contents
- [Blazium shaders — Compatibility renderer](#blazium-shaders--compatibility-renderer-canvas_item)
- [VFX timing and layers](#vfx-timing-and-layers)
- [Telemetry — privacy-respecting, offline-first](#telemetry--privacy-respecting-offline-first)
- [Crash reporting — Blazium Android](#crash-reporting--blazium-android)
- [Cloud save — offline-first, no backend assumed](#cloud-save--offline-first-no-backend-assumed)
- [Achievements — local-first, no grind](#achievements--local-first-no-grind)
- [Controller / gamepad](#controller--gamepad)

## Blazium shaders — Compatibility renderer, canvas_item

Eclipsia renders with Blazium's GL Compatibility renderer. Custom sprite
effects are `canvas_item` shaders (`.gdshader`) on `ShaderMaterial`;
verify every built-in/uniform against the pinned Blazium docs, never
from memory of another engine's shader language.

- Start from the sprite contract: `TEXTURE`/`UV` sampling, `COLOR`
  tint in/out, atlas-safe UVs. Test atlas, flip, modulate, masks,
  Y-sort/z_index, batching and editor preview for every shader.
- Alpha discipline: multiply by final alpha once, after
  flash/recolour/dissolve; check semi-transparent pixels on black and
  white (fringe = alpha applied twice or never). Never quietly change
  blend mode (`render_mode blend_mix` vs `blend_add`/`blend_premul_alpha`)
  on one effect — edge colours under tint/fade/dissolve change with it.
- Main sprite pass stays unlit; painted shading/palette/corruption
  marks live in the sprite or a mask channel, not realtime 2D lights.
  Avoid screen-reading (`hint_screen_texture`) tricks for ordinary
  sprite effects; they break batching and cost fill.
- One shared material per effect family; per-actor values (flash,
  dissolve, palette index, phase seed, outline colour, telegraph
  progress) via shader instance uniforms where the pinned build
  supports them, else a duplicated material with a named owner —
  never mutate a shared material for one actor. Update only changed
  values; reset on pool return.
- Compile cost: warm combat shaders/materials at load/sanctuary entry
  (instantiate pooled effects once behind the loading screen) — first
  ultimate/telegraph must not pay compile hitch at 120 FPS. Count
  shader variants before adding one; runtime state goes in uniforms,
  not new shader permutations.
- Atlas-safe sampling: outline/edge shaders need the sprite UV rect
  and clamped neighbour samples; atlas padding ≥ largest sampling
  radius. Nearest filtering, lossless import for pixel sprites; test
  outline/palette bleed at smallest zoom. Prefer baked 1px outline
  when it never changes; shader outline only for runtime
  colour/width/visibility. Fake glow with additive sprite/baked halo
  before post bloom; cap additive area + sorting.
- Vertex displacement (jelly/sway/squash/bob) moves neither node,
  sorting pivot, collider nor culling rect: expand the custom AABB /
  `visibility_rect`, anchor the foot pivot, quantise to whole art
  pixels, never communicate gameplay position via shader offset.
- Shader time: `TIME` follows engine time scale — hitstop freezes
  pulses/dissolves using it. Decide per effect: telegraph fill =
  simulation time passed as a uniform; menu/sanctuary shimmer =
  unscaled time uniform; hit flash readable during hitstop without
  extending the danger window. Phase-seed repeated effects so
  identical enemies don't pulse in unison. Gameplay timing never
  derives from shader time.
- Ground telegraph shader: flat dimetric quad/sprite on a ground
  layer below actors, shape authored in normalised local space. Three
  parts — exact boundary (whole warning), progress fill (completes on
  active tick), lock pulse (tracking stops). Boundary matches true
  hit area even if fill is inset; hard/one-pixel edge; never colour
  alone (shape + motion + pattern + sound + pose). Cancel removes it
  on the cancel tick. Test on brightest/darkest floors, under actors,
  min zoom.
- Occlusion: Y-sort/z bands, cutaway or fade-the-occluder before
  depth tricks. Fade via uniform, restore smoothly, keep ground
  shadow/foot marker visible; test overlapping occluders + telegraph
  + additive VFX.
- Fullscreen: at most one combined grade/vignette/damage-tint pass
  (`CanvasLayer` + shader). No default bloom/DoF/motion-blur/
  chromatic aberration at 120 FPS; damage vignette brief/edge-
  weighted/capped so it never hides telegraph edges; fullscreen flash
  area+frequency cap + reduced-flash option. Profile on device at
  real resolution — editor GPU time is not evidence.
- Data textures (noise/mask/ramp/palette): linear (non-sRGB) import,
  clamp repeat, deliberate nearest/linear filtering. Dissolve noise
  in sprite-local space, not world/atlas. Palette swap on authored
  indices/mask channel, never nearest-RGB matching.

## VFX timing and layers

- Author in 60 Hz simulation ticks first, ms second; 120 Hz render
  interpolates presentation, never a second gameplay timing. Record per
  attack: input accepted, anticipation start, telegraph appears,
  direction/target lock, active start, impact VFX spawn, active end,
  cancel opens, control returns, decorative tail ends. Telegraph fill
  completes on the active-start tick, not near it.
- Impact sparks/rings/reactions spawn from the confirmed hit event, not
  the animation clip; whiff/block/kill/multi-hit get different feedback.
  Decorative tails may outlive the hitbox but must stop looking dangerous
  (opacity/saturation/boundary sharpness down). Sim event log wins
  disagreements with animation/VFX/audio.
- Player starting defaults (playtest, not canon): light melee startup
  2–4 ticks, active 2–4, recovery-to-cancel 6–10; heavy 6–10/3–5/12–20;
  skill 4–8/effect-specific/8–16; ultimate 10–20 presentation/
  effect-specific/15–30 only while agency/threat stay clear. One strong
  smear frame (~1 tick) over even in-betweens; hold follow-through until
  cancel opens; secondary motion (hair/cloth/shards) settles 1–2 ticks
  after the body without delaying the strike silhouette.
- Enemy warning starting defaults: fast swipe 250–400 ms, standard AoE
  500–800 ms, large/high-damage 800–1,200 ms, boss signature
  1,000–1,500 ms. Warning must cover perception + decision + input +
  dash startup + travel out. Scale with damage/area/tracking/simultaneous
  threats; show tracking-lock moment; cap/stagger simultaneous
  high-priority telegraphs. Test sound-off, min brightness, overlapping.
- Layers: one job + one lifetime each (core flash shortest; arc/ring on
  active frames; sparks/debris longer; ground mark longest/least
  saturated; halo fades before obscuring next telegraph). Stagger 0–2
  ticks, fast layers shrink/disperse while slow expand — everything
  scaling/fading together reads as a resized sticker. Loops get a start
  pulse and definite end; danger shapes stop exactly with gameplay.
  Afterimages at fixed distance/tick interval, quantised alpha, gone
  before they resemble enemies. Trails sample at sim/fixed intervals —
  render-rate density differs at 60 vs 120 Hz.
- Importance tiers (ambient/basic/skill/elite-boss/ultimate) assigned
  before authoring; review at worst expected copy count, not one hero
  effect. Crowd suppression order: ambient particles → decorative debris
  → glow/halo → minor sparks. Never suppress telegraph boundaries, lock
  pulses, player marker, boss active edge. Blob of 20 copies → reduce
  area/opacity or stagger before adding contrast.
- Pool impact/telegraph/trail/projectile effects; prewarm at load
  (textures/materials/variants resident). On reuse reset start tick,
  shader progress/phase, sorting, scale/rotation, particle seed, audio
  state, danger-active state — a pooled telegraph must never flash the
  previous shape for one frame. Cap particle lifetime/screen size;
  textured quad/arc/ring/flipbook for main shape, particles for breakup.
- Verify: per-tick contact sheet telegraph→recovery with true hitbox
  overlay; check warning/lock/fill-complete/active/impact/danger-end/
  cancel ticks; whiff/hit/block/kill/interrupt/cancel separately; one
  copy and max crowd; bright/dark/white/battlefield; reduced flash/shake;
  device profile with real camera/enemy count/overlap.

## Telemetry — privacy-respecting, offline-first

Headline: demo ships with zero remote collection by default (local logs +
Play Android vitals). Any server later = vendor-neutral schema to an
endpoint we control or self-hosted privacy analytics; reject
Firebase/GameAnalytics-style analytics SDKs (identifier collection +
lock-in outweigh free tiers). No ads/IAP metrics (ARPDAU/LTV/funnels).

- Collect only to answer a named question with owner + action threshold;
  no decision change = no event. Fully playable offline/declined;
  collection never gates content/saves/performance.
- Never collect advertising/Android/hardware IDs, precise location,
  contacts, free-form player text, save contents, cross-game ID; no
  fingerprinting to reconstruct refused identity. Prefer anonymous
  session counting; honestly accept no true per-player retention/MAU and
  label session-based measures as such.
- Consent: default off; two separate plain toggles offered after the
  player can already play — (a) anonymous gameplay stats, (b) crash
  reports. Decline one tap, equally prominent, re-nag ≤ once per major
  version. Settings toggles permanent; turning off stops collection and
  deletes the unsent queue; state plainly that sent anonymous aggregates
  can't be traced back. Any resettable install ID needs written
  justification + Play Data safety declaration first.
- Declare exactly what leaves the device (Play Data safety: app
  interactions/crash logs/diagnostics) + short in-game privacy page:
  what/why/retention (raw ≤90 days suggested)/hosting/contact. Internal
  builds tagged `channel=internal`, excluded from player aggregates.
- Schema: bounded, versioned, vendor-neutral JSON. Per event only
  `schema_v`, random `event_id` (dedupe), random per-launch `session_id`
  (rotate after ~30 min background), `event_name`, second-resolution
  `ts`, build/version code, channel, coarse context (Android API major,
  RAM bucket, GPU family, language), consent state, small bounded-enum/
  number `props`. No gameplay free strings; new prop values need schema
  bump + registry entry (producer/condition/allowed values/unit/owner).
- Starter events, emitted once when the game commits the transition (not
  on UI render): `session_start/end` (active duration, clean-exit flag;
  end may be synthesised next launch from unclean marker),
  `chapter_start/complete`, `area_enter` (entry source),
  `encounter_end` (outcome/duration/deaths, once per attempt),
  `player_death` (cause enum, respawn sanctuary), `boss_attempt_end`
  (outcome/phase reached), `first_action` (active seconds from control
  granted, excl. loading/pause), `tutorial_step` (performed = taught
  input accepted), `perf_summary` (bounded window p50/p95/worst frame,
  hitches; never per-frame; excl. loading/pause/menus),
  `save_result/load_result` (category only), `settings_changed`
  (key + value enum).
- Denominators: every metric states entity (attempt/session/save),
  eligible population, numerator, denominator, window, builds, coverage.
  Consented n is never presented as all players. Missing completion ≠
  abandonment (crash/quit/lost delivery/uninstrumented). Attempts ≠
  players. Compare builds only with compatible definitions/device mix/
  mature windows; report n with every rate; flag tiny-sample rates.
  Delivery verified at three labelled levels: logic tests, device queue→
  flush, server-stored evidence — a mock success proves nothing.
- Transport: bounded on-disk queue (≤500 events/≤2 MB, drop-oldest;
  crash queue separate/higher priority), batches ≤50 with random
  `batch_id` (retry stored once), backoff+jitter capped, flush off the
  gameplay path, never block a frame/allocate per frame/wake-lock; on
  quit persist and send next launch. Server rejects unknown schema,
  oversized batches, unbounded props; rate-limit without storing IPs.

## Crash reporting — Blazium Android

- Four failure classes: GDScript runtime errors (engine log/error
  handling in QA builds; de-dupe by signature to a counter; a script
  error that doesn't kill the process is still a defect), native
  engine/plugin crashes (need native handler or Play vitals; script
  hooks can't see them), ANR/hangs (async loads, responsive loading
  screen, vitals ANR clusters), OOM/unclean exits (session marker
  cleared on clean quit; survivor = unclean-exit event, enriched via
  `ApplicationExitInfo` on Android 11+; ignore force-stop/self-exit).
- Report contents minimum + scrubbed: error type + normalised top
  frames (no addresses/instance IDs/player values), build/version
  code, pinned Blazium version, Android API, device class, RAM
  bucket, GPU family, scene/area/chapter enum, active-play seconds,
  bounded breadcrumb ring (~30–50 enum actions). No dialogue text,
  player names, user-data paths, default screenshots, tokens. Crash
  consent separate from telemetry; off = on-device log the player may
  share manually.
- Symbolication per release, non-negotiable: archive per
  `version_code` — git commit, pinned Blazium editor+template
  versions, native symbols for the exact export, R8 `mapping.txt` if
  minified. Symbols can't be recreated from a stripped build; missing
  archive = pipeline P0. Upload to Play and crash backend before
  rollout, verify upload logs. Upload token only in CI/build config,
  never in player/public repo; client endpoint rate-limited +
  payload-capped. Prove per release train on internal build: forced
  script error, native crash, hang — each arrives symbolicated; Play
  vitals cluster readable.
- Backend stance: no paid SaaS and no heavy self-hosted server by
  default; any Sentry-protocol alternative needs a spike proving
  native-minidump symbolication depth for a Blazium export before
  being named the backend, plus a tool-evaluation ticket. Play
  Android vitals always on as zero-SDK baseline (a floor, not truth;
  re-check thresholds in Play Console before quoting).
- Triage by normalised signature; rank by affected consented
  sessions + crash-free impact per build, not raw count. Record
  first/last-seen build, device/API/GPU clustering, symbols present.
  Startup/save-corrupting = stop rollout; single-GPU native cluster
  = device investigation; ANR rise after content = synchronous loads
  first; OOM = memory budget. Fix → new version code → signature
  absent over stated window with adequate n before "resolved";
  tiny-sample silence is unresolved. Raw reports ≤90 days, then
  signature aggregates only.

## Cloud save — offline-first, no backend assumed

Local save stays canonical (existing atomic persistence/migration).
Order: (0) Android Auto Backup check + manual export/import, (1) optional
Play Games Services Saved Games behind an adapter, only with Neonyne's
go. No own backend, no UGS/PlayFab/Firebase default (metered lock-in).

- `ICloudSaveProvider` adapter (`None`/`PlayGames`/future); gameplay/save
  code never references PGS types; sync reconciles already-valid local
  generations. Fully playable signed-out/offline; sign-in opt-in from
  Settings, never a launch gate; sync failure never blocks play or
  modals during combat.
- Tier 0: verify Auto Backup includes the save dir (exclude caches/device
  IDs), test uninstall→reinstall restore on the current test device; document as ~daily,
  latest-only safety net, not sync. Manual export/import via file picker:
  checksum + schema version, preview (chapter/sanctuary/level/playtime/
  date) before import, auto-backup current slot before overwrite.
- Tier 1 PGS: one snapshot per slot (≤3 MB, size-checked in tests; cover
  ≤800 KB, skip/rarely update). Same sign-in may later mirror
  achievements.
- Sync envelope wraps the save: `slotId`, monotonic `revision`,
  `baseRevision` + ancestor content hash, `savedAtUtc`, playtime, human
  summary, schema version, anonymised device label. Never order by
  wall-clock alone.
- Conflict order: hashes equal → no-op; one base = other's revision →
  fast-forward; divergent → deterministic merge only for provably safe
  fields (achievement/codex union, best boss times min, playtime max;
  settings per-device, excluded). Story progress/position/crystals/
  skills/inventory never auto-merged → side-by-side summary prompt, loser
  kept as local backup slot (second cloud snapshot if space), never
  silently deleted. Don't use PGS automatic strategies (longest-playtime/
  most-recent) as policy; manual resolution + rules above.
- Guest→signed-in and account-switch are conflicts, not merges: ask
  before linking/replacing significant progress; bind profile to hashed
  PGS player ID so accounts never inherit each other's saves.
- Behaviour: pull-check on launch/resume (short timeout, non-blocking;
  re-check before applying if play started); push debounced after
  sanctuary/chapter saves + backgrounding, not every autosave; manual
  Sync now + status (Synced/Pending/Offline/Conflict/Signed out) with
  last-synced time. Persistent dirty flag/pending revision survive death;
  backoff retry, coalesce to newest. Download to temp generation,
  validate, atomic swap; interrupted transfer leaves valid save untouched.
- Tests: two-device divergence, fast-forward, stale upload, account
  switch, guest-with-progress sign-in, airplane→reconnect, kill mid-
  transfer, corrupt/oversized snapshot, import over slot, Auto Backup
  restore. Every case explains the winner or prompts — no silent loss.

## Achievements — local-first, no grind

- Local definitions + persistent offline queue are canonical; PGS is an
  optional mirror, never source of truth. Every achievement does one
  job — signpost content, pace mastery, direct replay to optional
  content — or it's cut. Reward accomplishment/exploration, not hours.
- Shape before entries (~30–40 indicative; verify current PGS Level Up
  minimum before committing, never pad with filler): onboarding in first
  session/hour (several, reliably earnable), coarse arc/chapter
  milestones, exploration (sanctuaries/optional areas/lore), mastery
  (boss constraints, skill expression), small skill-based long-tail.
- Banned: thousand-count kill/collect counters, pure-RNG, daily/login
  streaks, FOMO/limited-time, purchase-required, hardest-difficulty bulk,
  unwarned missables without later route, collectibles without in-game
  tracker. Counters completable via normal varied play with visible
  progress (x/y + region hints).
- Name = flavour, description = exact contract; hidden only for story
  spoilers, never requirements. Assist/accessibility never blocks;
  no unsupported-build requirements. Record predicted unlock rates;
  big misses are design feedback, not a reason to add grind.
- Implementation: definitions as data (stable never-reused ID, category,
  trigger, target, hidden flag, localised text, icon); in-game screen
  canonical without account/network. Gameplay emits semantic events
  (`BossDefeated(id)` etc.); pure evaluator owns counters/unlocks — no
  checks scattered in combat/UI.
- Profile-wide scope (survives slot deletion/NG+), stored outside story
  slots so cloud conflicts can't relock; cloud merge = union unlocks,
  max counters.
- Persistent pending queue `{id, unlockedAtUtc, counterValue,
  lastAckedSteps, attempts}` written with the unlock; local toast
  immediate, exactly once, online or offline; later sync never re-toasts.
  Flush on sign-in/reconnect/resume with backoff; idempotent unlocks.
  Incremental counters: local authoritative, send delta only, advance ack
  on confirmed success, reconcile before resending after ambiguous
  failure (verify set-steps vs increment in pinned plugin version).
- Retroactive evaluation on load/update from recorded state; one-off
  feats only if recorded — never fabricate. PGS via `PlayGamesPlatform`,
  not deprecated `Social`; IDs mapped in one generated constants file.
- Tests: offline unlock → kill → reconnect (one toast, one PGS unlock);
  partial increments across sessions; late sign-in; account switch (no
  leakage); slot delete/NG+ keeps unlocks; conflict union; corrupt queue
  entry doesn't block later unlocks.

## Controller / gamepad

- Bind InputMap actions, not product layouts (`Input.get_connected_joypads`,
  joypad button/axis events). Android is a matrix (Xbox One supported;
  PS4 from Android 10, PS5 from 12); generic HID pads may appear as
  joystick — support
  explicitly or show "unsupported controller", never half-work scrambled.
  Vendor drivers vary per phone: test Xbox-family, PlayStation-family,
  generic Bluetooth, USB-C wired, disconnect/reconnect mid-combat.
  Rumble/lightbar/gyro/trigger motors never load-bearing; every rumble
  cue has visual/audio equivalent + intensity/off setting.
- One intent action set for touch + pad: `Move`, `AimOrTarget`, `Attack`,
  `Dash`, `Skill1–3`, `Ultimate`, `Interact`, `Pause`, UI `Navigate/
  Submit/Cancel`. Starting layout to playtest (not canon): left stick
  move, right stick aim flick, south attack, east dash, west/north +
  shoulders skills, ultimate single-press reachable. No essential action
  needs two sticks, stick+D-pad, stick-click, or simultaneous face
  buttons; every chord has a single-press alternative. D-pad gets a real
  job (menus/target cycle/8-way move). Whole maps switch gameplay vs
  menus/dialogue — pause must not leave attack/dash live underneath.
- Isometric: stick through camera basis (screen-up = screen-up), clamp
  magnitude to 1 (diagonals not faster), optional speed split ~0.55,
  16-direction facing hysteresis ~7.5–11.25° anti-flicker. Aim threshold
  higher (~0.25) so drift doesn't steal soft-auto-aim; flick biases/
  switches target, release returns to soft-aim rule. Dash uses move
  input first, aim/facing only when move neutral.
- Deadzones: inner 0.125 / outer 0.925 / button press 0.5 (release 75%)
  are the starting baseline, set per InputMap action. One radial stage
  only (action deadzone + code deadzone = double deadzone, numb feel); radial
  not per-axis (square dead region snaps diagonals); rescale remaining
  travel to 0–1 after inner removal. Settings: inner 0.00–0.40 step
  0.01, outer 0.85–1.00, per-stick/trigger sensitivity 0.50–1.50×
  (aim to 2.00× only if playtest-controllable), independent X/Y invert,
  stick swap, live stick-test panel (raw/processed/deadzone circle/
  magnitude).
- Hot-swap: track last deliberate input family, not device existence.
  Connecting a pad doesn't hide touch UI; first button press does, stick
  needs >~0.35 for two sampled frames (drift-proof); touch press switches
  back immediately. Unpairing can cancel actions/lose release callbacks —
  test held dash/skill/attack across switches. On-screen controls are
  Control nodes feeding the same InputMap actions, never a fake joypad;
  never infer a physical pad from touch state. Disconnect mid-play: zero movement, cancel held
  states, touch UI back within a frame, non-blocking notice, auto-pause
  only if combat active; reconnect needs fresh deliberate press. Menus
  stay usable by both methods.
- Rebinding: every gameplay action remappable in-game. Interactive
  rebind excludes pointer/touch/stick-axes-for-buttons/cancel control;
  ~0.1 s debounce, visible cancel, ~5 s timeout cancels cleanly.
  Conflicts explicit: swap / replace-with-warning / cancel — never
  silently share a combat button. Submit/Cancel/Pause unreachable =
  blocked; Android Back always escapes menus. Overrides as versioned
  JSON loaded before maps enable; reset per-action + all; stale layout
  fails safe to defaults. Prompts refresh everywhere immediately.
- Glyphs: resolve from effective binding + active physical family; never
  hard-code "A"/"Cross" in text. Families Xbox/PlayStation/Switch-style/
  generic + manual override for misdetection; text-label fallback (blank
  prompt = bug); cache invalidated on rebind/family/scheme/style change.
  Kenney Input Prompts (CC0, incl. 16×16 pixel set) is a viable free
  source — restyle to Eclipsia UI, check dark + light screens; trademark/
  certification of button symbols is a separate check. Never colour alone.
- Menus: `ui_*` navigation actions + `Submit`/`Cancel`; D-pad and
  left stick both navigate. Explicit first-selected element per screen,
  visible focus through scrolling, predictable back — no selection =
  gamepad soft-lock. Repeat ~0.35 s delay / ~0.12 s interval starting
  values. Sliders left/right adjustable with numeric values, live-apply;
  toggles need no analogue precision. Full loop pad-only: title →
  settings → rebind → gameplay → pause → dialogue → death/sanctuary →
  resume.
- Accessibility beside remapping: toggle-vs-hold alternatives, no
  rapid-press/long-hold-only routes, buffered-press window setting
  (~120–180 ms test range, one press = one action at 60 Hz sim),
  aim-assist strength and target-switch sensitivity separate, vibration
  0–100%, shake reduction, larger glyphs, standard + one-handed/mirrored
  presets (starting points, full custom after). Settings save immediately,
  restore before title is interactive.
- Timing: capture discrete presses in render/update path, consume once in
  fixed combat step (pressed-this-frame in fixed callback misses/repeats).
  Acceptance: no-pad touch-only; connected-untouched keeps touch; mid-
  combat press switches cleanly; touch returns without flip-loop;
  disconnect stops Elyra; rebind persists across restart with prompts;
  conflict outcomes behave; deadzone 0/0.125/0.40 checks; shallow
  diagonals don't snap; all menus pad-navigable; three pad families
  recorded with Android version/connection/mapping diffs; one press = one
  action at render/sim rates incl. frame dips.
