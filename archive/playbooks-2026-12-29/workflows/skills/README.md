# Eclipsia Portable Skills — Index

> Extracted 2026-12-28 per `../129-studio-knowledge-handoffs-portable-skills.md`
> §5. All eight packs are **candidate** (v0.1.1): usable by their author
> lane, citable as candidate, **not routed as studio process** until
> adopted (129 §5.4). Playbooks remain the detailed authority.

## Index

| Skill | Trigger (one line) | Source playbook(s) | Owner |
|---|---|---|---|
| [sprite-cast](sprite-cast/SKILL.md) | Produce/validate a cast sprite batch against the HD-2D contract | `../121-hd2d-sprite-cast-contract.md` (+120 cleanup, 127 sheet route) | 121 maker |
| [art-review](art-review/SKILL.md) | Take an art candidate from maker-done to Neonyne verdict packet | `../126-art-agent-review-protocol.md` | role 05 |
| [weapon-layer](weapon-layer/SKILL.md) | Produce the separate Dual-dagger layer (Ch1 Dual + Dawnbrand; Sword/Scythe paused) | `../123-weapon-shard-layer-production.md` (+121 §5, 70 forms) | roles/04 + roles/08 |
| [sprite-sheet](sprite-sheet/SKILL.md) | Turn cleaned/authored frames into a validated shipping atlas | `../127-sprite-sheet-making-pixelorama.md` (+121 contract, 120 cleanup) | role 05 |
| [residency](residency/SKILL.md) | Measure/warm residency + shader-compile hitches for an area | `../113-memory-shader-compile-stutter.md` (+118 pooling, 20 streaming) | 113 maker |
| [handoff](handoff/SKILL.md) | Write the durable lane handoff file + propose manifest rows | `../129-studio-knowledge-handoffs-portable-skills.md` §2–§3 (+39, 74, 58 pointers) | 129 maker + integrator |
| [video-watch](video-watch/SKILL.md) | Turn video into timestamped frame/clip evidence + review report | `../130-video-watch.md` (+05, 25, 58, 112, 126 pointers) | 130 maker |
| [image-ledger](image-ledger/SKILL.md) | Record append-only provenance row per image generation/edit | `../131-image-reference-ledger.md` (+31, 120, 121, 126, 129 pointers) | art lane + integrator |

## Extraction rule (129 §5.1–§5.2)

Extract only what is **repeatable** (run ≥2×, or once at high
cost-of-error), **bounded** (clear trigger and done-state), and
**checkable** (evidence a stranger can verify). One-off heroics,
canon judgements, and taste calls do not extract — they stay
playbook + verdict. A skill is concise task-entry instructions that
**invoke** playbooks/tools; it never restates locks, canon, or
playbook bodies (copies are defects, BOUNDARIES rule 1). Packs carry
no secrets, credentials, or assets (text only, examples described
not embedded), no machine-local absolute paths, and no parameters
read from chat memory. A skill never overrides canon, Neonyne, the
operating contract, or safety; an external skill is untrusted until
read and vetted.

## Fresh-executor test (129 §5.4 — required before adoption)

1. **Fresh executor:** an agent with no author context runs the pack
   on a real or fixture task **from the pack alone** (44 §21A). Every
   question it has to ask is a pack defect — fix the pack, not the
   executor.
2. **Known-bad test:** at least one input the Checks must *reject*
   (bad hash, wrong cell size, missing verdict). A skill whose
   checks never fail has no checks.
3. **Independent QC:** reviewer ≠ author (PB-D14 for code/proof
   claims); verdict + evidence in a handoff (129 §2).
4. **Adoption** is an integrator/coordinator act: status
   `candidate → adopted`, sync finder/README/BOUNDARIES/roles in the
   same change, announce in digest. Until then: candidate only.
5. **Retirement:** mark `retired` with a pointer to the successor;
   never delete while cited (grep first).

None of the eight packs above has passed this test yet — all are
candidate v0.1.1, gates in their source playbooks NOT RUN (residency
audit 15/15 hard PASS cycle 20, but MS2 device leg + G6 NOT PASS,
see that pack). Do not cite a pack as process evidence beyond the
files themselves.

**Latest locks / done rule (pointer, BOUNDARIES + CURRENT cycle 20
win):** MC = idle 0 crystals, Dual daggers combat-only
(Sword/Scythe paused), no ear/chest core, blue spine core
back-only (D25), purple scarf kept, black gloves/gold trim, blue
allowed (PB-D2–D5); D27 no hard RAM cap, D28 no borders. Assets
only when 100% done (132 §9) — candidates are never finished
assets, strictly-final art 0, Elyra look/integration NOT RUN.
Pixel Snapper banned (PB-D13); Unfaker allowed.

## Sync rule

**The playbook wins on conflict.** If a skill and its source
playbook (or BOUNDARIES / operating contract / a newer Neonyne
decision) disagree, follow the playbook, flag the skill as stale in
the handoff, and fix the skill in the same change that updates the
playbook where possible. Every skill is **dated** (frontmatter
`date:` + changelog at the foot, 129 §5.3): patch = wording, minor =
new step/check, major = trigger/inputs/outputs changed. Tickets and
handoffs pin the version run ("ran sprite-cast v0.1.1") so a later
edit cannot retroactively change what a past verdict meant.

## Changelog

- 2026-12-28 — index created with five candidate packs (v0.1.0).
- 2026-12-28 — handoff, video-watch, image-ledger added (eight packs, all candidate v0.1.0).
- 2026-12-28 — v0.1.1 stale-sync all eight vs BOUNDARIES/CURRENT
  cycle 20 (MC locks, residency cycle-20, 100%-done rule).
