#!/usr/bin/env python3
"""Cycle5 mutation harness: baseline must PASS; every mutation
must make validate_cycle5_ground.py FAIL with rc==1 and a FAIL
line (a crash/traceback does NOT count as caught). Shipped pack
never modified. Includes the 15 mutations that FALSE-PASSed the
Cycle4 validator in Cycle5 maker probes, plus pack-shape attacks.
For patched/ mutations the patch is regenerated, so semantic /
budget checks must catch without patch-mismatch help."""
import difflib, pathlib, shutil, subprocess, sys, tempfile

P = pathlib.Path(__file__).resolve().parent
PA = "patched/Assets/Gameplay/ProductionArt.cs"
GB = "patched/Assets/Gameplay/GreyboxLevelBuilder.cs"
GF = "patched/Assets/Data/GroundField.cs"
VK = "patched/Assets/Data/VisualKeyMap.cs"
ST = "patched/Assets/Data/GroundFieldSelfTests.cs"
# (name, relpath or None, old, new) ; None = special handled below
MUTATIONS = [
 # --- Cycle4 set ---
 ("wrapMode Repeat->Clamp", PA, "tex.wrapMode = TextureWrapMode.Repeat;", "tex.wrapMode = TextureWrapMode.Clamp;"),
 ("wrapModeU line deleted", PA, "tex.wrapModeU = TextureWrapMode.Repeat;", ""),
 ("wrapModeV Repeat->Clamp", PA, "tex.wrapModeV = TextureWrapMode.Repeat;", "tex.wrapModeV = TextureWrapMode.Clamp;"),
 ("marsh UV repeat W*0.5->1f", GB, "Mathf.Max(1f, prop.Footprint.W * 0.5f)", "1f"),
 ("FootprintQuad uv uRepeat->1f", GB, "new Vector2(uRepeat, vRepeat)", "new Vector2(1f, 1f)"),
 ("IsMarshPool west_edge_->west_edg_", GB, 'id.StartsWith("west_edge_"', 'id.StartsWith("west_edg_"'),
 ("marsh branch predicate swapped to clean", GB, "if (IsMarshPool(prop))", "if (IsCleanWaterPool(prop))"),
 ("fallback teal->purple", GB, "new Color(0.10f, 0.22f, 0.20f, 0.85f)", "new Color(0.40f, 0.10f, 0.50f, 0.85f)"),
 ("VisualKey marsh key->corruption key", VK, 'return "prop_marsh_pool";', 'return "prop_corruption_pool";'),
 ("GroundField rect coord drift", GF, "{ -64f, -64f, 10f, 1f }, // west_edge_s_0_a", "{ -63f, -64f, 10f, 1f }, // west_edge_s_0_a"),
 ("MarshPool assignment removed", GF, "if (marshDist <= 0f) return MarshPool;", "if (marshDist <= 0f) return Silt;"),
 ("shipped patch corrupted (validator must not heal it)", "cycle5-ground.patch", "TextureWrapMode.Repeat", "TextureWrapMode.Clamp"),
 ("wrap assignments comment-only", PA, "tex.wrapMode = TextureWrapMode.Repeat;", "// tex.wrapMode = TextureWrapMode.Repeat;"),
 ("CrossCode citation reverted to unsupported URL", "BENCHMARK.md",
  "https://www.moddb.com/news/path-finding-in-crosscode",
  "https://blakecrosley.com/blog/pixel-art-structures-on-iphone"),
 # --- Cycle5 false-pass probes vs Cycle4 validator (all PASSed it) ---
 ("wrap in if(false) dead code", PA, "tex.wrapMode = TextureWrapMode.Repeat;",
  "if (false) { tex.wrapMode = TextureWrapMode.Repeat; }"),
 ("wrap assignments as string literal only", PA,
  "tex.wrapMode = TextureWrapMode.Repeat;\n                tex.wrapModeU = TextureWrapMode.Repeat;\n                tex.wrapModeV = TextureWrapMode.Repeat;",
  'string fake = "tex.wrapMode = TextureWrapMode.Repeat; tex.wrapModeU = TextureWrapMode.Repeat; tex.wrapModeV = TextureWrapMode.Repeat;";'),
 ("IsMarshPool || -> &&", GB,
  'id.StartsWith("west_edge_",\n                    StringComparison.Ordinal)\n                || id.IndexOf("_deep_marsh",',
  'id.StartsWith("west_edge_",\n                    StringComparison.Ordinal)\n                && id.IndexOf("_deep_marsh",'),
 ("IsMarshPool negated return", GB, 'return id.StartsWith("west_edge_",',
  'return !(id.StartsWith("west_edge_",'),
 ("FootprintQuad u/v repeats swapped at marsh call", GB,
  "Mathf.Max(1f, prop.Footprint.W * 0.5f),\n                            Mathf.Max(1f, prop.Footprint.H * 0.5f),",
  "Mathf.Max(1f, prop.Footprint.H * 0.5f),\n                            Mathf.Max(1f, prop.Footprint.W * 0.5f),"),
 ("FootprintQuad triangles degenerate", GB,
  "triangles = new[] { 0, 1, 2, 0, 2, 3 },", "triangles = new[] { 0, 0, 0, 0, 0, 0 },"),
 ("sortingOrder marsh quad buried", GB,
  "renderer.sortingOrder = order - 300;", "renderer.sortingOrder = order - 30000;"),
 ("GroundField marsh branch band==0 -> band==99", GF,
  "if (band == 0)\n            {\n                float marshDist",
  "if (band == 99)\n            {\n                float marshDist"),
 ("silt apron comment-only", GF,
  "return ComposeMaterial(Silt, gx, gy, band,\n                        streamDist, streamKind);\n            }\n            // Fix2 ford",
  "return Silt;\n            }\n            // ComposeMaterial(Silt BorderMarshDistance Fix2 ford"),
 ("duplicate rect row", GF, "{ -64f, -64f, 10f, 1f }, // west_edge_s_0_a",
  "{ -64f, -64f, 10f, 1f }, // west_edge_s_0_a\n            { -64f, -64f, 10f, 1f }, // west_edge_s_0_a"),
 ("BorderMarshDistance sign flip", GF,
  "? System.Math.Max(dx, dy)", "? -System.Math.Max(dx, dy)"),
 ("VisualKey dead return after marsh key", VK, 'return "prop_marsh_pool";',
  'return "prop_marsh_pool"; if (false) return "x";'),
 ("self-tests marsh expect neutered", ST,
  'Expect(failures, "south border marsh is marsh_pool",',
  'Expect(failures, "deleted", true || ('),
 ("marsh variant always a", GB,
  "char mv = ((prop.Id.GetHashCode() & 1) == 0)\n                        ? 'a' : 'b';",
  "char mv = 'a';"),
 ("fallback Diamond order buried", GB,
  "new Color(0.10f, 0.22f, 0.20f, 0.85f),\n                            order - 300, job);",
  "new Color(0.10f, 0.22f, 0.20f, 0.85f),\n                            order - 30000, job);"),
 # --- pack-shape / scope attacks ---
 ("extra file smuggled into patched/", None, "extra-file", ""),
 ("patched file deleted", None, "delete-file", ""),
 ("copy base drifted (patch regenerated)", None, "copy-drift", ""),
 ("CRLF injected into patched file", None, "crlf", ""),
 ("BENCHMARK claim text edited (hash pin)", "BENCHMARK.md",
  "discrete height levels", "continuous height levels"),
 ("unrelated edit in ProductionArt (diff budget)", PA,
  "tex.filterMode = FilterMode.Point;\n                // Cycle4 QC fix",
  "tex.filterMode = FilterMode.Bilinear;\n                // Cycle4 QC fix"),
 ("marsh self-test coordinate changed (QC-found, pack freeze)", ST,
  "-1, -60, -64, 0),", "-1, 60, -64, 0),"),
 ("malformed extra rect row", GF, "{ -64f, -64f, 10f, 1f }, // west_edge_s_0_a",
  "{ -64f, -64f, 10f, 1f }, // west_edge_s_0_a\n            { -1f, -1f, 1f }, // bogus"),
]

