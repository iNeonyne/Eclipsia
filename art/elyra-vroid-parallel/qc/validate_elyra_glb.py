#!/usr/bin/env python3
"""Independent QC validator for the Elyra VRoid-build GLB (Eclipsia).

Lane: QC/VALIDATOR (independent; maker never self-QC).
Sources: workflows/41-asset-pipeline-import-validation.md (Layer B GLB audit,
  budgets S5.1, naming S3, Elyra S9.3, rig S16.6), 58-qc-quality-control.md
  (QC1-QC8, verdict taxonomy), 02-blender-character.md (identity, HM1-HM7).

Method: stdlib only. Parses the GLB JSON chunk; the only BIN bytes read are
embedded PNG IHDR headers (texture dimensions). No geometry is decoded, so
weight normalisation, deformation, clipping and actual colour values are
NOT RUN here -- they belong to the checklist gates, not this script.

Usage:
  python3 validate_elyra_glb.py MODEL.glb [--json REPORT.json] [--strict]
  python3 validate_elyra_glb.py --self-test

Exit: 0 = no FAIL (WARN allowed unless --strict), 1 = FAIL, 2 = parse error.
Verdicts: PASS / WARN (recorded waiver needed) / FAIL (blocks integration) /
NOT RUN (cannot be decided from the JSON chunk).
"""
import argparse, json, math, re, struct, sys, tempfile
from pathlib import Path

# --- Budgets (41 S5.1/S9.3/S16.5/S16.6, 02 hard numbers) -------------------
BODY_TRIS_MIN, BODY_TRIS_MAX = 8_000, 12_000      # Elyra LOD0, excl. shards
SHARD_TRIS_MAX = 2_000                            # shard forms, total
SURFACES_MAX = 4                                  # Elyra surfaces (41 S16.5)
MATERIALS_MAX = 4                                 # 1-3 body + 1 shared shard
BONES_MAX = 64                                    # proposed Elyra cap (41 S16.6)
TEXTURE_MAX = 2048                                # one 2048 atlas, test 1024
HEIGHT_PASS = (1.60, 1.75)                        # capsule ~1.7 m (41 S3.2)
HEIGHT_FAIL = (1.40, 1.95)                        # outside = scale error
FEET_PASS, FEET_WARN = 0.02, 0.10                 # |min Y| from ground plane
SHARD_COUNT = 12
BANNED_EXT = {"KHR_draco_mesh_compression", "EXT_meshopt_compression",
              "KHR_mesh_quantization", "KHR_texture_basisu",
              "EXT_texture_webp", "EXT_texture_avif"}          # 41 B02

SHARD_NAME = re.compile(r"^(?:elyra_)?shard(?:_[a-z]+)?_(\d{1,2})$")
SHARDISH = re.compile(r"shard|crystal", re.I)
MAT_NAME = re.compile(r"^mat_elyra_[a-z0-9]+(?:_[a-z0-9]+)*$")
# Colour law by material-name token (identity: 02; reserved colours: 41 S4.4).
# Names only -- sampled colour / delta-E is a separate NOT RUN gate (58 S11A.4).
COLOUR_RULES = [  # (token, allowed zone words in the same name, why)
    ("purple", {"scarf", "lining"}, "saturated purple = corruption / Elyra scarf+lining only"),
    ("red",    {"gem", "eye", "iris"}, "red = eyes/gems only"),
    ("gold",   {"halo", "ear", "gold", "trim"}, "gold = halo / ear units / trim only"),
    ("white",  {"hair", "crystal", "shard", "sclera"}, "white crystal/hair = Elyra only"),
]
FORBIDDEN_TOKENS = {"blue": "no blue outfit (identity lock C)",
                    "navy": "navy is Briarford banner heraldry, not Elyra",
                    "corruption": "corruption never on Elyra's materials",
                    "corrupted": "corruption never on Elyra's materials"}
