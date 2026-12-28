# 36 — Community & Feedback Playbook (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.

> Status: Proposal playbook. Not a marketing plan.
> Scope: playtester recruitment/management, feedback intake/triage,
> Discord/social basics, patch notes, spoiler/leak handling,
> moderation/safety, closed-test community.
> Out of scope (explicitly skipped): monetization, localization,
> accessibility, marketing campaigns, paid promotion, influencer outreach.
> Engine/context: Eclipsia, story dark-fantasy action RPG, 3D isometric,
> pixel-texture, mobile-only Android, Blazium 0.9.149 / Godot.
> Local-first. GitHub `iNeonyne/Eclipsia` is milestone archive mirror only.

## 0. Hard gates — read first
These override every workflow below. If a step conflicts, stop.

1. **Neonyne approval gate.** Every push / PR / merge / release / APK /
   distribution needs explicit Neonyne approval. Never force-push.
   No routine fetch/push. A community build is distribution.
2. **No signup / spend / publish without go.** Creating a Discord server,
   a Play Console account/track, a form service, a social account, or
   inviting external testers is publish/signup — needs explicit go.
3. **Free tools only** unless Neonyne approves an exception.
   CC0 / licence-check any third-party asset, bot, template, or text.
4. **MCP / network editor services off** without security review + go.
   Community tooling must not open the editor/project to the network.
5. **Canon / unique source never deleted** unless Neonyne names it.
   Delete only non-needed material, hash/reference-verified, reported.
   Feedback records that are the only copy of a decision are unique source.
6. **No marketing campaign.** This file is for a small, honest test
   community and clear communication, not growth hacking, hype cycles,
   fake engagement, bought testers, or review manipulation.
7. **Privacy by default.** Collect the minimum tester data, for a stated
   purpose, with consent, and delete it when the purpose ends.
   See `38-security-privacy.md`.
8. **Makers never self-QC final status.** Community enthusiasm is not QC.
   Independent QC decides PASS/FAIL; see §11.

### How to read sourced vs proposal
- **[Sourced]** = claim backed by a cited source in §14. Check the date;
  platform rules change, re-verify before acting.
- **[Proposal]** = our recommended way to apply it here.
  It is not canon and not Neonyne-approved until Neonyne says so.
- **[Gate]** = needs Neonyne explicit go before execution.

---

## 1. Purpose
### 1.1 Why a community playbook for a pre-release game
[Proposal] Eclipsia is story-heavy, combat-feel-heavy, and
mobile-only. Internal agents cannot fully judge:

- whether touch controls feel fair on varied Android phones;
- whether Chapter 1 pacing, dialogue, and difficulty land for a human
  who did not write them;
- whether performance/heat/battery are acceptable on mid/low devices;
- where players get lost, soft-locked, or bored in an open world;
- whether a build installs, updates, and preserves saves in the wild.

A small, well-run tester community answers those questions earlier and
cheaper than guessing. A badly run one leaks story, burns goodwill,
creates moderation debt, and produces noisy, unusable feedback.

### 1.2 What success looks like
- A known, consented pool of testers covering device tiers.
- Every report traceable to build, device, chapter/area, and steps.
- Feedback triaged into fix / design-change / wontfix with reasons.
- Patch notes a tester can understand in two minutes.
- Spoilers contained; leaks handled calmly without Streisand effect.
- No tester data kept longer than needed; no one harassed or doxxed.
- Closed-test requirements met honestly, with real engagement.

### 1.3 What this playbook is not
- Not a launch/marketing plan, content calendar for growth, or ads plan.
- Not a promise of release dates, features, or platforms.
- Not a support SLA. Set expectations: small team, best-effort.
- Not a substitute for internal QA (`27-qa-playtest.md` if present)
  or independent QC.

---

## 2. Principles
1. **Small and real beats large and noisy.** [Proposal]
   12–30 engaged testers beat 500 silent installs for Chapter 1.
2. **Consent and clarity first.** Testers know what build they get,
   what data is collected, spoiler level, and how to leave.
3. **One intake, one truth.** All feedback lands in one triage queue,
   even if it arrives via Discord, form, or DM. No shadow lists.
4. **Reproducibility over volume.** One report with build + device +
   steps + video beats fifty "it's laggy / hard" messages.
5. **Separate bug, balance, taste, and story.** Different owners,
   different evidence bars, different response times.
