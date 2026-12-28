#!/usr/bin/env python3
"""House3 v2: bright procedural pixel textures, embed GLB, pixel-filter iso render + side-by-side."""
import struct, json, io, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
random.seed(11); np.random.seed(11)
BASE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.expanduser('~/workspace/imagine_media/media-generation-high-quality-production-game-a-0-15dae982-3f28-4e8c-9853-cc2454f1682c.webp')
TEXDIR=os.path.join(BASE,'textures_v2'); os.makedirs(TEXDIR,exist_ok=True)
S=256
def canvas(base): return Image.new('RGB',(S,S),base)
def speckle(im,cols,count,rmin=1,rmax=3):
    d=ImageDraw.Draw(im)
    for _ in range(count):
        x,y=random.randrange(S),random.randrange(S); r=random.randint(rmin,rmax)
        d.rectangle([x,y,x+r,y+r],fill=random.choice(cols))
    return im
def thatch():
    im=canvas((232,176,72)); d=ImageDraw.Draw(im)
    cols=[(250,205,105),(240,185,80),(215,155,58),(195,132,45),(255,222,140)]
    for _ in range(2600):  # vertical straw streaks
        x,y=random.randrange(S),random.randrange(S); ln=random.randint(8,30)
        d.line([x,y,x+random.randint(-2,2),y+ln],fill=random.choice(cols),width=random.randint(1,3))
    for y in range(0,S,64):  # layer bands
        d.rectangle([0,y,S,y+7],fill=(150,105,42)); d.rectangle([0,y+7,S,y+11],fill=(255,224,150))
    return speckle(im,cols,500)
def stone(base,mortar,blocks):
    im=canvas(mortar); d=ImageDraw.Draw(im); bh=42
    for row,y in enumerate(range(0,S,bh)):
        off=-30 if row%2 else 0
        for x in range(off,S,86):
            c=random.choice(blocks)
            d.rounded_rectangle([x+3,y+3,x+83,y+bh-3],radius=8,fill=c)
            for _ in range(26):
                px,py=random.randint(x+6,x+78),random.randint(y+6,y+bh-6)
                d.rectangle([px,py,px+2,py+2],fill=tuple(max(0,v-random.randint(8,30)) for v in c))
    return im
def timber():
    im=canvas((128,78,38)); d=ImageDraw.Draw(im)
    for _ in range(300):
        x,y=random.randrange(S),random.randrange(S)
        d.line([x,y,x+random.randint(-3,3),y+random.randint(20,70)],
               fill=random.choice([(160,102,52),(105,60,28),(185,125,68),(88,48,22)]),width=random.randint(1,3))
    for x in range(0,S,64): d.rectangle([x,0,x+3,S],fill=(70,40,18))
    return im
def cream():
    im=canvas((246,228,188))
    return speckle(im,[(238,214,168),(252,240,210),(228,200,150)],900,1,4)
def glass():
    im=canvas((92,150,205)); d=ImageDraw.Draw(im)
    speckle(im,[(130,185,235),(70,120,185),(170,215,250),(55,95,160)],700,2,6)
    for i in range(-S,S,42): d.line([i,0,i+S,S],fill=(200,232,255),width=2)
    return im
def foliage():
    im=canvas((52,128,58)); d=ImageDraw.Draw(im)
    speckle(im,[(38,105,45),(72,155,70),(95,180,85),(28,85,40)],1600,2,6)
    speckle(im,[(235,80,80),(250,245,235),(245,150,170)],90,2,4)
    return im
def terra():
    im=canvas((190,95,55)); return speckle(im,[(210,115,70),(165,75,42),(225,140,90)],800,1,4)
TEX={
 'thatch':thatch(),
 'stone':stone(None,(150,125,92),[(222,192,145),(210,178,128),(232,205,160),(198,165,115)]),
 'stone_teal':stone(None,(38,88,95),[(82,145,150),(70,130,140),(98,162,162),(58,115,128)]),
 'cream':cream(),'timber':timber(),'glass':glass(),'foliage':foliage(),'terracotta':terra(),
}
for k,t in TEX.items():
    t=t.quantize(colors=56,method=Image.MEDIANCUT).convert('RGB'); TEX[k]=t
    t.save(os.path.join(TEXDIR,k+'.png'))
