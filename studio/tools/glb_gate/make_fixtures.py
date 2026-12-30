#!/usr/bin/env python3
"""Generate tiny GLB fixtures for the glb_gate self-test (stdlib only).

Writes good.glb + bad.glb into the given directory (default /tmp/glb_gate_fixtures).
Fixtures are GENERATED, never committed: GLBs stay local (LFS budget exceeded).

good.glb: closed outward cube (split verts, face normals, UVs inset in rect),
  1 material + 1 embedded atlas texture, nodes body / body_LOD1 / COL_body /
  anchor_top. Must PASS.
bad.glb: exporter-bug class - inverted winding, NO normals, UVs outside
  [0,1], 2 materials, one degenerate triangle. Must FAIL.
"""
import json, struct, sys, os

# Cube faces: (normal, 4 corners CCW seen from outside)
FACES = [
    ((0, 0, 1),  [(-.5,-.5,.5), (.5,-.5,.5), (.5,.5,.5), (-.5,.5,.5)]),
    ((0, 0, -1), [(.5,-.5,-.5), (-.5,-.5,-.5), (-.5,.5,-.5), (.5,.5,-.5)]),
    ((1, 0, 0),  [(.5,-.5,.5), (.5,-.5,-.5), (.5,.5,-.5), (.5,.5,.5)]),
    ((-1, 0, 0), [(-.5,-.5,-.5), (-.5,-.5,.5), (-.5,.5,.5), (-.5,.5,-.5)]),
    ((0, 1, 0),  [(-.5,.5,.5), (.5,.5,.5), (.5,.5,-.5), (-.5,.5,-.5)]),
    ((0, -1, 0), [(-.5,-.5,-.5), (.5,-.5,-.5), (.5,-.5,.5), (-.5,-.5,.5)]),
]
PNG_1PX = bytes.fromhex(  # 1x1 white PNG
    "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
    "0000000c49444154789c63f8ffff3f0005fe02fea7d94b7d0000000049454e44ae426082")


def cube(invert=False, uv_outside=False):
    pos, nor, uv, idx = [], [], [], []
    for n, corners in FACES:
        base = len(pos)
        for i, c in enumerate(corners):
            pos.append(c); nor.append(n)
            u, v = [(0.1, 0.1), (0.9, 0.1), (0.9, 0.9), (0.1, 0.9)][i]
            uv.append((u + 1.5, v) if uv_outside else (u, v))
        tris = [(0, 1, 2), (0, 2, 3)]
        if invert:
            tris = [(a, c, b) for a, b, c in tris]
        for t in tris:
            idx.extend(base + i for i in t)
    return pos, nor, uv, idx


class Builder:
    def __init__(self):
        self.bin = bytearray(); self.views = []; self.accessors = []
    def add(self, data, comp, typ, count, target=None, minmax=None):
        while len(self.bin) % 4: self.bin.append(0)
        off = len(self.bin); self.bin.extend(data)
        view = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
        if target: view["target"] = target
        self.views.append(view)
        acc = {"bufferView": len(self.views) - 1, "componentType": comp,
               "count": count, "type": typ}
        if minmax: acc["min"], acc["max"] = minmax
        self.accessors.append(acc)
        return len(self.accessors) - 1
    def vec3(self, rows):
        flat = [c for r in rows for c in r]
        return self.add(struct.pack("<%df" % len(flat), *flat), 5126, "VEC3",
                        len(rows), 34962,
                        ([min(r[i] for r in rows) for i in range(3)],
                         [max(r[i] for r in rows) for i in range(3)]))
    def vec2(self, rows):
        flat = [c for r in rows for c in r]
        return self.add(struct.pack("<%df" % len(flat), *flat), 5126, "VEC2", len(rows), 34962)
    def indices(self, idx):
        return self.add(struct.pack("<%dI" % len(idx), *idx), 5125, "SCALAR", len(idx), 34963)
    def raw(self, data):
        while len(self.bin) % 4: self.bin.append(0)
        off = len(self.bin); self.bin.extend(data)
        self.views.append({"buffer": 0, "byteOffset": off, "byteLength": len(data)})
        return len(self.views) - 1
    def write(self, path, gltf):
        gltf["buffers"] = [{"byteLength": len(self.bin)}]
        gltf["bufferViews"], gltf["accessors"] = self.views, self.accessors
        js = json.dumps(gltf).encode()
        js += b" " * (-len(js) % 4)
        binp = bytes(self.bin) + b"\x00" * (-len(self.bin) % 4)
        total = 12 + 8 + len(js) + 8 + len(binp)
        with open(path, "wb") as f:
            f.write(struct.pack("<4sII", b"glTF", 2, total))
            f.write(struct.pack("<I4s", len(js), b"JSON") + js)
            f.write(struct.pack("<I4s", len(binp), b"BIN\x00") + binp)


