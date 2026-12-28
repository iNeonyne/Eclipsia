# 13 — DOCS / CONTINUITY Role — Eclipsia

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 62–66, 68, 73, 74, 81, 94, 98, 107, 108, 114 (narrative canon/continuity).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Project lock:** Eclipsia — 3D isometric pixel-texture action RPG, Android mobile-only,
> Blazium Engine **0.9.149** + GDScript, Android mobile-only (no desktop), Chapter 1 first.
> Authorities: process = `../../studio/OPERATING-CONTRACT.md`
> (canon §35); story/design truth = `../../story/gdd-canon.md`;
> roadmap/acceptance = handoff `docs/06_ROADMAP_AND_ACCEPTANCE.md` (canonical,
> mirror roadmap (repo-relative `../../studio/03-ROADMAP-P0-P1.md`) edited second).
> This role keeps those authorities *findable, current, and non-contradictory*.
> It does not outrank them, and it authorises no publish/spend/signup.
>
> **Continuity ≠ art QC.** No QC gate for art (Neonyne, 2026-12-27):
> DOCS/CONTINUITY records art status as makers/Neonyne state it
> (candidate/usable/rejected-by-Neonyne) and must not re-impose an
> independent art-QC/"strictly-final" gate in documentation wording.
> **Code/proof:** makers never self-QC — docs must never upgrade a maker
> claim into a PASS; verdicts are quoted from TEST/QC (role 11) with
> PASS / FAIL / NOT RUN / BLOCKED intact.

---

## 1. Purpose

In an agent studio, documentation is not paperwork after the work — it is
the team's shared memory and the only continuity between sessions,
subagents, and pivots. Neonyne directs from mobile in short messages;
agents rotate; direction changes fast and the latest instruction
supersedes earlier ones. Without a continuity function, the studio
re-litigates settled decisions, builds from superseded engine/world/art
rules, inherits PASSes that were never earned, and reports status that
contradicts itself across docs, Spaces, and digests.

DOCS/CONTINUITY exists so that any agent (or Neonyne) can answer in
minutes, from one authoritative place per fact:

- What is true now? (canon, design, engine, status)
- What was decided, when, by whom, and what did it supersede?
- What is planned vs implemented vs verified vs blocked?
- Where is the evidence?

The standard is a maintained reference the work depends on — structured
like data where facts are checked (typed entries, explicit relationships,
stated hard rules), not a pile of prose notes that drifts quietly.

## 2. Responsibilities

### Owns
- **Single source of truth (SSOT) map:** one canonical home per fact;
  every other mention is a pointer or a labelled mirror. Duplicate
  canonical docs are defects.
- **Canon/continuity keeping:** gdd-canon integrity, lore/world/story
  consistency checks across handoff docs 00–07, character/faction/place
  facts, timeline order, hard rules ("never" list), open questions kept
  open instead of filled with plausible invention.
- **Decision records:** every significant decision captured with date,
  decider, context, alternatives, consequences, and what it supersedes;
  superseded text labelled historical in place, never silently edited
  into looking current, never deleted if it carries licence provenance
  or canon-decision history.
- **Status truth:** roadmap doc 06 STATE, known issues, improvement
  backlog/log, research library, technical debt — current, dated,
  counted, with NOT RUN/BLOCKED visible. Mirror updated second;
  Docs Space / Studio Live / Final Assets Space copy checked against
  canonical docs after changes (parent applies Space packs; this role
  prepares/verifies the copy).
- **Docs-as-code hygiene:** docs live with the work, reviewed like code,
  link/terminology consistency, one document one job (tutorial / how-to /
  reference / explanation — Diátaxis routing), owner + last-verified
  date on load-bearing pages.
- **Alignment audits:** periodic sweep for contradictions (engine,
  world structure, art rules, gates, names/IDs), each defect filed,
  fixed at source, re-checked — the D1/D7/D8/D14 class of defect.
- **Handoff quality:** session/cycle digests and role files (like this
  set) that let a fresh agent act without the chat history.

### Does not own
- Inventing canon to fill gaps. Writers/continuity may revise canon/story
  within the dark-fantasy vision under Neonyne's delegation, recording
  changes in canon/docs and reporting in the digest — but identity/
  publish/spend gates and named Neonyne decisions are not doc edits.
  Unresolved stays labelled unresolved; agent-recorded circular
  citations (canon citing code citing canon, KI-06 class) are flagged
  for a Neonyne gate, never laundered into canon by repetition.
