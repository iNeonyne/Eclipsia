#!/usr/bin/env python3
"""QA headless performance + accessibility audit (Chapter 1).

Computes numbers from the live tree -- budget constants parsed from
PerformanceBudgets.cs / EnvAnimation.cs / HudLayout.cs / DialogueBox.cs
/ TouchHud.cs, texture sizes measured from PNG headers under
Assets/Resources (the runtime-loadable set), telegraph windups read
from BossRemnant.cs. It proves budget arithmetic and static sizes
only: static != runtime != visual != device. No POCO FPS/thermal,
touch-feel, or readability verdict can come from this script; those
need the device gate (Gate 1A-Production).

Usage: python3 qa_perf_accessibility_audit.py [--json]
Exit 0 always (audit, not a gate); FAIL/WARN lines are findings for
owners, ranked in Docs/QA-CH1-VERDICT-20261226.md.
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FINDINGS: list[tuple[str, str, str]] = []  # (level, area, text)


def finding(level: str, area: str, text: str) -> None:
    FINDINGS.append((level, area, text))
    print(f"[{level}] {area}: {text}")


def cs_const(path: str, name: str) -> float | None:
    text = (ROOT / path).read_text(errors="ignore")
    m = re.search(rf"\b{name}\s*=\s*([\d.]+)f?\s*;", text)
    return float(m.group(1)) if m else None


def png_sizes(base: pathlib.Path):
    """(count, total_px, [(px, w, h, relpath)]) via PIL if present,
    else PNG IHDR parsing (stdlib)."""
    out = []
    for f in sorted(base.rglob("*.png")):
        try:
            from PIL import Image
            with Image.open(f) as im:
                w, h = im.size
        except Exception:
            data = f.read_bytes()[:24]
            if data[:8] != b"\x89PNG\r\n\x1a\n":
                continue
            w = int.from_bytes(data[16:20], "big")
            h = int.from_bytes(data[20:24], "big")
        out.append((w * h, w, h, str(f.relative_to(ROOT))))
    return out


def perf() -> dict:
    budgets = "Assets/Gameplay/Performance/PerformanceBudgets.cs"
    max_renderers = cs_const(budgets, "MaxActiveRenderers")
    max_props_cell = cs_const(budgets, "MaxPropsPerCell")
    max_cells = cs_const(budgets, "MaxActiveCells")
    max_resident = cs_const(budgets, "MaxResidentBuiltCells")
    ground_per_cell = cs_const(budgets, "MaxGroundRenderersPerCell")
    particles = cs_const(budgets, "MaxLiveParticlesNormal")
    particles_peak = cs_const(budgets, "MaxLiveParticlesPeak")
    env_particles = cs_const(
        "Assets/Gameplay/Environment/EnvAnimation.cs", "MaxEnvParticles")
    draw_hard = cs_const(budgets, "DrawCallsHard")
    atlas_px = cs_const(budgets, "MaxAtlasPagePx")

    # Worst-case ring: every active cell at authored-worst prop count,
    # 3 renderers/prop (2 fake shadows + body, per EstimateCellNodes
    # comment) + merged ground. Budget comment claims ~827 prop
    # renderers real ring; this is the arithmetic ceiling.
    worst_ring = max_cells * (ground_per_cell + max_props_cell * 3)
    finding("PASS" if worst_ring <= max_renderers else "FAIL",
            "renderers",
            f"worst-case 3x3 ring {worst_ring:.0f} renderers "
            f"(9 cells x ({ground_per_cell:.0f} ground + "
            f"{max_props_cell:.0f} props x3)) vs budget "
            f"{max_renderers:.0f}; headroom "
            f"{100 * (1 - worst_ring / max_renderers):.0f}% "
            f"(editor-counted real ring ~827+18 per budget comment; "
            f"device cull/sort unmeasured)")
    finding("WARN", "renderers",
            f"draw-call hard cap {draw_hard:.0f} has no headless "
            f"counter: ~{worst_ring:.0f} renderers batch only if "
            f"they share materials/atlases; per-prop unique textures "
            f"would blow the cap long before the renderer cap. "
            f"Needs in-engine frame debugger count.")
    finding("PASS" if env_particles <= particles else "FAIL",
            "particles",
            f"env sub-budget {env_particles:.0f} of global normal "
            f"cap {particles:.0f} (peak {particles_peak:.0f} "
            f"ult/boss only); combat headroom "
            f"{particles - env_particles:.0f}. Admission is "
            f"code-enforced (AdmitParticles); no live counter "
            f"evidence on device.")
    finding("WARN", "streaming",
            f"residency cap {max_resident:.0f} built cells vs "
            f"{max_cells:.0f} active; UnloadRadius 2 permits 25 "
            f"resident in an unbounded region per budget comment -- "
            f"cap enforcement is a loader-ticket claim, headless "
            f"StreamingSelfTests pass, POCO hitch (QC-05) open.")

    sizes = png_sizes(ROOT / "Assets" / "Resources")
    total_px = sum(s[0] for s in sizes)
    rgba_mib = total_px * 4 / 1048576
    over_atlas = [s for s in sizes if s[1] > atlas_px or s[2] > atlas_px]
    over_4096 = [s for s in sizes if s[1] > 4096 or s[2] > 4096]
    finding("FAIL" if over_atlas else "PASS", "texture-memory",
            f"Assets/Resources: {len(sizes)} PNGs, "
            f"{total_px / 1e6:.0f} Mpx = {rgba_mib:.0f} MiB if all "
            f"resident RGBA32 uncompressed (naming standard: "
            f"textureCompression 0, mipmaps off in sampled metas). "
            f"Not all load at once, but Resources ships in-build "
            f"and loads whole textures: {len(over_atlas)} textures "
            f"exceed the {atlas_px:.0f}px atlas-page budget, "
            f"{len(over_4096)} exceed 4096px on an axis.")
    for px, w, h, rel in sorted(sizes, reverse=True)[:5]:
        finding("WARN", "texture-memory",
                f"{rel} {w}x{h} = {px * 4 / 1048576:.0f} MiB RGBA32 "
                f"resident when loaded (ASTC 6x6 would be "
                f"~{px * 3.56 / 8 / 1048576:.1f} MiB; compression "
                f"decision for 256-PPU pixel art is unmade).")
    elyra = [s for s in sizes if "Elyra" in s[3] and "256" in s[3]]
    if elyra:
        mib = sum(s[0] for s in elyra) * 4 / 1048576
        finding("WARN", "texture-memory",
                f"Elyra body+shards 256 sheets alone: "
                f"{len(elyra)} textures, {mib:.0f} MiB RGBA32 "
                f"resident -- before cast/enemies/VFX/tiles. "
                f"256 PPU quadruples texel count vs 128; sheet "
                f"packing/trimming or ASTC must be decided before "
                f"Gate 1A-Production, not after.")
    finding("WARN", "120fps",
            "frame budget 8.33ms, sustained work target 5.4ms; "
            "dynamic-resolution ladder below scale 1 breaks "
            "integer texels (validate_pixel_perfect_camera asserts "
            "this conflict) -- ladder owner must choose shimmer vs "
            "frame drop. No thermal-soak evidence exists; every "
            "number above is arithmetic, not a POCO verdict.")
    return {"worst_ring_renderers": worst_ring,
            "resources_pngs": len(sizes),
            "resources_rgba_mib_all_resident": round(rgba_mib),
            "over_atlas_budget": len(over_atlas),
            "over_4096": len(over_4096)}


def accessibility() -> dict:
    # POCO X6 Pro class: 2712x1220, ~446 dpi (HudLayout header).
    poco_w, poco_h, poco_dpi = 2712, 1220, 446
    scale = math.sqrt((poco_w / 1920) * (poco_h / 1080))

    def dp(ref_px: float) -> float:
        return ref_px * scale * 160 / poco_dpi

    hud = (ROOT / "Assets/Presentation/HUD/HudLayout.cs").read_text()
    radii = [float(r) for r in re.findall(
        r"Circle\(atk, [-\d.]+f, [-\d.]+f, ([\d.]+)f, s\)", hud)]
    radii += [float(r) for r in re.findall(
        r"new HudCircle\(\s*new Vec2\(inner\.MaxX[^)]*\), ([\d.]+)f \* s\)",
        hud)]
    smallest_d = min(radii) * 2 if radii else 0
    finding("PASS" if dp(smallest_d) >= 48 else "FAIL", "touch",
            f"smallest action button diameter {smallest_d:.0f} "
            f"ref-px = {dp(smallest_d):.0f}dp on POCO class "
            f"(scale {scale:.2f}); Android floor 48dp, design "
            f"floor 64-84dp. Attack {dp(184):.0f}dp. Thumb reach/"
            f"arc comfort still needs device playtest.")
    for label, path, pattern in [
            ("dialogue body", "Assets/Presentation/Dialogue/DialogueBox.cs",
             r"_bodyStyle = MakeStyle\(([\d.]+)f"),
            ("dialogue hint", "Assets/Presentation/Dialogue/DialogueBox.cs",
             r"_hintStyle = MakeStyle\(([\d.]+)f"),
            ("HUD label", "Assets/Presentation/HUD/TouchHud.cs",
             r"_labelStyle = MakeStyle\(([\d.]+)f"),
            ("HUD small", "Assets/Presentation/HUD/TouchHud.cs",
             r"_smallStyle = MakeStyle\(([\d.]+)f"),
            ("HUD bar", "Assets/Presentation/HUD/TouchHud.cs",
             r"_barStyle = MakeStyle\(([\d.]+)f")]:
        m = re.search(pattern, (ROOT / path).read_text(errors="ignore"))
        if not m:
            finding("WARN", "text", f"{label}: size not found in {path}")
            continue
        size_dp = dp(float(m.group(1)))
        level = "PASS" if size_dp >= 14 else "FAIL"
        has_scale = "TextScale.Current" in (ROOT / path).read_text(
            errors="ignore")
        finding(level if has_scale else "FAIL", "text",
                f"{label} {m.group(1)} ref-px = {size_dp:.1f}dp "
                f"on POCO class at default text scale 1.0 (body "
                f"text should be >=14dp, prefer 16dp+; "
                + ("TextScale setting wired, 0.85-1.5x)"
                   if has_scale else
                   "NO text-scale setting in this view)"))
    boss = (ROOT / "Assets/Gameplay/Enemies/BossRemnant.cs").read_text()
    windups = [float(w) for w in re.findall(
        r"TelegraphTier\.\w+,\s*TelegraphShape\.\w+,\s*([\d.]+),", boss)]
    if windups:
        finding("PASS" if min(windups) >= 0.8 else "WARN",
                "telegraph",
                f"boss windups {sorted(windups)}s (min "
                f"{min(windups):.2f}s vs 0.15s reaction allowance "
                f"+ escape time, validate_combat proves escape); "
                f"shapes are Circle/Cone geometry, not colour-only. "
                f"VFX sheet is candidate/FAIL-final: in-engine "
                f"telegraph readability at phone size unproven.")
    vfx = ROOT / "Assets/Presentation/Production/VFX/ch1-vfx.json"
    if vfx.exists():
        text = vfx.read_text(errors="ignore")
        finding("WARN", "colour-only",
                "telegraph red / corruption purple / white crystal "
                "are colour-coded in ch1-vfx.json palette semantics"
                + (" with plum outline + shape classification "
                   "(drawn==true ground-space) as the non-colour "
                   "channel" if "plum" in text else "")
                + "; GameFeelRules adds shape/pattern + alpha-floor "
                  "0.80 + edge-pulse/lock as non-colour channels and "
                  "PauseMenu wires shake slider, reduce-flash and "
                  "left-handed HUD (credit where due), but no "
                  "colour-blind simulation evidence exists; text-scale "
                  "setting now wired (TextScale, pause menu). HP/repair/ult bars "
                  "are stacked+labelled positions, not colour-only; "
                  "element/form identity is icon+colour (verify "
                  "icons differ by silhouette, UI owner).")
    return {"poco_scale": round(scale, 3),
            "smallest_button_dp": round(dp(smallest_d)),
            "boss_windups_s": sorted(windups)}


def main() -> int:
    print("== QA perf audit (headless arithmetic only) ==")
    perf_data = perf()
    print("== QA accessibility audit (static sizes only) ==")
    a11y_data = accessibility()
    counts = {lvl: sum(1 for f in FINDINGS if f[0] == lvl)
              for lvl in ("PASS", "WARN", "FAIL")}
    print(f"AUDIT: {counts['PASS']} PASS / {counts['WARN']} WARN / "
          f"{counts['FAIL']} FAIL (findings for owners; not a gate)")
    if "--json" in sys.argv[1:]:
        print(json.dumps({"counts": counts, "perf": perf_data,
                          "accessibility": a11y_data,
                          "findings": FINDINGS}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