6. **Close the loop.** Tell testers what changed because of them,
   and what was declined and why. Silence kills participation.
7. **Spoiler respect is product respect.** Story is core value;
   protect first-time experience for testers and future players.
8. **Moderate behaviour, not criticism.** Harsh critique of the game
   is allowed; harassment of people is not.
9. **Never buy or fake engagement.** [Sourced context §5] Closed-test
   rules require real opted-in testers; fake testers risk account and
   trust. Do not use tester-selling services.
10. **Document decisions, not people.** Keep the finding and fix;
    minimise personal data attached to it.
11. **Agents draft, humans approve outward posts.** [Gate] Any public
    post, invite, or patch-note release needs Neonyne go.
12. **Assume screenshots leave.** Anything shown to testers may be
    shared. Design builds/channels accordingly; do not rely on secrecy
    alone for major story beats.

---

## 3. Audience segments (proposal)
| Segment | Who | Access | Purpose | Risk |
|---|---|---|---|---|
| Internal | Neonyne + agents | Full builds, canon | Direction, QC | Tunnel vision |
| Trusted playtesters | Known volunteers, NDA-lite agreement | Closed builds, spoiler channels | Deep chapter/combat feedback | Leak, burnout |
| Closed-test pool | Opted-in Play testers | Closed track build | Install/device/retention, Play requirement | Low engagement |
| Public followers | Anyone | Public posts only | Patch notes, devlogs if approved | Spoiler demand, hype |
| Lapsed testers | Left/inactive | None (revoked) | — | Stale access if not removed |

[Proposal] Keep segments separate in permissions. A public
follower must never inherit tester channels by accident. Review
membership at every milestone and when someone leaves.

### Device / experience coverage matrix
Recruit for coverage, not just enthusiasm:

- [ ] Low / mid / high Android tiers; at least one low-RAM device.
- [ ] Small and large screens; different aspect ratios / notches.
- [ ] Touch-only players; no controller assumption (mobile-only).
- [ ] Action-RPG veterans and story-first / casual players.
- [ ] Players new to Eclipsia lore (cold onboarding test).
- [ ] At least one tester who will report accessibility-adjacent
      friction (readability, tap targets) — note: full accessibility
      programme is out of scope here, do not promise it.
- [ ] Different network conditions: offline play must be tested.

Record device model / Android version / RAM only with consent and
only for test coverage. Do not collect IMEI, phone number, or precise
location — ever, for community purposes.

---

## 4. Playtester recruitment
### 4.1 Before recruiting — readiness checklist
- [ ] Build installs cleanly on a fresh device; save/load works.
- [ ] Known-issues list written; game-breaking bugs disclosed.
- [ ] Feedback form/channel ready (§6); triage owner named.
- [ ] Tester agreement / expectations text ready (§4.3).
- [ ] Spoiler level of the build stated (e.g. "full Chapter 1 story").
- [ ] Data collected stated; retention/deletion stated.
- [ ] Exit path: how to opt out, uninstall, request data deletion.
- [ ] [Gate] Neonyne approves build, audience size, and invite text.
- [ ] [Gate] Distribution route approved (Play closed track vs direct
      APK). Direct APK sharing is distribution — explicit go required.

If any box is unchecked, recruitment is BLOCKED, not "mostly ready".

### 4.2 Where to recruit (no marketing campaign)
[Proposal] In order of trust:

1. People Neonyne already knows and trusts.
2. Small, relevant communities where self-promotion rules allow it,
   with moderator permission first. Read rules; ask mods.
3. Existing followers who opted in to tester calls.
4. Play closed-test pool built from the above.

Anti-patterns: mass DM spam, posting in unrelated servers, buying
testers/installs/reviews, promising rewards you cannot deliver,
recruiting minors without appropriate safeguards/consent process.
Discord users must be 13+ per its terms as summarised in its server
rules guidance [Sourced]. Set Eclipsia's own age floor as an open
decision (§13) — do not assume.

