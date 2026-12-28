#!/usr/bin/env python3
"""Derive pixel textures from source pic, embed in GLB with box-projected UVs, render iso preview."""
import struct, json, io, os, math
import numpy as np
from PIL import Image, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser('~/workspace/imagine_media/media-generation-high-quality-production-game-a-0-15dae982-3f28-4e8c-9853-cc2454f1682c.webp')
TEXDIR = os.path.join(BASE, 'textures'); os.makedirs(TEXDIR, exist_ok=True)
pic = Image.open(SRC).convert('RGB'); W, H = pic.size
print('src', W, H)

# crop boxes as fractions of 1600px pic (chosen on flat material areas)
CROPS = {
 'thatch':     (0.415,0.27,0.515,0.37),
 'stone':      (0.20,0.165,0.265,0.275),
 'stone_teal': (0.795,0.745,0.875,0.805),
 'cream':      (0.185,0.415,0.24,0.485),
 'timber':     (0.105,0.585,0.16,0.705),
 'glass':      (0.165,0.60,0.225,0.685),
 'terracotta': (0.205,0.105,0.26,0.16),
 'foliage':    (0.10,0.685,0.20,0.765),
}
def make_tex(name, box, size=256):
    c = pic.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    c = c.resize((size,size), Image.LANCZOS)
    c = c.quantize(colors=40, method=Image.MEDIANCUT).convert('RGB')
    a=np.asarray(c).astype(float); h,w=a.shape[:2]
    # offset-blend seamless: roll half, feather-blend seams at centre, roll back
    for axis in (0,1):
        a=np.roll(a,(h//2 if axis==0 else w//2),axis=axis)
        n=a.shape[axis]; f=48
        idx=np.arange(n); alpha=np.clip(1-np.abs(idx-n/2)/f,0,1)
        shape=[1,1,1]; shape[axis]=n
        flipped=np.flip(a,axis=axis)
        a=a*(1-alpha.reshape(shape)*0.5)+flipped*(alpha.reshape(shape)*0.5)
        a=np.roll(a,-(h//2 if axis==0 else w//2),axis=axis)
    t=Image.fromarray(np.clip(a,0,255).astype('uint8')).quantize(colors=48,method=Image.MEDIANCUT).convert('RGB')
    t.save(os.path.join(TEXDIR,name+'.png'))
    return t
TEX = {k: make_tex(k,v) for k,v in CROPS.items()}
# contact sheet
sheet = Image.new('RGB',(256*4,256*2),(30,30,30))
for i,(k,t) in enumerate(TEX.items()): sheet.paste(t,((i%4)*256,(i//4)*256))
sheet.save(os.path.join(BASE,'textures_sheet.png'))

# material name -> (texture, repeats per metre)
def map_mat(n):
    n=n.lower()
    if 'thatch' in n or 'porch' in n: return ('thatch',0.85)
    if 'teal' in n: return ('stone_teal',0.9)
    if 'cream' in n: return ('cream',0.7)
    if 'glass' in n: return ('glass',0.8)
    if 'door' in n or 'shutter' in n or 'timber' in n or 'win' in n or 'mullion' in n or 'flowerbox' in n or 'barrel' in n or 'log' in n or 'stool' in n: return ('timber',1.0)
    if 'pot' in n: return ('terracotta',0.8)
    if 'flower' in n or 'ivy' in n or 'plant' in n or 'bloom' in n: return ('foliage',0.9)
    if 'stone' in n or 'chimney' in n or 'step' in n: return ('stone',0.9)
    return (None,0.5)

# --- parse GLB ---
d = open(os.path.join(BASE,'house3.glb'),'rb').read()
ln = struct.unpack('<I',d[12:16])[0]; gltf = json.loads(d[20:20+ln])
off = 20+ln; bln = struct.unpack('<I',d[off:off+4])[0]; binbuf = bytearray(d[off+8:off+8+bln])
def acc_data(i):
    a=gltf['accessors'][i]; bv=gltf['bufferViews'][a['bufferView']]
    ct={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]
    ncomp={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    arr=np.frombuffer(bytes(binbuf),dtype=ct,count=a['count']*ncomp,
        offset=bv.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],ncomp)
    return arr.copy()
def add_buffer(data, target=None):
    while len(binbuf)%4: binbuf.append(0)
    o=len(binbuf); binbuf.extend(data)
    bv={'buffer':0,'byteOffset':o,'byteLength':len(data)}
    if target: bv['target']=target
    gltf['bufferViews'].append(bv); return len(gltf['bufferViews'])-1

# embed textures
tex_index={}
gltf['samplers']=[{'magFilter':9728,'minFilter':9987,'wrapS':10497,'wrapT':10497}]  # NEAREST, repeat
gltf['images']=[]; gltf['textures']=[]
for name,t in TEX.items():
    buf=io.BytesIO(); t.save(buf,'PNG'); data=buf.getvalue()
    bv=add_buffer(data)
    gltf['images'].append({'bufferView':bv,'mimeType':'image/png','name':name})
    gltf['textures'].append({'sampler':0,'source':len(gltf['images'])-1,'name':name})
    tex_index[name]=len(gltf['textures'])-1

# node transforms (assume translation/rotation/scale or matrix, scene roots)
def node_mat(nd):
    if 'matrix' in nd: return np.array(nd['matrix'],dtype=float).reshape(4,4).T
    M=np.eye(4)
    t=nd.get('translation',[0,0,0]); s=nd.get('scale',[1,1,1]); q=nd.get('rotation',[0,0,0,1])
    x,y,z,w=q
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M[:3,:3]=R@np.diag(s); M[:3,3]=t; return M
mesh_world={}
def walk(idx,parent):
    nd=gltf['nodes'][idx]; M=parent@node_mat(nd)
    if 'mesh' in nd: mesh_world.setdefault(nd['mesh'],M)
    for c in nd.get('children',[]): walk(c,M)
for r in gltf['scenes'][gltf.get('scene',0)]['nodes']: walk(r,np.eye(4))

# add UVs + material textures; collect render tris
render=[]  # (world pos Nx3, uv, texname, basecolor)
for mi,mesh in enumerate(gltf['meshes']):
    M=mesh_world.get(mi,np.eye(4))
    for prim in mesh['primitives']:
        pos=acc_data(prim['attributes']['POSITION']).astype(float)
        nor=acc_data(prim['attributes']['NORMAL']).astype(float) if 'NORMAL' in prim['attributes'] else np.tile([0,1,0],(len(pos),1))
        idx=acc_data(prim['indices']).ravel().astype(int) if 'indices' in prim else np.arange(len(pos))
        mat=gltf['materials'][prim['material']] if 'material' in prim else {}
        tname,scale=map_mat(mat.get('name',''))
        wpos=(M[:3,:3]@pos.T).T+M[:3,3]
        wnor=(M[:3,:3]@nor.T).T
        uv=np.zeros((len(pos),2))
        ax=np.argmax(np.abs(wnor),axis=1)
        for a in range(3):
            m=ax==a; others=[i for i in range(3) if i!=a]
            uv[m]=wpos[m][:,others]*scale
        bv=add_buffer(uv.astype('<f4').tobytes(),34962)
        gltf['accessors'].append({'bufferView':bv,'componentType':5126,'count':len(uv),'type':'VEC2',
            'min':uv.min(0).tolist(),'max':uv.max(0).tolist()})
        prim['attributes']['TEXCOORD_0']=len(gltf['accessors'])-1
        if tname:
            pbr=mat.setdefault('pbrMetallicRoughness',{})
            pbr['baseColorTexture']={'index':tex_index[tname]}
            pbr['baseColorFactor']=[1,1,1,1]; pbr['metallicFactor']=0.0; pbr['roughnessFactor']=0.9
        bc=mat.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1,1,1,1])[:3]
        render.append((wpos,wnor,uv,idx,tname,np.array(bc if not tname else [1,1,1],float)))

gltf['buffers'][0]['byteLength']=len(binbuf)
js=json.dumps(gltf).encode(); js+=b' '*(4-len(js)%4 if len(js)%4 else 0)
bb=bytes(binbuf); bb+=b'\x00'*(4-len(bb)%4 if len(bb)%4 else 0)
out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(bb))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bb),b'BIN\x00')+bb
open(os.path.join(BASE,'house3_textured.glb'),'wb').write(out)
print('glb bytes',len(out),'textures',list(TEX))

# --- software iso render with affine texture mapping ---
S=900
allpos=np.vstack([r[0] for r in render]); ctr=(allpos.max(0)+allpos.min(0))/2
# camera: front (-z?) check: door at sculta -y -> glb z? use azimuth so front+right visible
az,el=math.radians(38),math.radians(30)
eye=np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)])  # from front-right-top if front=-z
fwd=-eye; right=np.cross(fwd,[0,1,0]); right/=np.linalg.norm(right); up=np.cross(right,fwd)
def project(p):
    q=p-ctr; return np.stack([q@right,q@up,q@eye],axis=1)  # z=depth toward eye
