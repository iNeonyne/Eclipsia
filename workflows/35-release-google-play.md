# 35 — Release & Google Play Playbook (AAB, Tracks, Signing, Rollout)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project:** Eclipsia — story-driven dark-fantasy action RPG, **3D isometric,
> pixel-texture style, mobile-only Android (no desktop)**, Blazium 0.9.149 /
> Godot + GDScript. Chapter 1: Briarford.
> **Authority:** canon / master directive win. **Publish / spend / identity /
> device / listening verdicts are Neonyne gates** — every upload, track
> promotion, store-listing publication and rollout step in this file needs
> explicit Neonyne go for that step. This playbook authorises nothing.
> **Labels:** **[L]** locked canon/brief · **[S]** sourced, date-stamped ·
> **[P]** Eclipsia proposal/procedure.
> **Volatile-facts warning:** Play requirements change yearly. Every
> requirement below was checked **2026-12-27** against official Google
> sources where possible (§14). Re-verify each **[S]** item in Play
> Console / official help *before* acting on it; a stale playbook is a
> rejection letter.
> **Out of scope:** monetization/pricing decisions (noted only as a gate),
> localization, accessibility programme, marketing/ASO strategy.

---

## 1. Purpose

Get Eclipsia from a Blazium project on the VM to a safe, reversible
Google Play release — and keep every later update equally safe —
without losing the signing key, shipping a debug build, breaking saves,
or discovering the 14-day closed-test rule on launch week.

Release is a pipeline with four assets to protect: **the keystore**
(identity), **the save format** (player progress), **the store listing**
(promise), and **the rollback path** (when, not if, a bad build ships).

## 2. Current Play requirements snapshot (checked 2026-12-27) — HISTORICAL snapshot, re-check current Play requirements

| Requirement | Current rule | Label |
|---|---|---|
| Format | New apps must be **Android App Bundle (.aab)**, not APK; required since Aug 2021 | [S1][S2] |
| Target API | From **31 Aug 2026**: new apps + updates must target **Android 16 (API 36)+**; existing apps must target API 35+ to stay available to new users on newer Android. Extension to 1 Nov 2026 has passed | [S3] |
| Closed test (personal acct) | Personal developer accounts created **after 13 Nov 2023**: closed test with **≥12 testers opted in continuously ≥14 days**, then apply for production access | [S4] |
| Internal test | Up to **100 testers**, builds available within minutes, optional but recommended first | [S5][S6] |
| Open test | Anyone can join, listing visible; for new personal accounts, available **after** production access | [S4][S6] |
| Play App Signing | Required path for new AAB apps; Google holds app signing key, you hold upload key (RSA ≥2048) | [S7] |
| 16 KB page size | Apps targeting API 35+ must support 16 KB memory pages on 64-bit; from **1 Feb 2027** non-compliant updates cannot be released. Eclipsia has native code (engine) — in scope | [S8] |
| Size limits | Base module 500 MB, each feature module 500 MB, each asset pack 1.5 GB, install-time total 4 GB, overall max 34 GB (compressed download); >200 MB shows mobile-data warning | [S9] |
| Data safety | **All** published apps incl. closed/open/production tracks must complete Data safety form + privacy policy link, even if no data collected; internal-only exempt | [S10] |
| Store listing | Title ≤30 chars, short description ≤80, full ≤4,000; icon 512×512; feature graphic 1024×500; ≥2 screenshots (phone 2–8) | [S11] — verify in Console |
| Staged rollout | Updates only (not first release); % chosen by you, never auto-increases; halt stops new recipients, existing keep the build | [S12] |

Unknowns that must be established before any schedule promise **[P]**:
does a Play Console account exist, personal or organisation, created
when (decides 12/14 rule), in whose name, and who holds admin access?
Until answered, every date in §10 is relative, not calendar.

## 3. Build pipeline: Blazium/Godot → signed AAB

Godot-family Android export facts **[S1][S2]**: AAB export needs the
Android build template / Gradle build setup; Play uploads must be
signed with a non-debug keystore; export preset holds release keystore
path + alias + password; "Export With Debug" must be off for release.
Blazium 0.9.149 specifics must be proven on the actual toolchain —
Godot docs are the starting point, not proof for this fork/version.

