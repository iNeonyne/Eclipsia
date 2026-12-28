import bpy,os,math
import numpy as np
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v8_shape.blend'))
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
# --- shape cycle 9 tweaks before texture: twist scarf tails, widen bone panel top, spread cloak lower panels
def clamp(v,a=0,b=1):return max(a,min(b,v))
for name in ['Elyra_ScarfTail_L','Elyra_ScarfTail_R']:
 o=bpy.data.objects.get(name)
 if o:
  for v in o.data.vertices:
   t=clamp((1.33-v.co.z)/.7);cx=-.13 if 'L' in name else .075
   dx=v.co.x-cx;v.co.y+=dx*math.sin(t*2.2)*.8;v.co.x=cx+dx*math.cos(t*2.2*.35)
  o.data.update()
o=bpy.data.objects.get('Elyra_BonePanel')
if o:
 for v in o.data.vertices:
  t=clamp((1.29-v.co.z)/.57);v.co.x*=1.25-.45*t;v.co.y+=.012*math.sin(t*math.pi)
 o.data.update()
for name,side in [('Elyra_Cloak_L',-1),('Elyra_Cloak_R',1)]:
 o=bpy.data.objects.get(name)
 if o:
  for v in o.data.vertices:
   t=clamp((1.42-v.co.z)/1.25)
   if abs(v.co.x)<.06 and t>.45:v.co.x+=side*.035*(t-.45)
  o.data.update()
# --- procedural textures (self-generated, concept palette)
def make_tex(name,fn,size=512):
 img=bpy.data.images.new(name,size,size,alpha=False)
 y,x=np.mgrid[0:size,0:size].astype(np.float32);u=x/size;v=y/size
 rgb=fn(u,v);a=np.ones((size,size,1),np.float32)
 px=np.concatenate([np.clip(rgb,0,1),a],axis=2).astype(np.float32)
 img.pixels.foreach_set(px.ravel());img.update();img.pack();return img
def noise(u,v,s=40):return .5+.5*np.sin((u*127.1+v*311.7)*s)*np.sin((u*74.7-v*19.3)*s*.7)
cloak=make_tex('ElyraTex_Cloak',lambda u,v:np.stack([.012+.025*noise(u,v,18)+.02*np.exp(-((u-.5)**2)/.01),.010+.018*noise(u,v,18),.030+.045*noise(u,v,18)+.05*(1-v)**2],axis=2))
scarf=make_tex('ElyraTex_Scarf',lambda u,v:np.stack([.24+.10*np.sin((u+v)*90)**2,.02+.03*noise(u,v,30),.42+.14*np.sin((u-v)*70)**2],axis=2))
armor=make_tex('ElyraTex_Armor',lambda u,v:np.stack([.018+.035*noise(u,v,24)+.10*(np.abs(np.sin((u+v)*40))>.985),.018+.030*noise(u,v,24)+.07*(np.abs(np.sin((u+v)*40))>.985),.040+.045*noise(u,v,24)],axis=2))
bone=make_tex('ElyraTex_Bone',lambda u,v:np.stack([.72+.10*noise(u,v,20)-.18*(np.abs(u-.5)<.012),.69+.09*noise(u,v,20)-.15*(np.abs(u-.5)<.012),.60+.08*noise(u,v,20)],axis=2))
crystal=make_tex('ElyraTex_Crystal',lambda u,v:np.stack([.78+.20*np.abs(np.sin((u+v)*18)),.86+.14*np.abs(np.sin((u-v)*22)),.98*np.ones_like(u)],axis=2))
gold=make_tex('ElyraTex_Gold',lambda u,v:np.stack([.72+.22*np.sin(u*160)**2,.47+.16*np.sin(u*160)**2,.12+.06*noise(u,v,30)],axis=2))
# UV box projection for added Elyra meshes + material texture/bump
texmap={'Elyra_CloakBlack':cloak,'Elyra_PurpleLiningScarf':scarf,'Elyra_PurpleDeep':scarf,'Elyra_BlackArmor':armor,'Elyra_BoneCeramic':bone,'Elyra_WhiteCrystal':crystal,'Elyra_Gold':gold}
for o in bpy.data.objects:
 if o.type!='MESH' or not o.name.startswith('Elyra_'):continue
 if not o.data.uv_layers:
  uv=o.data.uv_layers.new(name='UVMap')
  for loop in o.data.loops:
   co=o.data.vertices[loop.vertex_index].co;uv.data[loop.index].uv=((co.x+co.y)*1.4%1,(co.z+co.y*.5)*.8%1)
for mname,img in texmap.items():
 m=bpy.data.materials.get(mname)
 if not m:continue
 m.use_nodes=True;bs=m.node_tree.nodes['Principled BSDF']
 tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=img;tex.location=(-350,200)
 bump=m.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.location=(-120,-100)
 m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
 m.node_tree.links.new(tex.outputs['Color'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
 if mname=='Elyra_WhiteCrystal':
  bs.inputs['Emission Color'].default_value=(.55,.65,.9,1);bs.inputs['Emission Strength'].default_value=.35;bs.inputs['Roughness'].default_value=.12
# repaint existing dress/hair images with detail preserving shading
def recolor(img,fn):
 w,h=img.size;px=np.empty(w*h*4,dtype=np.float32);img.pixels.foreach_get(px);a=px.reshape(h,w,4);fn(a,w,h);img.pixels.foreach_set(px);img.update();img.pack()
for img in bpy.data.images:
 if 'Onepiece' in img.name:
  def f(a,w,h):
   y,x=np.mgrid[0:h,0:w];fil=(np.abs(np.sin((x+y)/9.))>.992)|(np.abs(np.sin((x-y)/13.))>.995)
   a[fil,0]=.45;a[fil,1]=.30;a[fil,2]=.08
  recolor(img,f)
 elif 'Hair' in img.name and 'ElyraTex' not in img.name:
  def f(a,w,h):
   y,x=np.mgrid[0:h,0:w];s=.88+.18*np.sin(x/3.1)**2;a[:,:,:3]*=s[:,:,None]
  recolor(img,f)
# dialogue density: subdivide cloth panels only
for name in ['Elyra_Cloak_L','Elyra_Cloak_R']:
 o=bpy.data.objects.get(name)
 if o and not any(m.type=='SUBSURF' for m in o.modifiers):
  m=o.modifiers.new('DialogueDensity','SUBSURF');m.levels=1;m.render_levels=1
arm.animation_data.action=bpy.data.actions['idle'];bpy.context.scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v9_textured.blend'))
# export dialogue
for aname in ('idle','walk','dash'):
 if aname in bpy.data.actions and aname not in [t.name for t in arm.animation_data.nla_tracks]:
  tr=arm.animation_data.nla_tracks.new();tr.name=aname;tr.strips.new(aname,1,bpy.data.actions[aname])
bpy.ops.export_scene.gltf(filepath=os.path.join(BASE,'elyra_v9_dialogue.glb'),export_format='GLB',export_animations=True,export_animation_mode='NLA_TRACKS',export_skins=True,export_yup=True,export_apply=True)
print('V9_TEXTURED_DONE')