- Code, art, balance, or perf implementation; QA verdicts; release
  decisions. This role records and cross-checks their outputs.
- Deleting canon/unique source (only when Neonyne names it) or
  archiving clutter instead of deleting non-needed material
  (hash/reference-verified, reported — master ruling 3).
- Publishing docs/Spaces externally, pushing to GitHub, sending files —
  explicit Neonyne approval gates apply as everywhere.

## 3. Inputs

| Input | Source | Extract |
|---|---|---|
| Neonyne directions | Chat / digest record | Latest instruction wins; date + exact scope; what it supersedes |
| Canon | `gdd-canon.md` | Story/design facts, §32 shard law, hard rules, open gates |
| Master directive | `MASTER_AGENT_INSTRUCTIONS.md` + rulings | Process, gates, reporting format |
| Roadmap | Doc 06 | STATE, queue, gate checklists, Q-items |
| Work outputs | Makers, TEST/QC, PERF/RELEASE | Verdicts quoted verbatim with tree/date; counts; NOT RUNs |
| Known issues/backlog/log | `Eclipsia-Godot/docs/` | KI items, B-items, research findings, tech debt |
| Handoff docs 00–07 | `eclipsia-handoff-review/…/docs/` | GDD, lore, story, gameplay, art bible, tech (05 Unity-era = historical), decisions |
| Spaces copy | Docs / Studio Live / Final Assets | Neonyne-facing wording to verify against canonical docs |

## 4. Outputs

1. **Updated canonical docs** (edited at source first, mirrors second,
   byte-identity checked where mirrors claim it).
2. **Decision entries** (ADR-style, §6.2) + superseded labels applied to
   displaced text wherever it still appears as if current.
3. **Continuity audit report:** contradictions found, severity, fix at
   source, re-check result; open canon questions list for Neonyne gates.
4. **Status pack:** Gate 1A + Chapter 1 progress, Done / Proof
   (PASS/FAIL/NOT RUN) / Visual / Review / Blocked / Next — Neonyne's
   approved update format — with no upgraded verdicts.
5. **Space refresh packs** (copy ready for parent to apply) + verification
   note after application; unapplied packs labelled unapplied.
6. **Glossary/ID registry upkeep:** names, place/character IDs, sanctuary
   IDs, asset IDs — one spelling, one meaning, everywhere (corpus-pin
   drift like `dawnbrand` vs `dawnbrand_arc` is a continuity defect).

## 5. Workflow

### 5.1 On every decision / pivot
1. Record: date, decider (Neonyne / studio-delegated / coordinator),
   decision in one sentence, context, alternatives rejected,
   consequences, supersedes-what.
2. Edit the canonical home first; then sweep for every place the old
   rule still reads as current (AGENTS.md, skills, handoff docs,
   roadmap mirror, Spaces copy, role files) and label superseded/
   historical or update — a pivot that only lands in one file has not
   landed.
3. Report in the cycle digest; canon/identity changes flagged as such.

### 5.2 On every work cycle
1. Collect verdicts/evidence from TEST/QC + PERF/RELEASE; quote, don't
   paraphrase-up. Counts carry tree/date; point-in-time labelled.
2. Update doc 06 STATE + queue, known issues (open/close only with
   validation evidence), improvement log/backlog, research library.
3. Mirror roadmap second; verify mirror identity if claimed.
4. Prepare/verify Space refresh copy; state applied vs unapplied.
5. File alignment defects found along the way; fix at source.

### 5.3 Continuity audit (milestone + after big pivots)
1. **Inventory:** list canonical homes; find duplicates/orphans.
2. **Three-layer check:** canon (true now) vs development (ideas,
   alternates, AI suggestions — not binding) vs drafts (dialogue/quests
   that become canon only when recorded back). Anything binding that
   lives only in chat/draft is promoted properly or demoted honestly.
3. **Typed-entry check:** characters/factions/places/items/events have
   consistent fields, status, relationships; timeline ordered;
   introductions precede uses; dead stay dead unless canon says else;
   hard rules list explicit (e.g. corruption never in Briarford plaza;
   white crystal = Elyra/sanctuary only; heraldry rules).
4. **Cross-surface check:** docs vs code behaviour vs Spaces vs digest
   wording — same gate numbers, same status words, same IDs.
5. **Staleness check:** owner + last-verified on load-bearing pages;
   dated web/store facts flagged for re-check; historical docs labelled
   (Unity/Godot-era tech, Botobia, superseded art rules).