Pipeline **[P]**, scripted and repeatable (no hand-clicked releases):

1. **Freeze:** tag/commit the release candidate; record engine version
   (Blazium 0.9.149 **[L]**), export preset hash, plugin list.
2. **Version:** bump versionCode/versionName (§8) in one place only.
3. **Export AAB** (release, arm64-v8a at minimum; decide armeabi-v7a
   support explicitly — size vs old-device reach, open decision §13).
   Also export a same-commit APK for local device sideload testing;
   APK is never the Play upload for a new app **[S1]**.
4. **Verify the artifact, not the settings:** inspect AAB manifest
   (targetSdk ≥36 **[S3]**, package id, versionCode), check native
   libs for 16 KB alignment **[S8]**, confirm no debug flag, confirm
   signing certificate is the upload key.
5. **Install-test the exact build** on device (Neonyne device gate for
   verdict): fresh install, upgrade-over-previous, save migration,
   first-5-minutes tutorial (`33`), one boss, sanctuary fast travel,
   interruption/resume, offline launch.
6. **Archive:** AAB + mapping/symbols if any + release notes + checksums
   (SHA-256) stored with the tag. The archived AAB is the rollback/
   hotfix baseline; "rebuild it later" is not identical and not a plan.

Secrets hygiene: keystore file and passwords never in git, never in
chat, never in this workspace's docs. Passwords via secure vault /
environment at build time. A leaked upload key is resettable **[S7]**;
a leaked password in a repo is still an incident.

## 4. Signing & keystore (do this once, correctly)

Concepts **[S7]**: **upload key** — yours, in a Java keystore
(.jks/.keystore), RSA ≥2048, signs the AAB you upload, Google verifies
identity, resettable if lost/compromised. **App signing key** — held by
Google under Play App Signing, signs APKs users install, Google-
generated RSA 4096; you cannot download it. The two keys should differ.

Procedure **[P]**:

1. Generate upload keystore once (`keytool -genkeypair`, RSA 4096 **[P]**,
   validity ≥25 years / 10,000 days pattern **[S1]**), alias recorded.
2. Store: primary copy in secure vault, one offline backup, passwords
   in vault separately from the file. Record SHA-1/SHA-256 fingerprints
   (public, safe to document) in the release log.
3. First AAB upload enrols Play App Signing; confirm in Console which
   key is upload vs app-signing, screenshot/record fingerprints.
4. Any API that authenticates by signing fingerprint (if ever used)
   registers the **app signing** fingerprint from Console, not the
   upload key **[S7]** — classic "works in sideload, fails from Play".
5. Lost upload key: generate new keystore, export certificate PEM,
   request reset in Console **[S7]**. Lost app-signing key cannot
   happen under Play App Signing because Google holds it — another
   reason never to self-manage signing for a Play-only game **[P]**.
6. Debug keystore is for development only; a release signed with it
   is a FAIL at §11 gate, however well it runs.

## 5. Testing tracks — order and purpose

Tracks **[S5][S6]**: internal (≤100 testers, minutes, pre-setup OK) →
closed (invited lists/groups, app setup complete, review applies) →
open (public, after production access for new personal accounts) →
production. Testers cannot leave public reviews on test versions;
closed/open testers give private feedback **[S6]**.

Eclipsia track plan **[P]**:

| Stage | Track | Who | Exit criteria |
|---|---|---|---|
| T0 | Local APK sideload | Studio + Neonyne device | §3 step 5 passes; tutorial/combat smoke |
| T1 | Internal | ≤100 trusted (studio, Neonyne) | Install-from-Play works, signing correct, no crash on launch/first fight |
| T2 | Closed (the 12/14 gate if applicable **[S4]**) | ≥12 real testers, recruit 16–20 **[P]** buffer | 14 continuous days met; feedback triaged; crash/ANR clean |
| T3 | Production application | — | Answer Console questions honestly from T2 evidence |
| T4 | Open testing (optional, post-access) | Public volunteers | Only if a public beta serves Chapter 1; listing must be public-ready |
| T5 | Production | Public | Staged rollout for updates (§9); first release has no staged % **[S12]** |

