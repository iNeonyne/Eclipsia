# Free apps for Eclipsia (agents-only)

Installed 2026-12-26 as portable AppImages in `~/workspace/tools/apps/` (525 MB total).
All free/open-source (GPL-family / MIT / BSD as per each project). No sudo, no system install.

## Run recipe (important)

`/tmp` is only 512 MB and fills during AppImage extraction — always point TMPDIR at workspace:

```bash
cd ~/workspace/tools/apps
mkdir -p .tmp .home
TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  ./<App>.AppImage --appimage-extract-and-run <args>
rm -rf .tmp .home   # extraction cache, ~1.3 GB if left
```

- Tiled ships only the xcb Qt plugin: wrap with `xvfb-run -a` instead of offscreen.
- LMMS refuses root: add `--allowroot`.
- `libs/` holds portable `libEGL.so.1` (Ubuntu noble libegl1 deb, extracted) — Tiled/Audacity need it via LD_LIBRARY_PATH above.

## Installed + verified headless (`--version`)

| App | Version | Path | Use |
|---|---|---|---|
| LibreSprite | 1.3 | `apps/LibreSprite.AppImage` (94 MB) | pixel sprite batch/CLI |
| Tiled | 1.12.2 | `apps/Tiled.AppImage` (46 MB) | tile maps, CLI export (xvfb) |
| Inkscape | 1.4.3 | `apps/Inkscape.AppImage` (115 MB) | SVG icons, CLI export |
| LMMS | 1.2.2 | `apps/LMMS.AppImage` (92 MB) | music, headless render (`--allowroot`) |
| Audacity | 4.0.2 | `apps/Audacity.AppImage` (71 MB) | audio edit/CLI |
| LDtk | 1.5.3 | `apps/LDtk.AppImage` (109 MB) | level editor; Electron GUI only — launched under xvfb, no CLI version output |
| ffmpeg | 9.1 | `/usr/bin/ffmpeg` (already present) | capture/encode/trailer |

Sources: official GitHub releases (LibreSprite, mapeditor/tiled, LMMS, audacity, deepnight/ldtk), inkscape.org AppImage. Tiled SHA-256 matched GitHub digest.

## Art-pipeline constraint

Eclipsia production visuals are directly authored 2D pixel art. Blender is retained only as an optional spatial-reference aid; its renders are not production inputs. Sculta is not part of the active art pipeline. See `docs/PIXEL_ART_PRODUCTION_BIBLE.md`.

## Added 2026-12-26 (gap scan)

| App | Version | Path | Use |
|---|---|---|---|
| Git LFS | 3.8.1 | `tools/bin/git-lfs` (14 MB) | large binaries in repo; `PATH=~/workspace/tools/bin:$PATH git lfs …` |
| oxipng | 10.2.1 | `tools/bin/oxipng` (1.1 MB) | lossless PNG shrink for sprites/atlases |
| fontTools | 4.46.0 | python3 (already present) | font inspect/subset; no FontForge needed |
| PIL | 10.2.0 | python3 | validator/packer |
| Blender | 4.2.9 | `tools/blender/blender` | optional spatial/composition reference only; never render production sprites |

Skipped again: Krita (~382 MB, LibreSprite covers), OBS, ImageMagick/sox (PIL/ffmpeg cover), FontForge (fontTools covers), pngquant (oxipng lossless preferred for pixel art).

## Added 2026-12-26 (second gap scan — headless/agent gaps only)

Official GitHub releases, portable in `tools/bin/` (no sudo). SHA-256 verified where upstream publishes sums (scrcpy, gitleaks, astcenc, uv). All smoke-tested headless.

| App | Version | Path | Licence | Use |
|---|---|---|---|---|
| inklecate | 1.2.1 | `bin/inklecate` (62 MB) | MIT | Ink dialogue compiler gate: `inklecate -o out.json story.ink` (compile-check before Unity import; no dialogue drafting until Neonyne says) |
| scrcpy | 5.2 | `bin/scrcpy/scrcpy` (+ bundled adb, 45 MB) | Apache-2.0 | POCO mirror/record/control over USB or Wi-Fi adb for playtest capture: `scrcpy --record=file.mp4` (needs device adb access) |
| gitleaks | 8.30.1 | `bin/gitleaks` (21 MB) | MIT | secret audit before every GitHub push: `gitleaks dir <path> --no-banner` / `gitleaks git .` |
| spright | 4.0.0 | `bin/spright` (1.4 MB) | GPL-3.0 | sprite atlas packer + JSON metadata (spright.conf: output/description/glob); Unity SpriteAtlas stays in-engine route, this is QA/web/external sheets |
| astcenc | 5.7.1 | `bin/astcenc` (3.9 MB, AVX2) | Apache-2.0 | ASTC texture encode/QA for Android budgets: `astcenc -cl in.png out.astc 4x4 -fast` (pixel sprites stay uncompressed unless a ticket proves otherwise) |
| jsfxr | 1.4.1 | `tools/jsfxr/` (npm, node) | Unlicense | deterministic retro SFX synth → WAV from presets/params, no samples: `node -e "const {sfxr}=require('jsfxr');…sfxr.toWave(sfxr.generate('blipSelect'))"`; clean in Audacity/ffmpeg |
| uv / uvx | 0.14.0 | `bin/uv`, `bin/uvx` (38 MB) | MIT/Apache-2.0 | fast Python venv/package runner for agent scripts (`uvx ruff …` on demand, nothing else preinstalled) |

Skipped this scan: Laigter (sprite normal maps — no Linux release, Qt build not worth it; fake lighting in shader/PIL), TexturePacker (paid; spright + Unity cover), Furnace/OpenMPT trackers (LMMS covers), butler/itch (no publish channel decided), bundletool (needs Java; Unity/Gradle cover), ImageMagick (PIL/ffmpeg cover), pandoc/Vale/lychee (docs Space + agents cover), Krita/OBS (as above).

## Added 2026-12-27 (quality apps, Neonyne approved)

| App | Version | Path | Licence | Use |
|---|---|---|---|---|
| Krita | 5.3.5 (git 1706bc8) | `apps/Krita.AppImage` (364 MB, sha256 `05bfa8e1…fa8`) | GPL-3.0 | **concept painting / colour scripts / paintovers only** — never production sprites (LibreSprite, 256 PPU pure 2D) |
| oxipng | 10.2.1 | `tools/bin/oxipng` (already present, re-verified) | MIT | lossless PNG shrink for sprites/atlases; preferred over pngquant for pixel art |
| SoX | 14.4.2 (`14.4.2+git20190427-5build1` debs) | `tools/bin/sox` wrapper → `tools/sox/rootfs/` (2.9 MB) | GPL-2.0/LGPL-2.1 | batch audio: normalise/trim/convert/stat (`sox in.wav out.ogg`, `sox in.wav -n stat`) |
| pngquant | pkg 2.18.0-1build3 (binary prints libimagequant `4.0.3`) | `tools/bin/pngquant` wrapper → `tools/pngquant/rootfs/` (56 KB) | GPL-3.0 | lossy palette PNG shrink; only where lossy is acceptable, oxipng first for sprites |

