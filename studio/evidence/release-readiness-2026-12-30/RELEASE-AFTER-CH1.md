# Eclipsia — Release readiness after Chapter 1 (2026-12-30)

Status: PLAN ONLY. Chapter 1 NOT READY, Gate 1A 0/18, final art 0.
No publish/spend/account action taken. Every launch item below is
NOT RUN until its proof exists. QC bar >=75, style blocker <75.

## Verdict first

Release is not a Chapter-1 task; it is a parallel track that must
start during Chapter 1 because three clocks run outside our control:
(1) personal-account closed test 12 testers x 14 continuous days,
(2) identity/D-U-N-S verification (org up to 30 days),
(3) yearly target-API + 16 KB deadlines. Start account + tester
recruiting at Gate 1A, not after content-complete.

Blazium 0.9.149 + android-36 platform are installed (ENV.md);
Blazium docs claim 0.9.149 meets target API 36 and 16 KB pages for
arm64-v8a/x86_64 — NOT RUN locally: presets have empty target_sdk,
no AAB/alignment proof exists yet (R0 produces it). Bad news, verified in presets:
both projects export APK (export_format=0), Gradle build OFF,
arm64 only, release keystore EMPTY, debug-signed previews only.
AAB proof is owed and is the first release engineering task.

## Current official requirements (checked 2026-12-30)

- Target API: new apps + updates must target Android 16 (API 36)
  since 31 Aug 2026; extension to 1 Nov 2026 has passed.
  Source: support.google.com/googleplay/android-developer/answer/11926878
- 16 KB page sizes: apps targeting API 35+ must support on 64-bit;
  from 1 Feb 2027 non-supporting updates cannot release.
  Source: developer.android.com/guide/practices/page-sizes
  Blazium 0.9.149 engine libs meet it; every GDExtension/Android
  plugin .so must separately be 16 KB-aligned (LimboAI etc. NOT RUN).
- AAB required for new Play apps (since Aug 2021); Gradle build +
  Export AAB in Blazium. Source: docs.blazium.games/docs/store-uploads
- Developer account: one-time US$25. Personal (created after
  13 Nov 2023): government ID, Android device verification, closed
  test >=12 testers opted in continuously 14 days, then apply for
  production access. Organization: D-U-N-S (free, up to 30 days),
  org document, verified website/phone shown publicly.
- Privacy: every app needs privacy policy in Play Console AND in-app;
  Data safety form must match actual SDK behaviour; account creation
  => in-app + web account-deletion paths.
  Source: support.google.com/googleplay/android-developer/answer/10144311
- Store listing: name <=30 chars, short desc <=80, full <=4000;
  icon 512x512 32-bit PNG <=1024 KB; feature graphic 1024x500
  JPEG/24-bit PNG no alpha; phone screenshots 2-8, sides 320-3840,
  >=3 at >=1080px for game recommendation formats; preview video
  optional (YouTube). Alt text <=140 chars per screenshot.
- Content rating: IARC questionnaire in Play Console (violence,
  horror, gambling-like mechanics, user interaction, location
  sharing, digital purchases) -> regional ratings. Eclipsia dark
  fantasy combat: expect Teen-ish, questionnaire decides, not us.
- Billing (only if monetized): Play Billing Library >=8 for new
  apps/updates since 31 Aug 2026 (v9 current; v8 sunset 31 Aug 2027).
  Fees are region-staggered and must be re-read at decision time:
  rolled-out regions first $1M 10%+5% billing, new-install
  non-recurring 20%+5% (existing installs 25%+5%, program 15/20%+5%),
  recurring 10%+5%; rest-of-world stays 15% first $1M / 30% above
  until 30 Sep 2027. Do not quote headline numbers as universal.
- Size: 200 MB compressed download limit for base bundle; larger via
  Play Asset Delivery (install-time/on-demand packs, total <=4 GB).
  Current preview APK ~162 MiB debug: AAB + asset packs + texture
  compression plan owed before content grows.

## Decision #0: registration country (blocker, resolve first)

QC flag 2026-12-30: as of late-2026 checks Syria appears NOT on
Google Play's developer/merchant registration list and NOT a
targetable distribution country; signup may stop at payments-profile
creation. User timezone is Asia/Damascus but legal residence/entity
country is unconfirmed — user must state it. Branches, lawful only,
never false registration details: (a) user has lawful residence/
entity in a supported country -> register there, tax advice owed;
(b) wait + re-check official supported-locations list at Gate 1A;
(c) non-Play distribution (GitHub/itch) with developer-verification
limits below. R2 cannot execute until this resolves. Arabic launch
cannot target Syria via Play while unlisted.

