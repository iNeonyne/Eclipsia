#!/usr/bin/env python3
"""Validate env/VFX 256 integration (ticket B): every sprite the
EnvVfx256 data references exists in Resources under the naming
standard, Env256 metas keep the 256 PPU / point / no-mip /
Sprite contract, every Env256 canvas fits its Android
maxTextureSize cap (ticket A3-1: Unity downscales the largest
dimension to the cap, so an unsplit sheet over cap ships below
256 PPU even when ASTC/PPU meta checks pass), and the Android
ASTC import policy holds (texture_import_android --check)."""
from __future__ import annotations

import pathlib
import re
import struct
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = ROOT / "Assets" / "Resources" / "Production"

# Sprites referenced by EnvVfx256.cs (stems after the prefix).
TILES = [
    "BaseMarble_A", "BaseMarble_B",
    "BaseMarbleCracked_A", "BaseMarbleCracked_B",
    "TransMarbleMarbleCracked_NW_A",
    "TransMarbleMarbleCracked_NW_B",
    "TransMarbleMarbleCracked_SW_A",
    "TransMarbleMarbleCracked_SW_B",
] + [f"WaterClean_F0{i}" for i in range(1, 9)] \
    + [f"StreamSegment_F0{i}" for i in range(1, 7)] \
    + [f"BankFoamOverlay_F0{i}" for i in range(1, 5)] \
    + [f"Ripple_F0{i}" for i in range(1, 5)]
VFX = [
    "TelegraphLight_Sheet", "TelegraphStandard_Sheet",
    "TelegraphHeavy_Sheet", "DawnbrandArc_Sheet",
    "DualBladeRibbon_Sheet", "HealRing_Sheet",
    "BossSweep_Sheet", "BossSlam_Sheet",
    "SanctuaryCleanse_Sheet", "HitSpark_Sheet",
    "DashTrail_Sheet", "AmbientSmoke_Sheet",
    "AmbientLantern_Sheet", "AmbientLaundry_Sheet",
    "AmbientSignSwing_Sheet", "AmbientGrassSway_Sheet",
]
ENV = ["BannerNavyRedCross"]


def png_size(path: pathlib.Path):
    """(w, h) from the PNG IHDR header, or None. No pixel decode."""
    if not path.exists():
        return None
    head = path.read_bytes()[:24]
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def android_max_texture_size(meta_text: str):
    """Android platformSettings maxTextureSize, or None if absent."""
    m = re.search(r"buildTarget: Android\b.*?maxTextureSize:\s*(\d+)",
                  meta_text, re.S)
    return int(m.group(1)) if m else None


def canvas_cap_failures(metas) -> list[str]:
    """Canvas vs Android cap for every Env256 sprite (A3-1).
    metas: iterable of .png.meta paths. A canvas whose largest
    dimension exceeds the cap is an unsplit sheet: Unity
    downscales it on Android import, so effective density drops
    below 256 PPU. Fix is splitting the sheet (or raising the cap
    with device proof), never silent downscale."""
    failures = []
    for meta in metas:
        png = pathlib.Path(str(meta)[:-len(".meta")])
        rel = png.relative_to(ROOT) if png.is_relative_to(ROOT) else png
        size = png_size(png)
        if size is None:
            failures.append(f"{rel}: missing/unreadable PNG "
                            "(canvas vs Android cap unverifiable)")
            continue
        cap = android_max_texture_size(meta.read_text(errors="ignore"))
        if cap is None:
            failures.append(f"{rel}: no Android maxTextureSize in "
                            ".meta (canvas vs cap unverifiable)")
            continue
        w, h = size
        if max(w, h) > cap:
            failures.append(
                f"{rel}: canvas {w}x{h} exceeds Android "
                f"maxTextureSize {cap} (unsplit sheet; Unity "
                f"downscales largest dimension; effective density ~"
                f"{256 * cap // max(w, h)} PPU, not 256)")
    return failures


def main() -> int:
    failures = []
    checked = 0
    for folder, prefix, stems in (
            ("Tiles", "TIL_Env256", TILES),
            ("VFX", "VFX_Env256", VFX),
            ("Environment", "ENV_Env256", ENV)):
        for stem in stems:
            png = RES / folder / f"{prefix}{stem}.png"
            if not png.exists():
                failures.append(f"missing {png.relative_to(ROOT)}")
            checked += 1
    metas = sorted(RES.glob("*/*Env256*.png.meta"))
    if len(metas) != 109:
        failures.append(f"Env256 metas {len(metas)} != 109")
    for meta in metas:
        t = meta.read_text()
        for want in ("spritePixelsToUnits: 256", "filterMode: 0",
                     "enableMipMap: 0", "textureType: 8",
                     "spriteMode: 1"):
            if want not in t:
                failures.append(f"{meta.name}: missing {want}")
    failures += canvas_cap_failures(metas)
    proc = subprocess.run(
        [sys.executable,
         str(ROOT / "Tools/texture_import_android.py"), "--check"],
        capture_output=True, text=True)
    if proc.returncode != 0:
        # Full drift output: truncating to a tail hid the DRIFT
        # count and cut the first entry mid-line.
        failures.append("Android ASTC policy drift:\n  "
                        + proc.stdout.strip().replace("\n", "\n  "))
    if failures:
        print(f"validate_env_vfx_256: FAIL {len(failures)}")
        for f in failures:
            print("  " + f)
        return 1
    print(f"validate_env_vfx_256: PASS ({checked} referenced "
          f"sprites, {len(metas)} Env256 metas, canvas <= Android "
          "cap for all Env256, ASTC policy OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
