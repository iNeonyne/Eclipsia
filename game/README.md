# Eclipsia (Blazium Engine)

> **2026-12-27 pivot:** 3D isometric, mobile-only Android, pixel-texture
> style. Non-reusable 2D deleted per `docs/REUSE_AUDIT_3D_2026-12-27.md`
> (record: `docs/DELETION_2D_2026-12-27.md`); reusable story/save/dialogue/
> quest/audio/HUD/touch/combat-logic kept, `scenes/main.tscn` is an empty
> Node3D stub awaiting the greybox ticket. Chapter 1 is **not ready**;
> Gate 1A 0/2. Sections below describing the 2D slice are history.

> **Master directive (process authority, Neonyne adopted 2026-12-27; canon §35):** [`docs/MASTER_AGENT_INSTRUCTIONS.md`](docs/MASTER_AGENT_INSTRUCTIONS.md) — read before Eclipsia work; `gdd-canon.md` remains story/design truth.

> Production engine per canon §34 (Neonyne, 2026-12-27): **Blazium
> Engine 0.9.149 + GDScript**, used fully — MIT Godot fork on the
> Godot 4.8 line (latest stable 2026-12-26), superseding the
> same-day Godot 4.8 decision (§33, history) and Unity (headless
> licence blocker). No account, no royalty; `--headless`
> automation. Former Ruinlight title superseded; game name is
> **Eclipsia**. This folder keeps its legacy `Eclipsia-Godot` name.
> `project.godot` opens unchanged in Blazium; conversion to
> `project.blazium` is a toolchain step (not done by this docs
> change). Android export requires matching Blazium templates —
> **never Godot templates**. Godot/Unity proof is history: proof
> is re-earned in Blazium, NOT inherited.

Story action RPG — Western Awakening Battlefield first-area slice
(Chapter 1: Ashes of the West). Elyra, isometric dimetric action,
melee floating white crystal shards, Dawnbrand Arc, dash, sanctuary,
one corrupted remnant with a telegraphed strike.

> **Scope/status (truth, 2026-12-27): Chapter 1 candidate slice,
> art paused.** Gate 1A is **not passed** and Chapter 1 is **not
> done** — this is not the finished chapter or the §30 open world.
> Current candidate state (independent QC/playthrough pending):
> western battlefield/Briarford area with TileMapLayer ground
> candidate, Elyra, remnant enemies, sanctuary, all 15 main
> Chapter 1 dialogue sequences with gated call sites in
> `scripts/main.gd` (incl. Nia/Maren NPC dialogue triggers, first
> meal → west-open gating), Dawnbrand locked until sanctuary
> resonance. Streaming decision logic exists in
> `scripts/world/resource_streaming.gd` but is unwired/logic-only —
> not a game system yet (Q-12 `FAIL`). Art production is paused
> (Neonyne, 2026-12-27) until the style is fixed; former
> strictly-final 10 HD props demoted — strictly-final is **0
> pending independent re-QC**, everything else candidate. Current
> checks (integrator final cycle 2026-12-27): import `PASS`, Autowork
> 205 tests / 5038 passing / 0 failing, autotest 32/32, world-check
> 39/39, greybox 17/17 `PASS`; Elyra/NPC/enemy candidate sprites wired
> in-game (were invisible); Ch.1 asset list 116/116 ids on disk,
> candidate only;
> shipped-set residency 21.91 MiB RGBA / 75 textures. Gate 1A
> **0/2**, Chapter 1 **not ready**, device proof **NOT RUN**,
> visual validation **NOT RUN**, publish needs Neonyne's go.

- **Engine:** Blazium Engine **0.9.149** (MIT Godot fork, Godot 4.8 line), GDScript only, no addons.
- **Renderer:** Compatibility (`gl_compatibility`, including mobile).
- **Display:** 1280×720 landscape design size, `canvas_items` stretch with
  `expand` aspect (fills 20:9 phones such as the POCO X6 Pro; HUD/touch
  controls anchor to the real viewport edges).
- **Simulation:** 60 Hz physics ticks with physics interpolation on;
  render target 120 FPS (`run/max_fps=120`, vsync enabled).
- **Pixel art:** default canvas texture filter is nearest.

> **Agents-only development.** Everything here is scripted/automated by
> agents — code, art staging, builds, tests, docs, release prep. Neonyne
> directs, decides, playtests, and gives publish go/no-go; no manual
> editor/dev steps are expected of them. Reports carry evidence or
> blockers only.

## Layout