12/14 mechanics that bite **[S4]**: testers must be opted in
*continuously* — opt-out/opt-in restarts that tester's 14 days; at
application moment ≥12 must currently be opted in with preceding 14
days complete; internal testers do not satisfy the closed requirement.
Recruit buffer testers on day 1, brief them "stay opted in 14 days,
install updates, actually play Chapter 1", and track opt-in dates in a
sheet. Buying fake testers / tester farms: prohibited-risk, worthless
feedback, never **[P]**.

Each track promotion is a Neonyne publish gate. Promoting the *same*
AAB between tracks is preferred over rebuilding per track **[P]** —
what was tested is what ships.

## 6. Store listing & App content

Listing assets **[S11]**, verify exact specs in Console at upload time:
title ≤30 chars ("Eclipsia" fits; no ranking/price/emoji stuffing),
short description ≤80, full ≤4,000, icon 512×512 PNG, feature graphic
1024×500 (no alpha), phone screenshots 2–8 (use 6–8 **[P]**: Briarford,
combat telegraph, form swap, sanctuary, boss, dialogue — real renderer
captures, HUD visible, no mock/concept art passed as gameplay).

App content declarations **[P checklist]**: privacy policy URL (live,
reachable, matches actual behaviour), Data safety form (§7), content
rating questionnaire (dark fantasy violence — answer accurately;
rating is an outcome, not a choice), target audience, ads declaration
(truthful — monetization decision is a Neonyne gate; declaration must
match the shipped build), app category, contact email, permissions
declaration if any sensitive permission is requested (goal: none
beyond essentials; every permission needs a feature justification).

Listing honesty rules: screenshots/description describe the shipped
Chapter 1 scope; no features "coming soon" presented as present; no
awards/rankings/testimonials claims **[S11]**. Identity assets (icon,
key art, Elyra likeness) are Neonyne identity gates before upload.

## 7. Data safety & privacy (declaration, not programme)

Rule **[S10]**: every app on closed/open/production tracks completes
Data safety + privacy policy, including "collects nothing" apps;
developer alone is responsible for complete/accurate declaration,
including third-party SDK behaviour.

Eclipsia procedure **[P]**:

1. Inventory data: save files (on-device), settings, crash logs,
   analytics (only if approved — see `33`/`34` open decisions), any
   SDK that phones home (engine, plugins). Default ambition: **no
   account, no ads SDK, no analytics SDK, offline playable** — then
   Data safety is short and true.
2. For each data type: collected? shared? purpose? encrypted in
   transit? deletion path? Answer from the inventory, not aspiration.
3. Privacy policy states the same in plain language, hosted at a
   stable URL Neonyne controls; in-app link to it.
4. Any later SDK/analytics addition re-opens this section *before*
   the build that contains it reaches a track. Data safety drift is
   a policy rejection and a trust failure.
5. Permissions audit per release: manifest diff vs previous version;
   new permission = justification + declaration update or removal.

## 8. Versioning

- **versionCode:** integer, strictly increases every upload, never
  reused, well below Play maximum; one code per AAB (Play assigns it
  to generated APKs) **[P procedure; verify limits in Console]**.
- **versionName:** human string, e.g. `0.1.0` closed test, `1.0.0`
  Chapter 1 production, `1.0.1` hotfix, `1.1.0` content update **[P]**.
- Scheme **[P]**: versionCode = `MAJOR*10000 + MINOR*100 + PATCH`
  (1.0.1 → 10001) until it doesn't fit; hotfix branch increments PATCH
  and code; never decrease, never reuse a code from a rejected upload
  without checking Console state.
- Save-format version is separate from app version; every release
  notes save compatibility (forward migration tested §3) and the
  oldest version that can upgrade directly.
- Release notes per track: player-facing (what changed, known issues)
  + internal log (commit, AAB checksum, targetSdk, tester evidence).

## 9. Staged rollout, hotfix, rollback