def run_validator(root):
    r = subprocess.run([sys.executable, str(P / "validate_cycle5_ground.py"),
                        str(root)], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

def fresh_copy(td):
    dst = pathlib.Path(td) / "pack"
    shutil.copytree(P, dst, ignore=shutil.ignore_patterns("evidence"))
    return dst

def regen_patch(root):
    out = []
    for q in sorted((root / "patched").rglob("*")):
        if q.is_file():
            r = str(q.relative_to(root / "patched"))
            a = root / "copy" / r
            al = a.read_text().splitlines(keepends=True) if a.exists() else []
            bl = q.read_text().splitlines(keepends=True)
            if al != bl:
                out.extend(difflib.unified_diff(al, bl, fromfile=f"a/{r}",
                                               tofile=f"b/{r}"))
    (root / "cycle5-ground.patch").write_text("".join(out))

results = []
with tempfile.TemporaryDirectory() as td:
    rc, out = run_validator(fresh_copy(td))
    ok = rc == 0
    results.append(("baseline unmutated PASSes", ok))
    print("baseline unmutated PASSes", "OK" if ok else "FAIL",
          out.strip().splitlines()[0] if out.strip() else "")

for name, rel, old, new in MUTATIONS:
    with tempfile.TemporaryDirectory() as td:
        root = fresh_copy(td)
        if rel is None:
            if old == "extra-file":
                (root / "patched/Assets/Data/Smuggled.cs").write_text("// x\n")
            elif old == "delete-file":
                (root / "patched/Assets/Data/VisualKeyMap.cs").unlink()
            elif old == "copy-drift":
                f = root / "copy/Assets/Data/GroundField.cs"
                f.write_text(f.read_text() + "// drift\n"); regen_patch(root)
            elif old == "crlf":
                f = root / PA
                f.write_bytes(f.read_bytes().replace(b"\n", b"\r\n", 1))
                regen_patch(root)
        else:
            f = root / rel; txt = f.read_text()
            if txt.count(old) < 1:
                results.append((name, False)); print(name, "ANCHOR-MISSING")
                continue
            f.write_text(txt.replace(old, new, 1))
            if rel.startswith("patched/"):
                regen_patch(root)
        rc, out = run_validator(root)
        caught = rc == 1 and "\n FAIL" in out and "Traceback" not in out
        first_fail = next((l.strip() for l in out.splitlines()
                           if l.startswith(" FAIL")), "")
        results.append((name, caught))
        print(name, "CAUGHT" if caught else f"MISSED(rc={rc})", first_fail)

caught = sum(1 for _, ok in results[1:] if ok)
print(f"MUTATIONS CAUGHT {caught}/{len(MUTATIONS)}; "
      f"baseline {'PASS' if results[0][1] else 'FAIL'}")
sys.exit(0 if results[0][1] and caught == len(MUTATIONS) else 1)
