import bpy, os, re, math, json
from mathutils import Vector
BASE=os.path.expanduser("~/workspace/your_files/models-p0/cottage-trees-ground")
stats={}
def tris(objs): return sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs if o.type=='MESH')
def clean_scene():
 bpy.ops.wm.read_factory_settings(use_empty=True)
def tex_mat(name,path):
 m=bpy.data.materials.new(name); m.use_nodes=True
 bsdf=m.node_tree.nodes["Principled BSDF"]; bsdf.inputs["Roughness"].default_value=0.9
 t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); t.interpolation='Closest'; t.extension='REPEAT'
 m.node_tree.links.new(t.outputs["Color"],bsdf.inputs["Base Color"]); return m
def flat_mat(name,rgb,emit=None):
 m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
 b.inputs["Base Color"].default_value=(*rgb,1); b.inputs["Roughness"].default_value=0.85
 if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=1.2
 return m
def box(name,loc,dims,mat,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=dims
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if mat: o.data.materials.append(mat)
 return o
def cyl(name,loc,r,h,mat,verts=10,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=h,location=loc,rotation=rot)
 o=bpy.context.object; o.name=name
 if mat: o.data.materials.append(mat)
 return o
def uv_cube(o,size=4.0):
 bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
 bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
 try: bpy.ops.uv.cube_project(cube_size=size,correct_aspect=True,scale_to_bounds=False)
 except Exception as e: print("UV fail",o.name,e)
 bpy.ops.object.mode_set(mode='OBJECT')
def dissolve(o,angle=0.22):
 o.data=o.data.copy()
 bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
 mod=o.modifiers.new("diss","DECIMATE"); mod.decimate_type='DISSOLVE'; mod.angle_limit=angle
 bpy.ops.object.modifier_apply(modifier=mod.name)
def decimate(o,ratio):
 o.data=o.data.copy()
 bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
 mod=o.modifiers.new("dec","DECIMATE"); mod.ratio=ratio; bpy.ops.object.modifier_apply(modifier=mod.name)
def join_by_material(objs,prefix):
 groups={}
 for o in objs:
  key=o.data.materials[0].name if o.data.materials else "none"; groups.setdefault(key,[]).append(o)
 out=[]
 for key,grp in groups.items():
  bpy.ops.object.select_all(action='DESELECT')
  for o in grp: o.select_set(True)
  bpy.context.view_layer.objects.active=grp[0]
  if len(grp)>1: bpy.ops.object.join()
  o=bpy.context.object; o.name=f"{prefix}_{key}"; out.append(o)
 return out
def export_glb(objs,path):
 bpy.ops.object.select_all(action='DESELECT')
 for o in objs: o.select_set(True)
 bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
def render(objs,path,center,scale):
 # temp ground+sun+cam, render, remove temps
 g=box("TMP_ground",(center[0],center[1],-0.02),(30,30,0.04),flat_mat("tmp_g",(0.35,0.5,0.3)))
 bpy.ops.object.light_add(type='SUN',location=(6,-6,12)); sun=bpy.context.object; sun.data.energy=4; sun.rotation_euler=(math.radians(50),0,math.radians(35))
 bpy.ops.object.camera_add(); cam=bpy.context.object
 d=scale*2.2; cam.location=(center[0]+d*0.7,center[1]-d*0.7,center[2]+d*0.75)
 direction=Vector(center)-cam.location; cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO'; cam.data.ortho_scale=scale
 sc=bpy.context.scene; sc.camera=cam; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.device='CPU'
 sc.render.resolution_x=720; sc.render.resolution_y=560; sc.render.filepath=path
 sc.world=bpy.data.worlds.new("W"); sc.world.use_nodes=True
 sc.world.node_tree.nodes["Background"].inputs[0].default_value=(0.75,0.82,0.9,1); sc.world.node_tree.nodes["Background"].inputs[1].default_value=0.7
 # hide non-render objs
 hidden=[]
 for o in bpy.data.objects:
  if o not in objs and o not in (g,sun,cam) and o.type=='MESH': o.hide_render=True; hidden.append(o)
 bpy.ops.render.render(write_still=True)
 for o in hidden: o.hide_render=False
 for o in (g,sun,cam): bpy.data.objects.remove(o,do_unlink=True)

# ---------- COTTAGE ----------
bpy.ops.wm.open_mainfile(filepath=os.path.expanduser("~/workspace/your_files/house-blender-no-textures/west_house_no_textures.blend"))
KEEP=('main_wall_core','right_wall_core','main_gable','right_gable','main_roof_e_underlay','main_roof_w_underlay',
'right_roof_n_underlay','right_roof_s_underlay','chimney_core','chimney_cap','chimney_pot_','timber_beam','timber_post',
'bargeboard','door_plank','door_arch_top','door_band','step_','barrel_','crate','banner_','lantern_glass','lantern_top',
'lantern_base','round_window_frame','round_pane','round_mull','corner_brace','truss_')
kept=[]; glow=[]
for o in list(bpy.data.objects):
 if o.type!='MESH': bpy.data.objects.remove(o,do_unlink=True); continue
 mats=[s.material.name if s.material else '' for s in o.material_slots]
 if o.name.startswith('window_') and 'window_glow' in mats and max(o.dimensions)>0.8:
  glow.append(o); kept.append(o); continue
 if o.name.startswith(KEEP) and not o.name.startswith('barrel_band'):
  kept.append(o)
 else: bpy.data.objects.remove(o,do_unlink=True)
print("kept",len(kept),"glow windows",len(glow),"tris raw kept",tris(kept))
stone=tex_mat("mat_cottage_stone_wall",f"{BASE}/textures/tex_cottage_stone_wall_256.png")
roofm=tex_mat("mat_cottage_roof_tile",f"{BASE}/textures/tex_cottage_roof_tile_256.png")
timberm=tex_mat("mat_cottage_timber",f"{BASE}/textures/tex_cottage_timber_256.png")
for o in kept:
 n=o.name
 if n.startswith(('main_wall','right_wall','main_gable','right_gable','chimney_core','chimney_cap','step_')): o.data.materials.clear(); o.data.materials.append(stone)
 elif 'underlay' in n: o.data.materials.clear(); o.data.materials.append(roofm)
 elif n.startswith(('timber_','bargeboard','barrel','crate','banner_pole','corner_brace','truss_')): o.data.materials.clear(); o.data.materials.append(timberm)
# additions: foundations, ridges, window frames+shutters, planters, logs, path
adds=[]
adds.append(box("foundation_main",(-1.55,0.35,0.19),(3.9,5.5,0.38),stone))
adds.append(box("foundation_right",(1.75,-1.05,0.19),(3.7,3.1,0.38),stone))
adds.append(box("ridge_main",(-1.55,0.35,5.42),(0.34,6.35,0.22),roofm))
adds.append(box("ridge_right",(1.82,-1.05,4.22),(4.45,0.34,0.22),roofm))
teal=flat_mat("mat_cottage_teal",(0.08,0.42,0.42))
for i,g in enumerate(glow):
 loc=tuple(g.location); dims=tuple(g.dimensions)
 # frame: slightly bigger, behind pane (toward house centre approx: shrink offset dir)
 frame=box(f"window_frame_{i}",loc,(dims[0]+0.18 if dims[0]>0.3 else 0.12, dims[1]+0.18 if dims[1]>0.3 else 0.12, dims[2]+0.18),timberm)
 frame.location.z=loc[2]
 # push frame inward so pane sits proud: move toward (-0.5,0) centre-ish
 frame.location.x+= ( -0.04 if loc[0]>0 else 0.04) if dims[0]<0.3 else 0
 frame.location.y+= ( -0.04 if loc[1]>0 else 0.04) if dims[1]<0.3 else 0
 adds.append(frame)
 # shutters on wide axis
 if dims[0]>0.3:
  for s in(-1,1): adds.append(box(f"shutter_{i}_{s}",(loc[0]+s*(dims[0]/2+0.22),loc[1],loc[2]),(0.36,0.07,dims[2]),teal))
 else:
  for s in(-1,1): adds.append(box(f"shutter_{i}_{s}",(loc[0],loc[1]+s*(dims[1]/2+0.22),loc[2]),(0.07,0.36,dims[2]),teal))
for i,(x,y) in enumerate([(-2.5,-2.62),(1.0,-2.82),(3.78,-1.48)]):
 rot=(0,0,math.radians(90)) if i==2 else (0,0,0)
 adds.append(box(f"planter_{i}",(x,y,0.78),(1.25,0.32,0.26),timberm,rot))
bark=flat_mat("mat_cottage_bark",(0.32,0.22,0.14))
for i in range(6):
 adds.append(cyl(f"log_{i}",(4.05,-2.0+(i%3)*0.34,0.18+(i//3)*0.32),0.16,1.05,bark,verts=8,rot=(math.radians(90),0,0)))
for i in range(4):
 adds.append(box(f"path_stone_{i}",(-0.52,-3.6-i*0.55,0.05),(0.95,0.45,0.1),stone))
lod0=kept+adds
for o in lod0:
 dissolve(o,0.22)
 if o.data.materials and o.data.materials[0].name.startswith("mat_cottage_") and o.data.materials[0].name!="mat_cottage_teal" and o.data.materials[0].name!="mat_cottage_bark":
  uv_cube(o,4.0)
print("LOD0 tris",tris(lod0),"objs",len(lod0))
lod0_joined=join_by_material(lod0,"cottage_LOD0")
print("LOD0 joined tris",tris(lod0_joined),[o.name for o in lod0_joined])
# LOD1 from copy, drop small props first (by joined name can't) -> duplicate before join would be better; do decimate joined
lod1=[]
for o in lod0_joined:
 bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
 bpy.ops.object.duplicate(); d=bpy.context.object; d.name=o.name.replace("LOD0","LOD1"); lod1.append(d)
for o in lod1: decimate(o,0.42)
print("LOD1 tris",tris(lod1))
col=[box("cottage_main_collision-convcolonly",(-1.55,0.35,1.62),(3.7,5.3,3.25),None),
     box("cottage_right_collision-convcolonly",(1.75,-1.05,1.37),(3.5,2.9,2.75),None)]
stats['cottage']={'lod0_tris':tris(lod0_joined),'lod1_tris':tris(lod1),'col_tris':tris(col),'lod0_meshes':len(lod0_joined),'materials':sorted({o.data.materials[0].name for o in lod0_joined if o.data.materials})}
export_glb(lod0_joined+col,f"{BASE}/cottage/cottage_a_LOD0.glb")
export_glb(lod1,f"{BASE}/cottage/cottage_a_LOD1.glb")
render(lod0_joined,f"{BASE}/cottage/cottage_a_LOD0_iso.png",(0,-0.5,2.2),11)
render(lod1,f"{BASE}/cottage/cottage_a_LOD1_iso.png",(0,-0.5,2.2),11)
bpy.ops.wm.save_as_mainfile(filepath=f"{BASE}/cottage/cottage_a_game.blend")

# ---------- TREES ----------
for key,src in [('a','agent-a/tree_a.blend'),('b','agent-b/tree_b.blend'),('c','agent-c/tree_c.blend')]:
 bpy.ops.wm.open_mainfile(filepath=os.path.expanduser(f"~/workspace/your_files/tree-3agents/{src}"))
 meshes=[]
 for o in list(bpy.data.objects):
  if o.type!='MESH' or 'preview' in o.name.lower() or 'ground' in o.name.lower():
   bpy.data.objects.remove(o,do_unlink=True)
  else: meshes.append(o)
 # trunk radius from low verts
 pts=[o.matrix_world@v.co for o in meshes for v in o.data.vertices]
 low=[p for p in pts if p.z<1.4]
 r=max((math.hypot(p.x,p.y) for p in low),default=0.3); r=min(max(r*0.75,0.18),0.45)
 height=max(p.z for p in pts)
 colh=min(2.4,height*0.45)
 col=[cyl(f"tree_{key}_trunk_collision-convcolonly",(0,0,colh/2),r,colh,None,verts=8)]
 lod1=[]
 for o in meshes:
  bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
  bpy.ops.object.duplicate(); d=bpy.context.object; d.name=f"tree_{key}_LOD1_{o.name}"; lod1.append(d)
 for o in lod1: decimate(o,0.38)
 for o in meshes: o.name=f"tree_{key}_LOD0_{o.name}" if not o.name.startswith(f"tree_{key}_LOD0") else o.name
 stats[f'tree_{key}']={'lod0_tris':tris(meshes),'lod1_tris':tris(lod1),'col_tris':tris(col),'col_radius':round(r,2),'col_height':round(colh,2),'height':round(height,2)}
 export_glb(meshes+col,f"{BASE}/trees/tree_{key}_LOD0.glb")
 export_glb(lod1,f"{BASE}/trees/tree_{key}_LOD1.glb")
 render(meshes,f"{BASE}/trees/tree_{key}_LOD0_iso.png",(0,0,height/2),height*1.55)
 render(lod1,f"{BASE}/trees/tree_{key}_LOD1_iso.png",(0,0,height/2),height*1.55)
 bpy.ops.wm.save_as_mainfile(filepath=f"{BASE}/trees/tree_{key}_game.blend")
print("STATS",json.dumps(stats,indent=1))
open(f"{BASE}/stats.json","w").write(json.dumps(stats,indent=1))