### 4.3 Tester expectations text (template)
> Eclipsia closed playtest — please read before opting in.
> - Build: [version, chapter scope, spoiler level, known issues link]
> - Time ask: [e.g. 2 sessions of 30–45 min within 14 days]
> - Feedback ask: [form link]; bugs need steps + device + build.
> - Spoilers: do not share story screenshots/video outside tester
>   channels until [date / public release]. Bug screenshots are fine
>   inside tester channels.
> - Data: we collect [form answers, device model/Android version,
>   crash logs if you send them] to fix the game. We delete tester
>   contact details [when]. Contact [X] to opt out / delete.
> - No payment / no guarantee of release date or credit. Credit
>   policy: [state honestly or omit — do not improvise].
> - Be kind: critique the game freely; no harassment, hate, doxxing.
> - Leaving: opt out any time via [link]; no penalty.

[Proposal] Keep it one screen. If testers will not read it,
it is too long. Store the agreed version with date; changes need
re-consent for existing testers if data/spoiler terms change.

### 4.4 Screening (lightweight)
Ask only what changes a decision:

- Android device model + version (coverage).
- Can you stay opted in for the test window? (closed-test continuity)
- Spoiler comfort: full story / gameplay-only build preference.
- Prior action-RPG experience (balance interpretation).
- Contact route for build notices (consented).

Do not ask for real name, address, ID, or social passwords. Ever.
Reject politely when coverage is full; keep a waitlist only with consent.

### 4.5 Onboarding workflow
1. Invite with expectations text; tester explicitly opts in.
2. Grant least-privilege role (tester channel only, not staff/canon).
3. Pin: build link/track, known issues, feedback form, spoiler rules.
4. First task: install, launch, complete tutorial/opening, report
   device + any blocker within 48h. This catches install failures early.
5. Confirm opt-in status for Play closed track (invited ≠ opted in).
6. Thank them; state next check-in date. No daily nagging.

---

## 5. Closed-test community (Google Play)

### 5.1 Sourced rule — verify before relying

[Sourced] Google Play requires personal developer accounts created
after 13 Nov 2023 to run a closed test with at least 12 testers opted
in continuously for at least 14 days before applying for production
access. Testers who opt out before 14 days do not count; re-opting in
restarts their consecutive period. At application, at least 12 must
still be opted in and have been so for the preceding 14 days.

Source: Play Console Help, "App testing requirements for new personal
developer accounts" (§14). Re-check at planning time — numbers changed
before (20 → 12) and may change again. Whether Eclipsia's account is
personal/organisation and its creation date is an open decision (§13);
do not assume the rule does or does not apply.

### 5.2 Eclipsia application

- [Proposal] Recruit 18–25 for a 12-tester requirement to
  survive dropouts without restarting the clock for everyone.
- Start the 14-day clock only when the build is stable enough that
  testers will actually engage; Google's production application asks
  about tester engagement/feedback, so silent opt-ins are weak evidence.
- Tell testers plainly: "Please stay opted in for 14 continuous days
  even if you finish early; opting out resets your count."
- Schedule two engagement beats: Day 1–2 install/opening, Day 7–10
  mid-chapter/combat, Day 13–14 wrap-up form. Keep asks small.
- Track opt-in continuity in a private sheet: tester alias, opt-in
  date, build, last feedback date. No personal data beyond need.
- Internal-track testers may not count as closed testers and may need
  to opt out of internal before joining closed — verify in Play Console
  Help at setup time; do not guess.
- [Gate] Creating the Play app/track, uploading AAB/APK, and inviting
  testers each need Neonyne go. No agent uploads on standing approval.

### 5.3 Closed-test QC gate

| Check | PASS | FAIL | NOT RUN / BLOCKED |
|---|---|---|---|
| ≥12 opted in continuously 14d | Console evidence + log | <12 or gaps | Track not created = NOT RUN |
| Real engagement | Feedback from majority | Opt-ins only, no play | No build approved = BLOCKED |
| Build identity | Version/hash recorded | Unknown build tested | — |
| Data safety / privacy | Form matches build (§38) | Mismatch | Form not done = BLOCKED for closed track* |

*Data safety form is required for closed/open/production tracks,
even if no data collected [Sourced, §14]. Internal-only is exempt.

---

## 6. Feedback intake

### 6.1 Channels

[Proposal] One primary form + one discussion channel.

- **Form** (structured): bugs, balance, story, performance.
  Free tool only; check where responses are stored, who can access,
  export/delete capability, and licence/privacy terms before use. [Gate]
- **Discord tester channel**: discussion, screenshots, quick questions.
  Not the system of record — triage owner copies findings to queue.