Staged rollout facts **[S12]**: updates only, random % of users, you
raise it manually, halt = no new recipients but existing keep build;
halting a 100% release makes previous fully-rolled version available
to new/not-yet-updated users, cannot halt first release on a track,
previous version with policy violation cannot substitute.

Rollout plan for updates **[P]** (first production release cannot be
staged **[S12]** — mitigate with closed/open evidence + launch timing
Neonyne chooses):

| Step | % | Hold | Advance only if |
|---|---|---|---|
| 1 | 5% | ≥24 h | No new crash cluster, ANR not worse, no save-loss reports |
| 2 | 20% | ≥24 h | Reviews/feedback normal, tutorial funnel intact |
| 3 | 50% | ≥24 h | Vitals in line with previous version |
| 4 | 100% | — | Keep watching ≥7 days **[P]** |

Small user base caveat: percentages of tiny numbers are noise; if
installs are low, hold longer or step 10→50→100 and rely on closed
track evidence. Never raise % on a schedule while signals are red.

**Hotfix:** branch from release tag, minimal fix only, versionCode+1,
internal track smoke → closed quick check if time → production staged
from 5% (or faster only with Neonyne go + stated risk). Save-compat
and "does hotfix read saves written by bad build" are mandatory tests.

**Rollback reality:** there is no true downgrade for users already on
the bad build — Android/Play will not install lower versionCode over
higher. Halt protects the not-yet-updated; affected users are rescued
only by a fixed higher-code build. Therefore: halt early, fix forward,
communicate in listing/release notes if player-facing. Keep previous
good AAB archived (§3) for halt-substitution and diffing.

**Kill-switches [P]:** any server-dependent feature (none planned for
Chapter 1) needs a remote off-switch before launch; offline game =
no kill-switch, which is a feature — do not add server dependency
casually at release time.

## 10. Release timeline (relative, gate-driven) **[P]**

| When | Work | Gate |
|---|---|---|
| R-6 to R-4 wks | Account facts established (§2 unknowns); keystore created/backed up; listing assets drafted; privacy policy drafted | Neonyne: account/spend |
| R-4 wks | Internal track live; AAB pipeline proven; targetSdk/16 KB verified | Neonyne: publish to internal |
| R-4 to R-2 wks | Closed test 12/14 running (if applicable); feedback + fixes as new AABs to closed | Neonyne: publish to closed |
| R-2 to R-1 wks | Production application; listing/App content final; content rating; Data safety submitted | Neonyne: identity + listing |
| R-1 wk | Release candidate freeze; full §11 gates; hotfix branch ready | Neonyne: device verdict |
| R0 | Production release (first release unstaged **[S12]**); monitor vitals/reviews daily | Neonyne: publish go |
| R+1..7 d | Daily vitals/review check; hotfix readiness; no silent changes | Neonyne: any update |
| Updates | §9 staged rollout every time | Neonyne per rollout |

If the account is organisation/older-personal and 12/14 does not
apply, closed testing is still run for evidence **[P]** — shorter,
but never zero external testers before production.


## 10b. Console submission sequence (one pass, in order) **[P]**

Do these in order; Console blocks later steps until earlier ones are
complete, and discovering that live wastes a review cycle.

1. **Create app** (name, default language, app/game, free/paid —
   free/paid is the monetization gate, §13.6; do not guess it here).
2. **App setup:** category, contact details, privacy policy URL.
3. **App content:** Data safety (§7), content rating questionnaire,
   target audience, ads declaration, permissions declarations.
4. **Main store listing:** title/short/full, icon, feature graphic,
   screenshots (§6); preview assets show across test tracks once added
   **[S11]**, so listing must be honest even during closed testing.
5. **Internal release:** upload signed AAB, release notes, tester list;
   verify install from Play on a real device (not sideload).
6. **Closed release:** promote/upload AAB, tester list/groups, opt-in
   link sent with 14-day briefing (§5); start opt-in date sheet.
7. **Pre-launch report:** review Console's automated device testing
   output for crashes/accessibility/security warnings; triage every
   crash as fix-or-waive-with-reason in the release log. (Report
   availability/coverage varies — treat absence as NOT RUN, not PASS.)