Gotchas:
- Krita AppImage ships **xcb only** (no offscreen Qt plugin): run via `xvfb-run -a` with the recipe above (TMPDIR/HOME in workspace, `--appimage-extract-and-run`); verified `--version` headless that way. Source: download.kde.org/stable/krita/5.3.5 (5.3.5 chosen over 6.0.5 major).
- SoX/pngquant: Ubuntu noble debs downloaded from azure.archive.ubuntu.com pool and extracted user-local (no system install; `apt-get update` hung via proxy, archive.ubuntu.com 403). SoX format plugins (ogg/mp3/flac/opus-read/wavpack/amr) live in `sox/rootfs/usr/lib/x86_64-linux-gnu/sox/`; libsox's compiled plugin path was patched in the extracted copy to `~/.soxfmt`, and the `tools/bin/sox` wrapper recreates that symlink + sets LD_LIBRARY_PATH. Extra codec libs (libflac14, libmad0, libid3tag0, libopusfile0, libwavpack1, libopencore-amr*) are extracted into the same rootfs. Opus is read-only in SoX (normal). Verified: synth WAV → stat/ogg/mp3/flac conversions.
- This supersedes the "Skipped" Krita/pngquant/SoX notes below.

## Skipped (don't bloat)

- **Krita** — official AppImage is ~382 MB alone; LibreSprite + PIL cover pixel needs. Get later only if painting needed.
- **OBS** — latest Linux build is a 159 MB .deb for Ubuntu 26.04 (this VM is 24.04), needs system install/deps; ffmpeg covers agent capture/encode. Get later only if live streaming needed.

## Godot pipeline audit 2026-12-27 (canon §33 — Godot 4.8, GDScript, `~/workspace/Eclipsia-Godot`)

Audited each app against Godot native TileMapLayer/TileSet, SpriteFrames/
AnimatedSprite2D/AnimationPlayer, texture/audio/SVG import, and audio buses.
Project state at audit: code-built scenes (no TileMapLayer/AnimatedSprite2D/
audio assets yet), PNG import lossless (`compress/mode=0`), mipmaps off,
nearest canvas filter, ETC2/ASTC VRAM import enabled in project settings.
**No new app installed — no clear win over what is already here.** Aseprite
and TexturePacker are paid; Tiled/LDtk/Aseprite importer plugins are
unapproved addons and native routes below are better for agents anyway.

| App | Verdict | Godot-native counterpart / routing |
|---|---|---|
| LibreSprite 1.3 | **KEEP — authoring** | Godot has no pixel editor. Godot replaces only playback/slicing: export sheet PNG (+frame data) → `SpriteFrames`/`AnimatedSprite2D` for frame anims, `AnimationPlayer` for timed/multi-track (hitboxes, VFX, cutscenes). No Aseprite-importer plugin. |
| Tiled 1.12.2 | **REPLACE for production → Godot `TileMapLayer` + `TileSet`** | Native isometric tile shape, terrain autotiling, per-tile physics/navigation/occlusion/custom-data, Y-sort, animated tiles, and `set_cell`/`set_cells_terrain_connect` code generation (agent-friendly, diffable `.tres`/`.tscn`). No TMX importer plugin needed. Tiled demoted to optional greybox/reference only; binary kept (no delete without gate). Same for LDtk (already cut). |
| Krita 5.3.5 | **KEEP — concept only** | No Godot painting equivalent needed; unchanged rule: concepts/colour scripts/paintovers, never production sprites. |
| Inkscape 1.4.3 | **KEEP — icons** | Godot imports SVG but rasterises at a fixed import scale (not runtime vector). Use SVG import for scalable UI icons, exported PNGs where pixel-exact sizes matter. Authoring stays Inkscape. |
| LMMS 1.2.2 | **KEEP — compose** | Godot has no DAW. Render stems/loops → OGG; adaptive playback in-engine via `AudioStreamInteractive`/`AudioStreamPlaylist`/buses, not LMMS. |
| Audacity 4.0.2 | **KEEP — edit/clean** | Godot import does trim/normalise/loop/QOA-or-IMA compression only; no waveform editing, noise cleanup or crossfades. Seamless-loop fixes happen here/SoX, loop points set in Godot `.import`. |
| SoX 14.4.2 | **KEEP — batch audio** | Scriptable trim/convert/level/stat at scale; Godot has no batch CLI for this. Music/ambience → OGG Vorbis (loop-safe), short SFX → WAV (Godot QOA import). Avoid MP3 for loops (encoder padding). |
| ffmpeg 9.1 | **KEEP — capture/encode** | Trailer/capture, OGG encode, loudness measure. Godot `--write-movie` can render deterministic frames if ever needed; ffmpeg still encodes. |
| PIL 10.2.0 | **KEEP — validate/pack** | Godot has no atlas packer or palette/alpha validator (`AtlasTexture` regions are manual). PIL stays validator/packer; spright stays QA/external sheets only. |
| oxipng 10.2.1 | **DEMOTE — repo/web only** | Godot re-encodes PNG → `.ctex` on import; the source PNG is **not** in the APK, so oxipng does not shrink APK or residency. Use only for repo/Docs Space/web images. Real size levers: dimensions, atlas packing, import `compress/mode` (pixel art stays lossless + nearest; VRAM ETC2/ASTC only if a ticket proves no quality loss). Supersedes "run before Godot import/APK sizing" routing. |
| pngquant | **REMOVE from game pipeline** | Lossy palette quantise before import only degrades pixels, and Godot re-encodes anyway — zero APK benefit. Web/docs thumbnails only, never sprites/tiles/UI. Binary kept. |
| astcenc / spright | **DEMOTE (bonus)** | Godot VRAM import (ETC2/ASTC) replaces astcenc for in-game textures; astcenc = QA/budget checks only. |

