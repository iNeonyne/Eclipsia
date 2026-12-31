---
name: dialogue-systems
description: Eclipsia dialogue in Blazium GDScript - Dialogue Manager (.dialogue, MIT, staged) first for Ch1 branching/choices/flags/save; Ink/Yarn parked alternatives with triggers. Use for conversation wiring, choice->flag, localization IDs, softlock validation. Not for writing lines alone or UI widget layout.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Dialogue Systems (re-based 2026-12-31)
Ch1 decision (research-coding-build): integrate Dialogue Manager
4.3.0 MIT (staged, free; support purchase excluded/not needed),
stateless runtime fits flag-service + save design. Hand-rolled
dialogue = classic solo-RPG time sink; never build a scripting
language. Proof owed: one Alba conversation, choice sets flag,
save/load preserves it, Android export with addon - NOT RUN until run.
## Current lock (2026-12-31, wins over history in this file)
- Blazium 0.9.149 + GDScript, Android, POCO X6 Pro 5G (12 GB) class first.
  Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), final art 0.
  POCO/FPS/touch/thermal + fresh-player playtest NOT RUN until run.
- Character: 128px hair-to-feet, 4 heads (head 32px), 160x160 cell,
  anchor (80,144), 8 directions ALL DRAWN (no mirror/flip), walk 8,
  full MC set 40/dir=320 (named NPC 144, background 96, same 128px),
  24fps timeline holds, 64-colour GAME palette (~34/hero, ~24-34 NPC),
  1px dark outline, normal map (+spec where needed), ellipse runtime
  shadow, 1080p (1920x1080) internal/judging. Concept = reference only,
  redraw simplified; never trace/convert the concept image as sprite.
- QC: visual >=85 AND style >=85 = lock candidate; 70-84 usable for
  integration/device only; <70 redo. Maker never self-QC. Owner look
  verdict final both ways. Candidate != done (validator PASS + IQC
  PASS + integration + owner verdict). Temporal proof for motion.
  Specific measured defects + concrete fixes. Breaker max 3 rounds.
- Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2
  art/environment, no characters; Mue3 research/QC/acquisition.
- Money excluded (owner 2026-12-31): free/open/our-built only. Any
  step needing money = parked, free alternative or NOT RUN
  (blocked-money-excluded). No spend/publish/delete without owner.
- Superseded, do not judge by: 75+75 lock bar (raised to 85+85,
  owner 2026-12-31), Cainos/iso 64x32/48px, >=90 sendable,
  iso >=80, 640x360 judging, pixel filter, selout, mirrored dirs,
  150px/720p cast, Unity. History/variants kept, not authority.
  Authority: Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md,
  CHARACTER-PIPELINES.md, STUDIO-PIPELINES.md.

## Eclipsia contract
- GDScript only, Blazium 0.9.149 APIs verified against installed
  engine/addon version, never guessed from vanilla Godot docs.
- Variables/flags live in one store outside UI (flag service + save),
  dialogue reads/writes it; cutscene/test/save see same state.
  Every flag writer has a reader; every reader has a writer or
  declared default. Exactly two authored Ch1 rewards, no skill
  tree/points/grind leaking into dialogue rewards.
- Costs/effects on the choice transition (paid once), never on a
  revisitable node. Once-only vs sticky choices explicit.
- Line IDs from day one (localization-ready EN, EN+AR owner decision
  open); display text from string table, IDs in scripts.
- Talk animation tier exists for named NPCs (talk6 x8 dirs); dialogue
  UI readability/touch judged 1080p + POCO (NOT RUN until device).
- Validate before handoff: addon compile/import clean, graph walk
  every choice path scripted, missing target/dead end/unreachable/
  undeclared variable = FAIL, softlock/retry path per conversation,
  save/load round-trip flag test (gdUnit4), zero tests = FAIL.
  Maker != QC: independent-qc checks flag readers + reachability.
## Workflow
1. Inspect project: existing .dialogue files/addon version/flag
   service/save format; keep what exists, one addon at a time.
2. Author node contract: line (speaker+ID) / choices (condition,
   effect, target) / command to game code / end. Commands whitelisted
   to game functions; no arbitrary eval from data files.
3. Wire runner -> UI (advance/choices/close), input touch+keyboard,
   pause/world state during dialogue, resume cleanly.
4. Test: compile, path-walk, flag set/read, save/load, export.
## Parked alternatives (free, trigger-gated, not Ch1)
- Ink (MIT, inklecate installed): writer-first weave/gather, read
  counts as flags. Parked: needs GDScript runtime integration we
  don't have. Trigger: writer pain with .dialogue files. Reference
  detail preserved in references/ink-and-yarn.md (history).
- Yarn Spinner: node/commands, line IDs. Parked: Godot maturity
  below Dialogue Manager, Unity heritage irrelevant (Unity stopped).
- Dialogic 2 (MIT): heavier timeline/portrait; revisit only if
  portrait staging becomes locked need. Custom JSON runner
  (references/runner.md): only if addon proven insufficient on copy.
## Gotchas
Display strings instead of IDs; cost on revisitable node; undeclared
variable silently defaulting (declare all); dead-end node stalling
conversation; choice text duplicated; addon version syntax drift
(pin version, check changelog on upgrade); dialogue state not in
save (flag lost on load = Blocker); UI-only testing without flag
reader (choice that changes nothing = defect).
## Report
Addon+version · conversations/choices/flags counts · compile+path-
walk+save/load evidence · softlock check · NOT RUN named (POCO
touch/readability, owner listening/look) · PASS/FAIL/NOT RUN.
