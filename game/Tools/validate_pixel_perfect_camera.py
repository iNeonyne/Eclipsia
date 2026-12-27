"""Pixel-perfect camera validator (bible-gap ticket 4/5).

Mirrors Assets/Core/PixelPerfectCameraMath.cs in Python and cross-checks
the C# constants/wiring, so the phone-resolution table is verified even
without Unity. Contract: integer 48-PPU texel scaling only inside the
deviation band (shrink <=10%, grow <=15% of the designed 6.0 ortho
half-height), snapped fallback at the exact designed ortho outside it,
final camera snapped to the screen-pixel grid inside the clamp bounds.
Two-tier conflict is asserted as measured fact: both 48 and HD 128
integer needs 384 screen px/unit (4608 px tall render) -- not a phone.

This proves the maths and wiring only. On-device shimmer/readability at
120 FPS still needs a POCO capture; dynamic resolution below scale 1
degrades integer texels (asserted below, flagged for the ladder owner).

Usage: python3 validate_pixel_perfect_camera.py [--self-test]
"""
from __future__ import annotations

import math
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validator_common import Reporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_PPU, HD_PPU, WORLD_PPU = 48, 128, 256
TARGET_ORTHO = 6.0
MAX_SHRINK, MAX_GROW = 0.10, 0.15

# C# constant resolution (QA fix 2026-12-26): the C# side moved its
# literals behind ArtSpec indirection (BasePpu = ArtSpec.LegacyBasePpu),
# so the old literal string-match ("BasePpu = 48") went stale and failed
# on correct code. Parse and resolve the const chain numerically instead:
# strictly stronger -- a changed value anywhere in the chain, a renamed
# constant, or an unresolvable expression all fail, while a pure
# refactor that keeps the values passes.
_CONST_RE = re.compile(
    r"public\s+const\s+(?:int|float|double)\s+(\w+)\s*=\s*([^;/]+);")


def parse_cs_consts(text: str) -> dict[str, str]:
    """Map const name -> raw RHS expression for one C# source text."""
    return {name: rhs.strip() for name, rhs in _CONST_RE.findall(text)}


def resolve_const(qualified: str, scopes: dict[str, dict[str, str]],
                  _seen: tuple[str, ...] = ()) -> float | None:
    """Resolve "Class.Name" to a number, following Class.Name references
    into that class's scope (so WorldPpu = ArtSpec.WorldPpu is not a
    self-cycle). None if missing, cyclic, or not number/reference."""
    if qualified in _seen or "." not in qualified:
        return None
    cls, name = qualified.rsplit(".", 1)
    rhs = scopes.get(cls, {}).get(name)
    if rhs is None:
        return None
    if re.fullmatch(r"[+-]?[\d.]+f?", rhs):
        return float(rhs.rstrip("f"))
    if re.fullmatch(r"\w+\.\w+", rhs):
        return resolve_const(rhs, scopes, _seen + (qualified,))
    if re.fullmatch(r"\w+", rhs):  # same-class reference
        return resolve_const(f"{cls}.{rhs}", scopes, _seen + (qualified,))
    return None


def cs_constants_ok(scopes: dict[str, dict[str, str]]) -> tuple[bool, str]:
    """Exact-value contract between the C# constants and this mirror."""
    expected = {
        "PixelPerfectCameraMath.BasePpu": BASE_PPU,
        "PixelPerfectCameraMath.HdPpu": HD_PPU,
        "PixelPerfectCameraMath.WorldPpu": WORLD_PPU,
        "PixelPerfectCameraMath.CommonIntegerPixelsPerUnit": 384,
        "PixelPerfectCameraMath.MaxShrinkFraction": MAX_SHRINK,
        "PixelPerfectCameraMath.MaxGrowFraction": MAX_GROW,
        "ElyraMetrics.CameraOrthoHalfHeight": TARGET_ORTHO,
        "ArtSpec.WorldPpu": WORLD_PPU,
        "ArtSpec.LegacyBasePpu": BASE_PPU,
        "ArtSpec.LegacyHdPpu": HD_PPU,
    }
    got = {name: resolve_const(name, scopes) for name in expected}
    bad = {n: (got[n], want) for n, want in expected.items()
           if got[n] is None or abs(got[n] - want) > 1e-9}
    # ElyraMetrics.PixelsPerUnit is the wired character density: legacy
    # 48 today, flips to WorldPpu 256 when Elyra's native sheet lands
    # (ElyraMetrics comment). Either declared tier is correct; any
    # other value (e.g. Unity's 100 default) is drift and fails.
    ppu = resolve_const("ElyraMetrics.PixelsPerUnit", scopes)
    if ppu not in (float(BASE_PPU), float(WORLD_PPU)):
        bad["ElyraMetrics.PixelsPerUnit"] = (ppu, f"{BASE_PPU} or {WORLD_PPU}")
    detail = ", ".join(f"{n.rsplit('.', 1)[1]}={got[n]}" for n in expected)
    detail += f", PixelsPerUnit={ppu}"
    if bad:
        detail += f" MISMATCH {bad}"
    return not bad, detail

