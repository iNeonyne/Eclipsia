# unity-updates channel published 2026-12-29
Release: https://github.com/iNeonyne/Eclipsia/releases/tag/unity-updates (prerelease, no APK)
Assets: catalog_0.1.0.bin (1947 B), catalog_0.1.0.hash, remoteupdates_assets_all_a9287693ea557bcc899adfa0ca21098e.bundle (1408 B), update-manifest.json (contentSeq 1, ECDSA P-256 signed), SHA256SUMS.txt. Local copies: published-unity-updates/.
Remote group "Remote Updates" (Remote.BuildPath/Remote.LoadPath, Can Change) with test asset update/test label default; Android content build ServerData/Android/.
Manifest signing: ECDSA P-256, private key OUTSIDE repo ~/workspace/tools/eclipsia-update-signing/private.pem (600), public SPKI embedded in UpdateManifest.cs, runtime rejects invalid signature. Sign: openssl dgst -sha256 -sign private.pem over manifest JSON with signature="__SIGNATURE__", base64 into signature field.
Verified: openssl verify OK; all 5 URLs downloaded, sha256sum -c OK.
NOT RUN: device download/consent/rollback, APK, in-player updater. Android editor reimport very slow (texture ~196s each) after platform switch; content build itself completed.
