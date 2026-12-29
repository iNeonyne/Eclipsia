# Small updates — GitHub-only setup (next build)

User direction 2026-12-29: use every way to make updates small because changes
and additions will be frequent; **first-install size does not matter**;
**GitHub hosting only — no Play Store, no CDN.** Nothing in this note publishes
anything. Current channel: GitHub Release tag `unity-updates` (see
`PUBLISHED.md`). Apply from the next build cycle; do not change Addressables
settings mid-APK-build.

## Core principle

GitHub Releases gives plain file downloads: no delta patching, no per-device
splits, no resumable Addressables bundle downloads. So the update download is
exactly: **signed manifest + remote catalog + catalog `.hash` + every bundle whose hash changed**.
Everything below exists to make that set as small as possible:

1. Most content never changes remotely — bake it into the APK (first install
   size is free, per user).
2. What does change remotely lives in many small, single-purpose bundles, so
   one edit re-downloads one small bundle, not a chapter.
3. Remote bundles use the strongest compression (LZMA).
4. Code changes are batched and rare; everything tweakable is data.

## 1. Group layout (implemented by `SmallUpdatesSetup.cs`, next build)

Run once before the next player build:
`Eclipsia/Updater/Apply Small-Updates Setup` menu, or
`Unity -batchmode -quit -projectPath <EclipsiaProof> -executeMethod Eclipsia.Editor.Updater.SmallUpdatesSetup.Apply`.
Re-run it after `Check for Content Update Restrictions` too: the generated
"Content Update" patch group defaults to LZ4/PackTogether, and `Apply()`
re-configures any such group to LZMA/ByLabel before the update build.
`RemoteChannelSetup.SetupAndBuild` now calls `Apply()` first for the same reason.
It is idempotent and does not build or publish.

| Group | Path | Update restriction | Bundle mode | Compression | Contents |
|---|---|---|---|---|---|
| Bootstrap | Local | Prevent Updates (static) | Pack Together | LZ4 | Updater UI, fonts, fallback art, shared deps used offline (no scenes) |
| Local Scenes | Local | Prevent Updates (static) | Pack Separately | LZ4 | Every shipped scene, one bundle each — in a Pack Together group one changed scene drags all scenes into the patch |
| Default Local Group | Local | Prevent Updates (static) | Pack Together | LZ4 | Stable shipped content |
| Remote Data | Remote (GitHub) | Can Change | Pack Together By Label | **LZMA** | JSON tables, dialogue, config, flags — one label per system |
| Remote Ch1 | Remote (GitHub) | Can Change | Pack Together By Label | **LZMA** | Chapter scenes/prefabs/art/audio — one label per area |
| Remote Shared | Remote (GitHub) | Can Change | Pack Together By Label | **LZMA** | Stable chapter-only shared deps, one label per dependency family |
| Remote Updates | Remote (GitHub) | Can Change | Pack Together By Label | **LZMA** | Existing test asset; keep for channel proof |

Why this shape:

- **Static local groups + content-update workflow:** when a shipped asset must
  change, `Check for Content Update Restrictions` moves only the changed
  assets (and dependents) into a small remote patch group. The player
  downloads just those, not the local bundle again. This only works if
  `addressables_content_state.bin` from the shipped APK build is preserved —
  archive it with every APK release, never regenerate casually.
- **Pack Together By Label:** a bundle is re-downloaded whole when any asset
  inside changes. Labels are the blast-radius control. **Exactly one label
  per entry** — bundles form per unique label-set, so multi-label entries get
  their own bundle and unlabeled entries collapse into one. One specific
  label per independently-changing system/area; no broad labels, never mix
  frequently-edited data with stable art in one label. Audit labels before
  every content build. Target bundle sizes: data labels ≤ ~500 KB,
  art/scene labels ≤ ~5 MB. Too many tiny bundles bloats the catalog and
  download concurrency — split by change frequency, not per file.
- **LZMA for remote:** smallest download; Addressables recompresses into the
  cache on device, so load cost is paid once. LZ4 stays for local bundles
  (fast load from APK; size there is free).
- **Shared dependencies explicit:** assets referenced by several bundles get
  duplicated into each bundle unless they live in their own group. Put shared
  deps in Bootstrap (if needed offline) or Remote Shared (chapter-only), and
  run Addressables **Analyze → Check Duplicate Bundle Dependencies** before
  every content build.
- **Catalog hygiene (script sets these):** remote catalog on, catalog update
  on startup off (consent flow owns it), optimize catalog size on, GUIDs and
  folder keys excluded from catalog (load by address/label only), labels and
  addresses included, bundle names append hash (immutable, cache-safe),
  CRC on, cache on, retry count 3, redirect limit 10 (GitHub download URLs
  redirect to signed asset URLs).

