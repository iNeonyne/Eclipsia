# Eclipsia Chapter 1 — 2h Roadmap / Coordinator Status

- Snapshot: 2026-12-28 07:42 Asia/Damascus (minute 0–10 inventory, read-only)
- Project: `~/workspace/Eclipsia-Godot` (Blazium 0.9.149 / GDScript, `gl_compatibility`, max_fps 60, 1280×720 landscape)
- Playbooks used (finder): `10-roadmap-studio-process.md`, `09-game-design-studio-process.md`,
  `39-agents-parallel-work.md`; roles `01-coordinator-producer`, `02-design-roadmap`.
  Rule applied (Playbook 10): cut scope before quality; milestone = inspectable state + evidence + owner.
- Locks for this run: iso ortho **9**, Elyra **256×384 gameplay portrait v3**, **8-dir core / 16-dir stretch**,
  **12 white 2D crystals**, no 3D MC, no publish/spend/GitHub/research/new chapters.
- Honest state: **Chapter 1 not ready, Gate 1A 0/2, device/listening/playtest NOT RUN**
  (`docs/KNOWN_ISSUES.md` KI-01/KI-02). This 2h run targets a playable, capturable Ch.1 slice — not Gate 1A.

## Snapshot state (local only, no push)

- `git status` in both `~/workspace/Eclipsia-Godot` and `~/workspace`: **fatal: not a git repository**.
  There is no `.git` in the project — no local commit/branch/dirty-list exists to snapshot, and nothing was pushed.
- Tree size: 10,685 files, ~540 MB total; `assets/` 294 MB (1,444 PNG, 537 GLB, 98 WAV, 13 OGG, 1,988 `.import`),
  `scripts/` ~29,300 lines GDScript, `tests/gdscript/` 48 test scripts (+`.uid`), `data/` 9 JSON.
- Consequence: parallel lanes have **no merge safety net**. Disjoint file ownership below is mandatory;
  integrator is the only lane allowed to touch shared wiring files. Before minute ~100 freeze, coordinator
  should record a hash manifest of touched files (local note only) so QC knows exactly what changed.

## Inventory — what exists

### Elyra (three competing 2D sets + forbidden 3D — pick one, now)
| Set | Contents | Fit to lock |
|---|---|---|
| `assets/characters/elyra_lane3_256/` (65 files, 4.6 MB) | 256×384: 8-dir full + parts (halo/head/legs/scarf_cloak/torso per dir), SE-only walk×4, run×4, attack dual/sword/scythe, dash, hurt, talk, ultimate, sanctuary; `crystal_shard_2d.png` 128×128 | **Matches 256×384 lock.** No "v3" label found in-tree — coordinator must confirm this is v3 before lanes build on it |
| `assets/characters/elyra_hd2d_8dir/` (49 files, 26 MB) | 640×1024: 8-dir full + 5 parts (cloak/leg_l/leg_r/torso/head) + crystal | What existing controller code expects; wrong canvas vs lock |
| `assets/characters/elyra_hd2d_volume/` (58 files, 26 MB) | Same as above + silhouettes | Duplicate candidate — cut from this run |
| `assets/world/west/cast/char_elyra_body_<16dir>.png` 512×640 + `char_elyra_shards.png` (+normal/emissive) | 16-dir bodies, shards as one sheet | Stretch reference only; shards must stay 12 separate sprites |
| `assets/characters/elyra/` (66 files), `assets/models/elyra/elyra_hq.glb` (+LOD1) | Legacy sprites/PixelLab; HQ 3D model | **Cut: no 3D MC.** Do not wire, do not delete in this run |
- Code: `scripts/hd2d/elyra_hd2d_controller.gd` (341 lines; SubViewport Skeleton2D rig → Sprite3D FIXED_Y billboard,
  blob shadow, idle/walk/dash, form/assemble hooks) + `scripts/hd2d/crystal_field_2d.gd` (12 separate 2D shards,
  orbit ⇄ assembled Dual/Sword/Scythe, attack pulse) + `scripts/hd2d/facing16.gd` (16-sector logic, 6° hysteresis,
  8-dir fallback with lean). **Not wired into `main_3d.gd`/`main.tscn` at all** (grep: zero references);
  controller header gives a 3-line integrator hook (`bind_player`, hides 3D visual + 3D shards).