- **DMs**: for sensitive reports (harassment, personal data, leak).
  Redirect ordinary bugs to form so they are not lost.

Do not run intake across five platforms. Each extra channel is a
place feedback dies unread and personal data lingers.

### 6.2 Report template (bug)

```
Build/version:        Device / Android:
Chapter / area:       Character level / form:
What happened:
Steps to reproduce: 1. 2. 3.
Expected vs actual:
Frequency: always / sometimes / once
Screenshot/video: (tester channel only if spoiler)
Save/log attached? Y/N (only if requested; check for personal data)
```

### 6.3 Report template (feel / balance / story)

```
Build:  Area/boss/quest:  Playtime so far:
Moment that worked / did not work:
What you tried:  What you expected:
Difficulty: too easy / fair / too hard — why:
Story clarity: what you understood, where confused (spoiler-tag)
One change you would make:
```

[Proposal] Ask "what happened" before "what should we do".
Solutions from testers are input, not instructions; underlying problem
is the valuable part.

### 6.4 Intake hygiene

- Acknowledge within a stated window (e.g. 2–3 days, best-effort).
- Deduplicate: link duplicates to canonical report; count duplicates
  as severity signal, do not delete unique detail.
- Strip personal data accidentally posted (emails, IDs) promptly.
- Never paste tester DMs publicly without consent.
- Export/backup the queue with the project backup (§37); feedback
  that drives a canon/design decision becomes unique source.

---

## 7. Triage workflow

### 7.1 Cadence

[Proposal] During active test: triage twice weekly;
blockers daily. Outside test windows: weekly or pause intake honestly
("intake paused until next build") rather than ignoring reports.

### 7.2 Steps

1. **Intake:** new → unreviewed queue.
2. **Classify:** bug / performance / balance / story / UI-UX / request /
   praise / moderation / leak / other.
3. **Reproduce / evidence check:** steps complete? Build current?
   Request missing info once, kindly, with specific ask.
4. **Severity:** S0 blocker (crash, soft-lock, save loss, install fail),
   S1 major (quest/combat broken, severe perf), S2 minor, S3 polish.
5. **Owner:** gameplay / level / writing / art / performance / community.
6. **Decision:** fix now / schedule / design-change / wontfix / need data.
   Record reason in one line. Wontfix without reason erodes trust.
7. **Verify:** fix in named build; original reporter or independent
   tester confirms where possible. Maker does not self-verify final.
8. **Close loop:** patch note + reply to reporter/thread.

### 7.3 Prioritisation rules

- S0/S1 before new content. Save loss and soft-locks outrank balance.
- Frequency × severity × chapter criticality; a rare Chapter 1 blocker
  beats a common cosmetic issue.
- Device-tier pattern matters: "laggy" only on low tier is still real.
- Story confusion from multiple cold testers = writing/onboarding bug,
  not "players didn't pay attention".
- Taste split (half love, half hate a boss) → look for fairness/
  readability cause before nerfing/buffing numbers.
- Canon/identity changes from feedback need Neonyne gate, however
  popular. Community vote does not override canon authority.

### 7.4 Metrics that matter (and vanity to ignore)

Matter: blocker count by build, repro rate, time-to-acknowledge,
% reports with complete steps, tester retention across builds,
device-tier coverage, closed-test continuity.
Ignore: follower count, raw message volume, emoji counts.
Do not add analytics SDKs just to measure community — see §38.
If telemetry exists, it must match Data safety/privacy declarations.

---

## 8. Discord / social basics (without marketing)

### 8.1 Whether to have a Discord at all

[Proposal] Only when there are testers to serve and a moderator
to run it. An empty public server is a moderation liability and a
spoiler/leak surface. Start private/tester-only; open public channels
later only with Neonyne go. [Gate: creating server/accounts.]

### 8.2 Minimal channel structure

```
#welcome-and-rules     (read-only; rules, spoiler policy, age floor)
#announcements         (read-only; builds, patch notes)
#tester-builds         (tester role; links, known issues) [private]
#bug-reports           (tester role; template pinned, form link)
#feedback-discussion   (tester role; spoiler-tag rules)
#spoiler-story         (opt-in role; full story discussion) [private]
#general               (only if public; no spoilers, slowmode ready)
#mod-contact           (how to report; no public call-outs)
Staff/mod category     (private; mod log, leak log)
```

