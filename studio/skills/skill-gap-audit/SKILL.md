---
name: skill-gap-audit
description: Always look for gaps in our installed skills versus what the project actually needs. Use whenever the user asks to install/find/get a skill, before starting a new lane/phase/chapter, when work is blocked or repeatedly failing, during studio cycles/roadmap updates, and whenever a task feels uncovered, duplicated, or weaker than it should be. Audits coverage, rejects duplicates, and cherry-picks only skills that are genuinely missing or better.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: audit
  domain: studio-workflow
---

# Skill Gap Audit

## Purpose

Keep the skill library matched to the work. Bigger is not better: a skill earns its place only if it fills a real gap or beats current coverage for a current bottleneck. This skill exists because the user asked for a skill that always looks for gaps in our skills and needs (2026-12-29).

## When to run — always

Run this audit, at least in its short form, when any of these happen:

1. The user asks to install, find, get, or invoke any skill or skill pack.
2. A new lane, phase, chapter, engine route, or art route starts.
3. Work is blocked, repeatedly failing, or producing candidates that never pass QC.
4. A studio cycle / roadmap update is prepared (report only real gaps, not noise).
5. A task needs knowledge no installed skill clearly owns.
6. A tool, engine version, or project direction changes (old skills may be stale or wrong).

Do not wait to be asked. The user explicitly said "Without me asking" (2026-12-29): run this audit proactively on the triggers above, and when a free skill is genuinely missing/better, get it automatically under the rules below and report after. Ask first only for paid skills/tools, script-bearing skills that could run code, credit spends, or a real design-direction choice. If a gap is obvious mid-task, name it, check it, and act.

## The user's standing rules

- Before installing any skill the user asks for, check it is really needed and not already covered. Push back if covered, briefly and with evidence.
- If a skill is better than current coverage, get it. Cherry-pick only; never install a whole pack by default.
- Free tools/skills: Muse handles search, choice, install and configuration automatically. Paid: explicit approval with exact price first.
- Credit spends (image/3D generation APIs) need exact cost + explicit approval. A configured API key is never consent.
- Skills containing executable scripts: review before copying/running; if processing could run code, tell the user in plain words and get explicit go-ahead for those named skills.
- Preserve upstream licence + attribution (`LICENSE-upstream.txt`, `SOURCE.md` with repo/path/commit/licence) and append an Eclipsia override to every installed skill.
- Never present a candidate skill, asset, or result as done without verification. Report PASS / FAIL / NOT RUN honestly.

## Audit workflow

### 1. State the need from the project, not from the pack

Write the current bottleneck in one line: what work is next, what is failing, what quality bar it must hit. For Eclipsia, anchor on: Chapter 1 first, Blazium/GDScript Android, high top-down 2.5D, chibi whole-sprite cast (8 directions, 1px outline, no parts/layers, no weapon/VFX until the user says so), Briarford town, GitHub-only small updates, POCO device proof, independent QC, user look verdict final.

### 2. Map current coverage

Search installed skills before the web:

- `muse.skill_search` with 2–3 phrasings (task words, domain words, failure words).
- List `~/workspace/custom-skills/` and `~/.agents/skills/` names for the domain.
- Read the top candidates' headings, not just descriptions. A description can promise what the body does not deliver, and a body can hide the exact pattern needed.

Classify each relevant skill: **owns it** / **partial** / **adjacent** / **stale or wrong-route** / **duplicate**.

### 3. Score the gap

A gap is real only if at least one is true:

- No installed skill owns the task.
- The owning skill is partial where the bottleneck lives (e.g. systems but not writing; pacing but not town logic).
- The owning skill fights current direction (parts/layers vs whole-sprite; 3D vs 2.5D; Unity vs Blazium; paid API vs free route).
- Repeated FAILs trace back to missing method, not missing effort.

If none is true, the answer is "covered" — say so and install nothing.

### 4. Search outside only for the gap

Check, in order: packs already known (awesome-gamedev, GodotPrompter, gd-agentic-skills, Claude Code Game Studios, superpowers), skill registries (SkillMD, skills.sh / `npx skills`, get-skill), then GitHub/web. Read the actual `SKILL.md`, licence, and script list of top candidates. Compare content, not star counts or pack size.

