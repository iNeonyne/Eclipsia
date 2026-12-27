# Agent orchestration — Neonyne does not control agents

## Contents
- [Rule](#rule)
- [Coordinator decides](#coordinator-decides)
- [Gates: only four](#gates-only-four)
- [Tickets and parallelism](#tickets-and-parallelism)
- [Status digest, no spam](#status-digest-no-spam)
- [Failure handling](#failure-handling)

## Local-first autonomous studio (new rules, commit 871c712)
Local checkout authoritative; GitHub archive mirror only. The milestone
mirror requires Neonyne's owner-go prompt each time (typing the exact
milestone id), the APK is optional (`--no-apk` for source/docs milestones),
an included APK's signing certificate must match the pinned release-cert
SHA-256 with debug certificates rejected, and a partial mirror must be
resumable; publish/send outside the archive (publishing the draft is a
separate explicit go), spend, destructive delete, canon/identity, and
resuming after explicit stop remain owner-gated. Coordinator owns
planning/teams/parallelism/integration with no per-ticket approval inside
approved roadmap/canon/budget; full discover→plan→challenge→build→test→
independent review→repair→integrate→improve→report cycle; makers never QC
own work; one integrator on a frozen revision. Safe defaults: capacity 16
(Muse pool maximum 64 incl. lead; escalate per task only when justified;
Workflows ≤1,000 calls, ≤16 active), 60 model steps, effort high,
proxy-only network, approval ON (`--disable-approval` explicit per-run
opt-in only, never default/autopilot). NOT RUN is never PASS. Substantial
work benchmarks ≥3 reference games (`../eclipsia_game_dev/reference-game-benchmarking.md`).
Optional daily autopilot is opt-in only (stop-flag check, lockfile shared
with interactive runs, no `Persistent=true` catch-up, one short daily
digest); do not install/run without Neonyne go.

Neonyne directs the game (what, publish/spend/delete/canon go/no-go; asset final is independent-QC-decided). The coordinator
(main agent) owns how agents are used. Never ask Neonyne how many
agents, which roles, or whether to parallelise — decide, briefly say
the plan in one line, and run it. "Use more agents" / "speed" from
Neonyne means raise parallelism within the caps below, not a request
to manage the team.

## Coordinator decides
- **Count by dependency graph, not by habit:** 1 agent for a single
  sequential ticket; 2–5 for independent tickets/files; up to ~12
  parallel writers only for wide independent sweeps (research, audits,
  asset batches with disjoint files), inside the capacity-16 default
  above once reviewers and the coordinator are counted. Beyond that
  coordination waste beats speed.
- **Roles per ticket:** implementer always; reviewer independent for
  anything non-trivial; security only when flagged (secrets, publish,
  downloads, licences); playtester for playable milestones; designer
  for roadmap/canon sync; gardener/improver in background batches,
  never blocking the critical path.
- **Specialist teams** (Neonyne, 2026-12-26; tables `SKILL.md` §7,
  detail `teams.md` + `art-team.md`, briefs `templates/roles.md`):
  Art (Descriptor→Concept→Makers→Consistency→QC→Integrator→Playtest),
  Code (Spec→Implementers→Reviewer→Integrator→Playtest),
  Level (Descriptor→Greybox→Playtest→Dressing→QC),
  Story (Canon check→Writer→Continuity→Integrator→Playtest),
  Audio (Descriptor→Concept→Composer+SFX→Consistency→QC→Integrator→Playtest; agents can't hear, Neonyne's ears decide),
  QA (Planner→Runner→Triager→Reviewer; never fixes own findings),
  Release (Builder→Security→Device→Publisher; explicit go to send),
  Improver (Scout→Ideator→Challenger→Prototyper→Handoff→Verifier;
  cross-cutting ideas/improvements for the other teams, background
  capacity, max 3 ranked proposals per cycle, owning team decides
  adoption — never blocks the critical path or implements in
  another team's domain).
  Maker never checks their own work; coordinator assigns teams/roles
  without asking Neonyne.
- **One integrator** merges, runs the Blazium headless truth ladder (incl. Autowork)
  (STATIC→AUTOTEST→IMPORTED→RUNTIME→BUILT→DEVICE, per
  `../blazium_android_game_builds/SKILL.md`; lower rung ≠ higher),
  resolves conflicts, owns the
  status digest. Parallel writers get disjoint files; overlapping
  code gets branches/worktrees or sequencing, decided by coordinator.
- **Decision quality:** use `agent-decision-protocol.md` for research, option comparison, evidence language and the independent reviewer's challenge checklist. The coordinator records why the selected approach is the smallest reversible change that meets acceptance.
- **Briefs are self-contained:** ticket, acceptance, files in/out,
  skills to read by name, evidence required, stop conditions.
  Subagents never inherit chat context — put facts in the brief.
- **Auto-merge skills:** per canonical rule in `SKILL.md` §0.

## Gates: only four
Stop and ask Neonyne only for:
1. **Verdict** — look/feel/story/design choice only he can judge
   (show concrete options/pictures prepared in advance).
2. **Publish/send** — GitHub *release*, APK send, store, outreach:
   explicit go each time, per channel/version. (Local-first: no routine
   fetch/push/PR; the milestone mirror to `iNeonyne/Eclipsia` runs only
   after Neonyne's owner-go prompt, APK optional via `--no-apk`, draft
   stays unpublished until a separate explicit publish go.)
3. **Spend** — paid tools/assets/services, plan-heavy waves beyond
   the agreed scope.
4. **Delete/scope** — deleting work, scrapping/changing locked
   canon or direction, resuming stopped building.
Everything else inside approved scope: decide and proceed. A "stop /
hold / don't build" from Neonyne overrides everything immediately.

## Tickets and parallelism
- Approved roadmap = approved tickets. Coordinator slices milestones
  into tickets (goal, acceptance, files, dependencies, evidence,
  rollback) without asking per ticket.
- Pipeline by default: start each ticket when its dependencies land;
  barrier (wait for all) only for dedupe, cross-comparison, counts,
  or frozen-set merges.
- Review up front to avoid fix cycles; iteration budget 3 rounds per
  ticket, then coordinator re-scopes/splits or brings Neonyne one
  clear choice — never silent loop-until-green.
- Scripted checks (tests, validators, internal evidence captures,
  status refresh; evidence captures are QC material — progress
  screenshots to Neonyne stay off unless he asks; NOT RUN is never PASS)
  over agent re-reading; no polling loops.

## Status digest, no spam
- One digest per milestone or when Neonyne asks, explained in plain
  words (what changed, why, what next), never a bare code or count:
  done / running (count + what) / stopped (exact resume state) /
  blocked (named blocker) / next / decisions needed (max 3, options
  prepared). Label version, local vs published, placeholder vs
  production, candidate vs final. Percentages carry their denominator
  (gate items pass/fail/blocked/not run), asset counts split by status
  and integrated vs on disk, and time estimates are ranges with basis.
- No per-agent progress pings. Blockers that need a gate decision are
  raised immediately with options; everything else waits for digest.
- STATE digest at top of roadmap doc 06 stays the durable record and
  is the board of record — lead briefs point to it (queues: Perf/
  Release/Docs owns Q-10 Blazium import compression, Q-11 residency,
  Q-12 resource/scene streaming, Q-14 save corpus); chat digest
  mirrors it, never contradicts it.

## Failure handling
- Failed agent/ticket: coordinator retries once with corrected brief,
  reassigns, or splits — Neonyne hears about it in the digest with
  what changed, not as a request to manage it.
- Quiet or stuck agent: check its last activity and what files it has
  actually changed before acting. Do not spawn a duplicate onto the
  same files while the first may still write; close or reassign it,
  audit any partial edits, then restart from that verified state.
- Unknown outcome of an irreversible action: stop, verify state,
  report plainly; never repeat blindly.
- Build/device/asset-licence blockers (Blazium needs no licence seat
  or activation — canon §33; a licence blocker is never a reason to
  return to a superseded engine): state exact blocker, what was
  proven, what is unproven, and the cheapest unblock option.

## Reference

- `SKILL.md` in this folder: ticket pipeline, roles, gates and presentation format. Open with `muse.read` before dispatching or reporting status.
- `teams.md` and `art-team.md` in this folder: specialist team pipelines. Open before dispatching a team ticket.
- `templates/roles.md` in this folder: paste-ready role briefs. Open when spawning role subagents.