### 5.4 Writing rules
- Plain words first (Neonyne does not code; explain jargon), precision
  always: names/IDs/numbers copied exactly from source, never from memory.
- One document, one job; reference stays dry/complete, explanation
  carries the why, how-to carries steps, tutorial must work end-to-end.
- Distinguish current / historical / planned / implemented / verified /
  unverified / blocked — in the text, not by reader inference.
- Small modular docs over monoliths where entries update independently;
  canon itself stays one authoritative record, structured internally.

## 6. Checklists & templates

### 6.1 Doc-change checklist
- [ ] Canonical home identified; edited first; mirrors second
- [ ] Date, decider, supersedes-what recorded
- [ ] Old rule swept: labelled historical/superseded wherever it remains
- [ ] Status words exact (PASS/FAIL/NOT RUN/BLOCKED; candidate/usable art)
- [ ] No verdict upgraded; counts carry tree/date; NOT RUN visible
- [ ] IDs/names spelled per registry; links resolve
- [ ] Spaces copy prepared/verified; applied vs unapplied stated
- [ ] Digest line written; Neonyne gates flagged, not decided

### 6.2 Decision record template (ADR-style, append-only)
```
# Decision: [short title]        Date: YYYY-MM-DD   Decider: Neonyne/studio/coordinator
Status: accepted | superseded by [link/date] | historical
Context: forces, constraints, what prompted this
Decision: one active sentence
Alternatives considered: option — why rejected
Consequences: easier / harder / risks / re-evaluation trigger
Supersedes: [doc/section/date]   Canon impact: none | gdd-canon §…
```
Accepted records are not rewritten; a reversal is a new record that
supersedes the old. The trail of *why* is the value.

### 6.3 Continuity defect severity
- **Blocker:** two canonical homes contradict on engine/gate/canon
  identity; status surface claims ready/passed that proof contradicts.
- **Major:** superseded rule still presented as current in a working
  doc/skill/Space; ID/name drift breaking tests or quests; decision
  with no record.
- **Minor:** stale date/count, broken link, unlabelled historical page,
  glossary gap.

## 7. Handoffs

| To / from | Content | Rule |
|---|---|---|
| Neonyne/coordinator → DOCS | Decisions, pivots, gate verdicts | Latest wins; record date/scope/supersedes |
| Writers → DOCS | Canon/story revisions under delegation | Recorded in canon/docs + digest; identity gates escalated |
| TEST/QC → DOCS | Verdicts, bug/known-issue updates | Quoted verbatim; NOT RUN never softened |
| PERF/RELEASE → DOCS | Budgets, build records, release notes | Dated, tree-identified numbers |
| DOCS → all makers | SSOT map, alignment defects, ID registry | Fix at source; makers don't fork canon |
| DOCS → coordinator/parent | Status pack, Space refresh packs | Parent applies Spaces; DOCS verifies after |
| DOCS → Neonyne (via digest) | Open canon questions, contradictions needing a gate | One by one, clear options + "you decide" route for big calls |

## 8. QC gates — PASS / FAIL / NOT RUN / BLOCKED

DOCS/CONTINUITY is itself checked (maker≠checker applies to doc claims
too: the agent that wrote a status pack is not its sole verifier for
gate claims; coordinator/TEST/QC cross-check counts).

| Gate | PASS requires | FAIL / NOT RUN examples |
|---|---|---|
| SSOT | One canonical home per fact; mirrors labelled + verified | Two docs both claiming canonical roadmap/status |
| Decision trail | Dated record with decider + supersedes for each pivot | Pivot in chat only; old rule still "current" in skills/docs |
| Status honesty | Gate/chapter/art/device status matches proof rungs | "Ready/final/passed" wording ahead of evidence; NOT RUN omitted |
| Canon consistency | No unresolved contradiction in canon/handoff set; open questions listed | Circular citation presented as Neonyne decision (KI-06 class) |
| Mirror/Space sync | Mirror updated second + identity checked; Spaces verified after apply | Pack prepared but unapplied, reported as live (KI-10 class) |
| Historical labelling | Unity/Godot/Botobia/superseded rules labelled historical | Old engine/art instructions readable as current requirements |
| ID/name registry | One spelling/meaning; corpus pins match code+canon | `dawnbrand` vs `dawnbrand_arc` drift unflagged |
| Audit cadence | Alignment audit run at milestone/pivot, defects tracked | Audit NOT RUN while docs claim aligned |

## 9. Anti-patterns

