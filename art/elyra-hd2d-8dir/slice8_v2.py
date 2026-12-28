from PIL import Image, ImageDraw, ImageFilter
import numpy as np, os
from scipy import ndimage
sheet=Image.open('/home/hatch/workspace/your_files/elyra-hd2d-8dir/elyra_8dir_sheet_alpha.png')
a=np.array(sheet)[:,:,3]>40
lab,n=ndimage.label(a)
objs=ndimage.find_objects(lab)
comps=[]
for i,sl in enumerate(objs,1):
 area=int((lab[sl]==i).sum())
 if area>300: comps.append((area,i,sl))
comps.sort(reverse=True)
print('components',[(c[0],c[2][1].start,c[2][1].stop) for c in comps[:20]])
bodies=sorted(comps[:8],key=lambda c:(c[2][1].start+c[2][1].stop)/2)
centers=[(c[2][1].start+c[2][1].stop)/2 for c in bodies]
print('centers',centers)
dirs=['s','se','e','ne','n','nw','w','sw']
out='/home/hatch/workspace/your_files/elyra-hd2d-8dir/parts'
proj='/home/hatch/workspace/Eclipsia-Godot/assets/characters/elyra_hd2d_8dir'
arr=np.array(sheet)
W,H=640,1024
parts={'cloak':[(0,225,185,1024),(455,225,640,1024)],
 'leg_l':[(120,545,326,1024)],'leg_r':[(314,545,520,1024)],
 'torso':[(185,215,455,625)],'head':[(150,0,490,300)]}
for idx,(d,body,cx) in enumerate(zip(dirs,bodies,centers)):
 keep=np.zeros(a.shape,bool)
 for area,i,sl in comps:
  ccx=(sl[1].start+sl[1].stop)/2
  if min(range(8),key=lambda k:abs(centers[k]-ccx))==idx: keep|=lab==i
 # dilate keep slightly to restore feather edge
 keep=ndimage.binary_dilation(keep,iterations=2)
 img=arr.copy(); img[~keep,3]=0
 cell=Image.fromarray(img).crop((int(cx-W/2),0,int(cx+W/2),H))
 cell.save(f'{out}/elyra_{d}_full.png'); cell.save(f'{proj}/elyra_{d}_full.png')
 print(d,cell.getbbox())
 for pname,rects in parts.items():
  mask=Image.new('L',(W,H),0); dr=ImageDraw.Draw(mask)
  for r in rects: dr.rectangle(r,fill=255)
  mask=mask.filter(ImageFilter.GaussianBlur(2))
  p=cell.copy(); p.putalpha(Image.fromarray(np.minimum(np.array(cell)[:,:,3],np.array(mask)).astype(np.uint8)))
  p.save(f'{out}/elyra_{d}_{pname}.png'); p.save(f'{proj}/elyra_{d}_{pname}.png')
print('done')
