#!/usr/bin/env python3
"""Android texture-import policy for env/VFX (integrator ticket B).

Decision (Docs/CH1-ENV-VFX-256-INTEGRATION.md): authored 256 PPU
art is displayed at roughly 100 screen px per world unit on the
POCO-class camera, so source texels are downsampled ~2.5x before
they reach the panel. Uncompressed RGBA32 in Resources was the
memory risk (measured in the doc). Android-only override:
  * ASTC 6x6 (3.56 bpp) for large downsampled ground/water/
    ambient art - 9x smaller than RGBA32.
  * ASTC 4x4 (8 bpp) for VFX/telegraphs/props/banners where
    hard alpha edges and signal colours must stay crisp - 4x.
Editor/Standalone stay uncompressed so QC screenshots judge the
authored pixels, not the codec. Point filter, mipmaps off and
PPU are untouched. Cast sheets and UI are excluded (other
owners; cast is the remaining big resident and needs its own
ticket - numbers in the doc). maxTextureSize stays 2048: the
clamp already downscales oversized sheets proportionally and
EnvVfx256View slices by ratio, preserving pivots; raising it
would buy texels the panel cannot show.

Usage: texture_import_android.py [--check]
  default: rewrite .meta Android platformSettings in place.
  --check: report drift, exit 1 if any in-scope meta differs.
"""
from __future__ import annotations

import pathlib
import re
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = ROOT / "Assets" / "Resources"

ASTC_4X4 = 48   # UnityEngine.TextureFormat, verified vs toolchain
ASTC_6X6 = 50
BPP = {ASTC_4X4: 8.0, ASTC_6X6: 128.0 / 36.0}

CAST_PATTERNS = (
    "cast256", "CHAR_", "CRY_", "elyra", "nia_", "maren_",
    "alba_hd", "vey_", "tomas_", "enemy_", "boss_remnant_hd",
    "VFX_Enemy", "VFX_Boss",
)


def classify(rel: str) -> int | None:
    """ASTC format for a Resources-relative PNG, or None=excluded."""
    name = rel.rsplit("/", 1)[-1]
    if "/UI/" in "/" + rel or rel.startswith("Dialogue/"):
        return None
    if any(p in name for p in CAST_PATTERNS):
        return None
    if name.startswith("TIL_") \
            or rel.startswith("Production256/Ground/") \
            or name.startswith("VFX_Env256Ambient"):
        return ASTC_6X6
    return ASTC_4X4


def dims(png: pathlib.Path) -> tuple[int, int]:
    with png.open("rb") as fh:
        head = fh.read(24)
    return struct.unpack(">II", head[16:24])


def clamped_bytes(w: int, h: int, bpp: float) -> float:
    scale = min(1.0, 2048 / max(w, h))
    return int(w * scale) * int(h * scale) * bpp / 8.0


ANDROID_BLOCK = re.compile(
    r"(  - serializedVersion: 4\n"
    r"    buildTarget: Android\n"
    r"    maxTextureSize: )(\d+)(\n"
    r"    resizeAlgorithm: \d+\n"
    r"    textureFormat: )(-?\d+)(\n"
    r"    textureCompression: )(\d+)(\n"
    r"    compressionQuality: \d+\n"
    r"    crunchedCompression: \d+\n"
    r"    allowsAlphaSplitting: \d+\n"
    r"    overridden: )(\d+)")


def main() -> int:
    check = "--check" in sys.argv
    groups: dict[str, list[float]] = {}
    drift = []
    changed = 0
    for png in sorted(RES.rglob("*.png")):
        rel = png.relative_to(RES).as_posix()
        fmt = classify(rel)
        w, h = dims(png)
        before = clamped_bytes(w, h, 32.0)
        if fmt is None:
            key = "excluded (cast/UI, untouched)"
            after = before
        else:
            key = f"ASTC {'6x6' if fmt == ASTC_6X6 else '4x4'}"
            after = clamped_bytes(w, h, BPP[fmt])
            meta = pathlib.Path(str(png) + ".meta")
            if not meta.exists():
                drift.append(rel + ": missing .meta")
                continue
            text = meta.read_text()
            m = ANDROID_BLOCK.search(text)
            if not m:
                drift.append(rel + ": no Android platform block")
                continue
            want = (m.group(1) + "2048" + m.group(3) + str(fmt)
                    + m.group(5) + "1" + m.group(7) + "1")
            if m.group(0) != want:
                if check:
                    drift.append(
                        f"{rel}: Android format={m.group(4)} "
                        f"compression={m.group(6)} "
                        f"overridden={m.group(8)}, want ASTC {fmt}")
                else:
                    meta.write_text(
                        text[:m.start()] + want + text[m.end():])
                    changed += 1
        g = groups.setdefault(key, [0, 0.0, 0.0])
        g[0] += 1
        g[1] += before
        g[2] += after
    total_b = total_a = 0.0
    for key in sorted(groups):
        n, b, a = groups[key]
        total_b += b
        total_a += a
        print(f"{key}: n={int(n)} RGBA32-clamped "
              f"{b / 1048576:.1f} MiB -> Android "
              f"{a / 1048576:.1f} MiB")
    print(f"TOTAL Resources: {total_b / 1048576:.1f} MiB -> "
          f"{total_a / 1048576:.1f} MiB "
          f"({total_b / max(total_a, 1):.2f}x) "
          f"[resident-if-all-loaded model; streaming loads a "
          f"subset]")
    if check and drift:
        print(f"DRIFT {len(drift)}:")
        for d in drift[:20]:
            print("  " + d)
        return 1
    if not check:
        print(f"rewrote {changed} .meta Android overrides")
    else:
        print("import policy OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