# Humanoid core bones: canonical -> accepted name fragments (VRoid J_Bip_*,
# Blender/Rigify and plain names all normalise through `norm_bone`).
CORE_BONES = {
    "hips": ["hips", "pelvis"], "spine": ["spine"], "chest": ["chest", "upperchest"],
    "neck": ["neck"], "head": ["head"],
    "upper_arm.L": ["upperarm.l", "upperarml", "arm.l"], "upper_arm.R": ["upperarm.r", "upperarmr", "arm.r"],
    "forearm.L": ["lowerarm.l", "forearm.l", "lowerarml"], "forearm.R": ["lowerarm.r", "forearm.r", "lowerarmr"],
    "hand.L": ["hand.l", "handl"], "hand.R": ["hand.r", "handr"],
    "thigh.L": ["upperleg.l", "thigh.l", "upperlegl"], "thigh.R": ["upperleg.r", "thigh.r", "upperlegr"],
    "shin.L": ["lowerleg.l", "shin.l", "lowerlegl"], "shin.R": ["lowerleg.r", "shin.r", "lowerlegr"],
    "foot.L": ["foot.l", "footl"], "foot.R": ["foot.r", "footr"],
}
EXPECTED_CLIPS = ["idle", "walk"]  # minimum locomotion set; dash/attack = WARN if absent


class Report:
    def __init__(self, path):
        self.path, self.checks, self.facts = str(path), [], {}

    def add(self, cid, verdict, detail):
        self.checks.append({"id": cid, "verdict": verdict, "detail": detail})

    @property
    def verdict(self):
        v = [c["verdict"] for c in self.checks]
        return "FAIL" if "FAIL" in v else "WARN" if "WARN" in v else "PASS"

    def render(self):
        lines = [f"Elyra GLB QC validator -- {self.path}",
                 f"facts: {json.dumps(self.facts, default=str)}", ""]
        for c in self.checks:
            lines.append(f"[{c['verdict']:7}] {c['id']:22} {c['detail']}")
        n = {k: sum(c['verdict'] == k for c in self.checks)
             for k in ("PASS", "WARN", "FAIL", "NOT RUN")}
        lines += ["", f"OVERALL: {self.verdict}  "
                      f"(PASS {n['PASS']} / WARN {n['WARN']} / FAIL {n['FAIL']} / NOT RUN {n['NOT RUN']})",
                  "FAIL blocks integration. WARN needs a recorded waiver. "
                  "NOT RUN is never upgraded by optimism (41 S11)."]
        return "\n".join(lines)


def load_glb(path):
    data = Path(path).read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError("not a GLB (missing glTF magic)")
    version, length = struct.unpack_from("<II", data, 4)
    if version != 2:
        raise ValueError(f"glTF version {version}, expected 2")
    if length != len(data):
        raise ValueError(f"header length {length} != file size {len(data)}")
    clen, ctype = struct.unpack_from("<I4s", data, 12)
    if ctype != b"JSON":
        raise ValueError("first chunk is not JSON")
    gltf = json.loads(data[20:20 + clen])
    bin_chunk = b""
    off = 20 + clen
    if off + 8 <= len(data):
        blen, btype = struct.unpack_from("<I4s", data, off)
        if btype == b"BIN\x00":
            bin_chunk = data[off + 8:off + 8 + blen]
    return gltf, bin_chunk, len(data)


def prim_tris(gltf, prim):
    mode = prim.get("mode", 4)
    idx = prim.get("indices", prim["attributes"]["POSITION"])
    count = gltf["accessors"][idx]["count"]
    if mode == 4:
        return count // 3
    if mode in (5, 6):  # strip / fan
        return max(0, count - 2)
    return 0  # points/lines render no triangles


def mat_mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(4)) for c in range(4)] for r in range(4)]


