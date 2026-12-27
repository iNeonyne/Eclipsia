#!/usr/bin/env python3
"""Q-2 cliff-mesh maker validator (static/offline only).

Checks: delta-9 hashes (prep + snapshot + live read-only),
cobble visible-pixel identity, patch applies to pristine copies
and reproduces patched/ byte-for-byte, patch anchors/guards,
no collision files touched, brace balance, cliff geometry math,
face value prediction from the live strata texture.
NOT a compile, in-engine, walk-test or device proof: those are
NOT RUN and listed in INTEGRATION.md. Maker evidence, no QC verdict.
"""
import colorsys, hashlib, json, math, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ECL = HERE.parents[2]                      # ~/workspace/Eclipsia
PREP9 = pathlib.Path.home() / "workspace/studio-prep/q2-ground-fix2"
fails, warns = [], []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not ok: fails.append(name)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# ---- 1. delta-9 hashes ----
man = json.loads((PREP9 / "delta-9-manifest.json").read_text())
for t in man["tiles"]:
    q2 = PREP9 / t["q2_repaired_prep"]; snap = PREP9 / t["live_snapshot_prep"]
    live = ECL / "Assets/Resources/Production256/Ground" / t["name"]
    check(f"delta9 q2-hash {t['name']}", sha(q2) == t["q2_sha256"])
    check(f"delta9 snapshot-hash {t['name']}", sha(snap) == t["live_sha256_at_audit"])
    check(f"delta9 live-unchanged {t['name']}", live.exists() and sha(live) == t["live_sha256_at_audit"],
          "live drifted since audit: re-audit before integrating" if live.exists() and sha(live) != t["live_sha256_at_audit"] else "")
    check(f"delta9 live-meta {t['name']}", pathlib.Path(str(live) + ".meta").exists())

# ---- 2. cobble visible identity / skirt-trim geometry ----
try:
    from PIL import Image
    for t in man["tiles"]:
        a = Image.open(PREP9 / t["q2_repaired_prep"]).convert("RGBA")
        b = Image.open(PREP9 / t["live_snapshot_prep"]).convert("RGBA")
        check(f"dims 512x256 {t['name']}", a.size == (512, 256) and b.size == (512, 256), str(a.size))
        if t["name"].startswith("decal_cobble"):
            vis = sum(1 for x, y in zip(a.getdata(), b.getdata())
                      if x[3] > 8 and x != y)
            check(f"cobble visible-identical {t['name']}", vis == 0, f"visible diffs={vis}")
except ImportError:
    warns.append("PIL missing: pixel checks NOT RUN"); print("WARN PIL missing")

# ---- 3. patch applies + reproduces patched/ ----
targets = {
 "Assets/Data/GroundField.cs": "patched/GroundField.cs",
 "Assets/Gameplay/GreyboxLevelBuilder.cs": "patched/GreyboxLevelBuilder.cs",
 "Assets/Data/GroundFieldSelfTests.cs": "patched/GroundFieldSelfTests.cs",
}
baseline = {  # live hashes at pack creation; drift = rebase, fail closed
 "Assets/Data/GroundField.cs": "19a8b242e38b22c6173a07a6c8c75cd2702675f5ff6ff4725ba6bce2c558fe86",
 "Assets/Gameplay/GreyboxLevelBuilder.cs": "41cf6ac6c2e2cd0570b42d3b20a4c49c82df45c8e885e03df80710fc38a035e7",
 "Assets/Data/GroundFieldSelfTests.cs": "d2029c655cf9f7243993ef6cb08a1b12dce8599736878f2999c3db2ca3e8c59e",
}
for rel in targets:
    check(f"live baseline {rel}", sha(ECL / rel) == baseline[rel],
          "live file drifted: rebase patch before applying")
patch_text = (HERE / "q2-cliff-mesh.patch").read_text()
touched = sorted(set(re.findall(r"^\+\+\+ b/(.+)$", patch_text, re.M)))
check("patch touches exactly 3 files", touched == sorted(targets), str(touched))
check("patch touches no collision/heightfield",
      not any("Collision" in x or "HeightField" in x or "IsoMath" in x for x in touched))
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for rel in targets:
        dst = td / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ECL / rel, dst)
    r = subprocess.run(["patch", "-p1", "--batch", "-i", str(HERE / "q2-cliff-mesh.patch")],
                       cwd=td, capture_output=True, text=True)
    check("patch applies clean (patch -p1)", r.returncode == 0, (r.stdout + r.stderr).strip()[:300])
    for rel, patched in targets.items():
        check(f"patch result == {patched}", sha(td / rel) == sha(HERE / patched))

