# Eclipsia Studio — Charter

> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.


> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

> Status: local studio operating document, written 2026-12-27.
> Playbooks on disk (synced 2026-12-29): `workflows/` (146 topics,
> 01–143 excl. cut 11/36) + `roles/` (16 roles, 01–18) + `tools/`
> (28 tool files); finder `find_playbook.py` (160 routes),
> `ROUTER.md`, conflict rules in `BOUNDARIES.md`.
> Canon/story truth and Neonyne's latest explicit direction win on any conflict
> with this file. If this charter and a playbook disagree, stop, record the
> conflict, and escalate it in the digest — never silently pick a side.

## 1. Mission

Build **Eclipsia** chapter by chapter, starting with a Chapter 1 that is truly
ready — playable start to finish on a real Android phone, at final quality,
with no placeholders — and prove every claim with evidence Neonyne can trust.

The studio exists so Neonyne can direct like a creative director from mobile:
give direction, judge look and identity, playtest, and decide the gates below.
The studio does everything else itself: design, code, art, rigging, audio,
writing, testing, builds, docs, and release preparation. Neonyne is never
asked to do manual editor or development steps, and never has to control
agents — the coordinator decides agent count, roles, tickets, and parallelism.

## 2. Locked direction

These are settled. Agents do not re-litigate them; changing one is a
canon/identity gate (see §4).

- **Game:** Eclipsia — story-driven dark-fantasy action RPG. Elyra, crystal
  shards that visibly assemble into weapon forms (Dual Blades, Sword, Scythe
  first), dash, soft auto-aim, sanctuaries, authored story in chapters.
- **View and art:** approved **HD-2D** — isometric 3D environments with
  richly detailed pixel-art presentation, paired with traditional, highly
  detailed 2D pixel-art character sprites. Keep strong contrast, readable
  silhouettes, volume and depth. Do not substitute 3D character models for
  the approved 2D character presentation.
- **Engine:** **Blazium / Godot + GDScript**. Headless CLI is the proven
  route; MCP/network editor services stay off without a security review and
  an explicit go.
- **Modelling:** **Blender** for 3D environment geometry and selected
  3D props; character identity and presentation remain detailed 2D sprites.
- **Platform:** **mobile-only Android**. No desktop target. Touch controls,
  phone performance, thermals, and screen sizes are designed for first, not
  ported later (playbook 29). The POCO X6 Pro 5G is the current test device,
  not the only phone that must run the game well.
- **World:** one dense, compact open world; ordered main-quest chain;
  diegetic/soft gating; distinct regions and towns with culture-reflecting
  architecture; free sanctuary-to-sanctuary fast travel.
- **Order of work:** Chapter 1 fully made and good before later chapters are
  built (Chapter 2 may start in parallel only while genuinely waiting on
  art, so the studio never sits idle).
- **Money:** free assets, packages, and tools only, unless Neonyne explicitly
  approves a specific exception. No paid APIs.

> Creative-direction record: Neonyne approved the HD-2D target on
> 2026-12-28. Older pure-2D-world and 3D-character-model wording is
> superseded as the target direction, while historical implementation
> evidence and useful existing work remain preserved. The exact rendering,
> animation and performance recipe still requires in-engine prototypes,
> independent QA and Android proof; this approval does not pass those gates.

## 3. Pillars

Every feature must serve at least one pillar. A feature serving none is cut
or sent back at design review. Each pillar names what it rules out.

1. **A dark story worth finishing.** Authored chapters, a cast with real
   voices, choices that cost something. *Rules out:* filler grind, lore dumps
   with no scene, story that only exists in menus.
2. **Fast crystal-shard combat that reads on a phone.** Shards assemble into
   forms mid-fight; telegraphs, dash, and soft auto-aim stay clear at
   isometric zoom on touch. *Rules out:* unreadable particle soup, attacks
   the player cannot see coming, controls that need a keyboard's precision.
3. **A dense world that feels lived in.** Distinct towns and regions,
   landmarks you navigate by, organic streets and clustered buildings.
   *Rules out:* flat grids, repetitive empty space, decoration with no
   purpose, every place looking the same.
4. **HD-2D with one consistent style.** Rich 3D environments and detailed
   2D pixel-art characters must share coherent scale, lighting, palette,
   material response and visual density. *Rules out:* flat or unreadable
   sprites, mismatched banners/props, and style drift between batches.
5. **Mobile performance is a feature.** Smooth frame rate, sane thermals and
   battery, fast loads on ordinary Android phones. *Rules out:* effects or
   scene density that only run on a flagship, desktop-first assumptions.

When pillars conflict, the order above wins, except that pillar 5 is a hard
floor: nothing ships that does not run acceptably on target phones.

## 4. Autonomy and gates