def node_matrix(node):
    if "matrix" in node:  # column-major
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = node.get("translation", [0, 0, 0])
    x, y, z, w = node.get("rotation", [0, 0, 0, 1])
    s = node.get("scale", [1, 1, 1])
    rot = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
           [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
           [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[rot[r][c] * s[c] for c in range(3)] + [t[r]] for r in range(3)] + [[0, 0, 0, 1]]


IDENT = [[1 if r == c else 0 for c in range(4)] for r in range(4)]


def world_aabb(gltf, exclude_shards=False):
    """Bind-pose AABB from POSITION accessor min/max corners under node TRS.
    Approximation: exact for unskinned parts, bind pose for skinned parts."""
    mins, maxs, found = [math.inf] * 3, [-math.inf] * 3, False
    scene = gltf["scenes"][gltf.get("scene", 0)]

    def walk(idx, parent):
        nonlocal found
        node = gltf["nodes"][idx]
        world = mat_mul(parent, node_matrix(node))
        if "mesh" in node and not (exclude_shards and SHARDISH.search(node.get("name", ""))):
            for prim in gltf["meshes"][node["mesh"]]["primitives"]:
                acc = gltf["accessors"][prim["attributes"]["POSITION"]]
                if "min" not in acc:
                    continue
                found = True
                for cx in (acc["min"][0], acc["max"][0]):
                    for cy in (acc["min"][1], acc["max"][1]):
                        for cz in (acc["min"][2], acc["max"][2]):
                            p = [world[r][0] * cx + world[r][1] * cy +
                                 world[r][2] * cz + world[r][3] for r in range(3)]
                            for i in range(3):
                                mins[i], maxs[i] = min(mins[i], p[i]), max(maxs[i], p[i])
        for child in node.get("children", []):
            walk(child, world)

    for root in scene.get("nodes", []):
        walk(root, IDENT)
    return (mins, maxs) if found else None


def norm_bone(name):
    n = name.lower()
    n = re.sub(r"^(j_bip_|j_sec_|mixamorig[:_]?|armature[|_])", "", n)
    n = n.replace("_l_", ".l").replace("_r_", ".r")
    if n.startswith("l_"):
        n = n[2:] + ".l"
    if n.startswith("r_"):
        n = n[2:] + ".r"
    return n.replace("_", "")


def png_size(gltf, bin_chunk, image):
    bv = gltf.get("bufferViews", [])
    if "bufferView" not in image or image["bufferView"] >= len(bv):
        return None
    view = bv[image["bufferView"]]
    off = view.get("byteOffset", 0)
    head = bin_chunk[off:off + 24]
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return struct.unpack_from(">II", head, 16)


def validate(path):
    gltf, bin_chunk, size = load_glb(path)
    r = Report(path)
    nodes, meshes = gltf.get("nodes", []), gltf.get("meshes", [])
    mats, images = gltf.get("materials", []), gltf.get("images", [])
    skins, anims = gltf.get("skins", []), gltf.get("animations", [])
    mesh_nodes = [n for n in nodes if "mesh" in n]
    shard_nodes = [n for n in mesh_nodes if SHARDISH.search(n.get("name", ""))]
    body_nodes = [n for n in mesh_nodes if n not in shard_nodes]

    def instanced_tris(node_list):
        return sum(prim_tris(gltf, p) for n in node_list
                   for p in meshes[n["mesh"]]["primitives"])

    body_tris, shard_tris = instanced_tris(body_nodes), instanced_tris(shard_nodes)
    surfaces = sum(len(meshes[n["mesh"]]["primitives"]) for n in mesh_nodes)
    body_surfaces = sum(len(meshes[n["mesh"]]["primitives"]) for n in body_nodes)
    r.facts = {"file_bytes": size, "generator": gltf.get("asset", {}).get("generator"),
               "nodes": len(nodes), "meshes_unique": len(meshes),
               "mesh_nodes": len(mesh_nodes), "body_tris": body_tris,
               "shard_tris": shard_tris, "total_tris": body_tris + shard_tris,
               "surfaces_instanced_draw_proxy": surfaces, "body_surfaces": body_surfaces,
               "materials": len(mats), "textures": len(gltf.get("textures", [])),
               "images": len(images), "skins": len(skins),
               "bones": max((len(s.get("joints", [])) for s in skins), default=0),
               "animations": [a.get("name") for a in anims],
               "shard_nodes": len(shard_nodes)}

    # Extensions (41 B02) + cameras/lights
    used = set(gltf.get("extensionsUsed", []))
    required = set(gltf.get("extensionsRequired", []))
    banned = sorted((used | required) & BANNED_EXT)
    r.add("EXT_BANNED", "FAIL" if banned else "PASS",
          f"banned extensions present: {banned}" if banned
          else f"no Draco/meshopt/quantization/basisu/webp (used: {sorted(used) or 'none'})")
    unknown_req = sorted(required - BANNED_EXT)
    r.add("EXT_REQUIRED", "FAIL" if unknown_req else "PASS",
          f"extensionsRequired Blazium may refuse: {unknown_req}" if unknown_req
          else "no extensionsRequired")
    cam_nodes = [n.get("name") for n in nodes if "camera" in n]
    light_nodes = [n.get("name") for n in nodes
                   if "KHR_lights_punctual" in n.get("extensions", {})]
    has_lights = "KHR_lights_punctual" in used or bool(light_nodes)
    r.add("NO_CAMERA_LIGHT", "FAIL" if (gltf.get("cameras") or cam_nodes or has_lights) else "PASS",
          f"cameras={len(gltf.get('cameras', []))} camera_nodes={cam_nodes} light_nodes={light_nodes}")

    # Geometry budgets
    if body_tris > BODY_TRIS_MAX:
        r.add("BODY_TRIS", "FAIL", f"{body_tris:,} body tris > {BODY_TRIS_MAX:,} budget (41 S5.1); decimate/retopo, never auto-decimate Elyra (02)")
    elif body_tris < BODY_TRIS_MIN:
        r.add("BODY_TRIS", "WARN", f"{body_tris:,} body tris < {BODY_TRIS_MIN:,} target floor; under-detail needs waiver")
    else:
        r.add("BODY_TRIS", "PASS", f"{body_tris:,} body tris in {BODY_TRIS_MIN:,}-{BODY_TRIS_MAX:,}")
    r.add("SHARD_TRIS", "FAIL" if shard_tris > SHARD_TRIS_MAX else "PASS",
          f"{shard_tris:,} shard tris (budget <={SHARD_TRIS_MAX:,} total)")
    r.add("MESHES_DRAW", "FAIL" if body_surfaces > SURFACES_MAX else "PASS",
          f"{len(meshes)} unique meshes, {len(mesh_nodes)} mesh nodes, "
          f"{surfaces} instanced surfaces = draw-call proxy "
          f"(body {body_surfaces} vs <={SURFACES_MAX}, 41 S16.5; shards pooled in-engine)")
    r.add("MATERIAL_COUNT", "FAIL" if len(mats) > MATERIALS_MAX else "PASS",
          f"{len(mats)} materials (budget <={MATERIALS_MAX}: 1-3 body + 1 shared shard, 41 S5.1)")
    dup_mats = [n for n in {m.get('name') for m in mats}
                if [m.get('name') for m in mats].count(n) > 1]
    r.add("MATERIAL_DUPES", "FAIL" if dup_mats else "PASS",
          f"duplicate material names: {dup_mats}" if dup_mats else "material names unique")
    blend = [m.get("name") for m in mats if m.get("alphaMode") == "BLEND"]
    r.add("ALPHA_MODE", "WARN" if blend else "PASS",
          f"alphaMode BLEND (slowest, no shadow cast): {blend}" if blend else "no BLEND materials")
    dbl = [m.get("name") for m in mats if m.get("doubleSided")]
    r.add("DOUBLE_SIDED", "WARN" if dbl else "PASS",
          f"doubleSided needs whitelist (cloak lining/hair cards only): {dbl}" if dbl
          else "all materials single-sided")

    # Shards: exactly 12, canonically named, separate, shared
    names = [n.get("name", "") for n in shard_nodes]
    r.add("SHARD_COUNT", "PASS" if len(shard_nodes) == SHARD_COUNT else "FAIL",
          f"{len(shard_nodes)} shard/crystal mesh nodes (need exactly {SHARD_COUNT}): {names}")
    indices, bad_names = [], []
    for name in names:
        m = SHARD_NAME.match(name)
        (indices.append(int(m.group(1))) if m else bad_names.append(name))
    index_ok = sorted(indices) in (list(range(12)), list(range(1, 13)))
    r.add("SHARD_NAMING", "PASS" if not bad_names and index_ok else "FAIL",
          "shard_00..shard_11 (or elyra_shard_*)" if not bad_names and index_ok
          else f"non-canonical shard names {bad_names}; indices {sorted(indices)} "
               f"(want shard_00..shard_11, lowercase snake_case, 41 S3.1)")
    shard_meshes = {n["mesh"] for n in shard_nodes}
    shard_mats = {p.get("material") for n in shard_nodes
                  for p in meshes[n["mesh"]]["primitives"]}
    r.add("SHARD_SHARED", "PASS" if len(shard_meshes) <= 3 and len(shard_mats) <= 1 else "WARN",
          f"{len(shard_meshes)} unique shard meshes, {len(shard_mats)} shard materials "
          f"(want 1 shared mesh/material pooled, <=3 variants, 41 S9.3 / 02)")

    # Colour-law material names
    bad_mat, colour_hits = [], []
    for m in mats:
        name = m.get("name", "")
        if not MAT_NAME.match(name):
            bad_mat.append(name)
        words = set(re.split(r"[_\-\s]+", name.lower()))
        for token, why in FORBIDDEN_TOKENS.items():
            if token in words:
                colour_hits.append(f"{name}: '{token}' -- {why}")
        for token, zones, why in COLOUR_RULES:
            if token in words and not (words & zones):
                colour_hits.append(f"{name}: '{token}' outside {sorted(zones)} -- {why}")
    r.add("MATERIAL_NAMING", "FAIL" if bad_mat else "PASS",
          f"not mat_elyra_<zone> lowercase snake_case: {bad_mat}" if bad_mat
          else "all materials mat_elyra_<zone>")
    r.add("COLOUR_LAW_NAMES", "FAIL" if colour_hits else "PASS",
          "; ".join(colour_hits) if colour_hits
          else "no reserved-colour token outside its zone (names only; sampled colour NOT RUN)")

    # Textures
    if not images:
        r.add("TEXTURES", "WARN", "no embedded images; body atlas expected (plain shard material OK)")
    else:
        problems, sizes = [], []
        for img in images:
            label = img.get("name", "<unnamed>")
            if img.get("mimeType") not in (None, "image/png"):
                problems.append(f"{label}: {img.get('mimeType')} (PNG only, 41 S4.4)")
            wh = png_size(gltf, bin_chunk, img)
            if wh is None:
                problems.append(f"{label}: size NOT RUN (external or non-PNG)")
            else:
                sizes.append((label, wh))
                if any(v & (v - 1) for v in wh):
                    problems.append(f"{label}: {wh[0]}x{wh[1]} not power-of-two")
                if max(wh) > TEXTURE_MAX:
                    problems.append(f"{label}: {wh[0]}x{wh[1]} > {TEXTURE_MAX} cap")
        hard = [p for p in problems if "NOT RUN" not in p]
        r.add("TEXTURES", "FAIL" if hard else "WARN" if problems else "PASS",
              f"{len(images)} images {sizes}; " + ("; ".join(problems) or "PNG, POT, within cap"))
    used_images = {t.get("source") for t in gltf.get("textures", [])}
    unused = [images[i].get("name") for i in range(len(images)) if i not in used_images]
    r.add("TEXTURE_UNUSED", "WARN" if unused else "PASS",
          f"embedded but unreferenced images: {unused}" if unused else "all images referenced")

    # Rig
    if not skins:
        r.add("RIG_SKIN", "FAIL", "no skin; Elyra must export rigged")
        joint_names = []
    else:
        joints = skins[0].get("joints", [])
        joint_names = [nodes[j].get("name", "") for j in joints]
        r.add("RIG_SKIN", "FAIL" if len(joints) > BONES_MAX or not joints else "PASS",
              f"{len(joints)} joints in skin '{skins[0].get('name')}' (cap {BONES_MAX}, 41 S16.6)")
    normed = [norm_bone(n) for n in joint_names]
    missing = [canon for canon, frags in CORE_BONES.items()
               if not any(any(f.replace("_", "") in nb for f in frags) for nb in normed)]
    r.add("RIG_CORE_BONES", "FAIL" if missing else "PASS",
          f"missing humanoid core bones: {missing} (joints: {joint_names})" if missing
          else "hips/spine/chest/neck/head + arms/legs L/R all present")
    skinned_prims = [p for n in mesh_nodes if "skin" in n
                     for p in meshes[n["mesh"]]["primitives"]]
    over4 = [meshes[n["mesh"]].get("name") for n in mesh_nodes if "skin" in n
             for p in meshes[n["mesh"]]["primitives"] if "JOINTS_1" in p["attributes"]]
    unskinned_body = [n.get("name") for n in body_nodes if "skin" not in n]
    r.add("RIG_INFLUENCES", "FAIL" if over4 else "PASS",
          f"JOINTS_1 present (>4 influences): {over4}" if over4
          else f"<=4 influences on {len(skinned_prims)} skinned primitives (JSON level)")
    r.add("RIG_UNSKINNED_BODY", "WARN" if unskinned_body else "PASS",
          f"body mesh nodes without skin (rigid parts must be declared): {unskinned_body}"
          if unskinned_body else "every body mesh node is skinned")
    r.add("RIG_WEIGHTS", "NOT RUN",
          "weight normalisation / zero-weight verts need BIN decode + stress poses (HM2)")

    # Animations
    if not anims:
        r.add("ANIMATIONS", "FAIL", "no animation clips")
    else:
        details, problems = [], []
        for a in anims:
            dur = 0.0
            for s in a.get("samplers", []):
                acc = gltf["accessors"][s["input"]]
                dur = max(dur, (acc.get("max") or [0])[0])
            details.append(f"{a.get('name')}({dur:.2f}s,{len(a.get('channels', []))}ch)")
            if dur <= 0 or not a.get("channels"):
                problems.append(f"{a.get('name')}: zero duration/channels")
        have = {re.sub(r"(_loop|-loop)$", "", (a.get("name") or "").lower()) for a in anims}
        absent = [c for c in EXPECTED_CLIPS if c not in have]
        if absent:
            problems.append(f"missing expected clips: {absent}")
        r.add("ANIMATIONS", "FAIL" if problems else "PASS",
              f"clips {details}" + (f"; {'; '.join(problems)}" if problems else ""))
        unlooped = [a.get("name") for a in anims
                    if re.sub(r"(_loop|-loop)$", "", (a.get("name") or "").lower())
                    in ("idle", "walk", "run")
                    and not re.search(r"(_loop|-loop)$", a.get("name") or "")]
        r.add("ANIM_LOOP_NAMING", "WARN" if unlooped else "PASS",
              f"looping clips without _loop suffix (Godot loop flag, 41 S3.1): {unlooped}"
              if unlooped else "loop clips carry _loop suffix")

    # Height / origin (bind pose, shards excluded for body height)
    aabb = world_aabb(gltf, exclude_shards=True)
    if aabb is None:
        r.add("HEIGHT_ORIGIN", "NOT RUN", "no POSITION min/max in accessors")
    else:
        mins, maxs = aabb
        height = maxs[1] - mins[1]
        cx, cz = (mins[0] + maxs[0]) / 2, (mins[2] + maxs[2]) / 2
        r.facts.update({"body_aabb_min": [round(v, 3) for v in mins],
                        "body_aabb_max": [round(v, 3) for v in maxs],
                        "body_height_m": round(height, 3)})
        if not (HEIGHT_FAIL[0] <= height <= HEIGHT_FAIL[1]):
            verdict = "FAIL"
        elif not (HEIGHT_PASS[0] <= height <= HEIGHT_PASS[1]) or abs(mins[1]) > FEET_WARN:
            verdict = "WARN"
        elif abs(mins[1]) > FEET_PASS or abs(cx) > 0.15 or abs(cz) > 0.15:
            verdict = "WARN"
        else:
            verdict = "PASS"
        r.add("HEIGHT_ORIGIN", verdict,
              f"body height {height:.3f} m (pass {HEIGHT_PASS[0]}-{HEIGHT_PASS[1]}), "
              f"feet minY {mins[1]:+.3f} m (pass |.|<={FEET_PASS}), "
              f"XZ centre ({cx:+.3f},{cz:+.3f}); bind-pose AABB, shards excluded")
    scene_roots = gltf["scenes"][gltf.get("scene", 0)].get("nodes", [])
    scaled = [(nodes[i].get("name"), nodes[i].get("scale")) for i in scene_roots
              if nodes[i].get("scale") not in (None, [1, 1, 1])]
    r.add("ROOT_SCALE", "FAIL" if scaled else "PASS",
          f"root scale != 1: {scaled}" if scaled else "root scale 1,1,1 (1 unit = 1 m)")

    # Node naming hygiene
    junk = [n.get("name") for n in nodes
            if re.search(r"\.\d{3}$|\s", n.get("name", ""))]
    r.add("NODE_NAMING", "FAIL" if junk else "PASS",
          f"Blender .001 suffix / spaces in node names: {junk}" if junk
          else "no .001 suffixes or spaces in node names")
    r.add("VISUAL_GATES", "NOT RUN",
          "HM1 silhouette, HM2 deformation, HM3 clipping, HM7 value-mass, "
          "colour sampling, Blazium import (Layer C) and device proof are "
          "checklist gates -- this script cannot pass them")
    return r


# --- Self-test fixtures: a validator that never failed is unproven (41 S8.2)
def _glb_bytes(gltf, bin_chunk=b""):
    js = json.dumps(gltf).encode()
    js += b" " * (-len(js) % 4)
    out = b"glTF" + struct.pack("<II", 2, 12 + 8 + len(js) + (8 + len(bin_chunk) if bin_chunk else 0))
    out += struct.pack("<I4s", len(js), b"JSON") + js
    if bin_chunk:
        out += struct.pack("<I4s", len(bin_chunk), b"BIN\x00") + bin_chunk
    return out


def _fixture(bad=False):
    bones = ["hips", "spine", "chest", "neck", "head", "upper_arm.L", "forearm.L",
             "hand.L", "upper_arm.R", "forearm.R", "hand.R", "thigh.L", "shin.L",
             "foot.L", "thigh.R", "shin.R", "foot.R"]
    png = b"\x89PNG\r\n\x1a\n" + struct.pack(">I4sII", 13, b"IHDR", 1024, 1024) + b"\x00" * 9
    png += b"\x00" * (-len(png) % 4)
    gltf = {
        "asset": {"version": "2.0", "generator": "qc-self-test"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"name": "char_elyra", "children": list(range(1, 1 + len(bones) + 13))}]
                 + [{"name": b} for b in bones]
                 + [{"name": "elyra_body", "mesh": 0, "skin": 0}]
                 + [{"name": f"shard_{i:02d}", "mesh": 1} for i in range(12)],
        "meshes": [
            {"name": "elyra_body", "primitives": [{"attributes": {"POSITION": 0, "JOINTS_0": 0},
                                                  "indices": 1, "material": 0}]},
            {"name": "shard", "primitives": [{"attributes": {"POSITION": 2},
                                              "indices": 3, "material": 1}]}],
        "materials": [{"name": "mat_elyra_cloak_black"}, {"name": "mat_elyra_crystal_white"}],
        "accessors": [
            {"count": 4000, "min": [-0.3, 0.0, -0.2], "max": [0.3, 1.68, 0.2]},
            {"count": 27000}, {"count": 40, "min": [-0.05, 1.2, -0.05], "max": [0.05, 1.5, 0.05]},
            {"count": 300}, {"count": 10, "max": [1.0]}],
        "skins": [{"name": "elyra_rig", "joints": list(range(1, 1 + len(bones)))}],
        "animations": [{"name": "idle_loop", "channels": [{"sampler": 0, "target": {"node": 1, "path": "rotation"}}],
                        "samplers": [{"input": 4, "output": 4}]},
                       {"name": "walk_loop", "channels": [{"sampler": 0, "target": {"node": 1, "path": "rotation"}}],
                        "samplers": [{"input": 4, "output": 4}]}],
        "images": [{"name": "tex_elyra_atlas_1024", "mimeType": "image/png", "bufferView": 0}],
        "textures": [{"source": 0}],
        "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(png)}],
        "buffers": [{"byteLength": len(png)}],
    }
    if bad:  # camera + blue material + 3 shards + 3 m tall: must FAIL
        gltf["cameras"] = [{"type": "perspective", "perspective": {"yfov": 0.7, "znear": 0.1}}]
        gltf["materials"][0]["name"] = "mat_elyra_dress_blue"
        gltf["accessors"][0]["max"] = [0.3, 3.0, 0.2]
        gltf["nodes"] = gltf["nodes"][:-9]
        gltf["nodes"][0]["children"] = gltf["nodes"][0]["children"][:-9]
    return _glb_bytes(gltf, png)