# ---- 4. anchors / guards in patched copies ----
gf = (HERE / "patched/GroundField.cs").read_text()
gb = (HERE / "patched/GreyboxLevelBuilder.cs").read_text()
st = (HERE / "patched/GroundFieldSelfTests.cs").read_text()
for name, ok in [
 ("flag single source", gf.count("UseCliffMeshForCorrupted = true") == 1
  and "GroundField.UseCliffMeshForCorrupted" in gb),
 ("corrupted suppresses skirt/trim", "plan.CliffMesh = true" in gf
  and "plan.CliffMesh ? null" in gb),
 ("mask+drop recorded", "plan.CliffEdgeMask |= 1 << i" in gf
  and "plan.CliffDropBands" in gf),
 ("mesh at cliff order-2", "BuildCorruptedCliffMesh(t, parent, order - 2" in gb),
 ("coping at order+3", "BuildCopingTrim(t, parent, order + 3" in gb),
 ("slope pieces skip corrupted", gb.count("IsCorruptedCliffCell(sampler, gx, y0)") >= 1
  and "IsCorruptedCliffCell(sampler, x0, gy)" in gb),
 ("legacy runs segmented", "BuildLegacyCliffRuns" in gb),
 ("mesh owned/tracked", "job.TrackOwnedMesh(mesh)" in gb
  and "MergedGroundMeshOwner" in gb),
 ("no collider added", "Collider" not in patch_text),
 ("selftests present", all(s in st for s in
  ["corrupted cliff mesh on", "corrupted skirt suppressed",
   "rollback skirt name", "grass no cliff mesh"])),
 ("trigger counter+log", "LastCorruptedCliffSegmentCount" in gb
  and "[Q2-CLIFFMESH]" in gb),
]:
    check("anchor: " + name, ok)
for name, src in [("GroundField", gf), ("GreyboxLevelBuilder", gb), ("SelfTests", st)]:
    stripped = re.sub(r'"(?:\\.|[^"\\])*"', '""', src)
    stripped = re.sub(r"//.*", "", stripped)
    check(f"brace balance {name}", stripped.count("{") == stripped.count("}"),
          f"{stripped.count('{')} vs {stripped.count('}')}")
    check(f"paren balance {name}", stripped.count("(") == stripped.count(")"))

# ---- 5. geometry math (IsoMath.GroundToRender, lift 0.85) ----
def g2r(x, y, h): return (x - y, (x + y) * 0.5 + h * 0.85)
# south segment cell (0,0) band1 drop1: top edge (0,0)-(1,0)
topA, topB = g2r(0, 0, 1), g2r(1, 0, 1)
botA, botB = g2r(0, 0, 0), g2r(1, 0, 0)
check("south face vertical drop = 0.85u", abs((topA[1] - botA[1]) - 0.85) < 1e-9
      and topA[0] == botA[0])
check("south face render width = sqrt(1.25)",
      abs(math.dist(topA, topB) - math.sqrt(1.25)) < 1e-9, f"{math.dist(topA, topB):.4f}")
# west segment corner cell shares SW vertex with south segment
west_top = g2r(0, 1, 1); west_bot_corner = g2r(0, 0, 1)
check("SW corner vertex shared (no gap)", west_bot_corner == topA)
check("drop2 face height = 1.70u", abs(g2r(0, 0, 2)[1] - g2r(0, 0, 0)[1] - 1.70) < 1e-9)
# UV: u repeat every 2 ground units; v = drop*0.8 (legacy CliffMesh scale)
check("uv scale matches legacy CliffMesh", "edgeLen * 0.5f" in gb and "drop * 0.8f" in gb)

# ---- 6. texture + value prediction ----
tex = ECL / "Assets/Resources/Production/cliff_strata_hd.png"
check("cliff strata texture exists", tex.exists())
try:
    from PIL import Image
    im = Image.open(tex).convert("RGBA")
    vis = [p for p in im.getdata() if p[3] > 8]
    lum = sum(0.2126*r + 0.7152*g + 0.0722*b for r, g, b, _ in vis) / len(vis)
    print(f"INFO strata {im.size} meanLum={lum:.1f} (legacy 128 PPU, repeat/point in ProductionArt.CliffTexture)")
    for label, tint in [("SE shade", (0.62, 0.55, 0.66)), ("SW lit", (0.78, 0.70, 0.84)),
                        ("coping", (0.55, 0.48, 0.62))]:
        tl = 0.2126*tint[0] + 0.7152*tint[1] + 0.0722*tint[2]
        h, s, v = colorsys.rgb_to_hsv(*tint)
        print(f"INFO predicted {label} lum={lum*tl:.1f} tintSat={s:.2f} hue={h*360:.0f}deg")
        check(f"predicted {label} lum in 28..55 (below corrupted top ~52, above Q0 ~25)",
              28 <= lum * tl <= 55, f"{lum*tl:.1f}")
        check(f"tint {label} saturation <= 0.30", s <= 0.30, f"{s:.2f}")
except ImportError:
    print("WARN PIL missing: value prediction NOT RUN")

print(f"\nRESULT: {'FAIL ' + str(fails) if fails else 'PASS (static/offline only)'}"
      f" warns={warns}")
print("NOT RUN: Unity compile, self-tests in engine, captures, walk-test, "
      "telegraph-over-ground, atlas repack, device/POCO. NOT RUN != PASS.")
sys.exit(1 if fails else 0)