Stale Unity pointers above (spright "Unity SpriteAtlas", inklecate "before
Unity import") are superseded by this section: atlas route is PIL/spright →
Godot `AtlasTexture`/`SpriteFrames`; Ink compiles before Godot import.

## Engine: Blazium 0.9.149 (2026-12-27, Neonyne — supersedes Godot §33 and Unity)

Eclipsia production engine is **Blazium Engine + GDScript**: MIT Godot
fork, current line built on Godot 4.8. MIT, no engine account/licence
gate, headless import/test/run/export on the VM is the proof route.
This section supersedes the Godot pipeline audit above wherever it
says "Godot" — read TileMapLayer/TileSet, SpriteFrames/AnimatedSprite2D,
AnimationPlayer, `.import`/`.ctex`, AudioStreamInteractive/buses and the
app verdicts (LibreSprite/Tiled-demoted/Krita/Inkscape/LMMS/Audacity/SoX/
ffmpeg/PIL keep; oxipng/pngquant/astcenc/spright demoted) as Blazium
equivalents. Stale Unity pointers earlier in this file (spright
"Unity SpriteAtlas", inklecate "before Unity import", bundletool
"Unity/Gradle cover") are likewise superseded: atlas = PIL/spright →
Blazium `AtlasTexture`/`SpriteFrames`; Ink compiles before Blazium import.

| Item | State |
|---|---|
| Editor | Blazium 0.9.149 pin. `tools/blazium/downloads/BlaziumEditor_v0.9.149_linux.x86_64.zip` present (40,603,648 bytes at audit); install/extract + `--version` verification owned by the port ticket — do not claim installed until proven headless |
| Export templates | **Matching Blazium templates only** for the exact pinned version/channel. Godot/Redot templates do not match a Blazium editor — never mix. Template install state to be recorded by the port ticket |
| Android trap | Blazium 0.9.83–0.9.142 exports install then close on launch (wrong start class); fixed in 0.9.149. Update editor **and** templates, delete any in-project `android/build`, re-export. Never ship an APK from the bad range |
| Project file | `project.blazium` first; Blazium also opens `project.godot`, converting renames it (`.bak` kept, stock Godot then cannot find the project). Cache dir stays `.godot/` — never hand-edit |
| Tests | Autowork headless (`blazium --headless --path <project> --aw-dir=res://tests/gdscript`); read `user://autowork_results.json` |
| Android build | JDK 17 + Android SDK in editor settings; `--install-android-build-template` in-project before Gradle/AAB, reinstall after any engine change; package id `com.eclipsia.game` |
| Off by default | JustAMCP/remote_control/ACP/Hub/Blazium Games store/crash analytics/Steam/Discord modules, experimental traits/structs/Luau — ticket adoption only |
| Proof | Gate 0 and Gate 2 proof is **re-earned in Blazium**; Unity/Godot import/autotest/export/device evidence never carries over. Truth ladder + procedure: `~/workspace/custom-skills/blazium_android_game_builds/SKILL.md` |
| Legacy tools | Godot editor/templates deleted 2026-12-27 after Blazium proof; Unity project reference only — never production, never gate evidence |

## Blazium pipeline 2026-12-27 (supersedes Godot 4.8 / Unity sections above)

Neonyne chose **Blazium Engine** (Godot fork) 2026-12-27; delete non-needed,
do not archive. Blazium is Godot-compatible: GDScript, scenes, `TileMapLayer`,
import system and export presets carry over — pipeline below is the Godot audit
above re-pinned to Blazium, not a new art/audio pipeline.

### Engine pin (in progress — parallel agent downloading/porting, do not re-download)

| Item | Pin / path | Status 2026-12-27 ~05:35 UTC |
|---|---|---|
| Editor | Blazium **v0.9.149** linux x86_64 → `~/workspace/tools/blazium/` (binary + `blazium` symlink once extracted) | `blazium/downloads/BlaziumEditor_v0.9.149_linux.x86_64.zip` present and **still growing** (39→74 MB during this audit, not yet a valid zip) — partial download by parallel agent; NOT extracted/verified yet |
| Headless | `<blazium> --headless --path <project> --import / --export-release / -s script.gd` (same CLI as Godot) | verify `--version` + `--headless --check-only` once download completes; record exact version string here |
| Export templates | matching v0.9.149 templates → `~/.local/share/blazium/export_templates/0.9.149.stable/` (confirm dir name from editor on first run; Godot used `~/.local/share/godot/export_templates/`) | not yet present; must match editor version exactly or Android export fails |
| JDK | **17** Temurin 17.0.21.1+2 at `~/workspace/android-toolchain/jdk/bin/java` (no system java) | verified |
| Android SDK | `~/workspace/android-toolchain/sdk/` — platforms android-34/35/36, build-tools 34.0.0–36.1.0, cmdline-tools 16.0/latest, platform-tools | present; point Blazium Editor Settings → Export → Android at this SDK + JDK 17 above |
| Tests | **Autowork** (Blazium's built-in test framework) headless via editor CLI | adopt for unit/scene tests; no GUT/external addon unless a ticket proves Autowork insufficient |
| Godot 4.8 (old) | deleted 2026-12-27 (tools/godot + godot-toolchain, ~1.6 GB) after Blazium import/autotest/APK proof; debug keystore moved to tools/blazium/keystores/ |

### App audit for Blazium (keep / replace / demote)

| App | Verdict | Routing |
|---|---|---|
| LibreSprite 1.3 | **KEEP — authoring** | Pure 2D isometric pixel art, 256 PPU. Sheet PNG → `SpriteFrames`/`AnimatedSprite2D`, `AnimationPlayer` for timed tracks. No importer plugin. |
| Krita 5.3.5 | **KEEP — concept only** | Concepts/colour scripts/paintovers; never production sprites. |
| Inkscape 1.4.3 | **KEEP — icons** | SVG import rasterises at fixed scale; export PNG where pixel-exact. |
| LMMS 1.2.2 | **KEEP — compose** | Render OGG stems/loops; adaptive playback in-engine (buses/`AudioStreamInteractive`). |
| Audacity 4.0.2 + SoX 14.4.2 | **KEEP — edit/batch audio** | Clean/loop-fix/convert; music+ambience OGG Vorbis, short SFX WAV (QOA import). No MP3 loops. |
| ffmpeg 9.1 | **KEEP** | Capture/encode/loudness; Blazium `--write-movie` frames if needed. |
| PIL 10.2.0 | **KEEP — validator/packer** | Palette/alpha/atlas validation; `AtlasTexture` regions are manual in-engine. |
| Tiled 1.12.2 | **DEMOTE — greybox only** | Production maps = native **`TileMapLayer` + `TileSet`** (isometric shape, terrain autotiling, per-tile physics/nav/occlusion/custom-data, Y-sort, codegen via `set_cell`/`set_cells_terrain_connect`). No TMX importer plugin. |
| oxipng / pngquant / astcenc / spright | **DEMOTE — repo/web/QA only** | Engine re-encodes PNG→`.ctex` on import; source PNG not in APK. Import compression: pixel art **lossless (`compress/mode=0`) + nearest filter + mipmaps off**; ETC2/ASTC VRAM only if a ticket proves no quality loss. pngquant never on sprites/tiles/UI. |
| inklecate, jsfxr, scrcpy, gitleaks, git-lfs, uv | **KEEP** | Ink compile-check before Blazium import; SFX synth; device mirror; secret audit; LFS; script runner. |
| Blender 4.2.9 | **KEEP — spatial reference only** | Never renders production sprites (pure 2D rule). |
| LDtk 1.5.3, Sculta test, glTF tooling, NeoCube status script | **DELETED 2026-12-27** | See deletions below. |

### Deletions 2026-12-27 (hash/reference-checked, `~/workspace/tools/` only)

Reference check: no live references outside archived crons, agent logs and
Botobia research docs. Game source/canon untouched.

- `apps/LDtk.AppImage` (109 MB, sha256 `8b5cd2b5…a737d3`) — cut long ago; TileMapLayer production, Tiled greybox.
- `sculta-test/` (35 MB) — Sculta not in pipeline.
- `gltf/` (66 MB, glTF-Transform/validator) + `bin/gltfpack` (4.0 MB, `59544104…e7da3`) + `bin/gltfpack-ubuntu.zip` (1.9 MB, `0666d9dc…d06017`) — 3D/Botobia-era; game is pure 2D.
- `neocube-build-status.py` (20 KB, `47313d96…06870e`) — Botobia scrapped.

Deleted after proof: `tools/godot/`,
`wrong-pipeline-test/` (19 MB, not clearly Godot/Unity-only — coordinator call),
Blender (spatial reference), Tiled (greybox).

## Added 2026-12-27 (Sculta, Neonyne approved)
| Sculta | 0.5.1 | `tools/sculta/sculta` (+`sculta-mcp`) | GPL-3.0-or-later | pure-Rust headless 3D polyhedral modelling for agents; official wrong-nebula/sculta release v0.5.1 linux-x86_64-musl, SHA-256 verified `21dab1a6…104d10d` vs release digest + .sha256 asset. CLI only, no GUI/MCP use without approval. |

## Added 2026-12-27 (OpenCode, Neonyne approved)
| OpenCode | 2.6.7 | `tools/opencode/opencode` | MIT | open-source terminal coding agent; official anomalyco/opencode (formerly sst/opencode) release v2.6.7 linux-x64, SHA-256 verified `528ca8f3…87217` vs release digest. `--version`/`--help`/`auth --help` verified. No model/API key configured, no MCP enabled — needs provider login (`opencode auth login` / `/connect`) or free models to code. |

## Added 2026-12-27 (Pixelorama, Neonyne approved)
| Pixelorama | 1.2.5 | `tools/pixelorama/pixelorama` (→ `Pixelorama.x86_64` + `Pixelorama.pck` + `pixelorama_data/`, 80 MB) | MIT | free open-source pixel editor (Godot-based, Orama Interactive); official GitHub release v1.2.5 Linux 64-bit, SHA-256 verified `a0fa82ea…abc9` vs release digest. Headless verified: `./pixelorama --headless --quit -- --pixelorama-version` → `v1.2.5-stable` (Godot 4.8 engine). CLI export: `pixelorama --headless --quit -- file.pxo --export --output out.png` (Pixelorama options after `--`). Native `.pxo` = ZIP (data.json + raw RGBA cel data). |

## Added 2026-12-27 (cosprite, Neonyne approved localhost-only)
| cosprite | 0.1.0 (HEAD 50761a3) | `tools/cosprite/` (npm deps 157 MB, `--ignore-scripts`) | MIT | agent pixel-sprite editor (gracelungu/cosprite); server binds 127.0.0.1:4777 only — never expose (`--host 0.0.0.0` forbidden, it can start agents/shells). Run: `cd tools/cosprite && npm run build && node server/index.mjs`. CLI: `node bin/sprite.mjs info|render|from-png <file.sprite.json>`. Cottage test: `your_files/village-cosprite/` (.sprite.json + render). |

## Added 2026-12-27 (spritefusion-sprite-normals, Neonyne approved)
| spritefusion-sprite-normals | 0.1.0 (HEAD d14b067) | `tools/bin/spritefusion-sprite-normals` (src `tools/spritefusion-sprite-normals/`, Rust in `tools/rust/`) | MIT | normal maps from sprites/sheets/GIF for dynamic 2D lighting (Hugo-Dz). Build: `cargo build --release --locked` (Rust 1.101 user-local). Use: `spritefusion-sprite-normals sprite.png -o sprite_n.png` (defaults strength 1.5/detail 6/shape 1.15, OpenGL green). Engine: normal PNG = data texture, disable sRGB, same size/alpha as colour. Test: `your_files/ch1-assets/normals-test/` shrine+cottage normals + lit previews. |

## Added 2026-12-27 (Lospec palette, Neonyne approved)
| Resurrect 64 palette | 64 colours | `tools/palettes/resurrect-64.hex` + `.gpl` + `.png` + `README.md` | Kerrie Lake via Lospec (credit author; not relicensed) | full-game ramps fitting Eclipsia semantics (plum shadow, teal/blue-green, navy, corruption purple, crystal white). Source https://lospec.com/palette-list/resurrect-64 (.hex fetched 2026-12-27). Cottage palette-lock test `your_files/ch1-assets/palette-test/`: 197,517 colours -> 55/64 used, mean dE76 11.42, posterises/saturates — use as generation/reference palette first, hard lock only on approval. |

## Added 2026-12-27 (Laigter, Neonyne approved)
| Laigter | 1.13.1 AppImage (binary prints 1.12.0; 1.14.0 has no Linux asset) | `tools/laigter/laigter` wrapper → extracted `squashfs-root/usr/bin/laigter` (129 MB with AppImage) | GPL-3.0-or-later | normal/specular/occlusion/parallax maps from sprites (azagaya/laigter), official GitHub release AppImage SHA-256 verified `775572e0…a7c` vs release digest. xcb-only Qt: wrapper sets LD_LIBRARY_PATH to `tools/apps/libs` libEGL + `xvfb-run -a`. CLI: `tools/laigter/laigter --no-gui -d sprite.png -n -c -o -p -l outdir` (suffixes `_n/_s/_o/_p`). Test: `your_files/ch1-assets/laigter-test/` cottage+shrine maps + lit previews — normals plausible, occlusion near-all-white at default (weak), specular = blurry luminance. Supersedes earlier "Laigter skipped, no Linux release" note. |

## Added 2026-12-27 (Pixel Snapper, Neonyne approved despite check)
| spritefusion-pixel-snapper | 1.0.0 (HEAD 02f9315) | `tools/bin/spritefusion-pixel-snapper` (1.5 MB, src `tools/spritefusion-pixel-snapper/`) | MIT (Hugo Duprez) | AI pixel-art grid snapper + palette quantise (Hugo-Dz), Rust CLI. Build: `cargo build --release --locked` (Rust 1.101 in `tools/rust/`). Use: `spritefusion-pixel-snapper in.png out.png [COLORS] [--pixel-size N] [--palette hex,...]`. Test `your_files/ch1-assets/snapper-test/` cottage+shrine 16/32/64/128 colours: auto pixel-size ~5px shrinks 640-tall sprites to ~137px native grid, chunky, high detail lost — too coarse for Eclipsia high-detail style; `--pixel-size 2` + 128 colours (325x320) stays close to original. Verdict: optional cleanup only, not default. |

## Added 2026-12-27 (PixelLight 2D, Neonyne approved)
| PixelLight 2D | 1.1.0 | `Eclipsia-Godot/addons/pixel_light_2d/` (zip kept `tools/pixellight-2d/pixellight-2d-addon-only.zip` 19,154 B, SHA-256 `7b800706…34bc51`) | MIT (Antahonist) | Godot 4.3+ GDScript addon: auto normal maps (`name_n.png` found or generated), lights from glowing pixels / `_emit` image, base/silhouette LightOccluder2D, PLDayNight sun+sky tint+lights at dusk, PLLight presets (Torch/Campfire/Candle/Lantern/Magic/Neon/Moonlight/Lava, follow node). Source https://antahonist.itch.io/pixellight-2d-normal-maps-lights-for-godot — **addon-only zip only; demo town art NOT downloaded/licensed, never use**. Enabled in project.godot `[editor_plugins]`. Test `Eclipsia-Godot/tests/pixellight/shrine_night_test.tscn` (shrine+shrine_n+shrine_emit) real Blazium renderer xvfb capture `your_files/ch1-assets/pixellight-test/preview_shrine_pixellight_night.png`: PLDayNight 21:00 + 5 hand PLLights good. Warning: PLAuto auto-glow on detailed emissive mask made **103 PointLight2D** (preview_shrine_auto103lights.png) — too many for mobile; use few hand lights / merge, normals from spritefusion still preferred. |

## Added 2026-12-27 (rembg + BiRefNet, Neonyne approved)
| rembg | 2.0.98 | `tools/rembg/venv/` (785 MB, Python 3.12 venv, `rembg[cpu,cli]`, onnxruntime 1.32.0) | MIT | AI background removal / asset cutouts. Models in `tools/rembg/models/` via `REMBG_HOME=~/workspace/tools/rembg`: `birefnet-general` (928 MB, MIT weights) + `birefnet-general-lite` (214 MB, Swin-tiny, MIT). **Never use `bria-rmbg`** (CC BY-NC non-commercial). CLI: `REMBG_HOME=~/workspace/tools/rembg tools/rembg/venv/bin/rembg i -m birefnet-general-lite in.webp out.png`. Low-memory direct-ORT script: `tools/rembg/cut.py in out [1024]` (env `BIREFNET_MODEL` to switch). WARNING: BiRefNet fixed 1024×1024 input, CPU inference peak >~2 GB — OOM-killed 2026-12-27 when VM MemAvailable ~1.2 GB (shared cell); run only when several GB free, one image at a time. |

## Added 2026-12-27 (sprite-gen, Neonyne approved — BLOCKED/quarantined)
| sprite-gen | 4.7.0 (HEAD 927b393) | `tools/sprite-gen/` cloned only, NOT installed/run/tested | Apache-2.0 | aldegad/sprite-gen sprite/animation atlas pipeline. Clone failed an execution-risk check on 2026-12-27 — quarantined, do not install/build/run/import until Neonyne explicitly approves going ahead despite the check. Generation routes need own provider credential (codex/grok/gemini/openai) — no paid API per task; offline utilities/extraction/atlas/breathe are the intended test route after approval. Elyra idle/walk test NOT RUN. |

## Update 2026-12-27 (rembg deleted, pixfix quarantined)
- rembg **DELETED** 2026-12-27 at Neonyne's cancel: `tools/rembg/` verified path (venv+models+cut.py, 2.4 GB) removed, verified gone. Supersedes rembg section above. BiRefNet CPU inference was OOM-killed anyway; white-key flood-fill remains the fast cut route.
- pixfix 0.2.0 (HEAD 73ffde4, lovelaced/pixfix) cloned to `tools/pixfix/`, MIT per Cargo.toml/README — clone **failed an execution-risk check**, quarantined: do not build/run/test until Neonyne explicitly approves going ahead despite the check. Intended use after approval: Rust CLI flood-fill/chroma cut (`pixfix process in.png out.png --remove-bg` / `--chroma-key`), grid snap, palette, sheet split; test cut cottage/shrine/Elyra vs current flood-fill edges+speed.

## Update 2026-12-27 (pixfix built, Neonyne approved despite check)
- pixfix 0.2.0 (lovelaced/pixfix, HEAD 73ffde4, MIT) built `cargo build --release --locked -p pixfix` PASS 5m03s, binary `tools/bin/pixfix` 5.8 MB. Supersedes quarantined note above.
- Cut test cottage/shrine/Elyra: `pixfix --no-config process in out --remove-bg --bg-color FFFFFF --no-quantize --min-confidence 1.0 --overwrite` (min-confidence 1.0 = no grid snap, keep detail; grid-size min 2). Speed ~1.0-1.3 s/image. Binary alpha 0/255, near-white edge px cottage 1 / shrine 4 / Elyra 29. Previews `your_files/ch1-assets/pixfix-test/preview_all.png`, manifest.json there.
- Honest: white-key shrine roof has small holes where white highlights connected to bg — use per-asset key colour opposite subject (rule recorded in asset lists/docs/templates 2026-12-27).

## Update 2026-12-27 (combined cut route = default, Neonyne "Use it")
- **Default asset cut route: pixfix chroma (per-asset key colour) + despill/choke.** Generate on key colour opposite/absent from subject (record `key_colour`); `tools/bin/pixfix --no-config process in.png out.png --chroma-key <HEX> --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite` (tune tolerance up for noisy key; 0.05 default bad; `--remove-bg` not default for saturated keys); then choke key-tinted edge px (~1 px, ≤2 passes) + despill/unmix key colour in ~2 px edge band, trim, binary alpha; validate fringe + interior key counts = 0, dark/light/saturated previews.
- Evidence shrine HQ magenta (`your_files/ch1-assets/cut-combined/`): combined 0 fringe / 0 interior, ~1.4 s; pixfix alone 701/20; flood-fill alone 7,682 interior. Caveats: grid-2 slight pixelation, choke trims thin tips.
- Recorded as default in Chapter 1 + village asset lists, `Eclipsia-Godot/docs/ASSETS.md`, `assets/README.md`, `eclipsia_game_dev` SKILL.md + asset-spec template, manifest template (`cut_route` field). rembg deleted, not the route.

## Tooling integrator verdicts 2026-12-27 (internal report `~/workspace/tooling-integrator/TOOLING_REPORT.md`)
- **Cut default:** pixfix chroma (per-asset key) + despill/choke (above). Re-verified shrine: pixfix alone 400 magenta edge px, combined 0.
- **Normal default: spritefusion-sprite-normals (defaults, OpenGL) for architecture, vegetation and stone/emissive alike** — alpha match 100%, moderate even contrast, ~3 s/asset. Laigter (RGB, no alpha, 82 s/3, harsh p5 lit 0.047 on shrine, over-bevel) is a recorded-exception hero tool only, never mixed per-asset (consistency). Comparison: `tooling-integrator/normals/normal_comparison.png` + `metrics.json`.
- **PixelLight 2D:** few hand `PLLight`s only; `PLAuto.lights=false` always (auto-glow = 103 lights on shrine), occluder/normal-apply only. Normals from spritefusion `_n.png`, not addon-generated.
- **Tiled 1.12.2** re-verified headless: greybox/reference only; production = Blazium `TileMapLayer`+`TileSet`, no TMX importer.
- **spright atlas:** batch10 native rects = 3.14x a 2048² sheet (one native sheet impossible). Half-scale test packs all 10 into one 2048×2048, 78.25% occupancy, padding 2, no rotation (`tooling-integrator/atlas/`). Production: multiple ≤2048 sheets at native, or one uniform adopted scale first; pack diffuse/`_n`/`_e` with identical rects.
- **Resurrect 64:** guide/generation reference only, original colours kept, NO hard lock (sampled mean nearest RGB dist 28.9–36.4; hard lock posterises).

## Update 2026-12-27 (sprite-gen installed/tested offline, Neonyne approved despite check)
- sprite-gen 4.7.0 (aldegad/sprite-gen, HEAD 927b393, Apache-2.0) installed user-local: `tools/sprite-gen/.venv/bin/sprite-gen` (venv 102 MB, Python 3.12, Pillow 13.0.0, NumPy 2.5.5; `pip install -e .`). Supersedes quarantined note above. **Offline only, no paid API/provider used** — gen/video routes need own codex/grok/gemini/openai credential, not run.
- Elyra test `your_files/ch1-assets/spritegen-test/`: `unpack-atlas` walk 6x16 cell 160x168 (1.7s, 96 frames) → `compose-atlas` (1.1s) repack **pixel-identical** to our `elyra_walk.png` (960x2688, 0 diff px) + manifest.json frame_layout + Aseprite JSON export (96 frames). `compose-gif` 16 direction GIFs (3.3s; fps defaults 6 on unpack — set fps in request, ours is walk 10). `inspect` PASS no errors/warnings; `inspect-motion` walk S: needs-review (no manual contacts/foot ROI), 1 exact duplicate frame, bbox height 148-150, bottom locked 160, no edge contact.
- Compare vs our sheets: sprite-gen offline does **not** improve art/consistency — same pixels in/out. Value = atlas/manifest/GIF/QA packaging. Our sheets: identity consistent, green fringe 0, bottom mostly locked; walk/run only 5 unique poses per 6 frames (1 duplicate/dir), leg motion subtle. Real animation improvement needs generation provider or new pose sheets, not offline repack.

## Update 2026-12-27 (SpriteTerrain run, Neonyne approved despite check)
- SpriteTerrain 0.4.0 (`waterdolphinkiller/sprite-terrain`, HEAD b702b96, MIT) at `tools/sprite-terrain/`. Tests PASS (`verify_core`, `verify_template`). CLI: `node packages/cli/bin/spriteterrain.mjs generate|template-guide|from-template`. Note: 47-blob is square-tile autotiling (iso = preview), not drop-in 2:1 diamond TileSet; used its auto-seamless (half-shift cosine feather, studio `makeSeamlessImage`) on our grass/plaza/road textures + `from-template` 47-blob atlases (128px) and `generate --proj iso`. Outputs `your_files/ch1-assets/spriteterrain-test/`. Integrated: seamless sources in `Eclipsia-Godot/assets/world/west/ground/seamless_{grass,plaza,road_worn}.png`, sampled world-space into macro ground bake (`west_world.gd _apply_seamless_detail`, rebake `-- --bake-macro-ground` then re-import). Capture `.qc/spriteterrain/briarford_plaza.png`.

## Added 2026-12-27 (Blender re-downloaded, Neonyne approved — 3D Elyra)
- Blender 5.2.4 LTS portable Linux x64 at `tools/blender/blender` (1.2G extracted), GPL. Source official mirror mirrors.ocf.berkeley.edu/blender/release/Blender5.2 (download.blender.org 403 via proxy); tarball SHA-256 verified OK against blender-5.2.4.sha256 (kept in tools/blender/), archive deleted after extract. Verified headless: `blender --version` = Blender 5.2.4 LTS build 2026-11-10 hash cd5dc428cce1 exit 0; background Python OK.
- Bundled addons verified enable headless: rigify, node_wrangler, io_scene_gltf2. Run with `BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts` for portable config/addons.
- TexTools (franMarz/TexTools-Blender master 89cb4cf, GPL) installed `tools/blender-config/scripts/addons/textools/`, zip kept `tools/blender-addons/textools-master.zip` sha256 b21bbc4a…30ec. Verified enable headless TEXTOOLS_OK (harmless previews ResourceWarning on exit). UV layout/texel density/bake tools.
- Material Maker 1.8 (RodZill4, MIT) at `tools/material-maker/material_maker_1_8_linux/material_maker.x86_64` (167M), tarball kept `tools/blender-addons/material_maker_1_8_linux.tar.gz` sha256 8e8eb705…13b3. Verified --help exit 0 (Godot 4.7.2). Procedural PBR + 3D paint, exports Blender/Godot. Headless export needs Vulkan — unverified on this VM (no GPU).
- Already present for 3D Elyra: Krita 5.3.5 (texture paint), Sculta 0.5.1 (primitive reference), pixfix, spritefusion normals.
- AI image-to-3D: no signup/spend done. Free no-signup hosted options researched (Depth3D 1/day, ImageTo3DGenerator 3/day TRELLIS.2, 3D Valley, 3D AI Studio Hunyuan3D-2) — uploading Elyra reference = external send/publish-adjacent, needs Neonyne explicit go + licence/privacy check before use. Local open models not viable here: TRELLIS.2 needs 24GB NVIDIA, TRELLIS 16GB, TripoSR ~6GB/CPU fallback (MIT, low detail). Meshy/Tripo free need signup; free output public/CC-BY or non-commercial — not for hero Elyra without paid/private.

## Added 2026-12-27 (3D tools gap, Neonyne "Get them" — install pending approval)
- Blender Extensions CLI sync OK but download install 403 via proxy for PolyQuilt_Fork, bsurfaces_gpl_edition, print3d_toolbox, mio3_uv, cloudrig, sculpt_subtools, sculpt_layers_multires, EdgeFlow, looptools, edit_mesh_tools, wiggle_bones. No spend/signup.
- Sources cloned to `tools/blender-addons/src/`: PolyQuilt Fork (Dangry98, retopo, fe9d9b6), Mio3 UV 2.2.0 (GPL-3.0-or-later, Blender 5.0+, 5a1a212), 3D Print Toolbox 1.5.0 (GPL-3.0-or-later, mesh cleanup/checks, ae8093b). QRemeshify clone incomplete (empty worktree, auto-retopo GPL-3.0, ksami) — do not use until re-cloned/approved.
- STOPPED before install/enable/headless test: downloaded addon code failed execution-risk check. Needs Neonyne explicit approval to install/enable/run these addons in Blender and verify headless. Sculpt/rig/texture gaps still covered by bundled Rigify + TexTools + Material Maker until then; Open Painter (GPL-3.0, Blender 5.2+) and CloudRig/Sculpt Subtools identified, not downloaded.

## Update 2026-12-27 (Blender addons installed/enabled, Neonyne approved despite check)
- Installed from cloned sources in `tools/blender-addons/src/` into `tools/blender-config/scripts/addons/`: **PolyQuilt_Fork 1.46.8** (manual retopo, GPL-3.0-or-later), **mio3_uv 2.2.0** (UV assistant, GPL-3.0-or-later, Blender 5.0+), **print3d_toolbox 1.5.0** (mesh cleanup/checks, GPL-3.0-or-later; installed from `print3d_toolbox/source/`). Supersedes "install pending approval" note above.
- Enabled + preferences saved (`tools/blender-config/userpref.blend`, with textools). Run Blender with `BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts`.
- Verified Blender 5.2.4: headless `-b --factory-startup` enable all three = `ALL_OK` exit 0; saved-prefs headless load lists all three (+textools; harmless TexTools previews ResourceWarning on exit); GUI under Xvfb enable all three OK. Functional smoke: `uv.mio3_align` present, `mesh.print3d_check_all` on cube = FINISHED. PolyQuilt is a viewport retopo tool — operators/drawing need GUI session.
- Local patch (installed copy only, source clone untouched): `PolyQuilt_Fork/utils/draw_util.py` defers GPU shader creation when `bpy.app.background` (upstream creates shaders at import, which fails headless with "GPU functions for drawing requires the gpu module to be initialized"). GUI behaviour unchanged; re-apply if PolyQuilt is updated/reinstalled.

## Added 2026-12-27 (3D iso tools research — gltfpack reinstalled)
- gltfpack 1.3 (zeux/meshoptimizer, MIT) at `tools/bin/gltfpack` (4.0 MB binary; ubuntu zip 1.98 MB, sha256 `0666d9dc…06017` matched GitHub release digest; binary sha256 `59544104…e7da3`). Headless CLI verified `gltfpack -h` = 1.3. Use: GLB optimize/simplify (`-si`), quantize, KTX2/WebP texture encode. Caution: default merges/prunes nodes — use flags preserving names/skeleton for characters; verify Blazium import after packing, esp. `-c/-cc` EXT_meshopt_compression and `-tc` KTX2 support. Supersedes 2026-12-27 deletion (that was pure-2D era).
- glTF Transform CLI 4.5.1 (@gltf-transform/cli, MIT) at `tools/gltf/node_modules/.bin/gltf-transform` (npm local, --ignore-scripts, 66MB with deps incl. gltfpack npm copy; native `tools/bin/gltfpack` preferred). Verified --version + inspect well GLB + optimize 1.41MB->879KB quantize/512 textures. Use inspect/validate/optimize/dedupe/prune/simplify; never join rigged characters; meshopt/KTX2 only after Blazium+Android import proof.

## Deleted 2026-12-27 (Neonyne: delete unneeded tools)
- Pixelorama (80M), OpenCode (259M + ~/.config/opencode + ~/.local/share/opencode 5.2M), cosprite (247M), sprite-gen (239M) deleted, verified absent. Theme Assist was not installed/present. Tiled + LibreSprite kept.

## Deleted 2026-12-27 (Neonyne: delete not-needed first, 3D mobile pixel-texture direction)
Deleted ~1.6G of 2D-sprite-era tools, verified absent: Tiled (46M), LibreSprite (94M), sprite-terrain (20M), laigter (129M), spritefusion-sprite-normals src+bin (85M), spritefusion-pixel-snapper src+bin (65M), pixfix src+bin (328M), pixellight-2d zip (112K, project addon copy untouched), spright (1.4M), pngquant wrapper+rootfs, rust toolchain (813M, only built deleted Rust tools). All re-downloadable free tools, no game/canon/art touched.
Kept for 3D mobile: Blazium, Blender+addons/config, Sculta, Krita (texture paint), Material Maker, Inkscape (icons), LMMS, Audacity, SoX, jsfxr, gltfpack + glTF Transform, astcenc, oxipng, inklecate, scrcpy, gitleaks, git-lfs, uv, palettes.

## Added 2026-12-27 (new free tools scan — CLI QA, Neonyne "look for new tools")
Playbook finder used first (`workflows/find_playbook.py` → 22-tools-needed,
41-asset-pipeline, 38-security). Installed + headless smoke-tested, free only:
- **gdtoolkit 4.8.0** (MIT) `tools/uv-tools/bin/{gdformat,gdlint,gdparse,gd2py,gdradon}`
  via `uv tool install "gdtoolkit==4.*"` (UV_TOOL_DIR/BIN_DIR under tools/uv-tools).
  Smoke: gdparse project .gd OK, gdlint clean file OK. Caveat: gdformat can lose
  data — `--check`/diff first, engine binary wins disputes.
- **ruff 0.17.8** (MIT) `tools/uv-tools/bin/ruff` — Python/Blender scripts lint+format.
- **Lefthook 2.3.3** (MIT) `tools/uv-tools/bin/lefthook` (uv tool) — git hooks wiring
  gitleaks/gdlint/ruff/shellcheck/validator; hooks bypassable, QA runs commands explicitly.
- **ShellCheck 0.12.0** (GPL-3.0 tool only) `tools/bin/shellcheck` — official GitHub
  linux x86_64 tar.xz; agent shell-script lint.
- **SVGO 4.1.0** (MIT) `tools/node-tools/node_modules/.bin/svgo` (npm --ignore-scripts,
  node-tools 12M total) — SVG icon shrink, preserve viewBox. Smoke OK.
- **glTF-Validator** (Apache-2.0, npm `gltf-validator` JS build, same node-tools) —
  spec gate on Blender GLBs via node validateBytes. Smoke: well v2 GLB errors 0,
  warnings 256 (review warnings, gate on errors=0).
Deferred (researched, not installed): KTX-Software/toktx (until Blazium KHR_texture_basisu
import proof), bundletool (AAB/Play stage), Perfetto trace_processor (device builds),
shfmt, pygltflib/trimesh (overlap), OpenImageIO/libvips (overlap ffmpeg/PIL).
Blender Extensions download still 403 via proxy; Bool Tool 2.1.0 / LoopTools /
EasyWeight / EdgeFlow remain candidates via clone route after approval.
Defer Phantom Camera, LimboAI/Terrain3D (GDExtension Android/Blazium spike first);
skip Dialogic (alpha), inkgd (unmaintained), Interaction Kit, FoliageFlow.

## Added 2026-12-27 (Neonyne approved "Sure": Ucupaint + PAWS + 4 Blazium addons)
- **Ucupaint 3.0.2** (GPL-3.0-or-later, clone HEAD `9fa3f94`) installed
  `tools/blender-config/scripts/addons/ucupaint/`, enabled in saved prefs,
  updater auto-check disabled. Smoke PASS headless (Blender 5.2.4): quick node
  setup + image/solid layers + mask, save/reload intact. Paint strokes/decals
  NOT RUN (GUI). Trap: factory material named `Material` gets targeted —
  unique material name in scripts.
- **PAWS Bakery 0.5.1** (GPL-3.0-or-later, tag v0.5.1, HEAD `f0b2708`;
  Bake Wrangler is paid — skip) installed `.../addons/paws_bakery/`, enabled
  in saved prefs. **LFS trap:** clone's `assets/materials.blend` was a 131B
  Git-LFS pointer; fixed via `tools/bin/git-lfs fetch` + manual copy (hooks
  disabled in this env, `git lfs pull` checkout fails). Any re-clone must
  repeat LFS fetch or baking breaks. Smoke: simple EMIT bake PASS under
  **Xvfb GUI** (timer/modal wait, 64² PNG written, centre pixel = emission
  colour); **FAIL in `-b` background** by design (expects RUNNING_MODAL,
  writes no PNG) — agent bake scripts must use Xvfb GUI mode. Texture-set
  bake / AO/normal maps NOT RUN.
- Existing Blender addons (textools/PolyQuilt/mio3/print3d/glTF/rigify)
  re-verified loading after install.
- **Blazium addons cloned + smoke PASS, NOT integrated into game** (separate
  decision): sources `tools/godot-addons/src/`, scratch project
  `tools/addon-smoke/` (README + logs). All MIT, pure GDScript, no
  GDExtension (Android risk low, device NOT RUN):
  Dialogue Manager 4.3.0 (`e442efb`, needs Godot 4.6+, Blazium 0.9.149 OK;
  `.dialogue` parse + line walk PASS), Godot State Charts 0.22.5
  (`76d226a`; Idle→Run transition PASS), ProtonScatter 4.2.0 (`7198cc0`,
  no tag — pin commit; scatter build → 1 MultiMesh, 12/12 instances PASS;
  strip `demos/` 12M on integration, editor-bake plan), Beehave 2.9.4-dev
  (`fe58915`, after v2.9.3; tree tick SUCCESS PASS). Integration must add
  autoloads (DialogueManager, BeehaveGlobalMetrics, BeehaveGlobalDebugger)
  — plugin list alone doesn't; prefer release tags v4.3.0/v2.9.3 or pin
  commits deliberately. Headless debugger-error noise expected in CI.

## Added 2026-12-28 (HD-2D tools, Neonyne directed)
- COA Tools 2 2.2.1 GPL-3.0-or-later: `tools/blender-config/scripts/addons/coa_tools2` (src `tools/hd2d/coa_tools2` @ a7f2634, github.com/Aodaruma/coa_tools2). Blender 5.2.4 headless enable PASS. Authoring only → native Skeleton2D converter/bake; repo Godot importer unverified.
- Pixelorama 1.2.5 MIT: `tools/pixelorama/pixelorama` (official Linux64 tar.gz sha256 a0fa82eae95abdad19154acd37962590e65b1a425e1784e68aee843203faabc9). Headless version PASS.
- LibreSprite 1.3 GPL-2.0 REVIVED for HD-2D: `tools/apps/LibreSprite.AppImage` 94MB sha256 fd90bddda8135fe00f4a9a9c8c9ebd48f9b07e8782ab269be5c9efb1a851af30. --version PASS.
- Importality 0.4.0 tag MIT (plugin.cfg 0.3.0): `tools/hd2d/importality` (github.com/nklbdev/godot-4-importality), editor-only, NOT integrated; Blazium headless editor load PASS scratch.
- rectpack 0.2.2 Apache-2.0 + Pillow: `tools/hd2d/rectpack-venv`, pack smoke PASS.

## Added 2026-12-28 (more HD-2D tools: cleanup/atlas/lighting)
- Laigter 1.13.1 REVIVED GPL-3.0-or-later: `tools/laigter/laigter` wrapper (libEGL path + xvfb) → extracted AppImage sha256 775572e0fa6cdc9899666965b9a68e72a398dbb1a38b46db86e2fc41da89fa7c verified vs GitHub digest; 1.14.0 no Linux asset. Smoke Elyra 256x384: `_n/_s/_o` PASS same size, no alpha. Hero-exception only.
- free-tex-packer-core 0.5.0 MIT: `tools/node-tools/node_modules/free-tex-packer-core` (npm --ignore-scripts). Smoke: 2 Elyra sprites, padding 4 extrude 2, GodotAtlas → PNG+.tpsheet PASS.
- colorgram.py 1.2.0 MIT: `tools/hd2d/rectpack-venv`. Palette smoke PASS; mask alpha first.
- Unfake.js CLI 0.3.0 MIT (Neonyne go 2026-12-28 despite execution-risk check): built `cargo build --release --locked -p unfake-cli` (Rust `tools/rust/`) → `tools/hd2d/unfake.js/target/release/unfake` 4.1M. Smoke Elyra 256x384: detect scale 7 (painterly, not true pixel grid — Track A no snap), quantize 64 same-size PASS, downscale s2 →127x191. Track B primary; libimagequant arm's-length local only, never embed/ship.
- Sprite Fusion Pixel Snapper 1.0.0 MIT (Neonyne go 2026-12-28 despite check): built `cargo build --release --locked` → `tools/hd2d/spritefusion-pixel-snapper/target/release/spritefusion-pixel-snapper` 1.5M. Smoke Elyra 256x384 `--pixel-size 2` 64c →124x184 PASS. Track B cross-check only, never default detailed cast. Preview `your_files/hd2d-cleanup-smoke/cleanup_smoke_preview.png`.
