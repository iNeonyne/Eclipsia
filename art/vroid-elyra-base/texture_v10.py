import bpy, os, math
import numpy as np
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
OUT=os.path.join(BASE,'textures_v10'); os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v9_textured.blend'))

# Concept palette (sheet): Bone F2F2E6, Void 121016, Purple 6B2FA6,
# Scarf 4A1F6E, Gold C9A44D, Eye CB1E2E. Canon override: shards WHITE.
# Playbooks 04/54/30: palette ramps, clustered texels (no per-texel noise),
# Closest sampling, albedo mostly flat, emissive rare. Self-generated:
# generic free/CC0 photo textures would clash with pixel style + palette,
# so no external texture used (licence-clean by construction).

def ramp(t, stops):
    t=np.clip(t,0,1); rgb=np.zeros(t.shape+(3,),np.float32)
    xs=np.array([s[0] for s in stops],np.float32)
    for c in range(3):
        rgb[...,c]=np.interp(t,xs,[s[1][c] for s in stops]).astype(np.float32)
    return rgb

def cluster(rgb, block=4, levels=7):
    h,w,_=rgb.shape
    small=rgb.reshape(h//block,block,w//block,block,3).mean(axis=(1,3))
    small=np.round(small*(levels-1))/(levels-1)
    return np.repeat(np.repeat(small,block,axis=0),block,axis=1)

def set_image(name, rgb):
    img=bpy.data.images[name]; h,w=img.size[1],img.size[0]
    if rgb.shape[:2]!=(h,w):
        yi=(np.arange(h)*rgb.shape[0]//h); xi=(np.arange(w)*rgb.shape[1]//w)
        rgb=rgb[yi][:,xi]
    px=np.concatenate([np.clip(rgb,0,1),np.ones((h,w,1),np.float32)],axis=2)
    img.pixels.foreach_set(px.astype(np.float32).ravel()); img.update(); img.pack()
    img.filepath_raw=os.path.join(OUT,name+'.png'); img.file_format='PNG'; img.save()
    return img

S=512
y,x=np.mgrid[0:S,0:S].astype(np.float32); u=x/S; v=y/S
rng=np.random.default_rng(7)
cell=rng.random((64,64)).astype(np.float32)
noise=np.repeat(np.repeat(cell,8,axis=0),8,axis=1)  # clustered breakup

# Cloak: void black, violet shadow bands, sparse faint stars, calm areas
t=.18+.30*noise+.22*np.sin((u*2.2+v*5.0)*math.pi)**2
cloak=ramp(t,[(0,(.012,.010,.030)),(.5,(.030,.022,.065)),(1,(.075,.045,.135))])
stars=(rng.random((128,128))>.997)
stars=np.repeat(np.repeat(stars,4,axis=0),4,axis=1)
cloak[stars]=[.45,.42,.60]
set_image('ElyraTex_Cloak',cluster(cloak,4,9))

# Scarf/lining: deep violet loose weave, fold bands, no checker
weave=.5+.5*np.sin((x+y)*math.pi/3)
t=.22+.38*np.sin((u*3.0-v*1.4)*math.pi*2)**2+.18*noise+.10*weave
scarf=ramp(t,[(0,(.055,.016,.125)),(.45,(.135,.045,.270)),(.8,(.235,.095,.430)),(1,(.340,.165,.560))])
set_image('ElyraTex_Scarf',cluster(scarf,4,9))

# Armour: void ceramic-metal, panel seams, sparse gold diamond filigree
t=.15+.35*noise+.20*np.sin(u*math.pi*6)**2
armor=ramp(t,[(0,(.010,.010,.026)),(.55,(.030,.028,.062)),(1,(.085,.075,.135))])
seam=(np.abs(((u*4)%1)-.5)>.485)|(np.abs(((v*4)%1)-.5)>.485)
armor[seam]*=.45
dia=np.abs(((u+v)*8)%1-.5)+np.abs(((u-v)*8)%1-.5)
fil=(dia>.93)&(noise>.45)
armor[fil]=[.52,.36,.13]
set_image('ElyraTex_Armor',cluster(armor,4,10))

# Bone ceramic: warm bone white, violet-grey shadow, gold centre motif
t=.68+.14*noise-.18*np.exp(-((u-.5)**2)/.004)
bone=ramp(t,[(0,(.42,.40,.46)),(.5,(.78,.76,.70)),(1,(.96,.95,.90))])
motif=(np.abs(u-.5)<.006)|((np.abs(u-.5)+np.abs(((v*6)%1)-.5)*.16)<.018)
bone[motif]=[.62,.45,.18]
set_image('ElyraTex_Bone',cluster(bone,2,24))

# White crystal: white core, lavender facet edges so it reads on light bg
facet=np.abs(np.sin((u+v)*math.pi*2))*np.abs(np.sin((u-v)*math.pi*1.5))
crystal=ramp(.45+.55*facet,[(0,(.68,.70,.88)),(.45,(.88,.90,.99)),(1,(1,1,1))])
edge=(np.abs(((u+v)*2)%1-.5)>.485)
crystal[edge]=[.62,.60,.84]
set_image('ElyraTex_Crystal',cluster(crystal,2,20))

# Gold: brushed bands on concept gold ramp
t=.35+.40*np.sin(u*math.pi*90)**2+.20*noise
gold=ramp(t,[(0,(.30,.19,.05)),(.5,(.62,.43,.16)),(1,(.95,.76,.38))])
set_image('ElyraTex_Gold',cluster(gold,4,10))

# --- repaint VRoid images preserving alpha/shading structure ---
def repaint(name, fn):
    img=bpy.data.images.get(name)
    if not img: return
    w,h=img.size; px=np.empty(w*h*4,dtype=np.float32); img.pixels.foreach_get(px)
    a=px.reshape(h,w,4); fn(a,w,h)
    img.pixels.foreach_set(px); img.update(); img.pack()
    img.filepath_raw=os.path.join(OUT,name+'.png'); img.file_format='PNG'; img.save()

def lum(a): return (.299*a[...,0]+.587*a[...,1]+.114*a[...,2])

for name in ['F00_000_Hair_00_01','F00_000_Hair_00_02','F00_000_HairBack_00']:
    def hair(a,w,h):
        L=lum(a); yy,xx=np.mgrid[0:h,0:w]
        band=.5+.5*np.sin(xx/9.0+yy/140.0)          # slick strand bands
        t=np.clip(L*.85+band*.22,0,1)
        a[...,:3]=ramp(t,[(0,(.30,.29,.42)),(.45,(.68,.68,.80)),(.8,(.92,.92,.97)),(1,(1,1,1))])
    repaint(name,hair)

def dress(a,w,h):
    L=lum(a); yy,xx=np.mgrid[0:h,0:w]; uu=xx/w; vv=yy/h
    t=np.clip(L*1.15,0,1)
    rgb=ramp(t,[(0,(.008,.008,.022)),(.5,(.035,.030,.075)),(1,(.16,.13,.24))])
    dia=np.abs(((uu+vv)*14)%1-.5)+np.abs(((uu-vv)*14)%1-.5)
    fil=(dia>.955)
    rgb[fil]=[.55,.38,.14]
    gem=(dia<.05)&(((uu*7)%1)>.4)&(((uu*7)%1)<.6)
    rgb[gem]=[.30,.10,.52]
    a[...,:3]=rgb
repaint('F00_002_Onepiece_01',dress)

def shoes(a,w,h):
    L=lum(a); yy,xx=np.mgrid[0:h,0:w]
    rgb=ramp(np.clip(L*1.2,0,1),[(0,(.008,.008,.02)),(.6,(.04,.035,.08)),(1,(.18,.15,.26))])
    trim=(np.abs(((yy/h)*5)%1-.5)>.485)
    rgb[trim]=[.55,.38,.14]
    a[...,:3]=rgb
repaint('F00_002_Shoes_01',shoes)

def iris(a,w,h):
    L=lum(a); sat=np.max(a[...,:3],axis=2)-np.min(a[...,:3],axis=2)
    t=np.clip(L*1.3,0,1)
    rgb=ramp(t,[(0,(.05,.002,.01)),(.4,(.45,.02,.05)),(.75,(.80,.08,.12)),(1,(1,.55,.45))])
    keep=sat>.08
    a[...,:3]=np.where(keep[...,None],rgb,a[...,:3])
repaint('F00_000_EyeIris_00',iris)

# --- material finish ---
finish={ # roughness, metallic, emission colour, strength
 'Elyra_CloakBlack':(.88,0,None,0),
 'Elyra_PurpleLiningScarf':(.82,0,None,0),
 'Elyra_PurpleDeep':(.85,0,None,0),
 'Elyra_BlackArmor':(.38,.55,None,0),
 'Elyra_BoneCeramic':(.32,.05,None,0),
 'Elyra_Gold':(.30,.85,(.45,.28,.05),.18),
 'Elyra_WhiteCrystal':(.10,.05,(.75,.82,1),.55),
 'Elyra_RedGem':(.16,.10,(.80,.03,.05),.9),
}
for mname,(rough,metal,emis,estr) in finish.items():
    m=bpy.data.materials.get(mname)
    if not m or not m.use_nodes: continue
    bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Roughness'].default_value=rough
    bs.inputs['Metallic'].default_value=metal
    if emis: bs.inputs['Emission Color'].default_value=(*emis,1)
    bs.inputs['Emission Strength'].default_value=estr
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE': n.interpolation='Closest'
        if n.type=='BUMP': n.inputs['Strength'].default_value=.10

arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
arm.animation_data.action=bpy.data.actions['idle']; bpy.context.scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v10_textured.blend'))
for aname in ('idle','walk','dash'):
    if aname in bpy.data.actions and aname not in [t.name for t in arm.animation_data.nla_tracks]:
        tr=arm.animation_data.nla_tracks.new(); tr.name=aname
        tr.strips.new(aname,1,bpy.data.actions[aname])
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_v10_dialogue.glb'),
    export_format='GLB',export_animations=True,export_animation_mode='NLA_TRACKS',
    export_skins=True,export_yup=True,export_apply=True)
print('V10_TEXTURES_DONE')
