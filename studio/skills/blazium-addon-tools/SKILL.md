---
name: blazium-addon-tools
description: >
  Eclipsia staged addon toolchain: Ink/inklecate compile checks, Dialogue Manager 4.3.0,
  Phantom Camera 0.12.1.1 and LimboAI 1.9.0 integration rules for Blazium/GDScript.
  Use when wiring dialogue, priority cameras or behavior trees with these addons.
  Not for dialogue design (dialogue-systems), camera framing (blazium-camera),
  or AI architecture/BT theory (game-ai, ai-behavior-trees-utility-ai).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Blazium addon tools (Ink, Dialogue Manager, Phantom Camera, LimboAI)

> Eclipsia locks win: GDScript only (no C#), CLI/headless first, free only, staged ≠ integrated,
> candidate never final without independent QC + user verdict. Verified 2026-12-30 (SOURCE.md).

## Installed / staged truth — none integrated into the game yet
- **inklecate** `~/workspace/tools/inklecate/inklecate` (+ `~/workspace/tools/bin/inklecate` symlink), ENV.md records v1.2.1. Smoke PASS 2026-12-30: tiny `.ink` → JSON, exit 0.
- **Dialogue Manager 4.3.0** staged `~/workspace/tools/godot-addons/dialogue_manager/` (MIT; itch copy is paid-support — never buy). Plugin name/version verified in its `plugin.cfg`.
- **Phantom Camera 0.12.1.1** staged `~/workspace/tools/godot-addons/phantom_camera/` (MIT, pre-1.0 API may break). Enabling auto-registers PhantomCameraManager autoload — expect project.godot diff.
- **LimboAI 1.9.0** staged `~/workspace/tools/godot-addons/limboai/` (MIT GDExtension for Godot 4.8; `version.txt` = v1.9.0). ENV.md: scratch-project smoke PASS (`BTPlayer` class exists); Android export with extension NOT RUN.
- Integration = coordinator copies to `game/addons/`, enables plugin, commits — a deliberate step with QC, never a side effect of reading this skill. **ASK before integrating any of them** (autoloads/GDExtension change export surface).

## Ink / inklecate
```bash
~/workspace/tools/inklecate/inklecate -o story.json story.ink   # exit !=0 on compile error = CI gate
~/workspace/tools/inklecate/inklecate -s story.ink               # stats JSON (word count)
~/workspace/tools/inklecate/inklecate -p story.ink               # play mode (interactive; not for CI)
```
- Ink owns prose-first branching only if chosen over Dialogue Manager — do not run two dialogue runtimes. Choice is a design decision: **ASK** (dialogue-systems owns the comparison).
- Compiled JSON is a build artifact; `.ink` is source. Walk every choice path in a scripted test; compile PASS ≠ story PASS.

## Dialogue Manager (if integrated)
- Author `.dialogue` text (titles/cues, responses, conditions, mutations); runtime balloon is presentation — restyle to Eclipsia UI, never ship example balloon as-is.
- Mutations call game state through one bridge; dialogue files never reach into scene internals. Line IDs from day one for l10n (godot-localization).
- Verify: headless import clean, balloon opens/advances/closes in a scripted scene test, save/load mid-conversation state defined.

## Phantom Camera (if integrated)
- Only where priority-based switching/tweened shots beat plain Camera2D (`blazium-camera` owns framing, deadzone, bounds, pixel snap). Top-down Briarford follow likely stays plain Camera2D; Phantom earns its place for cutscene/zone shots.
- One host camera; priorities explicit and documented per zone; tween durations tuned at game size on device. Pre-1.0: pin version, re-verify API on any update, never auto-upgrade.

## LimboAI (if integrated)
- BT/HSM runtime only; architecture choice stays with `game-ai`/`ai-behavior-trees-utility-ai` (FSM first for simple mobs). Custom tasks in GDScript, blackboard keys documented, tick cadence 5–15Hz staggered.
- GDExtension risk: prove Android (POCO) export + run before building content on it; a desktop-editor PASS is not evidence. Keep a pure-GDScript fallback plan for Chapter 1 mobs until device proof passes.

## QC gate
Staged → scratch-project smoke → integration diff reviewed → headless tests → device run → independent QC. Report each stage PASS/FAIL/NOT RUN separately.