sheet=Image.new('RGB',(S*4,S*2),(30,30,30))
for i,(k,t) in enumerate(TEX.items()): sheet.paste(t,((i%4)*S,(i//4)*S))
sheet.save(os.path.join(BASE,'textures_v2_sheet.png'))

def map_mat(n):
    n=n.lower()
    if 'thatch' in n or 'porch' in n: return ('thatch',0.55)
    if 'teal' in n: return ('stone_teal',0.8)
    if 'cream' in n: return ('cream',0.7)
    if 'glass' in n: return ('glass',0.9)
    if 'glow' in n: return (None,0.5)
    if any(w in n for w in ('door','shutter','timber','win','mullion','flowerbox','barrel','log','stool','hinge','lantern','ring')): return ('timber',0.9)
    if 'pot' in n: return ('terracotta',0.8)
    if any(w in n for w in ('flower','ivy','plant','bloom')): return ('foliage',1.1)
    if any(w in n for w in ('stone','chimney','step','quoin')): return ('stone',0.8)
    return (None,0.5)

d=open(os.path.join(BASE,'house3_v2.glb'),'rb').read()
ln=struct.unpack('<I',d[12:16])[0]; gltf=json.loads(d[20:20+ln])
off=20+ln; bln=struct.unpack('<I',d[off:off+4])[0]; binbuf=bytearray(d[off+8:off+8+bln])
def acc_data(i):
    a=gltf['accessors'][i]; bv=gltf['bufferViews'][a['bufferView']]
    ct={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]
    nc={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    return np.frombuffer(bytes(binbuf),dtype=ct,count=a['count']*nc,
        offset=bv.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],nc).copy()
def add_buffer(data,target=None):
    while len(binbuf)%4: binbuf.append(0)
    o=len(binbuf); binbuf.extend(data)
    bv={'buffer':0,'byteOffset':o,'byteLength':len(data)}
    if target: bv['target']=target
    gltf['bufferViews'].append(bv); return len(gltf['bufferViews'])-1
tex_index={}
gltf['samplers']=[{'magFilter':9728,'minFilter':9987,'wrapS':10497,'wrapT':10497}]
gltf['images']=[]; gltf['textures']=[]
for name,t in TEX.items():
    buf=io.BytesIO(); t.save(buf,'PNG'); bv=add_buffer(buf.getvalue())
    gltf['images'].append({'bufferView':bv,'mimeType':'image/png','name':name})
    gltf['textures'].append({'sampler':0,'source':len(gltf['images'])-1,'name':name})
    tex_index[name]=len(gltf['textures'])-1
def node_mat(nd):
    if 'matrix' in nd: return np.array(nd['matrix'],dtype=float).reshape(4,4).T
    M=np.eye(4); t=nd.get('translation',[0,0,0]); s=nd.get('scale',[1,1,1]); q=nd.get('rotation',[0,0,0,1])
    x,y,z,w=q
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M[:3,:3]=R@np.diag(s); M[:3,3]=t; return M
mesh_world={}
def walk(idx,parent):
    nd=gltf['nodes'][idx]; M=parent@node_mat(nd)
    if 'mesh' in nd: mesh_world.setdefault(nd['mesh'],M)
    for c in nd.get('children',[]): walk(c,M)
for r in gltf['scenes'][gltf.get('scene',0)]['nodes']: walk(r,np.eye(4))
render=[]
for mi,mesh in enumerate(gltf['meshes']):
    M=mesh_world.get(mi,np.eye(4))
    for prim in mesh['primitives']:
        pos=acc_data(prim['attributes']['POSITION']).astype(float)
        nor=acc_data(prim['attributes']['NORMAL']).astype(float) if 'NORMAL' in prim['attributes'] else np.tile([0,1,0],(len(pos),1))
        idx=acc_data(prim['indices']).ravel().astype(int) if 'indices' in prim else np.arange(len(pos))
        mat=gltf['materials'][prim['material']] if 'material' in prim else {}
        tname,scale=map_mat(mat.get('name',''))
        wpos=(M[:3,:3]@pos.T).T+M[:3,3]; wnor=(M[:3,:3]@nor.T).T
        uv=np.zeros((len(pos),2)); ax=np.argmax(np.abs(wnor),axis=1)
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
        render.append((wpos,wnor,uv,idx,tname,np.array(bc if not tname else [1,1,1],float),mat.get('name','')))
gltf['buffers'][0]['byteLength']=len(binbuf)
js=json.dumps(gltf).encode(); js+=b' '*(4-len(js)%4 if len(js)%4 else 0)
bb=bytes(binbuf); bb+=b'\x00'*(4-len(bb)%4 if len(bb)%4 else 0)
out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(bb))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bb),b'BIN\x00')+bb
open(os.path.join(BASE,'house3_v2_textured.glb'),'wb').write(out)
print('glb',len(out),'prims',len(render))