## Android developer verification (2027)

Protections began 30 Sep 2026 (BR/ID/SG/TH participating stores),
global rollout from 2027 to all install sources: unregistered apps
install/update only via ADB or advanced flow (24h wait). Tasks:
register package + signing key when program opens to us; GitHub
preview APK + patch-PCK channel degrades in 2027 — plan migration
of testers to Play tracks or accept friction. Add to R0/R7/Risks.

## Roadmap Gate 1A -> launch

| Phase | Work | Exit proof |
|---|---|---|
| R0 now | This plan; AAB dry export unsigned/debug on copy; keystore ceremony design; licence ledger | AAB builds, bundletool validates, size report |
| R1 Gate 1A | Device matrix proof POCO + low-end; save migration; crash logging local; privacy inventory of every SDK | Gate 1A 18/18 + device FPS/touch PASS |
| R2 account | User picks personal vs org; pay $25; identity verify; recruit 15+ testers (buffer over 12) | Account verified, tester list opted-in ready |
| R3 alpha | Internal track AAB, Play App Signing enrolled, upload key backed up 2 places; pre-launch report devices | Internal install from Play on POCO + 1 low-end |
| R4 closed beta | 12x14 closed test (personal) + fresh-player playtests; fix crash/ANR; store listing draft; IARC; Data safety; privacy policy live URL | Production access granted; crash-free >=99% sessions beta |
| R5 open beta / soft launch | Staged rollout 5%->20%->50%; localization tier-1; accessibility pass; trailer/screenshots final art only | Retention/crash/perf thresholds user sets |
| R6 launch | Production staged rollout, support email, review replies, hotfix branch + rollback plan, update cadence | Live, monitored 72h, hotfix path proven |
| R7 live | Seasonal/chapter updates via Play tracks + Asset Delivery; remove GitHub self-updater from Play build | Update ships without save break |

## Signing (highest-risk item)

- Generate upload keystore once; enroll Play App Signing (Google
  holds app signing key; upload key resettable via support if lost,
  app signing key is not user-held). Never commit keystore/passwords.
- Backup: encrypted copy in 2 user-chosen locations + password in
  user's password manager. Locations still owed by user (open since
  2026-12-29). Debug keystore must never sign a Play upload.
- Package name is permanent: com.eclipsia.game (game preset) vs
  com.eclipsia.game.arena (arena) — user locks final ID before first
  Play upload; it can never change after.

## Performance / device matrix

POCO X6 Pro 5G (12 GB) is ceiling reference, not floor. Matrix:
low-end 4 GB Android 12-13, mid 6-8 GB, POCO, one tablet/foldable
aspect check, 16 KB page emulator image. Budgets: 60 fps aim /
30 floor, cold start, install size, RAM, thermal 15 min, battery.
Play pre-launch report + Android vitals (crash/ANR thresholds affect
visibility) once on tracks. Renderer: Compatibility/OpenGL ES for
reach; Vulkan only with device evidence.

## Save / update / cloud

- Local save: versioned schema + migration tests + backup slot +
  corruption recovery before beta; save must survive updates.
- Play build updates via Play only: remove/disable GitHub patch-PCK
  self-updater in Play flavour (policy + signing conflict); keep it
  for GitHub preview builds only, compile-time flag.
- Cloud save optional: Play Games Services Saved Games adds account,
  privacy, deletion duties. Recommendation: local-only v1, cloud
  only if user decides accounts are worth it.
- Asset Delivery packs per chapter if base >200 MB compressed.

## Crash / analytics / privacy stance

Recommendation: privacy-first. No ads/analytics SDK in v1 unless
user decides monetization needs it. Crash reporting options:
Play Console vitals (free, no SDK, aggregated) vs Sentry/Firebase
Crashlytics (SDK => Data safety disclosure, consent, retention).
Local opt-in log export for beta testers covers most debugging.
Every SDK added = Data safety + privacy policy update, same commit.

## Localization / accessibility

- Tier 1 at launch decision: English + Arabic (user context) minimum
  candidate; string externalization NOW (no hard-coded UI text),
  RTL layout test, font coverage, plural/gender rules.
