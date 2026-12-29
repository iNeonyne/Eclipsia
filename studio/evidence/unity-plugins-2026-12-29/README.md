# Unity day-1 free plugin stack — prepared 2026-12-29

Status: **prepared only. No migration execution, no Unity project created, editor NOT verified** (`~/workspace/tools/unity7/` empty at check; Unity 7 beta tarball still downloading in parallel lane, 3.5G at last check). No paid plugin, no purchase.

Manifest: `Packages/manifest.json` (pinned, OpenUPM scoped registry for Yarn only).
Cache: `cache/` 169M total. Verify SHA-256 before use; re-resolve in editor and commit generated `packages-lock.json` at proof start.

## Pinned in manifest (Unity 6.7 LTS reproducibility first)

| Package | Pin | Source | Licence | Cached |
|---|---|---|---|---|
| URP `com.unity.render-pipelines.universal` | 17.7.0 | Unity core (editor-bundled in 6.7) | Unity Companion | No — core, comes with editor |
| Input System `com.unity.inputsystem` | 6.7.0 | Unity core renumbered in 6.7 (registry fallback 1.20.2) | Unity Companion | Fallback tarball 14,699,779 B |
| Cinemachine `com.unity.cinemachine` | 6.7.0 | Unity core renumbered in 6.7 (registry fallback 3.1.8) | Unity Companion | Fallback tarball 12,156,168 B |
| Addressables `com.unity.addressables` | 4.2.0 | Unity registry, released for 6000.7 | Unity Companion (LICENSE.md in tarball) | Yes 133,449,045 B |
| glTFast `com.unity.cloud.gltfast` | 6.22.0 | Unity registry stable (7.0.0-exp.2 skipped) | Apache-2.0 (LICENSE.md in tarball) | Yes 1,911,559 B |
| uGUI/TMP `com.unity.ugui` | 2.7.0 | Unity core | Unity Companion | No — core |
| AI Navigation `com.unity.ai.navigation` | 2.0.17 | Unity registry | Unity Companion | Yes 8,890,581 B |
| Test Framework `com.unity.test-framework` | 1.8.0 | Unity core, fixed to editor version in 6.7 | Unity Companion | No — core; **verify/rewrite on first editor open** |
| Yarn Spinner `dev.yarnspinner.unity` | 3.3.2 | OpenUPM (free; Yarn Spinner+ paid not taken) | MIT (LICENSE.md in tarball) | Yes 5,138,549 B |
| DOTween free | 1.3.055 | demigiant.com official zip (not UPM; OpenUPM 404) | DOTween free licence (own licence, commercial use; Pro not taken) | Yes 219,048 B zip, manual import + Utility Panel setup |

DOTween 1.3.055 notes: fix for editor errors in Unity 7 beta, static cleanup warnings in Unity 6.7+. Good candidate under user rule (7 feature/fix proven better), still label beta-risk until device proof.

## SHA-256 (cache)

- DOTween-1.3.055.zip `be66a54805935f18b5c862d9eb1a79cbc8cf372d0c0d4b27ad0cb415441a7c6d`
- com.unity.addressables-4.2.0.tgz `e93e07b48076f8149f95b87251d8042571bcf9e1d3d59574ea436ed65ac86de2`
- com.unity.ai.navigation-2.0.17.tgz `134c5b81d0aa1a0e0705987b1e12048bbc1f702bd978455b436243301240e8d4`
- com.unity.cinemachine-3.1.8.tgz `d5324dedace1d4550343dc7239a90bebbf3a5bfaf5292550e36cb717e6d5eef6`
- com.unity.cloud.gltfast-6.22.0.tgz `451cf3e9d133e597d462ca2ad75a17bc0e3d52ce19bc4f598e5f7218b68b0b6a`
- com.unity.inputsystem-1.20.2.tgz `b166bf4ca7684d12cdfcef4d601f9928095e7f8c6ca0409f861cd8b333331245`
- dev.yarnspinner.unity-3.3.2.tgz `c36898932c5de9e85b2bd7e972ba4e18d23f6ee350de4fd67722a1281a16bea3`

All tarballs verified: gzip OK, `package/package.json` name/version matches filename. Addressables deps include ScriptableBuildPipeline 4.0.3, Profiling Core 1.0.2, Test Framework 1.4.5 (editor resolves). glTFast deps: Mathematics 1.3.3, Burst 1.8.30, Collections 2.6.8. Cinemachine fallback deps: Splines 2.0.0.

## Blockers / honest limits

- Editor not verified: install/login/headless/Android module NOT RUN by this lane. Core packages (URP/Input/Cinemachine/uGUI/Test Framework 6.7 pins) cannot be cached from public registry — they ship with editor; manifest pins may be rewritten by 7 beta editor. Re-pin from generated lockfile at proof start, one plugin at a time with proof.
- Unity 7 beta package compatibility NOT RUN for any plugin. Yarn/DOTween state Unity 2022.3+/6; DOTween 1.3.055 explicitly fixes 7 beta editor errors.
- Addressables remote catalog + content-state must be set before first build (Playbook 146) — not done, proof-slice task.
- DOTween is DLL zip, manual import into Assets/Plugins, Utility Panel setup, generate ASMDEF; not in manifest.json.
- Cache is evidence/staging only; do not commit 169M cache to repo without user approval.