# --- pixel-filter render: low res, warm left / teal right, quantize, nearest upscale ---
RS=400
allpos=np.vstack([r[0] for r in render]); ctr=(allpos.max(0)+allpos.min(0))/2
az,el=math.radians(23),math.radians(28)
# GLB world: y up, front=-z, right=+x
eye=np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)])
fwd=-eye; right=np.cross(fwd,[0,1,0]); right/=np.linalg.norm(right); up=np.cross(right,fwd)
def project(p):
    q=p-ctr; return np.stack([q@right,q@up,q@eye],axis=1)
proj=[project(r[0]) for r in render]; allp=np.vstack(proj)
sc=(RS*0.94)/max(allp[:,0].ptp(),allp[:,1].ptp())
img=np.full((RS,RS,3),250.0); zbuf=np.full((RS,RS),-1e9)
sun=np.array([-0.55,0.8,0.35]); sun/=np.linalg.norm(sun)
texarr={k:np.asarray(t).astype(float) for k,t in TEX.items()}
for (wpos,wnor,uv,idx,tname,bc,mname),pr in zip(render,proj):
    sx=pr[:,0]*sc+RS/2; sy=RS/2-pr[:,1]*sc; dep=pr[:,2]
    tris=idx.reshape(-1,3)
    fn=np.cross(wpos[tris[:,1]]-wpos[tris[:,0]],wpos[tris[:,2]]-wpos[tris[:,0]])
    fn/=(np.linalg.norm(fn,axis=1,keepdims=True)+1e-9)
    diff=np.clip(fn@sun,0,1); shade=0.68+0.42*diff
    # right-facing surfaces -> teal shadow tint like pic; left/top warm
    tint=np.ones((len(tris),3))
    rightness=np.clip(fn[:,0],0,1)
    tf=0.35 if tname=='thatch' else 1.0
    tint[:,0]-=0.38*tf*rightness; tint[:,1]-=0.05*tf*rightness; tint[:,2]+=0.10*tf*rightness
    warm=np.clip(fn[:,2],0,1)+np.clip(fn[:,1],0,1)*0.5
    tint[:,0]+=0.08*warm; tint[:,2]-=0.06*warm
    for ti,tri in enumerate(tris):
        x=sx[tri]; y=sy[tri]
        x0,x1=int(max(0,x.min())),int(min(RS-1,x.max()+1)); y0,y1=int(max(0,y.min())),int(min(RS-1,y.max()+1))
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
        col=col*shade[ti]*tint[ti]
        sub=img[y0:y1+1,x0:x1+1]; sub[m]=col[m]; sub_z[m]=dpt[m]
# dark outline from depth discontinuities
edge=np.zeros((RS,RS),bool)
edge[:-1,:]|=np.abs(zbuf[:-1,:]-zbuf[1:,:])>0.14
edge[:,:-1]|=np.abs(zbuf[:,:-1]-zbuf[:,1:])>0.14
edge&=zbuf>-1e8
img[edge]*=0.45
pix=Image.fromarray(np.clip(img,0,255).astype('uint8'))
pix=ImageEnhance.Color(pix).enhance(1.18)
pix=pix.quantize(colors=72,method=Image.MEDIANCUT).convert('RGB')
pix.save(os.path.join(BASE,'preview_v2_pixel_small.png'))
big=pix.resize((960,960),Image.NEAREST)
big.save(os.path.join(BASE,'preview_v2_iso.png'))
# side-by-side: pic | v2
pic=Image.open(SRC).convert('RGB').resize((960,960),Image.LANCZOS)
combo=Image.new('RGB',(1928,960),(255,255,255)); combo.paste(pic,(0,0)); combo.paste(big,(968,0))
combo.save(os.path.join(BASE,'compare_pic_vs_v2.png'))
print('render done bounds',allpos.min(0),allpos.max(0))