# (label, width, height) landscape phones; height drives the solve.
PHONES = [
    ("POCO X6 Pro class 2712x1220", 2712, 1220),
    ("2400x1080", 2400, 1080),
    ("2340x1080", 2340, 1080),
    ("1920x1080", 1920, 1080),
    ("2640x1200", 2640, 1200),
    ("1600x720 budget", 1600, 720),
    ("3120x1440 flagship", 3120, 1440),
]


def solve(height_px: int, target_ortho: float = TARGET_ORTHO, base_ppu: int = BASE_PPU):
    """Mirror of PixelPerfectCameraMath.Solve."""
    best = None
    for k in range(1, 9):
        ortho = height_px / (2 * base_ppu * k)
        deviation = ortho / target_ortho - 1
        if deviation < -MAX_SHRINK or deviation > MAX_GROW:
            continue
        if best is None or abs(deviation) < abs(best[2]) - 1e-6:
            best = (k, ortho, deviation)
    if best is None:
        s = height_px / (2 * target_ortho)
        return {"integer": False, "scale": 0, "ortho": target_ortho,
                "deviation": 0.0, "texel": s / base_ppu, "hd_texel": s / HD_PPU,
                "grid": 1 / s}
    k, ortho, deviation = best
    return {"integer": True, "scale": k, "ortho": ortho, "deviation": deviation,
            "texel": float(k), "hd_texel": base_ppu * k / HD_PPU,
            "grid": 1 / (base_ppu * k)}


def snap_axis(value: float, grid: float) -> float:
    return math.floor(value / grid + 0.5) * grid


def validate() -> Reporter:
    r = Reporter("pixel-perfect camera (phone resolutions)")
    rows = []
    for label, width, height in PHONES:
        s = solve(height)
        rows.append(f"{label}: {'k=' + str(s['scale']) if s['integer'] else 'fallback'} "
                    f"ortho={s['ortho']:.3f} dev={s['deviation'] * 100:+.1f}% "
                    f"texel={s['texel']:.2f}px hdTexel={s['hd_texel']:.2f}px "
                    f"view={2 * s['ortho'] * width / height:.1f}x{2 * s['ortho']:.2f}u")
        if s["integer"]:
            r.check(f"{label}: integer texel inside deviation band",
                    s["texel"] == s["scale"]
                    and -MAX_SHRINK <= s["deviation"] <= MAX_GROW, rows[-1])
        else:
            r.check(f"{label}: snapped fallback keeps designed ortho",
                    s["ortho"] == TARGET_ORTHO, rows[-1])
    print("\n".join("  " + row for row in rows))

    poco = solve(1220)
    r.check("POCO class is integer scale 2", poco["integer"] and poco["scale"] == 2)
    r.check("1080p is integer scale 2", solve(1080)["scale"] == 2)
    r.check("720p/1440p are honest fallbacks (no 25% view change)",
            not solve(720)["integer"] and not solve(1440)["integer"])
    r.check("both tiers integer would need lcm(48,128)=384 px/unit "
            "(4608px render for 12u view: measured conflict, flagged)",
            math.lcm(BASE_PPU, HD_PPU) == 384 and 384 * 12 == 4608)
    r.check("HD texel at scale 2 is 0.75 screen px (non-integer, flagged)",
            poco["hd_texel"] == 0.75)
    # Dynamic resolution 0.85 (quality ladder) breaks integer texels:
    # effective height 1037, texel = 1037/(2*ortho)/48 != integer.
    eff_texel = (1220 * 0.85) / (2 * poco["ortho"]) / BASE_PPU
    r.check("dynamic-res 0.85 degrades integer texels (ladder conflict, flagged)",
            abs(eff_texel - round(eff_texel)) > 0.1, f"effective texel={eff_texel:.2f}px")

    grid = poco["grid"]
    samples = [0.0, 0.001, -0.001, 3.14159, -7.77, 100.004]
    r.check("snap lands on grid within half a screen px (incl. negatives)",
            all(abs(snap_axis(v, grid) / grid - round(snap_axis(v, grid) / grid)) < 1e-6
                and abs(snap_axis(v, grid) - v) <= grid / 2 + 1e-9 for v in samples))

    # C# sync: constants (resolved through ArtSpec indirection) and
    # wiring must match this mirror exactly.
    scopes = {cls: parse_cs_consts((ROOT / rel).read_text())
              for cls, rel in (
                  ("PixelPerfectCameraMath",
                   "Assets/Core/PixelPerfectCameraMath.cs"),
                  ("ElyraMetrics", "Assets/Core/ElyraMetrics.cs"),
                  ("ArtSpec", "Assets/Core/ArtSpec.cs"))}
    camera_cs = (ROOT / "Assets/Presentation/GreyboxCamera.cs").read_text()
    constants_ok, detail = cs_constants_ok(scopes)
    r.check("C# constants resolve to mirror values "
            "(48/128/256/384, band 0.10/0.15, ortho 6.0)",
            constants_ok, detail)
    r.check("GreyboxCamera wires solve + snap-within-bounds, rig untouched",
            "PixelPerfectCameraMath.Solve" in camera_cs
            and "SnapWithinBounds" in camera_cs
            and "CameraRigMath" in camera_cs
            and "Confiner" not in camera_cs)
    return r