- Duplicate logic: `scripts/characters/elyra_facing.gd` re-implements facing for the 256 set. One must win.
- Mismatch to fix: controller canvas/pivots/parts assume 640×1024 `elyra_hd2d_8dir` naming; lane3_256 parts differ
  (halo/head/legs/scarf_cloak/torso, no leg split). Cheapest 2h path: full-sprite 8-dir + procedural bob/lean/squash
  + crystal field; part-rig only if that lands early and capture looks stiff.

### Cast / enemies (single-direction sprites — no 8-dir in project)
- `assets/world/west/cast/` (75 files): Alba, Nia, Maren, ford trader, Millow repairer, villager man/woman/child
  (256×320 + normal/emissive), plus Elyra 16-dir above. Portraits: `assets/ui/ui_portrait_{elyra,elyra_hurt,nia,maren,alba}.png`.
- `assets/world/west/enemies/` (27 files): remnant soldier, rusher, bruiser, caster, shield remnant, swarm husk,
  boss corrupted remnant ×3 phases (each +normal/emissive). One direction each.
- Outside project: `~/workspace/your_files/ch1-cast-256/` has 8-dir idle-only Nia/Maren/boss sheets (candidate, old
  Unity-era notes, no walk/attack). Importing = new pipeline work; **cut for 2h** unless cast lane finishes early.
- Code: `scripts/corrupted_remnant.gd`, `scripts/combat3d/remnant_dummy.gd`, `scripts/world/npc_staging.gd`,
  `scripts/ui/cast_catalog.gd`, `scripts/ui/npc_dialogue_trigger.gd`. NPCs were static 1-frame at last visual QC (KI-14).

### Town / world (plenty of models; perf + placement are the risk, not content)
- `scenes/world/briarford_models.tscn` + `scripts/world/{greybox_briarford,west_layout,authored_dressing,region_models,region_authoring,chunk_streaming,interactable_registry}.gd`;
  `assets/world/west/`: buildings 116, props 146, vegetation 117, ground 355, vfx 32 files.
  `assets/models/` holds 537 GLB across all chapters/regions — most is out of scope.
- Known visual defects (KI-14): checker-diamond ground, black void east of Briarford, purple corruption in plaza
  (canon violation), rectangular corruption pools, overlapping greybox labels, roof occlusion / cramped town.
- Streaming is decision-logic only, no threaded load/free of resident West (KI-13) — do not claim open-world streaming.

### Gameplay / quest / combat / save (broad, already wired in one big integrator file)
- `scripts/main_3d.gd` (2,124 lines) is the composition root: greybox+models, player, HUD, dialogue→quest→save,
  front-end boot, death→sanctuary respawn, objective routing, audio/VFX dispatch, Second Bowl staging.
  **Single biggest merge-conflict / regression risk in parallel work.**
- Combat: `scripts/combat3d/{player_proto,form_kit,shard_rig,soft_target,input_buffer,telegraph_decal,status_effects,arena}.gd`,
  `scripts/shard_forms.gd` (3 forms), `scripts/combat/{combat_kit,combat_vfx,telegraph_director}.gd`, telegraph pool/manager.
  Note: `shard_rig.gd` is the 3D shard rig — must be hidden/replaced by the 2D crystal field, not run alongside it.
- Quest/dialogue data: `data/dialogue_ch1_main.json`, `data/dialogue_sq_west_second_bowl.json`,
  `data/dialogue/triggers_ch1.json`, `data/quests/sq_west_second_bowl.json`, `scripts/quest_second_bowl.gd`,
  `scripts/dialogue.gd` (916 lines). Fresh-save chain wired per main_3d header; Ch.2 quest/dialogue exists but is
  **unauthorised/cut** (no new chapters).
- Save: `scripts/save_game.gd` (1,013 lines; 3 slots, validate/migrate, sanctuary respawn, world_deltas).
- Systems present but cuttable: inventory/cooking/crafting/progression/recovery (`scripts/systems/`).
  **Healing consumable model is undecided** — field healing is refused in code; do not invent it in this run.

### Audio / UI (assets plentiful; proof missing)
- Audio: 112 files — 5 west music stems (explore/combat/boss/sanctuary/close), 8 ambience loops, ~98 SFX;
  `scripts/audio/{audio_wiring,audio_event_registry,audio_duck_controller}.gd`, `assets/audio/REGISTRY.json`.
  Listening verdict NOT RUN — wiring can be checked, quality cannot be claimed.