def self_test():
    with tempfile.TemporaryDirectory() as td:
        good, bad = Path(td, "good.glb"), Path(td, "bad.glb")
        good.write_bytes(_fixture(bad=False))
        bad.write_bytes(_fixture(bad=True))
        g, b = validate(good), validate(bad)
        print(g.render(), "\n")
        print(b.render(), "\n")
        ok = g.verdict == "PASS" and b.verdict == "FAIL"
        print(f"SELF-TEST: {'PASS' if ok else 'FAIL'} "
              f"(good fixture={g.verdict}, seeded-bad fixture={b.verdict})")
        return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("model", nargs="?", help="Elyra .glb to validate (read-only)")
    ap.add_argument("--json", help="also write the report as JSON to this path")
    ap.add_argument("--strict", action="store_true", help="WARN also exits nonzero")
    ap.add_argument("--self-test", action="store_true",
                    help="run seeded good/bad fixtures and exit")
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.model:
        ap.error("model path required (or --self-test)")
    try:
        report = validate(args.model)
    except (OSError, ValueError, KeyError, IndexError, json.JSONDecodeError) as exc:
        print(f"PARSE FAIL: {exc}", file=sys.stderr)
        return 2
    print(report.render())
    if args.json:
        Path(args.json).write_text(json.dumps(
            {"file": report.path, "verdict": report.verdict,
             "facts": report.facts, "checks": report.checks}, indent=2) + "\n")
    if report.verdict == "FAIL" or (args.strict and report.verdict == "WARN"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
