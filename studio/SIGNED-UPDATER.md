# Eclipsia — Signed PCK Updater Spec

> Status: **client built + local tests PASS + preview release published
> 2026-12-30 on owner go; device run NOT RUN.** GDScript client
> `game3d/scripts/updater/` (verify/rollback/manager/boot loader, boot
> loader is main scene), RSA-3072 key `eclipsia-update-2026-1` generated
> outside repo, public key pinned in client, private-key owner backup
> still owed (§9). Local: `studio/updater/test_local.py` 30 PASS
> (Python 9 + GDScript cross-verify/rollback/real-PCK mount + HTTP).
> Release: GitHub pre-release tag `updater-preview`, signed
> `manifest-preview.json` + `eclipsia-preview-3.pck` (version_code 3).
> No APK published. POCO install/download/rollback drill still NOT RUN.
>
> Why this exists: a PCK is not data, it is **code execution** — GDScript
> inside a loaded pack runs with the game's full permissions. The
> 2026-12-29 preview (debug-signed APK `v0.1.0-ch1-preview.1` + 276 KB test
> patch PCK, device install/download **NOT RUN**) had no signature and no
> rollback. That was the P0. Rule from here on: **unsigned = rejected,
> always, no debug exception in shipped builds.**

## 1. Gap analysis — what exists today (checked 2026-12-30)

| Existing | State | Gap vs this spec |
|---|---|---|
| Updater code in repo | **None.** No `load_resource_pack`, no HTTP update check, no verify code anywhere in GDScript. | Whole client (§5–§6) still to build in the base APK. |
| `story/release-plumbing/update-manifest.template.json` | Unity-era template: SHA-256 + size + versionCode, pack/patch placeholders, `packageId` still a Unity placeholder. | Hash only — **no signature**, so anyone who can swap the manifest can swap the hash too. Superseded by §3; keep file as history, do not ship from it. |
| `story/release-plumbing/release-plumbing-plan.md` (363 lines) | Unity-era plan. Principles still right: pack-first, delta next, full APK only with explicit consent showing size, publish only on explicit go, "unproven until it works end-to-end on the phone". | Engine specifics (Addressables/Unity package id) superseded; no signing, no boot-failure rollback. This spec inherits the principles, replaces the mechanics. |
| Preview channel proof | APK + 276 KB patch PCK published 2026-12-29 under specific approval; in-game download **NOT RUN** on device. | No evidence the update path works at all yet — §8 test plan is the gate, not this document. |

Dedupe note: this file is the single updater authority. Do not fork a second
manifest format; extend §3 with a schema bump instead.

## 2. Trust model in one paragraph

The base APK ships with one or more **pinned RSA public keys** (§9). A
release is a PCK plus a **signed manifest** (§3) naming the PCK's SHA-256,
size, version and minimum base-APK version. The client verifies the
signature over the manifest *before trusting anything in it*, then verifies
the downloaded PCK against the signed hash, and only then loads it (§5).
HTTPS/GitHub is transport, not trust: a compromised mirror, a swapped
release asset or a MITM can at worst cause a rejected update, never code
execution. The private signing key never touches the repo, CI logs, or chat.

**Algorithm choice:** RSA-3072, PKCS#1 v1.5 + SHA-256 ("RS256"). Not the
newest option, but it is what Blazium/Godot's built-in `Crypto` class
verifies in GDScript with zero GDExtension/native-plugin risk on Android.
Ed25519 would need a native plugin — parked unless that changes. RSA-2048 is
the floor if key size ever matters; do not go below it.

## 3. Signed manifest format (schema 1)

One JSON envelope per release per channel, published next to the PCK:

```json
{
  "manifest": {
    "schema": 1,
    "game": "Eclipsia",
    "channel": "preview",
    "version": "0.1.0-ch1-preview.2",
    "version_code": 2,
    "min_base_version_code": 1,
    "pck": {
      "file_name": "eclipsia-preview-2.pck",
      "size_bytes": 1234567,
      "sha256": "<64 hex chars>",
      "url": "https://github.com/iNeonyne/Eclipsia/releases/download/<tag>/eclipsia-preview-2.pck"
    },
    "save_schema": 1,
    "mandatory": false,
    "published_at": "2026-12-30T00:00:00Z",
    "notes_url": "https://github.com/iNeonyne/Eclipsia/releases/tag/<tag>"
  },
  "signature": {
    "alg": "RS256",
    "key_id": "eclipsia-update-2026-1",
    "value": "<base64 RSA signature>"
  }
}
```

Field rules:

- **Signed bytes** = the `manifest` object alone, JSON with sorted keys,
  compact separators, UTF-8. (Reference implementation:
  `studio/updater/updater.py:canonical`.) Any edit to any manifest field —
  including "fixing" the hash to match a tampered PCK — breaks the signature.
- `version_code`: monotonic integer, +1 per published build on that channel,
  never reused, never derived from the version string (inherited from the
  release-plumbing plan, still correct). Client rejects
  `version_code <= installed` — this kills downgrade and replay of an old,
  vulnerable-but-validly-signed pack.
- `min_base_version_code`: oldest base APK allowed to load this pack. Bump
  it whenever the pack needs newer engine/boot-loader features. Below it,
  the client must offer a full APK update instead of loading the pack.
- `save_schema`: save format the pack writes. A pack that migrates saves
  must still let the *previous* pack load them, or rollback (§6) becomes
  data loss. If that is impossible, the release is APK-only, not a PCK.
- `mandatory`: true only for save-corrupting/security fixes; still never
  auto-downloads without showing size (consent principle, §1).
- Unknown fields: client ignores them (forward compatibility); unknown
  `schema` or `alg`: client rejects.

## 4. Channels

| Channel | Audience | Manifest location | Notes |
|---|---|---|---|
| `internal` | Studio devices only | GitHub pre-release / local file | May be signed with the same key; never linked publicly. |
| `preview` | Current testers (the 2026-12-29 preview line) | GitHub release asset `manifest-preview.json` | Where the updater proves itself first. |
| `stable` | Public, later | GitHub release asset `manifest-stable.json`; Play track when §10 applies | Only after preview has survived real updates + one rollback drill. |

Rules: channel is **pinned in the base APK build**, not user-switchable in
release builds; a manifest for another channel is rejected even if validly
signed (tested, §8); version codes are monotonic per channel; promoting a
build preview → stable means re-signing a stable manifest for the same PCK
hash, never copying the preview envelope.

## 5. Client flow (to build in the base APK — does not exist yet)

Boot loader scene is the APK's main scene; the game itself lives in packs.

1. Read `user://updates/state.json`:
   `{active, previous, pending, boot_attempts, blacklist[]}` (version codes).
2. If `pending` exists: increment `boot_attempts`, persist *before* loading.
   If `boot_attempts >= 2` with no boot-ok marker → rollback (§6), don't load it.
3. Verify the pack about to load **every boot**, not just at download time
   (storage can be tampered between boots): signature → channel →
   min-base → version monotonicity → size → SHA-256. Any failure: fall back
   to `previous`, then to the pack bundled in the APK. Never load unverified.
4. `ProjectSettings.load_resource_pack(path, false)`; on `false`, treat as
   boot failure (rollback path), not as "continue without content".
5. Game main scene, once it reaches the menu and loads/creates a save,
   writes the boot-ok marker: `active = pending, previous = old active,
   pending = null, boot_attempts = 0`. Only now is the update real.
6. Update check (menu, not mid-gameplay): fetch channel manifest → verify
   signature → if newer and not blacklisted, show version + download size →
   on consent, download to `user://updates/staging/` → verify size+hash →
   move to `user://updates/pack-<version_code>.pck`, set `pending`, prompt
   restart. Interrupted downloads resume or restart cleanly; a partial file
   in staging is never loadable.