| Path | What |
| --- | --- |
| `project.godot` | Engine/display/input/physics/rendering settings (hand-maintained; opens unchanged in Blazium; `project.blazium` conversion is a toolchain step) |
| `scenes/main.tscn` | Main scene (single Node2D; actors are built in code) |
| `scripts/main.gd` | West greybox world, wiring (save/dialogue/HUD/touch), combat mediation, respawn |
| `scripts/elyra.gd` | Player: 16-direction facing, 200 ms input buffer, shard melee, dash + i-frames, Dawnbrand Arc |
| `scripts/shard_forms.gd` | Crystal forms/kits (Gate 1A: Dual Blades + Dawnbrand real; rest canon-locked stubs) |
| `scripts/camera_rig.gd` | Follow camera: deadzone, lookahead, world clamp |
| `scripts/dialogue.gd` | Chapter 1 dialogue box (text only; data in `data/`, choice `sets` applied by Main) |
| `scripts/save_game.gd` | Versioned JSON save (atomic write, .bak fallback, migration) |
| `scripts/corrupted_remnant.gd` | Enemy AI: chase → 0.6 s true-radius telegraph → strike → recovery |
| `scripts/sanctuary.gd` | Golden shrine landmark, interact ring; rest heals/repairs and saves (via Main) |
| `scripts/hud.gd` | HP, cooldowns, crystal form, objective, messages, debug overlay (FPS / frame ms / tick) |
| `scripts/touch_controls.gd` | Left virtual joystick + ATK/DASH/SKILL/SK2/SK3/FORM/ULT/USE buttons (multi-touch; mouse emulates touch on desktop; disabled during dialogue) |
| `tools/playthrough_ch1_3d.gd` | Full Ch1 headless playthrough (cycle6; dead 2D autotest/playthrough deleted) |
| `assets/` | Staged by the assets agent (not part of the code skeleton) |
| `export_presets.cfg` | Owned by the toolchain/export agent |

The game **runs before any assets land**: backdrop, Elyra, remnant, and
sanctuary are drawn procedurally in the locked first-area style. If these
files exist under `assets/`, they are picked up automatically (nearest
filter, foot-pivot placement):

- `assets/battlefield.png` (or `first_area.png` / `background.png`) — backdrop
- `assets/characters/elyra_front_idle.png` (or `assets/elyra.png` / `hero.png`)
- `assets/characters/enemy_remnant_front_idle.png` (or `assets/corrupted_remnant.png` / `enemy.png`)
- `assets/props/prop_sanctuary_shrine.png` (or `assets/sanctuary.png` / `shrine.png`)

## Controls

| Action | Keyboard | Touch |
| --- | --- | --- |
| Move | WASD / arrows | Left virtual joystick |
| Attack (crystal shards) | J / Z | ATK |
| Dash (i-frames) | K / X / Space | DASH |
| Dawnbrand Arc skill | L / C | SKILL |
| Skill 2 / Skill 3 (canon-locked in Gate 1A) | I / V, O / B | SK2 / SK3 |
| Form switch (Ch.2+) / Ultimate (Ch.8) | Q / Tab, R / G | FORM / ULT |
| Interact (sanctuary) / advance dialogue | E | USE / tap dialogue |
| Debug overlay | F1 / ` | — |

Movement is dimetric: input walks along the diamond tile axes.
Death returns Elyra to the sanctuary; resting there heals/repairs and
saves (`user://eclipsia_save.json`). On a fresh start the `ch1_wake`
dialogue plays (touch disabled while it is open, Skip available);
seen dialogue, sanctuary, HP, form and quest flags load at start.
All 15 main Chapter 1 sequences have gated in-world call sites
(candidate, 2026-12-27; incl. Nia/Maren NPC dialogue triggers gated
on story flags such as `flag_ch1_first_fight_done`); independent QC
and a full playthrough are still pending, so this is not yet proven
story flow.

## Run / test (agent automation)

```sh
# Blazium binary path/name is set by the toolchain ticket (engine not
# downloaded in the docs ticket); substitute it for <blazium> below.
# One-time asset import (agent/CI, after assets/ changes):
<blazium> --headless --path . --import

# Play (desktop):
<blazium> --path .

# Full Ch1 playthrough — prints PLAYTHROUGH PASS/FAIL, exit code 0/1:
<blazium> --headless --path . -s tools/playthrough_ch1_3d.gd
# Autowork suite:
<blazium> --headless --path . --aw-dir=res://tests/gdscript
```

> **Import before autotest is enforced (2026-12-29):** prefer
> `tools/run_blazium.sh autotest` / `tools/proof_ladder.sh` — both
> run `--import` first and fail closed / block downstream rungs if
> it fails. Direct `--aw-*` invocations like the one above must be
> preceded by a successful `--import` on the same tree; skipping it
> turns missing `.ctex` files into thousands of fake test failures.

> The `godot` commands and `tools/run_headless.sh` wiring from the
> Godot era are history until the toolchain ticket repoints them at
> the Blazium binary + matching Blazium export templates and
> re-runs import/autotest/export. Do not cite Godot-era PASS/APK
> evidence as Blazium proof.

Autotest checks: spawn, move, 16-direction facing, attack hits enemy,
dash + i-frames, Dawnbrand Arc, sanctuary heal via interact, enemy
telegraph windup and strike, project name, dialogue data, save
self-test, choice sets, touch buttons/disable, HUD form. Autotest and
greybox runs never read/write the real user save.

## Reusable inputs (reference only — Unity/Godot code/scenes/proof are superseded/history)

- Design: `~/workspace/ruinlight-design/` — `first-area/asset-checklist.md`,
  `first-area/tickets.md`, `art-audio-ui/pixel-style-guide.md`,
  `art-audio-ui/western-awakening-battlefield.md`,
  `art-audio-ui/asset-manifest.json`, `content/arc1/` JSON,
  `first-area-style-reference.webp`
- Prior art sources for the assets agent to stage from:
  `~/workspace/ruinlight-demo/Assets/Resources/FirstArea/first_area_atlas.png`,
  `~/workspace/ruinlight-demo/Assets/Resources/HeroPixel/`
- Canon guardrails: corruption is purple/black and is **not** an element;
  red/coral is Elyra's core only; no blue/teal on Elyra.