Least privilege: tester role cannot see staff, canon, or unreleased
build channels. Bots get minimum permissions; no admin bots by default.
Review bot data practices/licence before adding. Free only. [Gate]

### 8.3 Server rules (template)

[Sourced] Discord's Community Guidelines prohibit harassment, threats,
doxxing/PII sharing, hate speech/conduct, violent extremism, CSAM,
and more; they apply platform-wide and are incorporated into its ToS.
Discord's own server-rules guidance says server rules should build on
those guidelines plus community-specific norms [§14].

[Proposal] Eclipsia rules, short form:

1. Critique the game, not people. No harassment, hate, threats.
2. No doxxing / personal info — yours or anyone else's.
3. Spoilers only in spoiler channels, tagged. No spoiler in titles,
   avatars, usernames, or #general.
4. No leaked/unreleased content, pirated builds, cheats distribution.
   Discord guidance notes distributing cheat/hacked software is
   prohibited under its ToS summary [Sourced].
5. No spam, scams, impersonation, ban evasion, server raiding.
6. No NSFW content. Keep language welcoming to younger players
   within the stated age floor.
7. Mod decisions: appeal via mod-contact, not public pile-ons.
8. Recording/streaming tester builds only as build notice allows.

Pin rules; require acknowledgement for tester role. Rules without
enforcement are decoration — see §10.

### 8.4 Social accounts basics

