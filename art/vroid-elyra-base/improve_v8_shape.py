import bpy,os,math
BASE=os.path.expanduser('~/workspace/your_files/vroid-elyra-base')
bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE,'elyra_v7_shape.blend'))
def clamp(v,a=0,b=1):return max(a,min(b,v))
hair=bpy.data.objects['Hair001']
for v in hair.data.vertices:
 x,y,z=v.co
 if y>.055 and 1.42<z<1.58: v.co.z-=.022*abs(math.sin(x*95))
 if abs(x)>.085 and z<1.50: v.co.x=x*(.92+.08*clamp((z-1.34)/.16))
 if z>1.60: v.co.z+=.012; v.co.x*=1.03
hair.data.update()
for name in ['Face','Body']:
 o=bpy.data.objects[name]
 for v in o.data.vertices:
  if 1.40<v.co.z<1.50 and abs(v.co.x)<.09: v.co.x*=.90
 o.data.update()
for name in ['Elyra_Cloak_L','Elyra_Cloak_R','Elyra_CloakLining_L','Elyra_CloakLining_R']:
 o=bpy.data.objects.get(name)
 if o:
  for v in o.data.vertices:
   s=clamp(abs(v.co.x)/.42)
   if v.co.z<.38: v.co.z+=.055*s*(.38-v.co.z)/.38
  o.data.update()
o=bpy.data.objects.get('Elyra_ScarfTail_L')
if o:
 for v in o.data.vertices:
  t=clamp((1.33-v.co.z)/.7);v.co.x-=.045*t;v.co.y-=.17*t
 o.data.update()
for side in (-1,1):
 o=bpy.data.objects.get(f'Elyra_BootShaft_{side}')
 if o:
  for v in o.data.vertices:
   t=clamp((v.co.z-.10)/.56);cx=side*(.052+.028*t);f=1+.16*math.sin(t*math.pi)
   v.co.x=cx+(v.co.x-cx)*f;v.co.y=-.002+(v.co.y+.002)*f
  o.data.update()
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];arm.animation_data.action=bpy.data.actions['idle'];bpy.context.scene.frame_set(1)
for img in bpy.data.images:
 try:img.pack()
 except Exception:pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'elyra_v8_shape.blend'));print('V8_DONE')
