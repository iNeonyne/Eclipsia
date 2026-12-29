"""Fix weird stomach on clean Elyra base (candidate only).

Diagnosis (elyra_base_noclothes.glb, glTF y-up, front +z): centre-front
abdomen at y=1.05 reaches z=0.121, almost the bust (z=0.136 at y=1.25),
so the belly pouches out in front/side view. Fix is deliberately narrow:
pull ONLY the front abdominal surface back on a smooth height profile,
tapering to zero at the sides, back, pelvis and bust. Width, hips,
bust, arms, face and legs are untouched (the earlier waist/face/arm
pass was rejected as worse, so nothing else moves).
"""
import json, struct, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'elyra_base_noclothes.glb')
DST = os.path.join(HERE, 'elyra_base_stomachfix.glb')

d = open(SRC, 'rb').read()
ln = struct.unpack('<I', d[12:16])[0]
j = json.loads(d[20:20 + ln])
off = 20 + ln
bln = struct.unpack('<I', d[off:off + 4])[0]
buf = bytearray(d[off + 8:off + 8 + bln])


def acc(i):
    a = j['accessors'][i]
    bv = j['bufferViews'][a['bufferView']]
    dt = {5126: 'f4', 5123: 'u2', 5125: 'u4'}[a['componentType']]
    n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[a['type']]
    return np.frombuffer(bytes(buf), dtype=dt, count=a['count'] * n,
                         offset=bv.get('byteOffset', 0)).reshape(-1, n).copy()


prim = j['meshes'][0]['primitives'][0]
v = acc(prim['attributes']['POSITION']).astype(np.float64)
f = acc(prim['indices']).ravel().reshape(-1, 3).astype(np.int64)

# weld duplicate (UV-seam) verts so smoothing cannot crack seams
keys, uniq = {}, []
inv = np.empty(len(v), dtype=np.int64)
for i, p in enumerate(v):
    k = tuple(np.round(p, 6))
    if k not in keys:
        keys[k] = len(uniq)
        uniq.append(p)
    inv[i] = keys[k]
v = np.array(uniq)
f = inv[f]
orig = v.copy()
x, y, z = v[:, 0], v[:, 1], v[:, 2]

# --- front-abdomen pull-back profile A(y): metres to move centre-front back
# zero at pelvis (0.88) and bust (1.24+), peak over the belly pouch.
ys = np.array([0.86, 0.92, 0.97, 1.02, 1.07, 1.12, 1.17, 1.21, 1.25])
amp = np.array([0.000, 0.004, 0.012, 0.026, 0.030, 0.026, 0.019, 0.010, 0.000])
A = np.interp(y, ys, amp)
# taper across the front: full at centre, zero by |x|=0.13 (sides/arms stay)
wx = np.clip(1.0 - (np.abs(x) / 0.13) ** 2, 0, 1) ** 0.7
# only the front surface moves; back/sides (z<=0.01) stay put
wz = np.clip((z - 0.01) / 0.07, 0, 1)
wz = wz * wz * (3 - 2 * wz)  # smoothstep
v[:, 2] = z - A * wx * wz

# --- light Taubin smoothing restricted to the same front-abdomen patch,
# to melt any lump/step left by the pull-back without shrinking volume.
w = np.clip(A / 0.03, 0, 1) * wx * wz
nbr = [[] for _ in range(len(v))]
for a, b, c in f:
    nbr[a] += [b, c]; nbr[b] += [a, c]; nbr[c] += [a, b]
nbr = [np.unique(n) for n in nbr]
for _ in range(25):
    for lam in (0.5, -0.53):
        avg = np.array([v[n].mean(0) if len(n) else v[i]
                        for i, n in enumerate(nbr)])
        v = v + (w * lam)[:, None] * (avg - v)

# report centre-front profile before/after
for yy in (0.90, 0.95, 1.00, 1.05, 1.10, 1.15, 1.20, 1.25):
    m = (np.abs(orig[:, 1] - yy) < 0.012) & (np.abs(orig[:, 0]) < 0.03)
    print(f"y={yy:.2f} centre-front z {orig[m, 2].max():.3f} -> {v[m, 2].max():.3f}")
disp = np.linalg.norm(v - orig, axis=1)
print(f"verts {len(v)} tris {len(f)} moved>1mm {(disp > 0.001).sum()} "
      f"maxdisp {disp.max():.4f}")
print("bbox min", v.min(0), "max", v.max(0))

# normals, unwrap seams, write back
nrm = np.zeros_like(v)
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
for k in range(3):
    np.add.at(nrm, f[:, k], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
v, nrm = v[inv], nrm[inv]


def put(i, arr):
    a = j['accessors'][i]
    bv = j['bufferViews'][a['bufferView']]
    b = arr.astype('<f4').tobytes()
    o = bv.get('byteOffset', 0)
    buf[o:o + len(b)] = b


put(prim['attributes']['POSITION'], v)
put(prim['attributes']['NORMAL'], nrm)
pa = j['accessors'][prim['attributes']['POSITION']]
pa['min'] = v.min(0).tolist()
pa['max'] = v.max(0).tolist()
jb = json.dumps(j).encode()
jb += b' ' * ((4 - len(jb) % 4) % 4)
bb = bytes(buf)
bb += b'\0' * ((4 - len(bb) % 4) % 4)
out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(jb) + 8 + len(bb))
out += struct.pack('<I', len(jb)) + b'JSON' + jb
out += struct.pack('<I', len(bb)) + b'BIN\0' + bb
open(DST, 'wb').write(out)
print(DST, len(out))