## 2. Remote data — change without a new APK

Ship in Remote Data (Can Change, GitHub):

- Balance/enemy/quest/skill/spawn/loot/price/timer tables, feature flags,
  event schedules — versioned JSON, schema version in every file, APK rejects
  unknown major schema and falls back to baked defaults.
- Dialogue/story text + localisation strings.
- New enemy/skill/quest *instances* composed from existing components + data.
- Scenes/prefabs/sprites/animation/audio whose script/component types already
  exist in the installed APK.
- Kill switches + `minAppVersionCode` mandatory-APK prompt via signed manifest.

Design rule: if a tweak needs a code edit, first make it a table value.
Bake generic data-driven systems (FSM, quest, dialogue, telegraph, HUD) and
stub future component types into the APK ahead of the content that uses them.

## 3. What still forces a full APK (batch, ship rarely)

New/changed C#, new component types, new shader variants, Unity/package
upgrades, AndroidManifest/permissions, package id, signing key, SDK levels,
native libs, updater/bootstrap code, save-format breaks. IL2CPP cannot load
downloaded code; no downloadable-code tricks.

When an APK is unavoidable, keep it as small as GitHub allows:

- **ARM64 only** (already set: `AndroidTargetArchitectures: 2`). One APK for
  the POCO class; never fatten it with ARMv7/x86. If other ABIs are ever
  needed, publish per-ABI APKs (`AndroidBuildApkPerCpuArchitecture`) with
  distinct versionCodes — player downloads only theirs.
- IL2CPP + strip engine code (already on) + managed stripping as high as
  tests allow; remove unused packages/modules before release builds.
- ASTC textures, capped max sizes, Read/Write off; compressed audio
  (Vorbis), mesh compression. These shrink every future APK re-download too,
  even though first-install size itself doesn't matter.
- No OBB/split binary for GitHub installs; Addressables does that job.

## 4. GitHub channel rules

- One fixed tag: `unity-updates`. Remote.LoadPath baked into the APK:
  `https://github.com/iNeonyne/Eclipsia/releases/download/unity-updates/`
- **Immutable, hash-named bundles.** Never replace an asset under the same
  name; a changed bundle gets a new hash name. Old bundles stay on the
  release: players who skip versions only download bundles they don't have
  cached, and rollback is just a signed manifest pointing back.
- Catalog filename is tied to bundleVersion (`catalog_0.1.0.bin` + sibling `catalog_0.1.0.hash`); each APK
  version keeps its own catalog assets on the channel.
- Manifest: ECDSA-signed (key outside repo — back it up), `contentSeq`
  monotonic, `minAppVersionCode`, sizes + SHA-256 per file, rollback block.
  Publish order: bundles first, catalog + hash next, manifest last — a player
  must never see a manifest pointing at missing files.
- Limits (GitHub Docs, checked 2026-12-29): each release asset under 2 GiB,
  up to 1000 assets per release, no total-size or bandwidth limit. Bundle
  targets above keep us far from the asset-count limit; if the channel ever
  approaches it, start a `unity-updates-2` tag for new APKs only.
- No token in the APK; public release, anonymous download.

## 5. Per-update checklist

1. Edit data/content; assign correct group + single-purpose label.
2. Analyze: duplicate dependencies, bundle sizes vs targets.
3. Content update build from the shipped APK's preserved content state
   (Check for Content Update Restrictions first if static assets changed,
   then re-run `SmallUpdatesSetup.Apply` to fix the generated patch group).
   Never rename the generated "Content Update" group and never use the
   preview window's "Apply and Continue" — both bypass the LZMA re-configure.
4. Generate + sign manifest (`UpdateManifestBuilder`), bump `contentSeq`.
5. Publish to `unity-updates` **only with explicit approval for that
   publish**: bundles → catalog/hash → manifest → SHA256SUMS.
6. Verify download URLs + SHA-256 unauthenticated; device proof on POCO:
   patch download size shown = changed bundles only, decline, offline,
   rollback. (Device proof still NOT RUN as of 2026-12-29.)
7. Fold into a fresh APK base when cumulative patch size approaches
   ~30–50% of the base, or every ~5–10 patches.

## Honest limits

- A code bug in the installed APK cannot be patched remotely; flags can only
  disable the broken feature until the next APK.
- Interrupted bundle downloads restart that bundle (no resume) — another
  reason bundles stay small.
- GitHub is the chosen host (user, 2026-12-29): no Play Asset Delivery, no
  Play in-app updates, no CDN. If that ever changes, this doc gets revised,
  not silently extended.
- Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0 — unchanged.
