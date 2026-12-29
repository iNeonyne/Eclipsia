#!/usr/bin/env bash
# Arena updater build: base pack baseline + APK + delta PCK patch + manifest.
# Usage: tools/build_arena_update.sh base-pack|apk|patch <N>
# Channel: GitHub release tag "arena-updates" (manifest + patch_v<N>.pck).
# APK releases: versioned tag v0.1.0-arena-preview.<code>. GitHub only.
# Delta patch needs the baseline pack of the shipped APK; keep it preserved
# in studio/evidence/arena-updater-2026-12-29/ (never overwrite).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$(cd "$ROOT/.." && pwd)/studio/evidence/arena-updater-2026-12-29"
B="${BLAZIUM:-$HOME/workspace/tools/bin/blazium}"
export JAVA_HOME="${JAVA_HOME:-$HOME/workspace/tools/jdk-17}"
export ANDROID_SDK_ROOT="${ANDROID_SDK_ROOT:-$HOME/workspace/tools/android-sdk}"
export ANDROID_HOME="${ANDROID_HOME:-$HOME/workspace/tools/android-sdk}"
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:--Djava.io.tmpdir=$HOME/workspace/tools/tmp-export}"
mkdir -p "$OUT" "$HOME/workspace/tools/tmp-export"
case "${1:-}" in
  base-pack)
    "$B" --headless --path "$ROOT" --import
    "$B" --headless --path "$ROOT" --export-pack Android "$OUT/base_v0.1.0-arena-preview.2.pck"
    ls -lh "$OUT/base_v0.1.0-arena-preview.2.pck" ;;
  apk)
    "$B" --headless --path "$ROOT" --import
    "$B" --headless --path "$ROOT" --export-debug Android "$OUT/Eclipsia-v0.1.0-arena-preview.2-android-debug.apk"
    ls -lh "$OUT/Eclipsia-v0.1.0-arena-preview.2-android-debug.apk" ;;
  patch)
    N="${2:?usage: build_arena_update.sh patch <N>}"
    BASE="$OUT/base_v0.1.0-arena-preview.2.pck"
    [ -f "$BASE" ] || { echo "missing baseline $BASE"; exit 2; }
    cp "$ROOT/export_presets.cfg" "$OUT/.export_presets.bak"
    restore() { cp "$OUT/.export_presets.bak" "$ROOT/export_presets.cfg"; }
    trap restore EXIT
    python3 - "$ROOT/export_presets.cfg" "$BASE" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); s = p.read_text()
s = s.replace('patches=PackedStringArray()', f'patches=PackedStringArray("{sys.argv[2]}")')
s = s.replace('patch_delta_encoding=false', 'patch_delta_encoding=true')
p.write_text(s)
PY
    "$B" --headless --path "$ROOT" --import
    "$B" --headless --path "$ROOT" --export-patch Android "$OUT/patch_v$N.pck"
    restore; trap - EXIT
    python3 "$ROOT/../game/tools/build_update_manifest.py" \
      --pck "$OUT/patch_v$N.pck" --patch-version "$N" \
      --base-version 0.1.0-arena-preview.2 \
      --url "https://github.com/iNeonyne/Eclipsia/releases/download/arena-updates/patch_v$N.pck" \
      --out "$OUT/update_manifest.json" \
      --notes "Arena patch v$N: small PCK content update, no APK redownload."
    ls -lh "$OUT/patch_v$N.pck" "$OUT/update_manifest.json" ;;
  *) echo "usage: $0 [base-pack|apk|patch <N>]" >&2; exit 2 ;;
esac