proj=[project(r[0]) for r in render]
allp=np.vstack(proj); sc=(S*0.92)/max(allp[:,0].ptp(),allp[:,1].ptp())
img=np.full((S,S,3),245.0); zbuf=np.full((S,S),-1e9)
sun=np.array([-0.5,0.8,0.4]); sun/=np.linalg.norm(sun)
texarr={k:np.asarray(t).astype(float) for k,t in TEX.items()}
for (wpos,wnor,uv,idx,tname,bc),pr in zip(render,proj):
    sx=(pr[:,0]*sc+S/2); sy=(S/2-pr[:,1]*sc); dep=pr[:,2]
    tris=idx.reshape(-1,3)
    fn=np.cross(wpos[tris[:,1]]-wpos[tris[:,0]],wpos[tris[:,2]]-wpos[tris[:,0]])
    fn/= (np.linalg.norm(fn,axis=1,keepdims=True)+1e-9)
    shade=0.45+0.55*np.clip(fn@sun,0,1)
    for ti,tri in enumerate(tris):
        x=sx[tri]; y=sy[tri]
        if np.cross([x[1]-x[0],y[1]-y[0]],[x[2]-x[0],y[2]-y[0]])>=0 and False: pass
        x0,x1=int(max(0,x.min())),int(min(S-1,x.max()+1)); y0,y1=int(max(0,y.min())),int(min(S-1,y.max()+1))
        if x1<=x0 or y1<=y0: continue
        ys,xs=np.mgrid[y0:y1+1,x0:x1+1]
        den=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        if abs(den)<1e-6: continue
        a=((y[1]-y[2])*(xs-x[2])+(x[2]-x[1])*(ys-y[2]))/den
        b=((y[2]-y[0])*(xs-x[2])+(x[0]-x[2])*(ys-y[2]))/den
        c=1-a-b; m=(a>=0)&(b>=0)&(c>=0)
        if not m.any(): continue
        dpt=a*dep[tri[0]]+b*dep[tri[1]]+c*dep[tri[2]]
        sub_z=zbuf[y0:y1+1,x0:x1+1]; m&=dpt>sub_z
        if not m.any(): continue
        if tname:
            uu=a*uv[tri[0],0]+b*uv[tri[1],0]+c*uv[tri[2],0]
            vv=a*uv[tri[0],1]+b*uv[tri[1],1]+c*uv[tri[2],1]
            ta=texarr[tname]; th,tw=ta.shape[:2]
            col=ta[(np.floor(vv*th).astype(int)%th),(np.floor(uu*tw).astype(int)%tw)]
        else:
            col=np.tile(bc*255,(ys.shape[0],ys.shape[1],1))
        col=col*shade[ti]
        sub=img[y0:y1+1,x0:x1+1]; sub[m]=col[m]; sub_z[m]=dpt[m]
Image.fromarray(np.clip(img,0,255).astype('uint8')).save(os.path.join(BASE,'preview_textured_iso.png'))
print('render done, ctr',ctr,'bounds',allpos.min(0),allpos.max(0))
