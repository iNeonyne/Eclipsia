#!/usr/bin/env bash
# Eclipsia update build: base APK + delta PCK patch + manifest.
#
# Usage:
#   game/tools/build_update.sh apk            # debug APK candidate
#   game/tools/build_update.sh base-pack      # full PCK (delta baseline)
#   game/tools/build_update.sh patch <N>      # delta patch_v<N>.pck + manifest
#
# Outputs land in build/update/ (repo root). Publishing (approved
# 2026-12-29, APK on GitHub): upload APK + base pack to a versioned
# prerelease; upload patch_v<N>.pck + update_manifest.json to the
# fixed "updates" release tag the in-game updater polls. Never
# force-push; exclude .github/workflows/studio-workflow.yml from any
# source push (token lacks workflow scope).
#
# Delta proof 2026-12-29: full pack 130 MB, no-change delta patch
# 287 KB. Delta only works when the preset's patches= points at the
# baseline pack, so this script sets it temporarily and restores the
# preset file afterwards (trap), whatever happens.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
GAME="$ROOT/game"
OUT="$ROOT/build/update"
B="${BLAZIUM:-$HOME/workspace/tools/bin/blazium}"
export JAVA_HOME="${JAVA_HOME:-$HOME/workspace/tools/jdk-17}"
export ANDROID_SDK_ROOT="${ANDROID_SDK_ROOT:-$HOME/workspace/tools/android-sdk}"
export ANDROID_HOME="${ANDROID_HOME:-$HOME/workspace/tools/android-sdk}"
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:--Djava.io.tmpdir=$HOME/workspace/tools/tmp-export}"
mkdir -p "$OUT" "$HOME/workspace/tools/tmp-export"

cmd="${1:-}"
case "$cmd" in
  apk)
    "$B" --headless --path "$GAME" --import
    "$B" --headless --path "$GAME" --export-debug Android "$OUT/Eclipsia-v0.1.0-android-debug.apk"
    ls -lh "$OUT/Eclipsia-v0.1.0-android-debug.apk"
    ;;
  base-pack)
    "$B" --headless --path "$GAME" --import
    "$B" --headless --path "$GAME" --export-pack Android "$OUT/base_v0.1.0.pck"
    ls -lh "$OUT/base_v0.1.0.pck"
    ;;
  patch)
    N="${2:?usage: build_update.sh patch <version-number>}"
    BASE="$OUT/base_v0.1.0.pck"
    [ -f "$BASE" ] || { echo "missing baseline $BASE (run base-pack first)"; exit 2; }
    cp "$GAME/export_presets.cfg" "$OUT/.export_presets.bak"
    restore() { cp "$OUT/.export_presets.bak" "$GAME/export_presets.cfg"; }
    trap restore EXIT
    python3 - "$GAME/export_presets.cfg" "$BASE" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); s = p.read_text()
s = s.replace('patches=PackedStringArray()',
              f'patches=PackedStringArray("{sys.argv[2]}")')
s = s.replace('patch_delta_encoding=false', 'patch_delta_encoding=true')
p.write_text(s)
PY
    "$B" --headless --path "$GAME" --import
    "$B" --headless --path "$GAME" --export-patch Android "$OUT/patch_v$N.pck"
    restore; trap - EXIT
    python3 "$GAME/tools/build_update_manifest.py" \
      --pck "$OUT/patch_v$N.pck" --patch-version "$N" \
      --base-version 0.1.0 \
      --url "https://github.com/iNeonyne/Eclipsia/releases/download/updates/patch_v$N.pck" \
      --out "$OUT/update_manifest.json"
    ls -lh "$OUT/patch_v$N.pck" "$OUT/update_manifest.json"
    ;;
  *)
    echo "usage: $0 [apk|base-pack|patch <N>]" >&2; exit 2 ;;
esac
