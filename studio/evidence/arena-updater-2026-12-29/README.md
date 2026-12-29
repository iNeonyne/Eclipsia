# Arena updater proof — 2026-12-29

Blazium arena GitHub small-PCK updater. GitHub only, no Play/CDN.

- Base APK: Eclipsia-v0.1.0-arena-preview.2-android-debug.apk
  36,418,827 B, package com.eclipsia.game.arena, versionCode 2, ARM64,
  debug-signed, INTERNET + ACCESS_NETWORK_STATE.
  preview.1 had no updater/INTERNET, so preview.2 is the updater base.
- Delta patch: patch_v1.pck 12,544 B vs base PCK 1,225,896 B (1.02%)
  vs APK (0.034%). Built with export-patch + patch_delta_encoding
  against preserved base_v0.1.0-arena-preview.2.pck (keep, never overwrite).
- Channel: GitHub release tag arena-updates (update_manifest.json + patch).
  Updater autoload mounts user://updates patch before main scene,
  verifies SHA-256+size every boot, base_version + repo-host guard,
  prompts download (KB) then restart.
- Patch v1 changes update_content.json home/status note only (proof content).
- Proof: numbered_base_vs_patched.png (base pack run, then same base
  pack with patch mounted: "Patch v1 applied"). Autowork 6 tests/32 asserts.
- NOT RUN: device install/download/restart on POCO, user verdict.
  Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.
- Future patch: edit content, tools/build_arena_update.sh patch <N+1>,
  upload patch+manifest to arena-updates (replace assets), explicit
  approval per publish. Engine/permissions/native/updater-boot changes
  still need a new APK (new base_version + new baseline pack).