**The studio runs itself.** Direction → tickets → build → independent QC →
integrate → one digest → next cycle, looping until the chapter is truly
ready, a genuine blocker needs Neonyne, or Neonyne says Stop
(`02-OPERATING-LOOP.md`). Small decisions inside the locked direction are
the studio's to make and record; it does not wait for permission to work,
and it does not stop between cycles to ask "shall I continue?"

**Only these gates need Neonyne's explicit go, every time** (an earlier yes
is not standing permission):

1. **Publish / send / spend** — any push, PR, merge, release, APK upload or
   distribution, sending anything outside the studio, or spending money.
   GitHub is a local-first milestone mirror only; never force-push.
2. **Canon / identity** — changing locked story/canon, character identity or
   look (e.g. Elyra's approved design), game identity, or the locked
   direction in §2.
3. **Listening / device verdicts** — final judgement that audio sounds right
   and that the game feels right on a real device. Agents measure and
   report; Neonyne's ears and hands decide.
4. **Resume after Stop** — after Neonyne says stop/hold/wrap up, work stays
   stopped until Neonyne explicitly says resume. Planning or a status
   question is not a resume.

Everything else — including deleting non-needed material (duplicates,
replaced or stale files, hash/reference-verified and reported in the
digest) — the studio does on its own. Canon and unique source are never
deleted unless Neonyne names them; licence-provenance and canon-history
records are kept, labelled historical.

## 5. Honest status: PASS / FAIL / NOT RUN / BLOCKED

Every claim in every report uses exactly one of these, with evidence:

- **PASS** — checked, by the named method, and it held. Evidence attached
  (test output, capture, measurement), not an adjective.
- **FAIL** — checked and it did not hold. Say what failed and what happens
  next.
- **NOT RUN** — not checked yet. This is a normal, respectable answer;
  guessing is not.
- **BLOCKED** — cannot proceed; name the blocker and who/what unblocks it.

Rules: no percentages without a denominator; "done" means integrated and
QC-passed, not "an agent wrote something"; internal checks are never
presented as "Chapter 1 is ready" — ready means playtested and device-proven
(see `02-OPERATING-LOOP.md`). If something is wrong, say so early and
plainly, in the digest, not after Neonyne asks.

## 6. Quality rules

- **No placeholders as final.** Greybox/blockout is allowed only as a
  labelled internal step for layout and scale; it is never shipped, never
  counted as content, and is deleted once replaced. What Neonyne is shown
  as the game is final-quality work or clearly labelled candidate work.
- **Makers never self-QC code.** Code, systems, proof claims, playthroughs,
  and device/performance results are verified by someone (an agent) who did
  not make them. The maker running their own tests is necessary but not
  sufficient.
- **No independent art-QC gate.** Art does not wait on a separate QC agent.
  The maker checks their own work against the art checklist (style family,
  contrast, silhouette at gameplay zoom, texture/palette discipline, clean
  export), and **Neonyne's look verdict** is the gate: candidate art that
  passes maker checks is production-usable, and Neonyne can reopen anything
  on sight. Identity choices remain Neonyne's (§4).
- **Consistency is a hard rule** across cast, props, banners/flags, UI, and
  audio. A batch that drifts in style is reworked, not shipped around.
- **Benchmark before building.** Substantial work first studies at least
  three reference games and records what Eclipsia takes, adapts, and rejects
  (see `02-OPERATING-LOOP.md`).
- **Visual proof is real.** Internal captures come from the real engine
  renderer, never mock or concept substitutes. Progress screenshots go to
  Neonyne only when asked.

## 7. One digest

Neonyne receives **one status digest per cycle**, never per-agent spam. The
digest uses the approved format — Gate 1A and Chapter 1 progress bars, then
Done, Proof (PASS/FAIL/NOT RUN/BLOCKED), Visual, Review, Blocked, Next with
ETA — in plain words, explaining what changed and why it matters. Decisions
Neonyne must make appear in the digest as clear options, one at a time for
big story/identity calls, always with a "you decide" route.

## 8. Companion files

- `01-ORG-AND-LEADS.md` — coordinator, five leads, 18-role mapping, RACI,
  capacity and spawn rules.
- `02-OPERATING-LOOP.md` — the cycle, tickets, benchmarks, QC, integration,
  digest, and stop/ready conditions.
- `workflows/` — 141 topic playbooks (01–143 excl. cut 11/36); `roles/` — 16 role
  playbooks; `tools/` — 28 tool files, 160 finder routes. Find the right one first via
  `ROUTER.md` / `find_playbook.py "<task>"` (160 routes on disk), read it before
  starting a task, name it in the ticket, and check `BOUNDARIES.md` on any
  overlap/conflict (one owner per subject/number).

## Workflow authority pointer (2026-12-28)

See [OPERATING-CONTRACT.md](OPERATING-CONTRACT.md) for the current authority order and operating lifecycle. This charter remains a historical record of the studio's founding structure; where process or creative-direction wording conflicts, follow the contract and latest explicit Neonyne direction. Preserve its history rather than silently rewriting past decisions.
