#!/usr/bin/env python3
"""Eclipsia mechanical GLB gate (Stage B, adopted 2026-12-30).

Mechanical checks only: this gate can FAIL a broken export, it can never
PASS art. Validator/gate PASS != art QC (QC>=75 + style>=75 + owner verdict
still required; see studio/GLB-GATE.md).

Layers:
  1. Khronos glTF-Validator (Apache-2.0) if installed - spec compliance.
  2. glTF-Transform `inspect` ONLY (MIT) if installed - inventory evidence.
     BANNED, never invoked here: optimize, dedup, prune, quantize, draco,
     meshopt, resize, weld, simplify, instance, palette, etc. Their defaults
     silently rewrite geometry/UVs/materials; Eclipsia assets are never
     auto-optimized by a gate. (Also: Godot/Blazium import rejects
     EXT_meshopt_compression / KHR_draco_mesh_compression /
     KHR_mesh_quantization, so those extensions FAIL below.)
  3. Custom geometry/contract checks (this file, stdlib only):
     signed volume (inverted winding), vertex-normal vs face-normal
     agreement, degenerate triangles, boundary / non-manifold edge counts
     (position-welded), node contract (COL_ / anchor_ / _LOD<n>),
     1 material / 1 atlas, triangle + primitive budgets,
     UV inside rect inset by padding.

Usage:
  glb_gate.py MODEL.glb [--profile generic|prop|character|building]
      [--max-tris N] [--max-prims N] [--max-materials N] [--max-textures N]
      [--uv-rect u0,v0,u1,v1] [--uv-padding F] [--allow-uv-wrap]
      [--require-col] [--require-anchor] [--require-lod1] [--strict-closed]
      [--require-validator] [--no-validator] [--no-inspect] [--json OUT]

Exit: 0 PASS, 1 FAIL, 2 usage/IO error. WARN lines never fail the gate
unless the matching --require-*/--strict-* flag is set.
"""
import argparse, json, math, os, struct, subprocess, sys, tempfile
from collections import Counter, defaultdict

BANNED_EXTENSIONS = {"EXT_meshopt_compression", "KHR_draco_mesh_compression",
                     "KHR_mesh_quantization"}
# glTF-Transform subcommands this gate must never run (inspect only).
BANNED_TRANSFORM_COMMANDS = {"optimize", "dedup", "prune", "quantize", "draco",
    "meshopt", "resize", "weld", "simplify", "instance", "palette", "join",
    "flatten", "center", "merge", "partition", "reorder", "tangents", "unlit"}
PROFILES = {  # provisional defaults, override per asset; not owner locks
    "generic":   dict(max_tris=50000, max_prims=16, require_col=False,
                      require_anchor=False, require_lod1=False),
    "prop":      dict(max_tris=2000,  max_prims=4,  require_col=False,
                      require_anchor=False, require_lod1=False),
    "character": dict(max_tris=15000, max_prims=12, require_col=False,
                      require_anchor=True,  require_lod1=True),
    "building":  dict(max_tris=20000, max_prims=12, require_col=True,
                      require_anchor=False, require_lod1=True),
}
COMP = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 2), 5123: ("H", 2),
        5125: ("I", 4), 5126: ("f", 4)}
NCOMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


class Gate:
    def __init__(self):
        self.lines, self.fails, self.warns = [], 0, 0
    def ok(self, msg):   self.lines.append(f"  ok   {msg}")
    def info(self, msg): self.lines.append(f"  info {msg}")
    def warn(self, msg): self.warns += 1; self.lines.append(f"  WARN {msg}")
    def fail(self, msg): self.fails += 1; self.lines.append(f"  FAIL {msg}")


def load_glb(path):
    data = open(path, "rb").read()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError("not a GLB (bad magic); .gltf JSON not supported")
    version, length = struct.unpack_from("<II", data, 4)
    if version != 2:
        raise ValueError(f"glTF version {version}, expected 2")
    off, gltf, bin_chunk = 12, None, b""
    while off + 8 <= len(data):
        clen, ctype = struct.unpack_from("<I4s", data, off)
        chunk = data[off + 8: off + 8 + clen]
        if ctype == b"JSON":
            gltf = json.loads(chunk)
        elif ctype == b"BIN\x00":
            bin_chunk = chunk
        off += 8 + clen
    if gltf is None:
        raise ValueError("GLB has no JSON chunk")
    return gltf, bin_chunk


