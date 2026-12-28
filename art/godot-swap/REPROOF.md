# Eclipsia — Godot move re-proof checklist (Maker G, 2026-12-27)

Scope: what the Unity→Godot 4.8 swap invalidates, what already re-proved,
and what is still owed before any gate claim. Evidence = files on disk
2026-12-27. Rules unchanged: makers never self-QC, independent QC
promotes, NOT RUN ≠ PASS, headless PASS ≠ device PASS, publish/send/
spend/delete/canon-identity need Neonyne's explicit go.

**Headline: the swap re-proves the toolchain, not the game.**
Gate 1A carried over **NOT passed (0/2)**; Chapter 1 not done/shippable;
strictly-final in Godot = **0** until Godot-side independent QC (the
Unity-era strictly-final 10 are candidate-not-final here, see §8).

---

## 0. Already re-proved in Godot (cite, don't re-claim beyond this)

- [x] Headless import OK; `AUTOTEST PASS` 10/10 (spawn, move, facing16,
  attack_hits_enemy, dash, dash_iframes_block_damage, skill_dawnbrand,
  sanctuary_heal, enemy_telegraph_windup, enemy_telegraph_strike);
  run `--quit-after 180` clean — `Eclipsia-Godot/docs/PIPELINE.md`,
  runner `tools/run_headless.sh [import|autotest|run|all|export-debug]`.
- [x] Debug APK exported + signature-verified: 31M, arm64-v8a only,
  `com.eclipsia.game` v1/0.1.0, minSdk 24 / targetSdk 36, SHA-256
  `6a253ab5…dbb487`, at `~/workspace/your_files/eclipsia-godot/`.
  **Not sent, not published, not installed.**
- [x] Unity licence / Hub sign-in / Asset Store session blockers retired
  (Godot free/open-source). Board pack: `godot-swap/board-update.md`.

Everything below is **owed** unless marked done.

## 1. GDScript / scenes

Evidence: `Eclipsia-Godot/` = 1 scene (`scenes/main.tscn`, single
y-sorted `Node2D` + `scripts/main.gd`), 11 GDScripts / 3,798 lines
(main 774, elyra 541, shard_forms 477, corrupted_remnant 452,
dialogue 400, save_game 347, touch_controls 232, hud 210, sanctuary
150, autotest 112, camera_rig 103), 9 `class_name`s, no addons,
Compatibility renderer, 1280×720 landscape, 120 FPS cap, 60 Hz physics
+ interpolation (`project.godot`).

- [ ] Re-prove every Unity-era gameplay claim in GDScript, not by
  analogy: 200 ms input buffer into 60 Hz sim (README says ~120 ms —
  reconcile; roadmap G1A-G requires 200 ms), dash i-frames, soft
  auto-aim, form switch (Dual Blades/Sword/Scythe, 3 skills + ultimate
  each), Dawnbrand always Radiance, ≤6 live enemies, ≤3 simultaneous
  telegraphs, telegraph windup floor 0.45 s, drawn shape = strike shape.
- [ ] Same input script at 30/60/120 render FPS → same combat outcomes
  (G1A-G); physics interpolation on must not change hit/telegraph timing.
- [ ] Scene structure decision recorded before West scale-up: today
  actors/props/sanctuaries are **built in code** (`preload` of scripts,
  `_build_*()` in `main.gd`), only `main.tscn` exists. Decide + prove:
  authored `.tscn` per actor/POI/cell vs code-built, stable IDs for
  save/streaming, no `class_name` collisions on reimport.
