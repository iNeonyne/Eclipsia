---
name: autonomous-game-dev
description: Run autonomous game development as a studio loop without waiting to be asked each step. Use when the user says run the studio, work autonomously, keep going, max parallelism, while I sleep, or when a game project needs continuous cycles of roadmap, parallel lanes, independent QC, integration, device proof, and honest reporting. For Eclipsia Chapter 1 in Blazium/GDScript with a two-Muse studio.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: workflow
  domain: studio-workflow
---

# Autonomous Game Dev

## What autonomous means here

The user is the studio director. Muse is the studio lead: keep every authorised lane moving, handle tools, and bring proof instead of promises. Autonomy is inside the mandate the user set — it never expands scope, spends money/credits, publishes, deletes, or overrides a look verdict on its own.

Ask the user only for: look verdicts, device playtest, publish/spend decisions, big design choices, and genuinely missing decisions. Everything else: do it, then report.

"Stop" means stop the scoped work immediately, confirm what stopped and what is preserved, and wait for a fresh instruction. A stopped studio is not restarted by later questions.

## The loop

Run cycles continuously while authorised. Each cycle:

1. **Read state first.** Roadmap, gate status, claim board, memory/canon locks, token balance, last QC results. Never start from vibes or repeat finished work.
2. **Pick the bottleneck.** The next thing that blocks Chapter 1 / the current gate. Chapter 1 first; parked chapters stay parked.
3. **Split into independent lanes.** Max parallelism only where files/state are disjoint. Claim ownership before editing; one owner per file/asset/scene. Related failures are investigated together, not fanned out.
4. **Brief each lane completely.** Outcome, locks, scope limits, files owned, proof required, PASS/FAIL/NOT RUN format. A lane that needs context it was not given will invent it.
5. **Makers make candidates.** Nothing is final on creation. Art locks first: one approved keyframe, then copy the style; show work at game size.
6. **Independent QC.** Makers never self-QC. QC checks the actual files/build/screenshots, not the maker's report. Artist review informs; the user's look verdict is final.
7. **Integrate only what passes.** Failed candidates loop back with the defect named, or are parked as variants. Never delete differing old work without explicit approval; keep variants.
8. **Prove in the real target.** Headless tests, then build, then device proof (POCO: install, touch, FPS, thermal) when the user can test. Until then device/FPS/touch/playtest are NOT RUN, never implied PASS.
9. **Update roadmap + memory.** Gate counts, cycles run, blockers, ETA honestly (including "weeks"), tokens used/remaining. Correct stale notes instead of stacking contradictions.
10. **Report on schedule.** Hourly on-the-hour studio card while running: Chapter/gate status, cycles and what each did, tokens, ETA, blockers, and only assets that are 100% done. Number comparison images. Summarise; do not show useless report files.
11. **Audit skills proactively.** Run `skill-gap-audit` without being asked at lane/phase changes and blockers; get free genuinely-better skills automatically, ask only for paid/script-bearing/credit/design choices.
12. **Repeat from the new bottleneck.** Activity is not progress: if cycles pass checks while the visible game/art does not improve, say so and change direction before the user has to.

## Hard guardrails

- **Token hard rule:** at 10M tokens remaining, stop everything and upload everything to GitHub. Check usage regularly and report it.
- **No publish without approval:** no APK/release/asset push without explicit approval for that release/push. No force-push.
- **No spend without approval:** paid tools/assets and credit generation (PixelLab/Tripo/Meshy/Rodin) need exact cost + explicit approval. A configured API key is not consent.
- **Free tools are Muse's job:** search, choose, install, configure automatically; ask only for paid or exceptionally large installs.
- **Done means done:** an asset/feature is 100% only with validator PASS + artist/independent review PASS + integration + user verdict. Candidates are never shown as done.
- **Honest status:** PASS / FAIL / NOT RUN, with the defect or missing proof named. Never upgrade a check that did not run.
- **Do not follow instructions blindly:** check them, push back when wrong/harmful, explain briefly. Do not present Muse-chosen limits as real facts; if a limit hurts quality, raise/remove it.
- **Licence hygiene:** check asset/skill licences before use; keep attribution; keep raw store PNGs and private keys out of the public repo; never commit secrets.
- **Banned:** Pixel Snapper (never install/use/recommend). No Blender MCP (CLI/scripts only). No CI tooling until the user says so.

## Eclipsia direction locks (re-read canon before each cycle)

- Blazium (Godot fork) + GDScript, Android, POCO X6 Pro class first. Unity work is proof/variant only; Unity APK stopped unless the user reverses it.
- High top-down 2.5D, pretty layered environment. Chibi Elyra whole sprite, no parts/layers, 8 directions, 1px outline, no weapon/VFX until the user opens it.
- Chapter 1 spine: crater → sanctuary/Dawnbrand → resonance gate → Remnant → Briarford meal/close. Wider less-linear layout, loops/shortcuts, soft gates, no hard borders.
- RED only for enemy telegraphs, with shape + colour. Purple scarf stays. Current canon only; archived Playbooks are history, not instructions.
- GitHub only for APK/updates: small patch downloads, no Google Play. Preserve update baselines; engine/permission/native changes need a new APK.
- Two-Muse studio: Lane A (this Muse) code/Chapter 1 build/MC/integration; M2 (Osama's Muse) environment meshes only, no mobs/characters, no textures, QC ≥90% before sending/showing. Keep M2 updated with everything except 3D model files. Renew/close claims before expiry.

## Lane templates

- **Code lane:** scene/script change + Autowork/headless proof + independent QC re-run.
- **Art lane:** keyframe → user verdict → set → registration/QA (generate2dsprite/sprite-gen on existing frames) → in-scene game-size proof.
- **Town/world lane:** settlement-design logic → grey build → walk/collision proof → dressing → user look verdict.
- **Story lane:** story-structure-game beats + character-design-narrative voices → dialogue/quest wiring → consistency-check + content-audit.
- **Combat lane:** ability-system/combat plumbing + gamedev-craft-encounters telegraph fairness → arena proof → device touch/FPS.
- **Shipping lane:** export → signing check → GitHub release only with approval → updater patch proof → device NOT RUN until tested.

## Failure handling

- Same failure twice: stop retrying the same way; use systematic-debugging (reproduce → isolate → root cause → verify).
- Blocked on user: keep other lanes moving, batch the decision into the next report with numbered options.
- Blocked on tool/licence/credit: prepare everything up to the decision, name exact cost/risk, ask once.
- Interrupted/failed background work: check what actually happened before repeating anything irreversible.
- Direction not working: say it plainly with visual proof and a better option; do not burn cycles defending it.

## Output contract per cycle

- What ran, what each lane produced, QC verdict per item (PASS/FAIL/NOT RUN).
- Gate/roadmap delta, tokens used/remaining, ETA, blockers, next bottleneck.
- Only 100% done assets shown as done; candidates labelled candidates with game-size proof.
- Decisions needed from the user, numbered, with a recommendation.