def read_accessor(gltf, bin_chunk, idx):
    acc = gltf["accessors"][idx]
    n = NCOMP[acc["type"]]
    fmt, size = COMP[acc["componentType"]]
    if "bufferView" not in acc:
        return [(0.0,) * n] * acc["count"]  # sparse-only base; rare
    bv = gltf["bufferViews"][acc["bufferView"]]
    if bv.get("buffer", 0) != 0:
        raise ValueError("external buffers not supported in GLB gate")
    stride = bv.get("byteStride", size * n)
    base = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
    out = []
    for i in range(acc["count"]):
        vals = struct.unpack_from("<" + fmt * n, bin_chunk, base + i * stride)
        if acc.get("normalized"):
            mx = {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}[acc["componentType"]]
            vals = tuple(max(v / mx, -1.0) for v in vals)
        out.append(vals)
    return out


def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def norm(a):
    l = math.sqrt(dot(a, a))
    return (a[0]/l, a[1]/l, a[2]/l) if l > 0 else (0.0, 0.0, 0.0)


def check_primitive(g, gltf, bin_chunk, mesh_name, pi, prim, args, stats):
    label = f"{mesh_name}[{pi}]"
    if prim.get("mode", 4) != 4:
        g.fail(f"{label}: primitive mode {prim.get('mode')} != TRIANGLES(4)")
        return
    attrs = prim.get("attributes", {})
    if "POSITION" not in attrs:
        g.fail(f"{label}: missing POSITION"); return
    pos = read_accessor(gltf, bin_chunk, attrs["POSITION"])
    stats["verts"] += len(pos)
    if any(not math.isfinite(c) for p in pos for c in p):
        g.fail(f"{label}: NaN/Inf in POSITION")
    normals = None
    if "NORMAL" not in attrs:
        g.fail(f"{label}: missing NORMAL (exporter bug class: unlit/flat in engine)")
    else:
        normals = read_accessor(gltf, bin_chunk, attrs["NORMAL"])
        zero = sum(1 for v in normals if dot(v, v) < 1e-12)
        if zero: g.fail(f"{label}: {zero} zero-length normals")
        if any(not math.isfinite(c) for v in normals for c in v):
            g.fail(f"{label}: NaN/Inf in NORMAL")
    if "indices" in prim:
        idx = [t[0] for t in read_accessor(gltf, bin_chunk, prim["indices"])]
    else:
        idx = list(range(len(pos)))
    if len(idx) % 3:
        g.fail(f"{label}: index count {len(idx)} not divisible by 3")
    if idx and (min(idx) < 0 or max(idx) >= len(pos)):
        g.fail(f"{label}: index out of range (max {max(idx)}, verts {len(pos)})")
        return
    tris = [idx[i:i+3] for i in range(0, len(idx) - 2, 3)]
    stats["tris"] += len(tris)

    # UV rect + padding
    mat = gltf.get("materials", [{}])[prim["material"]] if "material" in prim else {}
    textured = "baseColorTexture" in mat.get("pbrMetallicRoughness", {})
    if "TEXCOORD_0" in attrs:
        uvs = read_accessor(gltf, bin_chunk, attrs["TEXCOORD_0"])
        u0, v0, u1, v1, pad = *args.uv_rect, args.uv_padding
        outside = sum(1 for u, v in uvs
                      if not (u0 + pad - 1e-6 <= u <= u1 - pad + 1e-6
                              and v0 + pad - 1e-6 <= v <= v1 - pad + 1e-6))
        if outside and not args.allow_uv_wrap:
            g.fail(f"{label}: {outside}/{len(uvs)} UVs outside rect "
                   f"({u0},{v0})-({u1},{v1}) inset by padding {pad}")
        elif outside:
            g.warn(f"{label}: {outside} UVs outside rect (wrap allowed by flag)")
        else:
            g.ok(f"{label}: UVs inside rect+padding ({len(uvs)} uvs)")
    elif textured:
        g.fail(f"{label}: textured material but no TEXCOORD_0")
    else:
        g.warn(f"{label}: no TEXCOORD_0 (untextured prim)")

    # Geometry: degenerate, signed volume, normal agreement, edges (welded)
    weld = {}
    def wid(p):
        key = tuple(round(c / 1e-6) for c in p)
        return weld.setdefault(key, len(weld))
    edges = Counter(); degenerate = 0; volume6 = 0.0
    agree = disagree = 0
    for a, b, c in tris:
        pa, pb, pc = pos[a], pos[b], pos[c]
        fn = cross(sub(pb, pa), sub(pc, pa))
        if dot(fn, fn) < 1e-14 or len({a, b, c}) < 3:
            degenerate += 1
        volume6 += dot(pa, cross(pb, pc))
        if normals and dot(fn, fn) >= 1e-14:
            avg = tuple(normals[a][k] + normals[b][k] + normals[c][k] for k in range(3))
            d = dot(norm(fn), norm(avg))
            if d > 0: agree += 1
            elif d < 0: disagree += 1
        for x, y in ((pa, pb), (pb, pc), (pc, pa)):
            wx, wy = wid(x), wid(y)
            if wx != wy:
                edges[tuple(sorted((wx, wy)))] += 1
    boundary = sum(1 for n in edges.values() if n == 1)
    nonmanifold = sum(1 for n in edges.values() if n > 2)
    stats["boundary"] += boundary; stats["nonmanifold"] += nonmanifold
    stats["degenerate"] += degenerate
    volume = volume6 / 6.0
    if degenerate:
        g.fail(f"{label}: {degenerate} degenerate triangles")
    if nonmanifold:
        g.fail(f"{label}: {nonmanifold} non-manifold edges (>2 faces, welded)")
    if boundary:
        msg = f"{label}: {boundary} boundary edges (open shell; signed volume unreliable)"
        g.fail(msg) if args.strict_closed else g.warn(msg)
    if boundary == 0 and volume <= 0:
        g.fail(f"{label}: signed volume {volume:.6g} <= 0 on closed shell "
               f"(inverted winding / inside-out)")
    elif boundary == 0 and not degenerate:
        g.ok(f"{label}: signed volume {volume:.6g} > 0 (closed, outward)")
    elif boundary == 0:
        g.info(f"{label}: signed volume {volume:.6g} (has degenerates)")
    if normals and (agree + disagree):
        frac = agree / (agree + disagree)
        if frac < 0.9:
            g.fail(f"{label}: normal agreement {frac:.3f} < 0.90 "
                   f"({agree} agree / {disagree} disagree; winding vs normals flipped?)")
        else:
            g.ok(f"{label}: normal agreement {frac:.3f}")
    g.info(f"{label}: tris={len(tris)} verts={len(pos)} boundary={boundary} "
           f"nonmanifold={nonmanifold} degenerate={degenerate}")


