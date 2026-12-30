---
name: google-play-release
description: Google Play release readiness for Eclipsia (Blazium Android): AAB/signing/target API/16KB, account+closed test, privacy/Data safety, store listing, beta tracks, monetization options. Use for release planning/checks. Never publish/spend/account-action without explicit user approval per release.
---

# Google Play release (Eclipsia)

Truth doc: `~/workspace/Eclipsia/studio/evidence/release-readiness-2026-12-30/RELEASE-AFTER-CH1.md`
(re-check official Play pages before any submission; policies move yearly).

## Hard gates
- No publish/upload/account/spend without explicit user approval for
  that exact release. Plan/proof only by default.
- Package ID permanent after first upload; user locks it first.
- Upload keystore never committed; backups in 2 user locations +
  password manager; Play App Signing enrolled; debug key never ships.
- Play build: AAB via Gradle build, target API current (36 since
  31 Aug 2026), 16 KB-aligned native libs incl. every GDExtension.
- GitHub self-updater compiled OUT of Play flavour.

## Checklist order
0. Registration country lawful + supported (Syria unlisted late-2026: re-check official list; never false details) + Android developer-verification registration for package/key (2027 sideload limits hit GitHub channel).
1. AAB dry export + bundletool validate + size (200 MB base limit,
   else Play Asset Delivery packs).
2. Account type (personal = 12 testers x 14 days closed test;
   org = D-U-N-S up to 30 days) + $25 + identity verification.
3. Privacy policy (Console + in-app), Data safety = actual SDKs,
   account deletion if accounts exist, IARC rating questionnaire.
4. Store listing: name<=30, short<=80, full<=4000, icon 512,
   feature 1024x500, screenshots 2-8 (>=3 >=1080px games).
5. Tracks: internal -> closed beta -> open/soft launch staged
   5/20/50/100%, crash-free + vitals thresholds, hotfix branch.
6. Device matrix: POCO ceiling + low-end 4GB floor + 16KB emulator.
7. Save migration + update-over-old-save test before beta.
8. Licence ledger complete; raw store art never in shipped bundle
   beyond licence; AI disclosure per current Play rules.
9. Monetization only after user decision; Billing Library current
   major (v9; >=8 required since Aug 2026), payout/tax eligibility
   checked for user's country first.

## Teach M2
AAB+signing first, account/tester clocks start at Gate 1A, privacy
inventory per SDK, staged rollout, no publish without approval.
