# Third-party assets — Eclipsia

Free only (Neonyne rule). Raw Unity Asset Store files must NOT be
redistributed in the public GitHub repo `iNeonyne/Eclipsia`: they are
gitignored (`Assets/ThirdParty/AssetStore/`, `*.unitypackage`) and a
fresh clone must re-obtain them through the Unity account (My Assets).
Embedded in a built game is allowed under the standard Asset Store EULA;
check each listing's extra terms before shipping anything from it.

## Requested 2026-12-26 (Neonyne: "Get them") — in My Assets, download pending

All 10 requested free assets (these 7 plus EditorAttributes, In-game
Debug Console, Sprite FX Free) were added to the Unity account's
My Assets on 2026-12-26 (verified "1 - 10 of 10 items"). The web
store offers no direct `.unitypackage` download — download/import
happens in Unity (Package Manager > My Assets), still pending.
Status for these 7: **in account, NOT downloaded/imported yet**.
See also `../THIRD_PARTY.md` (imported packages).
Once the `.unitypackage` files are in `~/workspace/Eclipsia/AssetStorePackages/`
(gitignored), run `Tools/import-asset-store-packages.sh`.

| # | Asset | Store URL | Price verified | Intended use / caution |
|---|---|---|---|---|
| 1 | Simple Outline Shader 2D (Roam Moon) | https://assetstore.unity.com/packages/package/408564 | $0.00 (page check 2026-12-26) | Sprite outline/pulse for interactables/enemies. CAUTION: store compatibility table shows Built-in RP "Not compatible" at Unity 6000.6.2f1, URP compatible — verify against 6000.3.31f1 Built-in before use; test mobile cost/sorting. |
| 2 | Timbeaux's 2D Fantasy SFX Pack | https://assetstore.unity.com/packages/audio/sound-fx/timbeaux-s-2d-fantasy-sfx-pack-406196 | $0.00 (page check 2026-12-26) | SFX library to pick/rework; not all fits dark fantasy. |
| 3 | Music For Your RPG | https://assetstore.unity.com/packages/audio/music/music-for-your-rpg-307295 | Free per shortlist 2026-12-26 | 28 tracks reference/backup; check loops/loudness. |
| 4 | Free Epic Fantasy Music Pack | https://assetstore.unity.com/packages/package/382266 | Free per shortlist 2026-12-26 | 33 tracks loop/non-loop; extra terms (no AI training/derivatives) — record before use. |
| 5 | Pixel Art Top Down - Basic (Cainos) | https://assetstore.unity.com/packages/2d/environments/pixel-art-top-down-basic-187605 | Free per shortlist 2026-12-26 | Reference/rework only (32×32 top-down, not iso HD). Import into empty project first — carries project settings; never import settings into Eclipsia. |
| 6 | Pixel UI Kit - Free | https://assetstore.unity.com/packages/2d/gui/pixel-ui-kit-free-panels-buttons-icons-428536 | Free per shortlist 2026-12-26 | UI layout/reference; AI-assisted sprites disclosed; rework before final use. |
| 7 | Dev Notes | https://assetstore.unity.com/packages/tools/utilities/dev-notes-384848 | Free per shortlist 2026-12-26 | Editor-only scene notes/checklists; zero runtime cost. |

Also requested in parallel (separate ticket, not this list):
EditorAttributes, In-game Debug Console, Sprite FX Free.

## Download attempt 2026-12-27 (Neonyne: "Try downloading/importing the useful ones")

Route that worked: Unity CLI `assetlibrary` plugin (installed
2026-12-27; install required accepting the Asset Store Terms/EULA
2024-12-04 via `--accept-eula`, done under Neonyne's download
approval). The plugin catalog indexes individual media assets, not
script/shader/tool packs.

Downloaded to `AssetStorePackages/downloads/` (gitignored, 849 MiB
raw WAV — never commit/redistribute; embedded-in-build only under
standard Asset Store EULA):

- **Timbeaux's 2D Fantasy SFX Pack** — only 6 indexed assets exist in
  the catalog (5 WAV: owl, crackling fire, rain, theme song ×2; plus
  StarPrefab/Stars.png/StarTwinkle.cs). This is NOT a combat SFX
  library; ambient loops only. Full pack contents, if more exist,
  need Package Manager download.
- **Music For Your RPG** (The Sound Guild) — 33 WAV loops/intros,
  44.1 kHz/16-bit, ~396 MiB. Measured loudness −20 to −24 LUFS
  (quieter than our −18 ±2 target; gain-normalise before use).
  Gloomy/Somber/Dark Creepy/Ethereal/Safe Haven fit dark fantasy.
- **Free Epic Fantasy Music Pack** — 66 WAV (33 tracks × loop/non-loop),
  ~489 MiB. Includes 04 Main Menu LOOP (59 s, −28.5 LUFS — very quiet,
  normalise), 03 Intro Ominous, 22 Pause Menu. Extra terms recorded
  earlier (no AI training/derivatives) still apply — re-check listing
  before shipping any track. Agents cannot hear; Neonyne listening
  verdict owed before any track is wired.

Not downloadable via CLI catalog (not indexed; still in My Assets,
need Package Manager > My Assets in a GUI Editor or browser route):
Sprite FX Free - 2D Shaders Sampler (heyheythere; 6 unlit sprite
shaders flash/blink/outline/shine/dissolve/hue-shift + C# helper;
listing: Built-in/URP/HDRP compatible at 6000.3.25f1, free),
Simple Outline Shader 2D (listing rechecked 2026-12-27 still says
Built-in **Not compatible** / URP Compatible at 6000.6.2f1 — our
caution stands; do not count on it for Built-in RP),
Pixel UI Kit - Free (Built-in compatible, free, AI-assisted sprites).

**Timbeaux's 2D Day/Night System** v1.0.5
(https://assetstore.unity.com/packages/tools/game-toolkits/timbeaux-s-2d-day-night-system-351522)
— free, added to My Assets 2026-12-27 (browser route), Built-in + URP
compatible at 6000.2.14f1 per listing. Not downloaded yet (see below).

Headless download retry 2026-12-27 (Sprite FX Free v1.3.0, Day/Night
v1.0.5, Pixel UI Kit - Free v1.0 — all in My Assets, web store offers
only "Open in Unity"): `assetlibrary` owned-catalog search indexes
only individual media files (105 owned: SFX/music packs); shader/
script/UI packs return 0 owned results, so no CLI download. Scratch
project (`/tmp/assetstore-scratch`, Unity 6000.3.31f1) batchmode via
internal Package Manager services (`ServicesContainer` →
`IAssetStoreClient.ListPurchases` / `IAssetStoreDownloadManager.Download`)
resolves and runs, but the Editor session is anonymous
(`isUserLoggedIn=False`, "Access token is unavailable") — Unity CLI
sign-in is not shared with the Editor, and `unity open --batchmode`
does not inject it. GUI-mode Editor under Xvfb hung before
`-executeMethod`. Exact blocker: no Editor UnityConnect session on
this machine (no Unity Hub session handoff). GUI route for an agent:
open a scratch project in a GUI Editor signed into the Unity account
(Hub sign-in first), Window > Package Manager > My Assets, download
each pack, then copy the `.unitypackage` from the Asset Store cache
(`~/.local/share/unity3d/Asset Store-5.x/`) into
`AssetStorePackages/` (gitignored) and evaluate in scratch before any
live-project import. Nothing imported into Eclipsia; no spend.

## Already in project

- Ink runtime (MIT, vendored) — `Assets/ThirdParty/InkRuntime/LICENSE.txt`.
- DOTween — approved exception, gitignored, not in public repo.