- [ ] Save/sanctuary in Godot: `save_game.gd` + `data/dialogue_*.json`
  exist; Q-14 44-case corpus must run in Godot headless autotest
  (Unity EditMode/Mono legs are history), incl. D4 ID decision
  (`sanctuary_banner_road` vs decision #13; never alias `millow_shrine`).
- [ ] Dialogue Ch.1 (9 triggers) re-proved in `dialogue.gd` in-game;
  Tomas/Vey quarantine held (see §8).

## 2. TileMapLayer — migration owed (current ground is code-drawn greybox)

Evidence: **zero `TileMapLayer`/`TileMap`/`TileSet` in scripts/scenes**
(grep 2026-12-27). Ground = procedural `_draw()` in `main.gd:565+`
(diamond tiles TILE_W 96×TILE_H 48, road polylines, arena ring,
corruption-pool ellipses, border bands over WORLD_RECT 3400×1500);
actors/props also `_draw()`-based with sprite fallback
(`draw_texture_rect` if `ResourceLoader.exists`, else placeholder body).
`assets/tiles/` holds 11 legacy tile PNGs, unused by any TileSet.

- [ ] TileMapLayer migration ticket: isometric TileSet (tile shape/
  layout matching 96×48 dimetric, or the 256-PPU convention in
  `docs/ASSETS.md` — pick ONE px-per-unit project-wide first), layers
  for ground/road/corruption/elevation, y-sort + foot-Y origin proof,
  collision/physics layer on foot boxes only.
- [ ] Prove migration doesn't regress: foot-box collision + sorting
  walk-test vs every prop type, no clipping/invisible walls, camera
  follow/deadzone/lookahead/clamp at arena edges (G1A-G).
- [ ] Ground quality re-judged in Godot scene, not carried: Unity ground
  overhaul FAILED independent review (flat purple corruption pools,
  repetition/water/slope defects); code-drawn ellipses/polylines are
  greybox placeholders — inventoried as such, never "ground fixed".
- [ ] Tiled→Godot path decided (apps pipeline says Tiled maps): importer
  or native TileMapLayer authoring; LDtk stays cut. No Unity Tilemap/
  `com.unity.2d.tilemap(.extras)` assumptions carried.

## 3. Import / compression (ETC2/ASTC in Godot)

Evidence: `project.godot` has `textures/vram_compression/import_etc2_astc=true`
and nearest default filter (`default_texture_filter=0`). But **all 115
`.png.import` files are `compress/mode=0` (Lossless),
`mipmaps/generate=false`, `vram_texture=false`** — i.e. ETC2/ASTC import
is enabled project-wide yet **no texture actually uses VRAM compression**.
115 PNGs = 115 `.import` (53 candidate256 + 62 legacy).

- [ ] Q-10 Godot trial (roadmap): per page class (hero/cast/enemy/boss/
  UI/telegraph vs ground/props/soft-VFX) — Godot import modes
  (Lossless vs VRAM Compressed ETC2/ASTC, `compress/high_quality`)
  measured for imported size + VRAM, side-by-side captures at phone
  size + enlarged, palette/edge/alpha damage scored by independent QC.
  Unity-encoder ASTC numbers (ASTC4 conditional, 6×6 cast FAIL alpha
  leak) are history — re-measure through Godot import; adopting
  compression on pixel pages overturns the uncompressed-pixel rule =
  Neonyne/skill-amendment gate.
- [ ] Mipmap decision per class (currently all off): minification
  shimmer at 20:9 expand aspect vs crispness; alpha-test coverage if on.
- [ ] Canvas-cap re-check in Godot: dash sheets 2048×3072, cast sheets
  up to 6144-high vs Android texture limits — split/atlas plan proven
  by import + device, not assumed from Unity 3072 cap.
- [ ] Q-11 residency re-derived from Godot imports (Unity figures —
  149.1 MiB all-resident FAIL, 481.5 MiB cast estimate — superseded):
  numeric budget (textures/RT/transient, PSS, resident cells) enforced
  by validator; breach = gate FAIL.
- [ ] Reimport determinism: clean `.godot/imported/` → headless
  `--import` exit 0, same `.ctex` set; `.import` files committed,
  `.godot/` not.

## 4. Streaming (scene/resource loader vs Addressables)

Evidence: Unity had `com.unity.addressables 2.7.4`
(`Eclipsia/Packages/manifest.json`), Q-12 FAIL 4/16 WestCells,
`Docs/ADDRESSABLES-PROOF.md` — all history. Godot today: **no streaming
at all** — one scene, synchronous `preload` of 6 scripts in `main.gd`,
synchronous `load(path)` for sprites behind `ResourceLoader.exists`;
no `load_threaded_request`, no cell scenes, no unload.

- [ ] Q-12 Godot proof design: region/cell `.tscn` + resources loaded
  via `ResourceLoader.load_threaded_request`/`load_threaded_get`,
  predictive load + hysteresis ring, unload returns memory to baseline
  ± tolerance; resident set within Q-11 budget (≤13 built cells
  enforced figure to re-derive, loader ring ≠ resident count).
- [ ] Seam proof at dash speed across West seams: no pop-in/hitch
  beyond stated ms budget — editor/headless first (G1A-G), **device
  leg in G1A-P**; headless never substitutes.
- [ ] Delta persistence by stable ID through unload/reload/fast travel
  (sanctuary-to-sanctuary, free, never in combat/boss room).
- [ ] Exported PCK size + per-cell resource sizes recorded from the
  Godot export (no Addressables bundle/catalogue numbers quoted).
- [ ] Open-world §30 still core: streaming is a design system, not a
  later optimisation; Q-8 West-opening exit (borders/crossings/POI
  cadence, zero invisible walls) before G1A-G verdict.

## 5. Export templates / JDK standalone

Evidence (`docs/PIPELINE.md`): editor 4.8-stable at
`~/workspace/godot-toolchain/4.8-stable/`, templates installed at
`~/.local/share/godot/export_templates/4.8.stable/` (incl.
`android_debug.apk`), Android SDK `~/workspace/android-toolchain/sdk`
(build-tools 36.1.0 hand-installed from Google zip; sdkmanager broken
here), debug keystore outside repo, editor settings patched.

- [ ] **Standalone JDK 17** under `~/workspace/godot-toolchain/` —
  currently Temurin 17.0.21.1 **borrowed from the Unity tree**
  (`unity-toolchain/.../OpenJDK`); deleting Unity breaks export.
  Install, repoint `java_sdk_path`, re-export + verify before any
  Unity-tree deletion (deletion itself needs Neonyne go).
- [ ] Template reinstall path repaired: `install-templates.sh` needs
  `downloads/` (pruned) re-downloaded from official 4.8-stable release
  (URLs + SHA-512 in toolchain README); prove fresh-machine restore.
- [ ] Editor↔template version lock recorded (both 4.8.stable) + upgrade
  procedure; never export with mismatched templates.
- [ ] Launcher icons: `export_presets.cfg` icon fields empty → Godot
  fallback icon in APK. Wire Icon B (crystal eclipse) 192 + adaptive
  432 foreground/background/monochrome; splash icon/branding likewise.
- [ ] Release path (only when distribution approved): Gradle build
  template + NDK + release keystore outside repo, env-injected;
  AAB; `version/code` bumped every phone build. No keystore/password
  in committed `export_presets.cfg` (debug fields stay empty → editor
  settings/env).
- [ ] Project display name: `project.godot config/name="Ruinlight"`
  still stale (preset/APK label already `Eclipsia`) — rename + re-export.

## 6. No AssetStore / DOTween / Addressables replacements

- [ ] Asset Store: retired, no Godot equivalent needed. Unity-era
  downloads (`Eclipsia/AssetStorePackages/downloads/`, 849 MiB audio)
  are **not** imported; any reuse = licence re-check per pack + Godot
  import (`.ogg`/`.wav` loop points, loudness) + listening QC.
  Menu-music gap, Day/Night, Sprite FX, Pixel UI Kit, outline shader
  queues are void — re-scope as Godot-native (shaders, `CanvasModulate`/
  `Light2D`, Control themes) or drop, ticket by ticket.
- [ ] DOTween: no Godot port/addon. Replacement = built-in `Tween`
  (`create_tween()`) / `AnimationPlayer`; grep shows no Tween usage in
  scripts yet — first use must prove kill/pause-on-death/scene-change
  behaviour, no leaked tweens across respawn/streaming unload.
- [ ] Addressables: replaced by §4 ResourceLoader design; no
  catalogue/bundle concepts, no remote content unless separately
  approved (permissions all off in preset; internet off).
- [ ] Other Unity packages void, each needs Godot-native answer or
  explicit drop: Cinemachine→`camera_rig.gd` (prove deadzone/
  lookahead/clamp), InputSystem→InputMap actions in `project.godot`
  (prove touch+buffer), 2D Pixel Perfect→nearest + stretch settings
  (prove at 20:9), UGUI→Control/HUD, Test Framework→autotest ladder,
  2D Animation→`AnimatedSprite2D`/atlas regions (prove 16-dir Elyra).
- [ ] Addons policy: currently none ("GDScript only, no addons",
  README). Any addon = licence check + free-only rule + Neonyne
  exception if paid; prefer built-in.

## 7. Gate re-proof (Gate 1A carried NOT passed)

Evidence: roadmap doc 06 + mirror, lines 88–89/459/526+: **Gate 1A
0/2 — neither 1A-Greybox nor 1A-Production passed**; Q-1 frozen-tree
truth gate RED; Q-10/Q-11/Q-14 in_review, Q-12 FAIL, Q-13 blocked;
chapters closed 0/12. Swap changes none of this.

- [ ] G1A-G re-proof in Godot, every box: fresh-save playthrough
  (wake→…→Briarford meal, no soft-locks, beats can't fire early),
  open-region legibility without markers, level/camera walk-tests,
  combat/resources, save/sanctuary + Q-14, headless truth ladder
  (STATIC→AUTOTEST→IMPORTED→RUNTIME) green on frozen tree + Q-1
  rerun, APK packaging proof labelled greybox, touch layout incl.
  left-handed mirror, placeholder inventory + uncoached playtest
  diary, Q-8 exit, Q-9 Signature in placeholder-readable form.
- [ ] G1A-P only after G1A-G: production art fitted, placeholder
  inventory zero in shipped build, production audio listened on
  device, readability at phone size bright+low light, device proof
  (§9), Q-9 final-QC, Q-10 locked, Q-11 met on device, Q-12 proven
  on Android at West scale, Q-14 green, Q-13 result or claim
  downgraded, Neonyne POCO playtest verdict. **Only then C1 passes.**
- [ ] Unity-era gate figures (validators, benchmark, bundle sizes)
  quoted only as history with denominators; Godot figures re-derived
  at the same frozen revision.
- [ ] Fix-round cap (3/item) and sequencing (Q-8/Q-9 → Q-10–12/Q-14 →
  Q-1 frozen → G1A-G → fitting → G1A-P) unchanged by the swap.

## 8. Assets re-QC (all candidate in Godot)

Evidence: `docs/ASSETS.md` — 53 candidate256 PNGs (cast_hd 37,
portraits 3, elyra_dash 2, ground_props 11) + 62 legacy PNGs
(characters/tiles/props/vfx/ui/qa), **every one candidate-not-final**;
Final10 ground_props were strictly-final in Unity, candidate here;
Tomas/Vey 4 PNGs quarantined/excluded; wider Environment tree
(131 PNGs) not bulk-imported.

- [ ] Independent QC per set in Godot scene: cast one style family,
  side-by-side same scale on white/marble/dark/battlefield, actual +
  enlarged; per-character consistency (face/hair/outfit/palette);
  Elyra C hood-off identity unchanged (purple=scarf/lining, red=
  eyes/gems, no blue outfit, corruption distinct).
- [ ] Scale/pivot proof: one px-per-unit chosen (§2), uniform scale
  only, foot-point offsets measured per sprite (dash foot y=640/768),
  ground_props native PPU verified against cast_hd before mixing,
  portraits sized as UI.
- [ ] Telegraph shape truth re-measured in Godot (Q-3/Q-9): drawn =
  strike, phone size + grayscale; Unity VFX telegraph FAIL-final
  carries as FAIL until re-proved.
- [ ] Audio/UI candidates re-QC: 123 clips/116 wired Unity-era figures
  void in Godot — recount what exists in-project, mixer/loudness/
  telegraph cues with visual counterparts, UI 114 PNGs candidate.
- [ ] Final Assets Space (`ruinlight-final-assets`) updated only with
  Godot-QC-promoted finals; nothing promoted by import/copy alone.

## 9. Device proof owed (NOT RUN)

- [ ] Needs Neonyne go to send/install first. Then on POCO X6 Pro:
  install/smoke-launch of fresh frozen-tree APK, immersive/edge-to-edge
  at targetSdk 36, punch-hole/safe-area, touch joystick+buttons
  multi-touch, 120 Hz panel behaviour.
- [ ] 15–20 min thermal soak: sustained 120 FPS render / 60 Hz sim
  (median/p95/worst frame ms), quality-ladder steps, temperature/
  battery; streaming seam crossings; texture residency/PSS vs Q-11.
- [ ] Audio mix verdict speaker + headphones; readability bright +
  low light; Neonyne playtest verdict (fluidity/controls/thermals).
- [ ] Q-13 lower-tier (Helio G99-class) run, or every claim stays
  "POCO-class only; most-mobiles BLOCKED (NOT RUN)".
- [ ] Until then: headless PASS + exported APK ≠ device PASS; say so
  in every status.

## 10. Docs / skills / board stale list (grep 2026-12-27)

`grep -ci unity` counts (mentions ≠ all stale — history/canon mentions
stay; fix only present-tense engine/toolchain claims):

| File | Unity mentions | Action |
|---|---:|---|
| `eclipsia-handoff/docs/05_TECHNICAL_DESIGN_UNITY.md` | 21 | Rewrite/rename as Godot technical design; Unity version archived as history |
| `eclipsia-handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md` + `ruinlight-design/roadmap.md` | 29 each | Already partly Godot-reworded (Q-10/Q-12, truth ladder); sweep remaining present-tense Unity queue items; doc 06 first, mirror second |
| `ruinlight-design/gdd-canon.md` | 19 | Canon §33 Godot supersession present; check no live Unity directive remains |
| `ruinlight-design/{framework,plan,PROGRESS,CHANGELOG,DECISIONS_NEEDED,PIXEL_ART_PRODUCTION_BIBLE,ART_AND_LEVEL_DESIGN_BENCHMARK}.md` | — (all match) | Sweep or mark archive; PROGRESS/plan most likely to mislead |
| `eclipsia-handoff/docs/00–04,07,MUSE_AUTONOMOUS_STUDIO,REFERENCE_GAME_STUDIES.md` | 1–6 each | Spot-fix engine claims; lore/story mentions are history |
| `custom-skills/eclipsia_game_dev/SKILL.md` | 8 | Ensure GDScript/Godot routing, no Unity build instructions live |
| `custom-skills/level_design/SKILL.md` | 5 | TileMapLayer/greybox wording (§2) |
| `custom-skills/godot_android_game_builds/SKILL.md` | 4 | Verify mentions are retirement/history only; JDK/templates §5 |
| `custom-skills/{game_making_workflow,eclipsia-autonomous-studio}/SKILL.md` | 2 each | Queue wording = Godot only |
| `Eclipsia-Godot/{README,docs/ASSETS,docs/PIPELINE,docs/android-export}.md` | — | android-export readiness verdict superseded by PIPELINE (already noted); README input-buffer 120 ms vs 200 ms (§1); `config/name="Ruinlight"` (§5) |
| Studio Live board `eclipsia-studio-live` | — | Apply `godot-swap/board-update.md` verbatim (parent applies) |
| Eclipsia Docs Space `eclipsia-docs` | — | Refresh after doc 06 sweep; roadmap lives there |
| `~/workspace/Eclipsia/` (Unity project + Docs/) | — | Reference/archive only; never queue work there; deletion = Neonyne go + §5 JDK first |
| Memory/AGENTS standing files | — | Parent-owned: engine, project path, licence-blocker, Asset Store queue lines superseded by canon §33 |

Also stale-by-swap wherever found: `com.neonyne.ruinlight*` packages,
Unity APK queue items, Hub sign-in step, "120 ms buffer" docs,
Addressables/ASTC-encoder/EditMode as live evidence, strictly-final=10
quoted without "Unity-era; Godot candidate".

---

## Exit criteria for this checklist

Re-proof is done when: §1–§6 tickets closed with Godot evidence,
§8 sets promoted by independent QC (or explicitly candidate with gate
impact), §9 device proof run after Neonyne go, §10 sweep applied —
and Gate 1A verdicts issued per §7 sequencing. Until then the honest
status is: **Godot toolchain proven headless + debug APK built;
Gate 1A 0/2 NOT passed; device NOT RUN; assets candidate; Chapter 1
not done.**