GDScript verify sketch (shape only — implement + test with the client lane):

```gdscript
var crypto := Crypto.new()
var key := CryptoKey.new()
key.load_from_string(PINNED_PUBLIC_KEY_PEM, true)  # public-only, pinned in APK
var digest := HashingContext.new()  # SHA-256 of canonical manifest bytes
# crypto.verify(HashingContext.HASH_SHA256, digest_bytes, signature_bytes, key)
```

Canonical-JSON in GDScript must byte-match §3 exactly (sorted keys, compact,
UTF-8, no float formatting surprises — keep manifest numbers integers).
This byte-match is the #1 integration risk; §8 includes a cross-check test
where GDScript verifies a manifest signed by `updater.py` and vice versa.

## 6. Keep-previous + rollback

- Keep exactly **previous + active** packs on disk (plus staging during a
  download). Delete older only after a newer pack has boot-ok'd. Storage cap
  is a feature: two packs, no archaeology.
- **Automatic rollback:** pending pack fails to boot-ok twice (crash, load
  failure, verify failure) → blacklist that `version_code`, active stays at
  previous known-good, player sees "update X didn't start, you're back on
  the previous version" — never a boot loop, never a dead game.
- **Blacklisted versions are never re-offered**, even if the manifest still
  advertises them; the fix ships as a higher `version_code`.
- **Manual rollback** (support/debug): a signed manifest cannot force a
  downgrade (§3 monotonicity). If a bad-but-booting pack must be pulled,
  ship the old content re-signed under a *new higher* version_code.
- Saves: rollback must not corrupt saves — see `save_schema` rule in §3.
  Test with a save written by the new pack, loaded by the previous (§8).

## 7. Small downloads / delta

Order of preference, smallest first (inherited principle):

1. **Split packs** (do this first): base APK carries engine + boot loader +
   minimal content; game content splits into a few packs (e.g. core /
   chapter1 / audio). An update downloads only changed packs, each with its
   own signed manifest entry. This is how the 276 KB test patch stays small
   at real scale. Schema 1 signs one pack per manifest; multi-pack = schema
   2 (list of packs, one signature over the list) — bump when splitting,
   don't pre-build it now.
2. **File delta (BUILT 2026-12-31, owner "Make the delta"):** schema 2
   signed manifest carries full target inventory `files[{path,sha256,size}]`
   + `deleted[]` tombstones + `delta_from_version_code`; `pck` is a delta
   pack with only changed/added files (`studio/updater/delta.py` diff,
   `make_delta_pack.gd` pack), optional `full_pck` for clients skipping
   versions (partial delta refused without it). Unchanged models/code are
   not re-downloaded. Deletes are tombstones — a PCK overlay cannot remove
   base-APK files, so content lookups honour `UpdateClient.is_deleted()`;
   physical removal happens at next full pack/APK. Rollback keeps previous
   pack + inventory; prune keeps active+previous+pending only. Tests:
   `test_delta.py` 7/7 + `test_delta.gd` 10/10 + `test_local.py` ALL PASS;
   proof delta pack 11,668 B (2 files) vs full 131,352 B (69 files).
   NOT RUN: POCO download/restart/rollback drill, publishing a schema-2
   release (owner approval per release).
3. **Binary delta** (parked): `zstd --patch-from` / bsdiff between pack
   versions, manifest signs the *result* hash + the required *source* hash;
   client applies patch only if installed pack hash matches source exactly,
   then verifies result hash before pending. Add only if split-pack sizes
   actually hurt on POCO-class connections; it is complexity + a new failure
   mode, and the result-hash check makes it safe but not free.
4. **Full APK**: only with explicit consent showing size; required when
   `min_base_version_code` is not met or the engine/boot loader changes.

## 7b. Resume, progress, channels, forced, save migration (2026-12-31)