8. **Production access application** (if 12/14 applies): answer from
   closed-test evidence — who tested, what feedback, what changed.
   Vague answers invite delay; link the tuning/feedback log summary.
9. **Production release:** final AAB (same artifact as tested where
   possible), release notes, countries, rollout decision (§9),
   managed-publishing choice if used — confirm who presses publish
   and that Neonyne's go covers that exact press.
10. **Post-submit:** record submission time, versionCode, AAB checksum;
    monitor review status; rejection = fix cause, new versionCode,
    resubmit — never argue by re-uploading identical artifact.

**Release-day checklist (print this):**

- [ ] §11 gates G1–G10 all PASS with evidence attached
- [ ] AAB checksum in log == AAB uploaded to Console
- [ ] versionCode/name correct; release notes player-readable
- [ ] Listing screenshots match this build's Chapter 1 scope
- [ ] Data safety/privacy/rating consistent with this build's SDKs
- [ ] Tester opt-in sheet proves 12/14 (if applicable)
- [ ] Previous good AAB archived; halt/hotfix owners named
- [ ] Neonyne go recorded for this step, this build, this track
- [ ] Monitoring rota for first 7 days named (who checks vitals)
- [ ] Support/contact email monitored; known-issues note drafted

**Review-rejection playbook [P]:** read the exact policy cited, fix
the cause (not the symptom), bump versionCode, note rejection+fix in
release log, resubmit once clean. Repeated identical resubmissions and
appeals without changes waste weeks and account standing.

## 11. QC gates

Verdicts only **PASS / FAIL / NOT RUN / BLOCKED**, evidence attached
(AAB checksum, Console screenshots, device model, tester sheet).
A release with any FAIL, or NOT RUN on G1–G6, does not ship.

| Gate | PASS requires | FAIL examples |
|---|---|---|
| G1 Artifact | AAB (not APK), release-signed with upload key, debug off, targetSdk ≥36 **[S3]**, package/version correct in manifest | Debug keystore; targetSdk 35; wrong package id |
| G2 16 KB | Native libs 16 KB-aligned, Console bundle explorer clean **[S8]** | Alignment warning ignored |
| G3 Keystore | Upload key backed up ×2, passwords in vault, fingerprints recorded, Play App Signing confirmed **[S7]** | Keystore only on VM; password in git/chat |
| G4 Install/upgrade | Fresh install + upgrade-over-previous + save migration pass on device | Save wipe on upgrade; crash on first launch |
| G5 Tracks evidence | Internal passed; closed 12/14 met if applicable **[S4]** with opt-in sheet; feedback triaged | 11 testers; tester restarted day 13 unnoticed |
| G6 Listing/content | Assets meet specs **[S11]**, real captures, rating/Data safety/privacy submitted and consistent with build | Mock screenshots; Data safety says no collection but analytics SDK present |
| G7 Permissions | Manifest diff reviewed; every permission justified | New sensitive permission, no declaration |
| G8 Rollback readiness | Previous AAB archived, halt procedure known, hotfix branch/version plan ready | "We'll rebuild old version if needed" |
| G9 Monitoring | Vitals/reviews checked daily post-release; halt criteria agreed before rollout | Rollout raised while crash cluster open |
| G10 Gates | Neonyne explicit go recorded for this exact upload/promotion/rollout step | "Approved last time" reused for new build |

BLOCKED examples: no Play account yet, account type/date unknown,
privacy policy URL not hosted, identity assets unapproved. Name the
blocker; do not convert BLOCKED into a schedule promise.

## 12. Anti-patterns

- Discovering 12 testers/14 days, target API 36, or 16 KB alignment
  during launch week.