- UI: `scenes/ui/mobile_hud.tscn`, `scripts/ui/{compact_hud,mobile_touch_cluster,front_end_flow,pause_settings_panel,map_objective_journal_screen,portrait_dialogue_overlay,service_screen,ui_kit}.gd`,
  `assets/ui/` 483 files (bars/buttons/icons/markers/panels/portraits/screens/theme + atlas).
  HUD was oversized at ortho 12; ortho 9 makes this worse unless rechecked.

### Camera lock gap (blocker #1)
- Lock says ortho **9**; code/scene still say **12**: `scenes/main.tscn` Camera3D `size = 12.0`,
  `scripts/main_3d.gd` `CAMERA_ORTHO_SIZE := 12.0`, pitch −35.264° / yaw 45° (those match).
  Changing to 9 shrinks visible town, enlarges Elyra/HUD relative read, affects occlusion, shadow distance,
  telegraph readability and capture framing. Integrator owns the change + immediate capture; every lane
  judges its work at ortho 9 only.

## Must-have (2h) vs Cut

### Must-have — the slice is not done without these
1. Ortho 9 in scene + code, capture at gameplay framing (whole street/plaza/shrine readable, no HUD covering play).
2. Elyra 256×384 v3 in-game: 8-dir facing (16-sector logic + lean acceptable), idle/walk/dash, feet pivot stable,
   contact shadow, **12 white 2D crystals** orbiting and assembling into Dual/Sword/Scythe; 3D MC + 3D shards hidden.
3. Cast present and talkable: Nia, Maren, Alba (+ trader/repairer/villagers as placed) with portraits + dialogue;
   enemies present and fightable: at least remnant soldier/rusher + boss with telegraphs, hit/death feedback.
4. Ch.1 chain playable start→close on fresh save: wake → first fight → meet Nia/Maren → sanctuary/Dawnbrand →
   boss → Alba meal/Second Bowl → close flag; objective text always matches next step; no soft-lock.
5. Save/load 3 slots + death→sanctuary respawn survive a reload mid-chain.
6. Town reads as Briarford at ortho 9: no black void in frame, no purple corruption in plaza, no overlapping
   greybox labels, roofs don't hide Elyra on the main street; collision matches visuals on the quest path.
7. Touch HUD usable: joystick + attack/dash/skill/form/interact, HP + objective visible, dialogue advance works.
8. Audio wired (not judged): explore/combat/sanctuary music states, swing/hit/dash/dialogue SFX fire, no missing-file errors.
9. Proof: headless import PASS, Autowork green on frozen tree, `tools/playthrough_ch1_3d.gd` PASS,
   real-renderer captures inspected internally (sent to Neonyne only on ask). Device/listening/playtest = NOT RUN, stated plainly.

### Cut / defer (explicitly out of this 2h)
- 16-dir authored Elyra/cast/enemy art (stretch only if 8-dir slice is already captured and green).
- 3D MC (HQ GLB, capsule visual), 3D shard rig as visible art, `elyra_hd2d_volume`, legacy `elyra/` sprites.
- Chapters 2/3/9, other regions (center/east/north/south/crossgame scenes), new dialogue/quests/canon.
- Healing consumable model, cooking/crafting/inventory depth, day/night + dynamic lights, threaded streaming,
  fast-travel-from-anywhere decision, interiors beyond Alba door trigger.
- Importing `ch1-cast-256` 8-dir sheets; re-authoring ground texture sets; deleting/archiving any assets.
- Publish/APK/GitHub/spend/research. No asset is called "final" — candidate/usable only, Neonyne look verdict pending.

## File ownership map (disjoint; integrator owns shared files)