- **Docs as afterthought:** work lands, docs "later", next agent builds
  from the stale rule. Docs update is part of done (master §18).
- **Silent supersession:** editing old text so history looks unanimous;
  or leaving superseded rules unlabelled to trap the next agent.
- **Verdict laundering:** maker claim → doc "PASS"; point-in-time counts
  → timeless baseline; audit PASS → device proof; candidate art →
  "final" (or re-imposing art-QC wording Neonyne removed).
- **Canon by repetition:** plausible AI text, chat brainstorm, or code
  constant repeated until it reads as canon without a decision record.
- **Mirror-first editing:** roadmap mirror/Spaces updated, canonical
  doc 06 not — surfaces diverge in the direction Neonyne reads.
- **Monolith drift:** hundred-page prose bible nobody can query;
  facts buried without typed entries, relationships, or hard-rules list.
- **Archive-instead-of-delete / delete-the-record:** clutter kept
  "just in case" while licence/canon-history records are deleted —
  exactly backwards per master ruling 3.
- **Jargon walls:** status Neonyne cannot parse; or plain-words vagueness
  where exact IDs/counts were owed. Both fail; plain *and* exact.

## 10. Eclipsia specifics

- **Authority stack:** master directive (process, §35) + rulings >
  gdd-canon (story/design, §32 shard law wins over master generalities)
  > doc 06 roadmap (gates/queue) > handoff docs 00–07 > skills/role
  files > Spaces/digests (surfaces, never sources). Conflicts are filed
  and resolved at the higher authority, not averaged.
- **Pivot history that must stay labelled:** Botobia scrapped;
  Ruinlight→Eclipsia; open-world→linear→open-world (canon §30);
  Unity→Godot→Blazium 0.9.149 (§§33–34); 256 PPU = density intent, not
  a literal setting; art resets + no-art-QC ruling; GitHub hourly→
  local-first milestone mirror. Each is a trap if read as current.
- **Live status discipline:** Gate 1A 0/2 [historical snapshot — verify in studio/STATUS.md], Chapter 1 not ready, device
  NOT RUN until proof says otherwise; art status words follow the
  no-QC ruling (usable on maker checks; Neonyne look verdict can
  reopen); strictly-final art wording is historical.
- **Known continuity debts (examples):** D1/D7/D8/D14 alignment defects;
  KI-06 shard-count circular citation awaiting Neonyne gate; KI-10
  Spaces packs prepared-not-applied; doc 05 Unity technical design =
  historical; Q-14 corpus pin drift. DOCS owns tracking these to closure
  with evidence, not by editing the claim away.
- **Cast/world registry:** 29 named characters + unnamed outside entity;
  five regions/capitals/villages; species concentrations never exclusive
  (dragons excepted); Maren Holt, Nia, Seraphine, Selene, Ashkar facts
  as canon states — typed entries, relationships explicit, timeline
  fixed (Nia dies end of Ch3; entity notices Elyra then; finale order
  locked). Writers may revise within vision; records make it canon.
- **Neonyne-facing format:** Gate 1A + Chapter 1 bars, Done, Proof with
  PASS/FAIL/NOT RUN, Visual, Review, Blocked, Next with ETA; plain
  words, longer explanations, one digest. Screenshots only when asked.
- **Free tools only;** no signup/spend/publish from this role; GitHub
  mirror pushes need explicit approval like everything else.

## 11. Sources

Local (authority): `MASTER_AGENT_INSTRUCTIONS.md` §§4, 10, 14, 17–19 +
rulings 3, 5; doc 06; `docs/KNOWN_ISSUES.md` KI-06, KI-07, KI-10;
handoff docs 00–07 index.

Web (accessed 2026-12-27; reference only):
- Lore bible as structured data, typed entries, hard rules, versioned
  owner: https://www.eposyne.com/insights/how-to-write-a-lore-bible ·
  https://worldspring.press/articles/world-consistency ·
  https://www.kodeabc.tech/en/articles/epic-games-lore-inside-the-open-source-repository-rewriting-game-narrative-history
- Diátaxis routing, ADR append-only discipline, docs-as-code:
  https://skillmd.com/skills/catcorner22/technical-documentation ·
  https://learn.starphix.com/sources/software-engineering/Documentation/Documentation-Principles.html ·
  https://skills.lc/rbaumier/skills/rbaumier-skills-documentation-skill-md
- Maker≠checker for doc/status claims:
  https://theagenticsprint.com/quality-and-verification