- Uploading an APK, a debug-signed build, or a rebuilt-not-tested AAB.
- Keystore in repo, password in chat, single copy on the VM.
- Fake tester farms; testers who opt in and never install/play.
- Store screenshots from concept art / editor mock / another build.
- Data safety copied from a template instead of the actual SDK list.
- 100% rollout of an update with no staged steps and no halt criteria.
- "Rollback" plan that assumes users can downgrade versionCode.
- Hotfix that also contains content/balance changes ("while we're in
  there") — untestable, unreviewable.
- Silent permission/SDK additions between closed test and production.
- Pricing/monetization fields filled by whoever is in Console that day
  — that decision is a Neonyne gate, made before, not during, upload.

## 13. Open decisions

1. Play Console account: exists? personal vs organisation? creation
   date (12/14 applicability)? account holder/admin access?
2. Package id confirmation for production (changing later = new app).
3. Architectures: arm64 only vs +armeabi-v7a; minimum Android version.
4. Tablet/foldable support declared or phone-only listing?
5. Analytics/crash SDK: none (recommended **[P]**) vs named SDK with
   Data safety consequences.
6. Monetization/pricing: **Neonyne gate, undecided here** — must be
   settled before listing/App content can be finalised truthfully.
7. Countries/regions for first release; staged country rollout?
8. Open testing before production (if account allows) or closed-only?
9. Privacy policy host/URL and contact email ownership.
10. Update cadence promise, if any, in listing copy (avoid promises
    the studio cannot keep).

## 14. Sources (checked 2026-12-27; re-verify before use)

- **[S1]** Godot docs, Exporting for Android — AAB since Aug 2021,
  non-debug keystore, export preset signing fields.
  https://docs.godotengine.org/en/4.3/tutorials/export/exporting_for_android.html
- **[S2]** Android Developers, Export Godot projects to Android —
  build template, APK vs AAB, keystore configuration.
  https://developer.android.com/games/engines/godot/godot-export
- **[S3]** Play Console Help, Target API level requirements — API 36
  for new apps/updates from 31 Aug 2026, extension to 1 Nov 2026.
  https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-GB
- **[S4]** Play Console Help, App testing requirements for new
  personal developer accounts — 12 testers / 14 continuous days,
  accounts after 13 Nov 2023, track requirements.
  https://support.google.com/googleplay/android-developer/answer/14151465?hl=en
- **[S5]** Play Console Help, Set up an open, closed, or internal
  test — internal ≤100 testers, track differences.
  https://support.google.com/googleplay/android-developer/answer/9845334
- **[S6]** Testing tracks summary in [S4] (internal minutes/optional,
  closed before production application, open after production access).
  https://support.google.com/googleplay/android-developer/answer/14151465?hl=en
- **[S7]** Play Console Help, Use Play App Signing — upload key
  RSA ≥2048/resettable, Google-held app signing key, fingerprints.
  https://support.google.com/googleplay/android-developer/answer/9842756
- **[S8]** Android Developers, Support 16 KB page sizes — API 35+
  scope, 1 Feb 2027 update block.
  https://developer.android.com/guide/practices/page-sizes?adobe_mc=MCORGID%3DA8833BC75245AF9E0A490D4D%2540AdobeOrg%7CTS%3D1794848370&auto_signin=false
- **[S9]** Play Console Help, App size limits — base/feature 500 MB,
  asset pack 1.5 GB, install-time 4 GB, overall 34 GB, 200 MB warning.
  https://support.google.com/googleplay/android-developer/answer/9859372?hl=en-GB
- **[S10]** Play Console Help, Data safety section — all published
  tracks incl. closed/open, even no-data apps, privacy policy required.
  https://support.google.com/googleplay/android-developer/answer/10787469?hl=en-GB
- **[S11]** Play Console Help, Add preview assets + store-listing
  requirements summaries — icon/feature/screenshot specs, text limits.
  https://support.google.com/googleplay/android-developer/answer/9866151?hl=en-my
  (secondary spec summary: https://www.playaudit.app/blog/google-play-listing-requirements)
- **[S12]** Play Console Help, Staged roll-outs + Halting a fully
  rolled-out release — updates only, manual %, halt semantics,
  cannot halt first release.
  https://support.google.com/googleplay/android-developer/answer/6346149?hl=en-GB
  https://support.google.com/googleplay/android-developer/answer/16285429?hl=en-GB

*Volatility note:* S3/S4/S8/S9/S11 are the fastest-moving; the date
2026-12-27 is part of the citation. If Console disagrees with this
file, Console/official help wins and this file gets corrected.
