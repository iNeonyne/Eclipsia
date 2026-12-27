#!/usr/bin/env python3
"""Validate env/VFX 256 integration (ticket B): every sprite the
EnvVfx256 data references exists in Resources under the naming
standard, Env256 metas keep the 256 PPU / point / no-mip /
Sprite contract, and the Android ASTC import policy holds
(texture_import_android --check)."""
from __future__ import annotations

import pathlib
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
    proc = subprocess.run(
        [sys.executable,
         str(ROOT / "Tools/texture_import_android.py"), "--check"],
        capture_output=True, text=True)
    if proc.returncode != 0:
        failures.append("Android ASTC policy drift:\n"
                        + proc.stdout[-2000:])
    if failures:
        print("validate_env_vfx_256: FAIL")
        for f in failures[:30]:
            print("  " + f)
        return 1
    print(f"validate_env_vfx_256: PASS ({checked} referenced "
          f"sprites, {len(metas)} Env256 metas, ASTC policy OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