def self_test() -> int:
    """Mutation checks: the band logic must reject the unsafe scales."""
    r = Reporter("pixel-perfect camera self-test (synthetic)")
    r.check("720 k=1 (+25% grow) is outside the band",
            720 / (2 * 48 * 1) / TARGET_ORTHO - 1 > MAX_GROW)
    r.check("1440 k=3 (-16.7% shrink) is outside the band",
            1440 / (2 * 48 * 3) / TARGET_ORTHO - 1 < -MAX_SHRINK)
    r.check("exact reference 1152 solves to ortho 6.0 k=2",
            solve(1152)["ortho"] == 6.0 and solve(1152)["scale"] == 2)
    r.check("snap halves round deterministically",
            snap_axis(0.5, 1.0) == 1.0 and snap_axis(-0.5, 1.0) == 0.0)
    # Mutation checks for the C# constant resolver: correct indirection
    # passes; every value drift / breakage must fail (never silently
    # pass because a string moved).
    good = {
        "PixelPerfectCameraMath": parse_cs_consts(
            "public const int BasePpu = ArtSpec.LegacyBasePpu;"
            "public const int HdPpu = ArtSpec.LegacyHdPpu;"
            "public const int WorldPpu = ArtSpec.WorldPpu;"
            "public const int CommonIntegerPixelsPerUnit = 384;"
            "public const float MaxShrinkFraction = 0.10f;"
            "public const float MaxGrowFraction = 0.15f;"),
        "ElyraMetrics": parse_cs_consts(
            "public const float PixelsPerUnit = ArtSpec.LegacyBasePpu;"
            "public const float CameraOrthoHalfHeight = 6.0f;"),
        "ArtSpec": parse_cs_consts(
            "public const int WorldPpu = 256;"
            "public const int LegacyBasePpu = 48;"
            "public const int LegacyHdPpu = 128;"),
    }
    r.check("resolver: ArtSpec indirection with correct values passes",
            cs_constants_ok(good)[0], cs_constants_ok(good)[1])
    flipped = {cls: dict(s) for cls, s in good.items()}
    flipped["ElyraMetrics"]["PixelsPerUnit"] = "ArtSpec.WorldPpu"
    r.check("resolver: Elyra density flipped to declared 256 tier passes",
            cs_constants_ok(flipped)[0])
    mutations = [
        ("LegacyBasePpu 48->50", "ArtSpec", "LegacyBasePpu", "50"),
        ("LegacyHdPpu 128->96", "ArtSpec", "LegacyHdPpu", "96"),
        ("WorldPpu 256->128", "ArtSpec", "WorldPpu", "128"),
        ("band shrink 0.10->0.25", "PixelPerfectCameraMath",
         "MaxShrinkFraction", "0.25f"),
        ("ortho 6.0->7.5", "ElyraMetrics", "CameraOrthoHalfHeight", "7.5f"),
        ("PixelsPerUnit -> Unity default 100", "ElyraMetrics",
         "PixelsPerUnit", "100f"),
        ("BasePpu reference renamed/broken", "PixelPerfectCameraMath",
         "BasePpu", "ArtSpec.NoSuchConstant"),
        ("BasePpu expression unresolvable", "PixelPerfectCameraMath",
         "BasePpu", "48 * 2"),
    ]
    for label, cls, const_name, rhs in mutations:
        mutated = {c: dict(s) for c, s in good.items()}
        mutated[cls][const_name] = rhs
        r.check(f"mutation rejected: {label}",
                not cs_constants_ok(mutated)[0],
                cs_constants_ok(mutated)[1])
    print(r.render())
    return 0 if r.ok else 1


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--self-test" in argv:
        return self_test()
    report = validate()
    print(report.render())
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