- **Resume:** interrupted downloads keep `staging/pack-<vc>.pck.part` +
  `staging/download.json` pinning it to one signed pack (vc+sha256+size+
  channel). Next attempt sends `Range: bytes=<offset>-`; 206 appends,
  200 (range ignored) replaces, complete-but-unverifiable is discarded.
  Size+SHA-256 still gate install — a bad resume can never load.
- **Progress:** `update_progress_detail` {downloaded,total,percent,
  speed_bps,eta_sec,text}; demo panel shows MB, %, speed, ETA.
- **Channels:** internal/beta/preview/stable, per-channel manifest URL,
  persisted in state; switching only where `ALLOW_CHANNEL_SWITCH`
  (test builds), version codes monotonic so beta→stable waits for newer.
- **Forced:** signed `mandatory: true` or installed below
  `min_supported_version_code` → `update_required`, auto-download,
  panel not dismissible. Signature is verified BEFORE any offer/forced
  decision, so an unsigned manifest can never force anything.
- **Save migration tests:** v0→v1 migrate + round-trip, future-version
  save rejected untouched, corrupt main → .bak, rollback leaves saves
  intact (`studio/updater/test_save_migration.gd`).

## 7c. Expiry, rollout, kill switch, telemetry, repair, metered/storage, base inventory (2026-12-31)

Owner: "Add them" (updater-research adopt list). All fields are signed
manifest fields; signature still verified before any decision.

- **Manifest expiry:** signed `expires_at` (unix). fresh → stale
  (14-day grace: still offered with warning, can NEVER force) →
  expired (not offered). Legacy manifests without it stay offerable;
  new releases must set it. Expiry never blocks booting an
  already-installed pack (offer-path only).
- **Staged rollout:** signed `rollout_percent` 0–100; client cohort =
  sha256(install_id:version_code) % 100 (identical GDScript/Python).
  install_id is random per install, persisted in state, no device ids.
- **Kill switch:** signed `halted: true` or `rollout_percent: 0` stops
  offers + forced for that version; `blacklisted_version_codes` kills
  named versions inside a newer manifest.
- **Telemetry:** minimal events (kind, patch_id, version, channel,
  result, bytes, error_code, install_id, ts) queued locally as capped
  JSON lines (`user://updates/telemetry.jsonl`); sent only if an
  endpoint URL is configured (none yet — local queue only, honest).
  patch_id = signed field or `<channel>-<vc>-<sha8>`, for crash/feedback.
- **Repair/verify:** `UpdateManager.verify_install()` re-verifies the
  active pack (signature+hash; corrupt → rollback) and hashes inventory
  files into a missing/mismatched re-download report
  (`repair_report` signal). Exported-build res:// remapping makes
  content mismatches advisory; pack hash is the hard gate.
- **Metered/storage gate:** before download, free-space precheck
  (remaining + full segment worst case + 5 MB margin; previous pack
  kept) always blocks; metered connection >50 MB (unknown >200 MB)
  warns via `update_metered_warning` and waits for consent — forced
  updates bypass the metered warn, never the storage block. Platform
  layer sets `connection_type` (Godot has no reliable metered API).
- **Bundled base inventory:** `game3d/base_inventory.json` ships in the
  APK (generated by `studio/updater/make_base_inventory.py`, regenerate
  at every base build). version_code 0 = bundled, so the first release
  manifest sets `delta_from_version_code: 0` and the first update
  already deltas. Stale inventory = bigger first delta, never unsafe.
- Tests: `test_gaps.py` + `test_gaps.gd` (bucket values cross-checked
  GDScript↔Python). POCO drill still NOT RUN; nothing published.

## 8. Test plan (local first; device gate before any real update)

Prototype already run locally 2026-12-30 — `studio/updater/test_updater.py`,
throwaway RSA-3072 key generated in `/tmp`, deleted with the temp dir,
**9/9 PASS**:

| # | Case | Expected | Result |
|---|---|---|---|
| 1 | Valid signed update | accepted | PASS |
| 2 | One byte flipped in PCK | reject (hash) | PASS |
| 3 | Manifest hash edited to match tampered PCK | reject (signature) | PASS |
| 4 | Unsigned manifest | reject | PASS |
| 5 | Unknown `key_id` | reject | PASS |
| 6 | `min_base` above installed base | reject, offer APK | PASS |
| 7 | Downgrade/replay version_code | reject | PASS |
| 8 | Cross-channel manifest | reject | PASS |
| 9 | Pending boot fails twice → previous active, bad version blacklisted | rollback | PASS (state-machine simulation) |

Still **NOT RUN** (required before first real signed update ships):

- GDScript client verify byte-matches `updater.py` canonical form, both
  directions (sign in Python → verify in Blazium; sign fixture → verify in Python).
- Full loop on POCO: install base APK → in-game download → restart → new
  pack active; then a deliberately broken pack → automatic rollback on device.
- Save written by new pack loads under previous pack after rollback.
- Interrupted download (kill app / airplane mode mid-download) → no partial
  pack ever loads; retry succeeds.
- Storage: two packs + staging fit comfortably; old pack actually deleted.

## 9. Keys — generation, pinning, backup (no key generated in this lane)

- One **update-signing keypair** (RSA-3072), separate from the Android APK
  signing keystore (§10). Private key: offline, never in repo/CI/chat;
  `.gitignore` already blocks `*.pem`/`*.key`/`*.keystore` — keep it that way.
- Public key pinned in the base APK; `key_id` names it
  (`eclipsia-update-<year>-<n>`). Rotation: ship a base APK pinning old+new,
  sign with new, drop old in the next base. A pack can never introduce a
  new trusted key — only a base APK can.
- **Backup requirement (before first signed release):** private key +
  passphrase in the owner's password manager **and** one offline copy
  (USB/printed) stored separately. Loss = no future PCK updates for existing
  installs, ever; compromise = attacker code execution on every install
  until a new base APK with a new pinned key replaces it. Treat accordingly.
- Signing happens on the owner's/studio machine at release time via
  `studio/updater/updater.py:sign`; record key_id + manifest hash in the
  release notes.

## 10. ⚠️ OWNER DECISION NEEDED — package name + release keystore

The current preview APK is **debug-signed**. Android will not update an
installed app in place if the signing certificate changes, so the
debug-signed preview **cannot update in place to a release-signed build** —
testers would uninstall/reinstall (and lose local saves unless exported).
Decide **before widening the preview**, because every new tester on the
debug build is a future forced reinstall:

1. **Final package id** (e.g. `com.<owner>.eclipsia` — owner's call, permanent
   once on Play).
2. **Release keystore**: generate once, back up like §9 (password manager +
   offline copy). Loss without Play App Signing = cannot update existing
   installs ever again. No keystore was generated or touched in this lane.
3. Then: release-signed preview build → testers reinstall once → all future
   updates (APK and PCK) flow in place.

**Play internal testing** (adopt when preview widens, per research item 11):
$25 one-time developer account, **manual first upload by owner**, internal
track for testers. Two consequences to decide then: (a) Play App Signing
holds the app signing key, owner keeps an upload key — loss becomes
recoverable; (b) Play policy restricts downloading executable code outside
Play — for the Play build, prefer Play tracks/AAB for code updates and keep
the PCK updater for the direct/GitHub channel, or get a policy check before
shipping self-updating packs through Play. Do not discover this at review.

## 11. What this lane did / did not do

- Did: gap analysis (§1), this spec, `studio/updater/updater.py` reference
  sign/verify, `studio/updater/test_updater.py` — 9/9 PASS locally, keys in
  `/tmp` only, deleted after the run.
- Did not: publish anything, generate any real key/keystore, touch secrets,
  build the GDScript client (§5 is a spec, next lane), run anything on device.