| Lane | Owns (only lane that edits) | Must not touch |
|---|---|---|
| Coordinator/Integrator | `scripts/main_3d.gd`, `scenes/main.tscn`, `project.godot`, this status file; ortho-9 change; HD-2D hook; freeze + digest | Lane internals (request changes via lane owner) |
| Elyra | `scripts/hd2d/*`, `scripts/characters/elyra_facing.gd` (delete-or-keep decision recorded), `assets/characters/elyra_lane3_256/*`, `tools/capture_elyra_*`, `tools/capture_hd2d_ch1.gd` | `main_3d.gd` (deliver 3-line hook + API), cast/enemy art |
| Cast/Enemy | `assets/world/west/cast/*`, `assets/world/west/enemies/*`, `scripts/world/npc_staging.gd`, `scripts/corrupted_remnant.gd`, `scripts/combat3d/remnant_dummy.gd`, portraits in `assets/ui/ui_portrait_*` | Elyra assets/code, quest data, `main_3d.gd` |
| Gameplay/Quest | `scripts/combat3d/{player_proto,form_kit,soft_target,input_buffer}.gd`, `scripts/shard_forms.gd`, `scripts/quest_second_bowl.gd`, `scripts/dialogue.gd`, `scripts/save_game.gd`, `data/dialogue*`, `data/quests/sq_west_second_bowl.json` | Town scenes/models, HUD layout, audio registry |
| Town/Perf | `scenes/world/*`, `scripts/world/*` (except `npc_staging.gd`), `assets/world/west/{buildings,props,vegetation,ground,vfx}/*`, `scripts/systems/perf_budget.gd`, `tools/{capture_town,audit_town_clipping,perf_worst_view}.gd` | `main_3d.gd` camera constants (integrator), character art |
| Audio/UI | `scripts/audio/*`, `assets/audio/*`, `scenes/ui/*`, `scripts/ui/*`, `scripts/{hud,touch_controls}.gd`, `assets/ui/*` (except portraits) | Quest/dialogue logic, combat numbers |
| QC (independent, makers never self-QC code) | `tests/gdscript/*`, `tools/{playthrough_ch1_3d,proof_ladder.sh,residency_audit.py,asset_validator.py}`, capture inspection, PASS/FAIL/NOT RUN report | Any production file (file defects back to lane owner) |

Shared-file rule: if a lane needs a change in another lane's file, it sends the exact patch/request to that owner
or the integrator — no direct edits. `main_3d.gd` changes are integrator-only, batched at integration points.

## 2h timeline (inspectable states, not task lists)

| Minutes | State to reach | Evidence |
|---|---|---|
| 0–10 | This inventory; locks + ownership broadcast; confirm lane3_256 = v3 | This file |
| 10–35 | Ortho 9 + Elyra 8-dir + 12 crystals in main scene; cast/enemy billboards placed; town void/plaza/label fixes started | First real-renderer capture at ortho 9 |
| 35–70 | Combat vs remnant/boss with 2D crystals; dialogue/quest chain walkable; HUD resized for ortho 9; audio states firing | Capture set (town, combat, dialogue) + playthrough partial |
| 70–100 | Full fresh-save chain start→close; save/reload + respawn; perf worst-view check; bug-fix only after 85 | `playthrough_ch1_3d` PASS, Autowork green |
| 100–115 | **Freeze.** QC reruns ladder on frozen tree, inspects captures, lists defects honestly | QC PASS/FAIL/NOT RUN per item |
| 115–120 | One digest to Neonyne: Done / Proof / Visual / Blocked / Next. No publish, no screenshot unless asked | Digest |

## Risks / blockers

1. **No git repo** — parallel edits can silently overwrite; ownership map + freeze + hash manifest are the only guard.
2. **Ortho 12→9 not yet applied** — all existing captures/HUD sizing are at the wrong framing; expect occlusion/HUD rework.
3. **Elyra set ambiguity** — three 2D sets, controller built for the 640×1024 one, lock says 256×384 v3, no v3 label in-tree.
   Wrong pick wastes the run; coordinator confirms before minute 10 ends. Fallback: ship 8-dir full-sprite + lean.
4. **HD-2D controller never integrated** — SubViewport rig cost, sorting vs roofs/props, and shadow read are unproven in town.
5. **`main_3d.gd` bottleneck** — every lane's wiring funnels through 2,124 lines owned by one integrator; batch requests.
6. **Cast/enemy single-direction art** — facing flips/bob only; if Neonyne expects 8-dir cast, that is a new art run, not this 2h.
7. **Known visual defects (KI-14)** — ground lattice, east void, plaza corruption, labels; town lane may not clear all in 2h at ortho 9.
8. **Proof ceiling** — headless/Autowork/capture PASS ≠ device, touch, FPS, listening, or Neonyne look verdict (all NOT RUN).
   Gate 1A stays 0/2 after this run unless Neonyne + device proof say otherwise.
9. **Undecided healing model** — combat difficulty must be tuned so Ch.1 is completable without field healing; do not invent items.
10. **Asset weight** — 294 MB assets / 537 GLB; export residency unproven (KI-13). Town/perf lane: measure worst view, don't add models.