def lod_level(name):
    """LOD level from _LOD<n> suffix (preferred) or LOD<n>_ prefix (legacy)."""
    if "_LOD" in name:
        s = name.rsplit("_LOD", 1)[1]
        return int(s) if s.isdigit() else None
    if name.startswith("LOD") and "_" in name:
        s = name[3:name.index("_")]
        return int(s) if s.isdigit() else None
    return None


def node_contract(g, gltf, args):
    nodes = gltf.get("nodes", [])
    names = [n.get("name", "") for n in nodes]
    dupes = [n for n, c in Counter(names).items() if n and c > 1]
    if dupes: g.fail(f"node contract: duplicate node names {dupes}")
    col = [n for n in names if n.startswith("COL_")]
    anchors = [n for n in names if n.startswith("anchor_")]
    lods = [n for n in names if lod_level(n) is not None]
    for n in nodes:
        name = n.get("name", "")
        if name.startswith("anchor_") and "mesh" in n:
            g.fail(f"node contract: {name} is anchor_* but has a mesh (anchors are empty)")
        if "_LOD" in name or name.startswith("LOD"):
            lvl = lod_level(name)
            if lvl is None or lvl > 3:
                g.fail(f"node contract: {name} bad LOD marker (want _LOD0.._LOD3 suffix, preferred; LOD<n>_ prefix accepted legacy)")
        if "mesh" in n and not name:
            g.fail("node contract: mesh node with empty name")
    for label, found, required in (("COL_* collision", col, args.require_col),
                                   ("anchor_*", anchors, args.require_anchor),
                                   ("_LOD1", [n for n in lods if lod_level(n) == 1],
                                    args.require_lod1)):
        if found: g.ok(f"node contract: {label} present {found}")
        elif required: g.fail(f"node contract: {label} required by profile/flag, absent")
        else: g.info(f"node contract: no {label} node (not required)")
    return set(col)