- Store listing localized per language; screenshots per language.
- Accessibility: remappable/scalable touch controls, text size,
  colour-blind-safe telegraphs (shape+colour already locked),
  reduce shake/flash, subtitles size, one-hand option study.
  Skill exists: game-accessibility-l10n + godot-localization.

## Licence audit (before any upload)

Ledger every asset/tool output: Cainos Basic (commercial, modify,
no redistribute raw; raw stays out of repo/Play bundle source),
Epic Interiors/Modular Village/No Empty Streets terms per pack,
AI-generated art provenance + store AI disclosure rules, fonts,
music/SFX samples, LimboAI MIT, Laigter GPL tool (output usable,
do not redistribute modified tool), Blazium MIT. Skill exists:
game-license-auditor. Raw store PNGs in shipped PCK = licence risk:
ship only derived/edited sprites per each licence, ledger proves it.

## QA / beta

Fresh-player playtest skill exists. Beta plan: internal (team) ->
closed 12x14 (policy + real feedback) -> open/soft launch.
Test charters: first 5 min hook, save/load, update-over-old-save,
offline play, low storage, interrupt call/notification, rotation/
fold, controller optional. Bug severity gate: no S1/S2 at launch.

## Monetization options (NO decision made)

1. Free, no ads/IAP: simplest policy, no billing SDK, no payout/tax.
2. Premium paid app: one price, fee on sale, refund window risk,
   discoverability harder for unknown IP.
3. Free Ch1 + paid chapter unlocks (IAP): fits chapter structure;
   Billing Library >=8/9, restore purchases, entitlement tests.
4. Cosmetic IAP: needs live-ops content pipeline we do not have.
5. Ads: conflicts premium dark-fantasy tone; ad SDK privacy cost.
Recommendation to decide at Gate 1A with playtest data: option 1 or
3. Check Play payout country/tax eligibility before 2/3/5.

## Costs

Known: $25 account once. Possible: D-U-N-S free; privacy policy
hosting (GitHub Pages free candidate); domain/email optional;
test devices (borrow/low-end buy, user approval); trailer capture
free in-engine; localization human review if paid (approval);
legal review of privacy/terms optional (approval). No spend done.

## Also owed (QC additions)

App-content declarations: ads, target audience/age, category/tags,
public contact email + developer name/country shown, review-access
credentials if login exists. Distribution: countries, pricing,
device exclusions; min-SDK floor decision; arm64-only excludes
32-bit devices (state as choice). Permissions: internet +
access_network_state currently ON — remove or justify for local-only
v1 before Data safety. Edge-to-edge enforcement test (preset
edge_to_edge=false) with API 36. Version-code scheme. Closed-test
testers must actually play (engagement checked), draft production-
access questionnaire during R4. Internal targets, NOT Play rules:
crash-free >=99%, staged 5/20/50%, 2-4wk review buffer, 60/30fps.

## Risks

- Keystore loss / package-name lock / account type wrong choice.
- 12x14 tester dropout resets streaks: recruit 15-20, daily check.
- API/16 KB yearly churn: engine upgrade cadence each August.
- GDExtension .so not 16 KB-aligned blocks updates Feb 2027.
- Size growth past 200 MB without Asset Delivery refactor.
- Licence/AI-disclosure rejection; Data safety mismatch rejection.
- Registration/payout country eligibility (Syria, decision #0);
  developer-verification 2027 sideload friction; rating surprises.
- Review rejection loop: budget 2-4 weeks submission buffer.

## Decisions owed by user (blockers when reached)

0. Legal residence/entity country + Syria branch (a/b/c above).
1. Personal vs organization account; legal name shown publicly.
2. Final package ID lock.
3. Keystore backup locations (2) + password manager.
4. Monetization option 1-5 (at Gate 1A).
5. Cloud save/accounts yes-no (default local-only).
6. Crash/analytics SDK yes-no (default vitals-only).
7. Launch languages tier-1.
8. Support email + privacy policy host.
9. Tester recruiting source (friends/community/paid service).
10. Launch scope: Ch1 only vs more chapters at 1.0.

## Skills gap

Covered: blazium-export, android-sdk-adb-jdk, blazium-save-systems,
game-accessibility-l10n, godot-localization, game-license-auditor,
fresh-player-playtest, mobile-development, blazium-performance.
Gap found: no Play release skill -> created google-play-release
(custom + repo mirror). Stale note: blazium-export override says
GitHub-only/no Play; that was preview policy, user release ask
2026-12-30 supersedes for planning; publishing still needs explicit
approval per release.