def prim(b, pos, nor, uv, idx, material=None):
    attrs = {"POSITION": b.vec3(pos), "TEXCOORD_0": b.vec2(uv)}
    if nor is not None: attrs["NORMAL"] = b.vec3(nor)
    p = {"attributes": attrs, "indices": b.indices(idx)}
    if material is not None: p["material"] = material
    return p


def good(path):
    b = Builder()
    pos, nor, uv, idx = cube()
    img_view = b.raw(PNG_1PX)
    gltf = {
        "asset": {"version": "2.0", "generator": "glb_gate make_fixtures (good)"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [
            {"name": "prop_root", "children": [1, 2, 3, 4]},
            {"name": "body", "mesh": 0},
            {"name": "body_LOD1", "mesh": 1, "scale": [0.9, 0.9, 0.9]},
            {"name": "COL_body", "mesh": 2},
            {"name": "anchor_top", "translation": [0, 0.5, 0]},
        ],
        "meshes": [
            {"name": "body", "primitives": [prim(b, pos, nor, uv, idx, 0)]},
            {"name": "body_LOD1", "primitives": [prim(b, pos, nor, uv, idx, 0)]},
            {"name": "COL_body", "primitives": [prim(b, pos, nor, uv, idx)]},
        ],
        "materials": [{"name": "atlas_mat", "pbrMetallicRoughness":
                       {"baseColorTexture": {"index": 0}, "metallicFactor": 0,
                        "roughnessFactor": 1}}],
        "textures": [{"source": 0}],
        "images": [{"bufferView": img_view, "mimeType": "image/png"}],
    }
    b.write(path, gltf)


def bad(path):
    b = Builder()
    pos, _nor, uv, idx = cube(invert=True, uv_outside=True)
    idx = idx + [0, 0, 1]  # degenerate triangle
    img_view = b.raw(PNG_1PX)
    gltf = {
        "asset": {"version": "2.0", "generator": "glb_gate make_fixtures (bad exporter)"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"name": "body", "mesh": 0}],
        "meshes": [{"name": "body", "primitives": [
            prim(b, pos, None, uv, idx, 0),          # no NORMAL, inverted, UV out
            prim(b, pos, None, uv, idx[:3], 1),      # second material
        ]}],
        "materials": [
            {"name": "mat_a", "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}}},
            {"name": "mat_b", "pbrMetallicRoughness": {"baseColorFactor": [1, 0, 0, 1]}},
        ],
        "textures": [{"source": 0}],
        "images": [{"bufferView": img_view, "mimeType": "image/png"}],
    }
    b.write(path, gltf)


def inverted(path):
    """Normals present and correct, winding flipped: signed volume < 0 and
    normal agreement 0. The pure exporter-winding bug."""
    b = Builder()
    pos, nor, uv, idx = cube(invert=True)
    img_view = b.raw(PNG_1PX)
    gltf = {
        "asset": {"version": "2.0", "generator": "glb_gate make_fixtures (inverted)"},
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"name": "body", "mesh": 0}],
        "meshes": [{"name": "body", "primitives": [prim(b, pos, nor, uv, idx, 0)]}],
        "materials": [{"name": "atlas_mat", "pbrMetallicRoughness":
                       {"baseColorTexture": {"index": 0}}}],
        "textures": [{"source": 0}],
        "images": [{"bufferView": img_view, "mimeType": "image/png"}],
    }
    b.write(path, gltf)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/glb_gate_fixtures"
    os.makedirs(out, exist_ok=True)
    good(os.path.join(out, "good.glb")); bad(os.path.join(out, "bad.glb"))
    inverted(os.path.join(out, "inverted.glb"))
    print(f"fixtures: {out}/good.glb {out}/bad.glb {out}/inverted.glb")
