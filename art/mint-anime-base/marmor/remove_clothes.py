"""Remove fused tee/shorts shell from Elyra base: targeted Taubin smoothing of
hem/neckline/sleeve/shorts ridges + slight inward offset where cloth sat,
leaving a plain smooth mannequin body. Candidate only."""
import json, struct, os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,'elyra_face.glb'); DST=os.path.join(HERE,'elyra_base_noclothes.glb')
d=open(SRC,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]
j=json.loads(d[20:20+ln]); off=20+ln; bln=struct.unpack('<I',d[off:off+4])[0]
buf=bytearray(d[off+8:off+8+bln])
def acc(i):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]
    dt={5126:'f4',5123:'u2',5125:'u4'}[a['componentType']]
    n={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]
    return np.frombuffer(bytes(buf),dtype=dt,count=a['count']*n,
                         offset=bv.get('byteOffset',0)).reshape(-1,n).copy(), bv.get('byteOffset',0)
prim=j['meshes'][0]['primitives'][0]
v,_=acc(prim['attributes']['POSITION']); v=v.astype(np.float64)
f,_=acc(prim['indices']); f=f.ravel().reshape(-1,3).astype(np.int64)
# weld duplicate (UV-seam) verts so smoothing cannot crack seams
keys={}
inv=np.empty(len(v),dtype=np.int64); uniq=[]
for i,p in enumerate(v):
    k=tuple(np.round(p,6))
    if k not in keys: keys[k]=len(uniq); uniq.append(p)
    inv[i]=keys[k]
v=np.array(uniq); f=inv[f]
print('welded',len(v))
x,y,z=v[:,0],v[:,1],v[:,2]  # glTF: y up, front +z
def g(c,s): return np.exp(-((y-c)/s)**2)
def band(lo,hi,s=0.03): return 1/(1+np.exp(-(y-lo)/s))/(1+np.exp((y-hi)/s))
torso=(np.abs(x)<0.17).astype(float); arms=(np.abs(x)>0.165).astype(float)
# smoothing weight: strongest on cloth edges/ridges
w=np.zeros(len(v))
w=np.maximum(w, g(0.978,0.028)*torso)          # shirt hem
w=np.maximum(w, g(1.415,0.022)*(np.abs(x)<0.13))# neckline
w=np.maximum(w, g(1.272,0.038)*arms)           # sleeve hems
w=np.maximum(w, g(0.875,0.045)*torso)          # shorts leg hems
w=np.maximum(w, g(0.945,0.030)*torso)          # shorts waistband
w=np.maximum(w, 0.65*band(0.84,1.40)*torso)    # shirt/shorts shell relax
w=np.maximum(w, 0.65*band(1.20,1.38)*arms)     # sleeve shell relax
bust=(z>0.075)&(y>1.16)&(y<1.38); w[bust]*=0.35 # keep chest form
freeze=(np.abs(x)>0.12)&(np.abs(z)>0.06)&(y>1.16)&(y<1.36); w[freeze]=0  # armpit contact, avoids self-intersection
# --- radial shrink: sleeve flare -> arm, hem/shorts flare -> body ---
def taper(lo,hi):
    return np.clip((y-lo)/0.04,0,1)*np.clip((hi-y)/0.04,0,1)
xc=np.sign(x)*(0.165+np.maximum(0,1.38-y)*0.273)  # arm axis x
sleeve=(np.abs(x)>0.14)*taper(1.235,1.43)
k=0.30*sleeve; v[:,0]=xc+(x-xc)*(1-k); v[:,2]=0.005+(z-0.005)*(1-k)
x,y,z=v[:,0],v[:,1],v[:,2]
hem=(np.abs(x)<0.19)*np.exp(-((y-0.985)/0.045)**2)
k=0.07*hem; v[:,0]=x*(1-k); v[:,2]=z*(1-k)
x,y,z=v[:,0],v[:,1],v[:,2]
shorts=(np.abs(x)<0.19)*taper(0.82,0.99)
k=0.045*shorts; v[:,0]=x*(1-k); v[:,2]=z*(1-k)
x,y,z=v[:,0],v[:,1],v[:,2]
# adjacency
nbr=[[] for _ in range(len(v))]
for a,b,c in f:
    nbr[a]+=[b,c]; nbr[b]+=[a,c]; nbr[c]+=[a,b]
nbr=[np.unique(n) for n in nbr]
orig=v.copy()
# pure diffusion across cloth step-edges (spreads the step into a smooth ramp)
wc=np.zeros(len(v))
for c,sg,m,fac in [(0.978,0.026,torso,0.75),(1.415,0.016,np.abs(x)<0.09,0.8),(1.272,0.032,arms,1.0),
               (0.875,0.040,torso,0.7),(0.945,0.028,torso,0.7)]:
    wc=np.maximum(wc,fac*g(c,sg)*m)
wc[freeze]=0; wc[y>1.435]=0; w[y>1.435]=0
for it in range(55):
    avg=np.array([v[n].mean(0) if len(n) else v[i] for i,n in enumerate(nbr)])
    v=v+(wc*0.45)[:,None]*(avg-v)
for it in range(50):
    for lam in (0.5,-0.53):  # Taubin, volume preserving
        avg=np.array([v[n].mean(0) if len(n) else v[i] for i,n in enumerate(nbr)])
        v=v+(w*lam)[:,None]*(avg-v)
# slight inward offset where cloth sat (not bust/face/legs)
cloth=np.maximum(band(0.96,1.42)*torso, band(1.19,1.39)*arms)
cloth=np.maximum(cloth, band(0.83,0.98)*torso)
cloth[bust]*=0.4; cloth[freeze]=0
# vertex normals
nrm=np.zeros_like(v); fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
for k in range(3): np.add.at(nrm,f[:,k],fn)
nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-12
v=v-nrm*(0.0035*cloth)[:,None]
disp=np.linalg.norm(v-orig,axis=1)
print(f"verts {len(v)} tris {len(f)} moved>1mm {(disp>0.001).sum()} maxdisp {disp.max():.4f} mean {disp.mean():.5f}")
print("bbox min",v.min(0),"max",v.max(0))
v=v[inv]; nrm=nrm[inv]
# write back positions+normals
def put(i,arr):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]
    b=arr.astype('<f4').tobytes(); o=bv.get('byteOffset',0); buf[o:o+len(b)]=b
put(prim['attributes']['POSITION'],v); put(prim['attributes']['NORMAL'],nrm)
pa=j['accessors'][prim['attributes']['POSITION']]
pa['min']=v.min(0).tolist(); pa['max']=v.max(0).tolist()
jb=json.dumps(j).encode(); jb+=b' '*((4-len(jb)%4)%4)
bb=bytes(buf); bb+=b'\0'*((4-len(bb)%4)%4)
out=b'glTF'+struct.pack('<II',2,12+8+len(jb)+8+len(bb))
out+=struct.pack('<I',len(jb))+b'JSON'+jb+struct.pack('<I',len(bb))+b'BIN\0'+bb
open(DST,'wb').write(out); print(DST,len(out))
