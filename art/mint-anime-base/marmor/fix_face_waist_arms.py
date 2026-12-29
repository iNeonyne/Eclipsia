"""Fix face/waist/arms on Elyra no-clothes base per review vs art. Candidate only.
glTF coords: y up (feet 0, crown 1.70), front -z. Smooth gaussian deformations,
topology unchanged; deterministic in position so UV-seam duplicates stay welded.
Face: shorten lower face (chin/jaw raised), widen cheeks, soften jaw, chin less pointed.
Waist: narrower waist, flatter abdomen, bust lifted, hips kept (hourglass).
Arms: slimmer around arm axis, forearm/hand lengthened, hands enlarged."""
import json, struct, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'elyra_base_noclothes.glb')
DST = os.path.join(HERE, 'elyra_base_fixed.glb')
d = open(SRC, 'rb').read(); ln = struct.unpack('<I', d[12:16])[0]
j = json.loads(d[20:20+ln]); off = 20+ln; bln = struct.unpack('<I', d[off:off+4])[0]
buf = bytearray(d[off+8:off+8+bln])
def acc(i):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    dt = {5126:'f4', 5123:'u2', 5125:'u4'}[a['componentType']]
    n = {'SCALAR':1, 'VEC2':2, 'VEC3':3}[a['type']]
    return np.frombuffer(bytes(buf), dtype=dt, count=a['count']*n,
                         offset=bv.get('byteOffset', 0)).reshape(-1, n).copy()
prim = j['meshes'][0]['primitives'][0]
v = acc(prim['attributes']['POSITION']).astype(np.float64)
f = acc(prim['indices']).ravel().reshape(-1, 3).astype(np.int64)
orig = v.copy(); x, y, z = v[:,0], v[:,1], v[:,2]
def g(c, s, t=y): return np.exp(-((t-c)/s)**2)
def clamp01(t): return np.clip(t, 0, 1)

# ---- FACE (head y>1.44) ----
head = clamp01((y-1.435)/0.02)
# shorten lower face: lift chin/jaw/mouth evenly toward cheek line, crown and
# neck fixed (mask excludes neck column: centre + not front)
face_mask = head * clamp01((np.maximum(np.abs(x)-0.030, -z-0.040))/0.02)
v[:,1] += face_mask * 0.020 * clamp01((1.55-y)/0.09)
# widen cheeks, soften jaw (partially undo earlier -18% taper)
v[:,0] *= 1 + head*(0.085*g(1.530, 0.028) + 0.105*g(1.488, 0.030))
# chin less pointed: pull centre-front chin back (+z, front is -z)
front = clamp01((-z-0.03)/0.05)
v[:,2] += head * front * 0.012 * g(1.475, 0.030) * np.exp(-(x/0.035)**2)
# slightly fuller cheek plane forward
v[:,2] -= head * front * 0.004 * g(1.540, 0.030) * np.exp(-((np.abs(x)-0.055)/0.035)**2)

# ---- WAIST / TORSO (exclude arms) ----
torso = clamp01((0.165-np.abs(x))/0.03)
waist = g(1.105, 0.055) * torso
v[:,0] *= 1 - 0.13*waist                            # narrower waist
v[:,2] = 0.008 + (z-0.008)*(1 - 0.09*waist)         # shallower waist depth
# flatten abdomen front
abd = g(1.070, 0.065) * torso * clamp01((-z-0.035)/0.05) * np.exp(-(x/0.10)**2)
v[:,2] += 0.016*abd
# clear pre-existing pelvis-front self-intersection in source base
v[:,2] += 0.004 * g(0.980, 0.035) * torso * clamp01((-z-0.05)/0.04) * np.exp(-(x/0.08)**2)
# lift + shape bust (front chest, off-centre)
bust = g(1.265, 0.055) * torso * clamp01((-z-0.045)/0.05) * np.exp(-((np.abs(x)-0.070)/0.055)**2)
v[:,1] += 0.013*bust
v[:,2] -= 0.007*bust
# hips kept, +2% for hourglass contrast
v[:,0] *= 1 + 0.02*g(0.945, 0.045)*torso
# lower-back curve: pull back waist in slightly (+z is back)
v[:,2] -= 0.008 * g(1.09, 0.05) * torso * clamp01((z-0.04)/0.05) * np.exp(-(x/0.09)**2)

# ---- ARMS ----
x, y, z = orig[:,0], orig[:,1], orig[:,2]           # mask from original positions
xc = np.sign(x)*(0.165 + np.maximum(0, 1.38-y)*0.273)   # arm axis x
arm = (np.abs(np.abs(x)-np.abs(xc)) < 0.058) & (np.abs(x) > 0.13) & (y < 1.40)
shoulder_blend = clamp01((1.38-y)/0.10)             # 0 at shoulder -> 1 below
hand = clamp01((0.905-y)/0.04)
slim = arm * shoulder_blend * (0.13*(1-hand) + 0.05*hand)
v[arm,0] = xc[arm] + (v[arm,0]-xc[arm])*(1-slim[arm])
v[arm,2] = 0.005 + (v[arm,2]-0.005)*(1-slim[arm])
# lengthen forearm+hand: elbow (y~1.12) fixed, fingertips down 28mm
lengthen = arm * clamp01((1.12-y)/0.34)
v[:,1] -= 0.028*lengthen
v[:,0] += np.sign(x)*0.006*lengthen*hand            # hand clearance from thigh
# enlarge hands around wrist/hand centre
hc = np.sign(x)*0.320
hw = arm * hand                                     # 0..1 weight
v[:,0] = hc + (v[:,0]-hc)*(1 + 0.14*hw)
v[:,2] = 0.002 + (v[:,2]-0.002)*(1 + 0.14*hw)
v[:,1] = 0.868 + (v[:,1]-0.868)*(1 + 0.07*hw)       # longer fingers (wrist ~0.868 after shift)

# normals
nrm = np.zeros_like(v)
fn = np.cross(v[f[:,1]]-v[f[:,0]], v[f[:,2]]-v[f[:,0]])
for k in range(3): np.add.at(nrm, f[:,k], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
disp = np.linalg.norm(v-orig, axis=1)
print(f"verts {len(v)} tris {len(f)} moved>1mm {(disp>0.001).sum()} maxdisp {disp.max():.4f}")
print("bbox min", v.min(0), "max", v.max(0))
def put(i, arr):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    b = arr.astype('<f4').tobytes(); o = bv.get('byteOffset', 0); buf[o:o+len(b)] = b
put(prim['attributes']['POSITION'], v); put(prim['attributes']['NORMAL'], nrm)
pa = j['accessors'][prim['attributes']['POSITION']]
pa['min'] = v.min(0).tolist(); pa['max'] = v.max(0).tolist()
jb = json.dumps(j).encode(); jb += b' '*((4-len(jb)%4)%4)
bb = bytes(buf); bb += b'\0'*((4-len(bb)%4)%4)
out = b'glTF'+struct.pack('<II', 2, 12+8+len(jb)+8+len(bb))
out += struct.pack('<I', len(jb))+b'JSON'+jb+struct.pack('<I', len(bb))+b'BIN\0'+bb
open(DST, 'wb').write(out); print(DST, len(out))