def run_khronos(g, path, args):
    """Official Khronos validator via its npm JS build, if installed."""
    candidates = [os.environ.get("GLTF_VALIDATOR_DIR", ""),
                  os.path.expanduser("~/workspace/tools/gltf-validator"),
                  os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules", "..")]
    mod = next((os.path.join(c, "node_modules", "gltf-validator")
                for c in candidates if c and os.path.isdir(
                    os.path.join(c, "node_modules", "gltf-validator"))), None)
    if not mod:
        msg = ("Khronos glTF-Validator NOT RUN (not installed; "
               "npm i gltf-validator in ~/workspace/tools/gltf-validator)")
        g.fail(msg) if args.require_validator else g.warn(msg)
        return None
    js = ("const fs=require('fs');const v=require(process.argv[1]);"
          "v.validateBytes(new Uint8Array(fs.readFileSync(process.argv[2])))"
          ".then(r=>console.log(JSON.stringify(r.issues)))"
          ".catch(e=>{console.error(String(e));process.exit(3)})")
    try:
        r = subprocess.run(["node", "-e", js, mod, os.path.abspath(path)],
                           capture_output=True, text=True, timeout=120)
        issues = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception as e:  # noqa: BLE001
        g.fail(f"Khronos validator errored: {e}"); return None
    errs, warns = issues.get("numErrors", 0), issues.get("numWarnings", 0)
    g.info(f"Khronos glTF-Validator: errors={errs} warnings={warns} "
           f"infos={issues.get('numInfos', 0)} hints={issues.get('numHints', 0)}")
    for m in issues.get("messages", [])[:10]:
        if m.get("severity", 9) <= 1:
            g.info(f"  validator[{m.get('code')}] {m.get('message', '')[:160]}")
    if errs: g.fail(f"Khronos glTF-Validator: {errs} errors")
    else: g.ok("Khronos glTF-Validator: 0 errors")
    return issues


def run_inspect(g, path):
    """glTF-Transform inspect ONLY. Banned commands are never constructed."""
    exe = next((p for p in [os.path.expanduser("~/workspace/tools/bin/gltf-transform"),
                            "gltf-transform"]
                if os.path.exists(p) or _which(p)), None)
    if not exe:
        g.warn("glTF-Transform inspect NOT RUN (not installed)"); return
    cmd = [exe, "inspect", os.path.abspath(path)]
    assert cmd[1] not in BANNED_TRANSFORM_COMMANDS  # inspect-only guard
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        head = [ln for ln in (r.stdout + r.stderr).splitlines() if ln.strip()][:6]
        g.info(f"glTF-Transform inspect (exit {r.returncode}): " + " | ".join(head)[:300])
    except Exception as e:  # noqa: BLE001
        g.warn(f"glTF-Transform inspect errored: {e}")


def _which(p):
    return any(os.access(os.path.join(d, p), os.X_OK)
               for d in os.environ.get("PATH", "").split(os.pathsep))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("glb")
    ap.add_argument("--profile", choices=PROFILES, default="generic")
    ap.add_argument("--max-tris", type=int); ap.add_argument("--max-prims", type=int)
    ap.add_argument("--max-materials", type=int, default=1)
    ap.add_argument("--max-textures", type=int, default=1)
    ap.add_argument("--uv-rect", default="0,0,1,1")
    ap.add_argument("--uv-padding", type=float, default=0.0,
                    help="UV units inset from rect edges (e.g. 2px/1024 = 0.00195)")
    ap.add_argument("--allow-uv-wrap", action="store_true")
    ap.add_argument("--require-col", action="store_true")
    ap.add_argument("--require-anchor", action="store_true")
    ap.add_argument("--require-lod1", action="store_true")
    ap.add_argument("--strict-closed", action="store_true")
    ap.add_argument("--require-validator", action="store_true")
    ap.add_argument("--no-validator", action="store_true")
    ap.add_argument("--no-inspect", action="store_true")
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    prof = PROFILES[args.profile]
    args.max_tris = args.max_tris or prof["max_tris"]
    args.max_prims = args.max_prims or prof["max_prims"]
    args.require_col |= prof["require_col"]
    args.require_anchor |= prof["require_anchor"]
    args.require_lod1 |= prof["require_lod1"]
    try:
        args.uv_rect = tuple(float(x) for x in args.uv_rect.split(","))
        assert len(args.uv_rect) == 4
    except Exception:
        print("ERROR --uv-rect must be u0,v0,u1,v1"); return 2
    try:
        gltf, bin_chunk = load_glb(args.glb)
    except Exception as e:  # noqa: BLE001
        print(f"ERROR cannot load {args.glb}: {e}"); return 2

    g = Gate()
    print(f"GLB GATE {args.glb} profile={args.profile} "
          f"budgets tris<={args.max_tris} prims<={args.max_prims} "
          f"materials<={args.max_materials} textures<={args.max_textures}")
    ext = set(gltf.get("extensionsUsed", []))
    banned = ext & BANNED_EXTENSIONS
    if banned:
        g.fail(f"banned extensions {sorted(banned)} (Blazium/Godot import rejects)")
    g.info(f"extensionsUsed={sorted(ext) or '[]'} generator="
           f"{gltf.get('asset', {}).get('generator', '?')}")

    col_names = node_contract(g, gltf, args)
    # Which meshes are collision-only (referenced solely by COL_ nodes)?
    col_meshes, render_meshes = set(), set()
    for n in gltf.get("nodes", []):
        if "mesh" in n:
            (col_meshes if n.get("name", "") in col_names else render_meshes).add(n["mesh"])
    col_only = col_meshes - render_meshes

    stats = defaultdict(int)
    materials_used, textures_used = set(), set()
    prim_count = 0
    # Draw-call honesty: only one LOD level renders at a time and COL_ never
    # renders, so budgets apply to the largest simultaneous render set,
    # not the file total. Mesh category comes from its referencing nodes.
    mesh_level = {}
    for n in gltf.get("nodes", []):
        if "mesh" in n and not n.get("name", "").startswith("COL_"):
            lvl = lod_level(n.get("name", "")) or 0
            mesh_level[n["mesh"]] = min(lvl, mesh_level.get(n["mesh"], lvl))
    level_prims, level_tris = defaultdict(int), defaultdict(int)
    for mi, mesh in enumerate(gltf.get("meshes", [])):
        for pi, prim in enumerate(mesh.get("primitives", [])):
            prim_count += 1
            before = stats["tris"]
            check_primitive(g, gltf, bin_chunk, mesh.get("name", f"mesh{mi}"),
                            pi, prim, args, stats)
            if mi not in col_only:
                lvl = mesh_level.get(mi, 0)
                level_prims[lvl] += 1
                level_tris[lvl] += stats["tris"] - before
            if mi not in col_only and "material" in prim:
                materials_used.add(prim["material"])
                mat = gltf["materials"][prim["material"]]
                tex = mat.get("pbrMetallicRoughness", {}).get("baseColorTexture")
                if tex: textures_used.add(tex["index"])
    draw_prims = max(level_prims.values(), default=0)
    draw_tris = max(level_tris.values(), default=0)
    g.info(f"per-LOD render prims={dict(sorted(level_prims.items()))} "
           f"tris={dict(sorted(level_tris.items()))} (file totals prims={prim_count} "
           f"tris={stats['tris']}; COL_ excluded from draw budget)")
    if draw_prims > args.max_prims:
        g.fail(f"simultaneous primitive count {draw_prims} > budget {args.max_prims} (draw calls)")
    else:
        g.ok(f"simultaneous primitive count {draw_prims} <= {args.max_prims}")
    if draw_tris > args.max_tris:
        g.fail(f"simultaneous triangle count {draw_tris} > budget {args.max_tris}")
    else:
        g.ok(f"simultaneous triangle count {draw_tris} <= {args.max_tris}")
    if len(materials_used) > args.max_materials:
        g.fail(f"{len(materials_used)} render materials > {args.max_materials} "
               f"(1 material rule; COL_ exempt)")
    else:
        g.ok(f"render materials {len(materials_used)} <= {args.max_materials}")
    if len(textures_used) > args.max_textures:
        g.fail(f"{len(textures_used)} baseColor textures > {args.max_textures} (1 atlas rule)")
    else:
        g.ok(f"baseColor textures (atlas) {len(textures_used)} <= {args.max_textures}")
    g.info(f"totals tris={stats['tris']} verts={stats['verts']} prims={prim_count} "
           f"boundary={stats['boundary']} nonmanifold={stats['nonmanifold']} "
           f"degenerate={stats['degenerate']} skins={len(gltf.get('skins', []))} "
           f"animations={len(gltf.get('animations', []))}")

    if not args.no_validator: run_khronos(g, args.glb, args)
    if not args.no_inspect: run_inspect(g, args.glb)

    print("\n".join(g.lines))
    verdict = "FAIL" if g.fails else "PASS"
    print(f"{verdict} {os.path.basename(args.glb)} fails={g.fails} warns={g.warns} "
          f"(mechanical only; not art QC)")
    if args.json:
        json.dump(dict(file=args.glb, profile=args.profile, verdict=verdict,
                       fails=g.fails, warns=g.warns, tris=stats["tris"],
                       prims=prim_count, lines=g.lines), open(args.json, "w"), indent=1)
    return 1 if g.fails else 0


if __name__ == "__main__":
    sys.exit(main())