### 5. Decide: get, adapt, make our own, or reject

- **Get** when a candidate is clearly better/new for the bottleneck, licence is clean, and route matches (engine, dimension, cost).
- **Adapt** when the method is right but framing is wrong (fiction → playable town; Claude hierarchy → Muse lanes): install with an Eclipsia override that strips what conflicts.
- **Make our own** when no candidate fits, candidates are immature/script-heavy, or the knowledge is project-specific (canon, locks, QC gates). Base it on the best found method, credited.
- **Reject** duplicates, wrong-dimension/wrong-engine skills, paid-API-dependent skills, persona/orchestration duplicates of native Muse behaviour, and anything whose main value is size.

Install at most 1–3 skills per gap. Verify frontmatter name/description valid and unique, licence + source + override present, and smoke-test harmlessly (no generation, no spend).

### 6. Report short and honest

Report: gap found or covered; what was got/rejected and why in one line each; licence; verification PASS/FAIL; what is still NOT RUN (e.g. not yet used on real work). Number comparison options when the user must choose. Do not show useless report files; summarise.

## Coverage matrix to re-check each audit

Walk these domains against the next phase of work; mark owns/partial/gap:

- Engine/code: GDScript, scenes/nodes, signals, resources, save, scene flow, performance, export/Android, updater.
- Gameplay: movement, camera, combat/abilities, bosses, AI/behaviour, quests, dialogue, HUD/UI, game feel, audio.
- Art: sprite production, pixel art, animation, tilemaps/Tiled, environment/props, visual proof, asset QA/atlas.
- World/story: settlement/town design, level design, story structure, character narrative, lore consistency, content audit, localisation.
- Studio: parallel dispatch/claims, independent QC, systematic debugging, roadmap/gates, token/time tracking, two-Muse coordination.
- Shipping: GitHub releases, patch updates, signing/key backup, device testing, store/licence checks for assets.

A domain with no skill is not automatically a gap — it is a gap only when upcoming work needs it.

## Known baseline (2026-12-29, update as it changes)

- Cherry-picked and installed: mobile-development, ability-system, hud-system, godot-combat-system (LGPL, reference/adapt), godot-scene-management (LGPL, reference/adapt), systematic-debugging, consistency-check, content-audit, settlement-design, story-structure-game, character-design-narrative, generate2dsprite + generate2dmedia + sprite-gen (verified on disk 2026-12-29).
- First proactive audit 2026-12-29 (user: "Without me asking"): matrix walked for Chapter 1 next work. Gaps filled automatically (free, docs-only, MIT): gamedev-craft-encounters (enemy telegraph timing/attack tokens/response windows — combat skills only mentioned RED telegraphs in overrides) and input-handling (touch/VirtualJoystick — blazium-input had no touch coverage and mobile-development pointed at its missing reference). Custom skills total 70 after audit.
- Known remaining gaps: NPC schedules + prop-dressing density as game systems (candidates: godot-genre-simulation LGPL script-bearing tycoon scope, Townlife Routines paid addon $5 CAD — both need go-ahead or make-our-own); story-bible/combat table checking with scripts (acpdk, needs go-ahead); device/FPS/touch proof is a testing gap, not a skill gap; asset-licence checking is ad-hoc, no dedicated skill yet.
- Rejected as covered: generic workflow, tool-discovery, dispatching-parallel-agents, game-world-building (presentation), frontend-design, pixel-art variants duplicating PixelForge, design-npc (3D behaviour, overlaps game-ai), enemy-design (card/horror concept, overlaps game-bosses).

## Eclipsia override (applies to every audit)

- Chapter 1 first; do not buy/install for parked chapters.
- Blazium is authority; verify Godot-version patterns against Blazium before use.
- Whole-sprite chibi route; reject parts/layers/paper-doll skills unless the user reverses this.
- No weapon/VFX skills until the user opens that route.
- GitHub-only updates; reject Play/IAP/ads skills.
- Makers never self-QC; the user's look verdict is final; candidate ≠ done.
- Track time and tokens in comparisons; respect the hard rule to stop and upload everything to GitHub at 10M tokens remaining.
- Update this baseline and `~/MEMORY.md` when a gap is filled or a new one is found, so the next audit starts from truth.
