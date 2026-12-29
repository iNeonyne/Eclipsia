# Addressables + keystore decision preparation — 2026-12-29

Status: **preparation only.** No Unity project created by this lane, no
keystore created, no password requested or used, nothing published,
no push/APK. Chapter 1 NOT READY, Gate 1A 0/18, final art 0.
Unity 7000.0.0b2 editor + Android module + Personal licence verified
in parallel lane; project/APK/update proof NOT RUN.

Checked on disk 2026-12-29: no `*.keystore`/`*.jks` in repo, no
`addressables_content_state.bin`, no Unity `ProjectSettings/` yet.
Addressables 4.2.0 tarball cached/verified in
`studio/evidence/unity-plugins-2026-12-29/` (133,449,045 B).

## Recommendation (decision for user)

### 1. GitHub test catalog channel

- Host: GitHub Releases on the existing public repo
  `iNeonyne/Eclipsia`, **new fixed tag `unity-updates`** (separate
  from Blazium `updates` tag so channels never collide).
- Stable remote catalog load path baked into first Unity build, e.g.
  `https://github.com/iNeonyne/Eclipsia/releases/download/unity-updates/`
  — **this path cannot change after ship** (Playbook 146 §4), so it
  must be chosen before first build, not after.
- Immutable versioned filenames, never replace an asset under the
  same name: `catalog_<contentSeq>.json/.hash`,
  `bundle_<group>_<contentSeq>_<hash>.bundle`, plus our
  `update_manifest.json` (contentSeq, base version, size, SHA-256
  per file). Old catalogs stay downloadable = rollback target.
- No GitHub token in APK; anonymous download needs public
  repo/release (already true; user approved APK on GitHub
  2026-12-29). Avoid api.github.com (rate limits); deterministic
  release-download URLs only.
- Groups: `Cannot Change Post Release` = large/static shipped in
  APK; `Can Change Post Release` = small/frequent remote bundles
  (chapter content, dialogue, grey meshes). Addressables Analyze
  before every content build.
- Runtime layer (ours, Addressables alone is not this): check
  catalog → show download size → download to staging → verify
  size + SHA-256 (+ signed manifest later) → apply at safe scene
  boundary/restart → rollback to previous catalog on failure →
  save snapshot before apply. Deliberate bad-patch test must
  recover without reinstall/save loss (Playbook 146 §6H).
- Code/native/engine/permission/bootstrap changes still need a
  new APK. Addressables = content updates only; no script-hotfix
  promise.
- Play later: AAB + Play Asset Delivery + Play In-App Updates,
  GitHub self-updater removed from Play flavour. Test channel
  decision does not lock Play channel.

### 2. Durable keystore (before first Unity APK)

- One Android keystore, created once, used for every Unity test
  APK so updates install over previous builds. Switching key =
  uninstall/reinstall + save-loss risk. Blazium debug APK already
  cannot upgrade to Unity APK (signing break, known).
- Passwords: **secure vault capture only, never chat/repo/docs.**
  Keystore creation waits for user go + vault capture step; this
  lane deliberately did not create one.
- Backup: keystore file in **two places outside the repo**
  (e.g. user's own storage + second copy), fingerprint (SHA-256
  of signing cert) + creation date + alias recorded in build
  ledger (fingerprint is public-safe; password/key never in repo).
- Restore proof: verify fingerprint from a backup copy once
  before proof verdict, not after shipping.
- Update-manifest signing key (later, if signed manifests):
  private key outside repo/vault, public key in APK; losing it =
  new APK with new public key.
- Package id + versionCode monotonic + contentSeq separate must
  be fixed at same time as keystore (identity trio).

### 3. Proof gate (G3, before migrate verdict)

All NOT RUN until Unity proof project exists:

1. Addressables remote catalog enabled **before first player
   build**; `addressables_content_state.bin` preserved/archived
   per published build (losing it = full redownload risk).
2. First APK installs on POCO; small content change published to
   `unity-updates`; in-game download shows size, applies, restart
   shows change; download size ≪ full APK (PCK parity target:
   276 KB test patch vs ~130 MB full pack).
3. Bad-patch rollback test passes; offline start passes; save
   survives update + rollback.
4. Keystore fingerprint verified from backup; second APK signed
   same key installs over first without uninstall.
5. One-command build fails closed on missing keystore record,
   content-state, licence row, or catalog URL.
6. Independent QC (maker ≠ QC), user verdict. Device/FPS/touch/
   listening/playtest still owed separately.

## Decisions needed from user

1. Approve GitHub `unity-updates` test catalog channel + stable
   URL above (baked into first build, hard to change later).
2. Approve creating the durable keystore via secure-vault
   password capture, and name the two backup locations.
3. Package id for Unity build (keep existing or new — affects
   install-over/save identity).

Nothing above is executed until user answers; proof project can
be built grey/local in parallel, but first *published* APK waits
for 1+2.