- One official handle if/when approved; consistent name/avatar (Icon B
  identity is Neonyne's pick — do not redesign in community posts).
- Bio states: in development, mobile Android, no release date promise
  unless Neonyne sets one.
- Post only approved material: patch notes, tester calls, devlogs.
  [Gate per publish/send rule.]
- Never post tester screenshots/words without consent + spoiler check.
- Turn on 2FA, strong unique passwords, recovery codes stored safely
  (§38). Account takeover is a community incident.
- Do not engage bait, leaks, or harassment threads publicly; report,
  block, document privately.

---

## 9. Patch notes & tester communications

### 9.1 Principles

- Written for testers, not for hype. Plain words, no jargon dump.
- State build, date, scope, known issues, what to retest.
- Spoiler-free by default; story fixes described vaguely
  ("fixed Chapter 1 quest blocker after the shrine") or spoiler-tagged.
- Credit feedback generically ("tester reports") unless named credit
  was consented.
- Never claim fixed without verification build; use "fix attempted,
  please retest" when honest.

### 9.2 Template

```
Eclipsia test build [version] — [date]
Scope: [chapter/areas]  Spoiler level: [none/partial/full Ch.1]
Install/update: [track/link, save compatibility: kept / reset + why]
Please test: [3 focused asks max]
Fixed: [player-visible wording, grouped: blockers/combat/story/perf]
Changed/balance: [what + why in one line]
Known issues: [honest list + workarounds]
Not in this build: [prevent false reports]
Feedback: [form link, deadline if any]
Stay opted in reminder (closed test): [if applicable]
```

### 9.3 Cadence and versioning

[Proposal] Patch notes per tester build, archived with build
hash/version in project docs. Version scheme must match §37 tags.
If a build is pulled, say so promptly with reason and next step;
silent replacement destroys repro trust ("which build did you test?").

### 9.4 Difficult messages

Delay, save reset, feature cut, test pause: state what, why, impact
on testers, what happens next, and when next update will come.
Do not blame testers, platforms, or individuals. Neonyne approves
outward wording for major news. [Gate]

---

## 10. Moderation & safety

### 10.1 Roles

- **Owner:** Neonyne (final authority, account holder where possible).
- **Moderator(s):** named, trusted, minimum permissions, no canon/
  build access unless needed. Agents may draft mod actions; human
  approves bans/public statements unless pre-agreed emergency rule.
- **Triage owner:** feedback queue; may be same person at small scale,
  but record decisions separately from moderation.

No moderator should moderate a dispute they are part of. Recuse.

### 10.2 Enforcement ladder

1. Friendly redirect / reminder (public, brief).
2. Remove content + private warning with rule cited.
3. Timeout / mute; remove tester role if build rules broken.
4. Kick / ban for repeat, severe, or safety violations.
5. Report to platform (Discord/Play/social) for guideline violations;
   preserve evidence privately, minimise personal data.
6. Law-enforcement referral only for credible serious harm threats —
   Neonyne decision, seek appropriate advice; do not improvise.

[Sourced] Discord states enforcement can include warnings, content
removal, suspension, permanent removal, and reporting to law
enforcement for guideline violations [§14]. Server mods enforce
server rules in addition, not instead.

Immediate action (skip ladder): doxxing, CSAM (report, do not download/
share), credible threats, scam/phishing links, leaked personal data.
Remove, ban, report, log.

### 10.3 Mod log

Private log: date, alias, rule, action, moderator, evidence link/ID,
appeal outcome. No unnecessary personal data. Retention: keep while
community active + defined period; then delete per §38. Mod log is
not public entertainment; never screenshot it into public channels.

### 10.4 Safety practices

- Slowmode / verification level ready for raids; lock channels fast,
  communicate after.
- AutoMod / keyword filters for slurs, scam links, spoiler terms in
  public channels — test filters; false positives need appeal path.
- Disable DMs from server members by default guidance for testers;
  mods never ask for passwords, codes, or payment.
- Impersonation watch: pin official handles; warn testers mods will
  never DM build links asking for credentials.
- Minor safety: enforce age floor, no private 1:1 mod-minor DMs;
  use visible channels / second mod present. Open decision §13.

### 10.5 Appeals

One appeal route, reviewed by someone other than original mod where
possible, decision with reason, no public trial. Ban evasion = ban.
Restoring tester access after spoiler/leak breach needs Neonyne go.

---

## 11. Spoiler & leak handling

### 11.1 Spoiler taxonomy

| Level | Example | Where allowed |
|---|---|---|
| Public | Approved screenshots, premise | Public channels |
| Tester gameplay | Combat, areas in test build | Tester channels |
| Tester story | Chapter plot, boss identity | Spoiler opt-in only |
| Canon future | Later chapters, ending, twists | Never in community |

[Proposal] Future-canon material must not be in tester builds
or channels at all. The best leak control is not shipping secrets.
Strip debug menus, unused dialogue, and future assets from tester
builds where feasible; assume datamining of distributed builds.

### 11.2 Prevention

- Watermarking builds per tester: consider only if proportionate,
  disclosed, and privacy-reviewed; do not secretly track testers.
- Stagger sensitive content: gameplay build before story build.
- Remind at onboarding + each build notice; make spoiler tags easy.
- Limit tester count for story builds; trusted segment only.

### 11.3 Leak response workflow

1. **Verify privately.** Is it real, current, spoiler level? Do not
   confirm authenticity publicly by reacting precisely.
2. **Contain:** remove from Eclipsia channels, revoke role/link if
   source is internal, rotate invite links. Preserve evidence privately.
3. **Do not amplify:** no public denunciation thread quoting the leak,
   no hunting suspects in public, no threats.
4. **Platform report:** copyright/ToS report where appropriate via
   official routes; [Gate] Neonyne approves external/legal steps.
5. **Assess harm:** story beat burned? Build compromised? Personal
   data involved → incident response in §38.
6. **Communicate minimally:** if public, short statement: unreleased
   material, please avoid spoilers, no confirmation of details.
7. **Learn:** how did it escape, tighten segment/build, log decision.
   Do not punish whole community for one leak without evidence.

### 11.4 Tester accidental spoiler

Remove/tag, private reminder, no shaming. Repeat/intentional →
enforcement ladder. Distinguish accident from leak-for-clout.

---

## 12. QC gates (PASS / FAIL / NOT RUN / BLOCKED)

Independent reviewer (not maker/community poster) checks evidence.

| Gate | PASS evidence | FAIL | NOT RUN | BLOCKED |
|---|---|---|---|---|
| Tester readiness | §4.1 checklist signed, build hash | Unstable build sent | No test planned | Awaiting Neonyne go |
| Closed test | §5.3 evidence | <12 / <14d / fake engagement | Track not created | Play account/data safety missing |
| Intake | Form works, queue triaged ≤ cadence | Reports lost/unread | Intake paused, stated | Tool not approved |
| Triage | Decisions+reasons, S0 owned | S0 unowned >24h in test | No active test | Owner unavailable, stated |
| Patch notes | Match build, known issues honest | Claims unverified fix | No build issued | Awaiting approval |
| Moderation | Rules pinned, mod log current | Harassment/doxxing unaddressed | No community yet | No moderator named |
| Spoiler control | Channels/roles audited | Future canon in build/channel | No story build | Leak under review |
| Privacy | Data minimised, deletion path works | Excess/personal data kept | No tester data | Policy/form mismatch |
| Outward posts | Neonyne approval recorded | Unapproved publish | Nothing posted | Awaiting go |

Rules: NOT RUN is honest; never convert NOT RUN to PASS by enthusiasm.
BLOCKED names blocker + owner + next step. FAIL stops next tester
build until S0/community-safety cause is fixed or Neonyne accepts risk
in writing.

### Pre-build community checklist

- [ ] Build version/hash, save compatibility, known issues ready.
- [ ] Spoiler level + future-canon strip checked.
- [ ] Tester list/roles audited; lapsed access removed.
- [ ] Form/queue open; triage owner + cadence named.
- [ ] Patch notes drafted; Neonyne approval obtained. [Gate]
- [ ] Closed-test continuity reminder included if applicable.
- [ ] Moderator coverage for launch window; raid controls ready.

### Post-test checklist

- [ ] Thank testers; summarise what changed / declined and why.
- [ ] Archive patch notes + triage decisions with build record.
- [ ] Remove/expire tester access per agreement; delete contact data
      past retention; keep anonymised findings.
- [ ] Leak/spoiler/mod incidents reviewed; rules updated if needed.
- [ ] Independent QC verdict recorded PASS/FAIL/NOT RUN/BLOCKED.

---

## 13. Anti-patterns

- Buying testers, installs, reviews, followers, or engagement.
- Recruiting before build/form/triage exist ("community first, game later").
- Public Discord with no moderator, or bots with admin by default.
- Feedback in DMs only; decisions in chat scrollback, unrecorded.
- Promising dates/features/credit/rewards to recruit testers.
- Treating loudest tester / vote count as design authority.
- Punishing criticism; deleting negative feedback to look good.
- Spoiler in announcement title, thumbnail, or patch-note headline.
- Confirming leak details while "denying" them.
- Collecting emails/IDs "just in case"; keeping tester data forever.
- Sharing tester screenshots/DMs publicly without consent.
- Agents posting/inviting/uploading builds without Neonyne go.
- Shadow-banning / secret rules; enforcement without cited rule.
- Letting lapsed testers keep private channel/build access.
- Adding analytics/social SDKs for community metrics without §38 review.

---

## 14. Open decisions for Neonyne

1. Closed-test account type/creation date — does 12×14 rule apply?
2. Community home: private Discord, Play track only, or both? When?
3. Age floor for testers/community and minor-safety process.
4. Tester agreement: informal expectations vs signed NDA-lite.
5. Credit policy for testers (none / generic / named opt-in).
6. Spoiler embargo rule and streaming/recording permission per build.
7. Feedback tool choice (free, data location, export/delete).
8. Moderator appointment(s); agent authority in emergencies.
9. Public social presence: none until milestone X, or minimal handle?
10. Retention periods: tester contacts, mod log, feedback forms.
11. Build distribution route for trusted testers vs closed pool.
12. Response-time expectation to publish to testers.

Until decided, defaults in this playbook are proposals only and
outward actions remain gated.

---

## 15. Sources

Sourced claims above; re-verify before acting (rules change).

- Google Play Console Help — App testing requirements for new
  personal developer accounts (12 testers, 14 continuous days):
  https://support.google.com/googleplay/android-developer/answer/14151465?hl=en
- Google Play Console Help — Provide information for Data safety
  section (required incl. closed track; even if no data collected):
  https://support.google.com/googleplay/android-developer/answer/10787469
- Discord — Community Guidelines (harassment, doxxing, hate, etc.):
  https://discord.com/guidelines
- Discord — Developing Server Rules (build on guidelines + server norms;
  13+ summary; cheat/hacked software prohibition summary):
  https://discord.com/community/developing-server-rules
- Discord — Policies and Guidelines / moderation levers:
  https://discord.com/safety/360043709612-our-policies
- Google Play Console Help — User data (third-party/SDK responsibility):
  https://support.google.com/googleplay/android-developer/answer/10144311?hl=en-GB

Everything else labelled [Proposal] is our application for
Eclipsia's scale and gates, not a platform rule or Neonyne decision.
