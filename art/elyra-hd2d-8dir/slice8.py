from PIL import Image, ImageDraw, ImageFilter
import numpy as np, os
from scipy import ndimage
src='/home/hatch/workspace/your_files/elyra-hd2d-8dir/media-generation-create-one-clean-8-direction-h-0-e97ac5f8-ee8e-413d-8ac2-89506c5999c0.webp'
out='/home/hatch/workspace/your_files/elyra-hd2d-8dir/parts'
proj='/home/hatch/workspace/Eclipsia-Godot/assets/characters/elyra_hd2d_8dir'
os.makedirs(out,exist_ok=True); os.makedirs(proj,exist_ok=True)
im=np.array(Image.open(src).convert('RGB')).astype(np.int16)
# background = near-black connected to border (flood), keep interior cloak blacks
dark=im.max(axis=2)<28
lab,n=ndimage.label(dark)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(border))
alpha=np.where(bg,0,255).astype(np.uint8)
# feather edge 1px
a=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.6))
rgba=np.dstack([im.astype(np.uint8),np.array(a)])
sheet=Image.fromarray(rgba)
sheet.save('/home/hatch/workspace/your_files/elyra-hd2d-8dir/elyra_8dir_sheet_alpha.png')
dirs=['s','se','e','ne','n','nw','w','sw']
# part masks in 512x1024 cell coords: (x0,y0,x1,y1)
parts={'cloak':[(0,225,165,1024),(347,225,512,1024)],
 'leg_l':[(60,545,262,1024)],'leg_r':[(250,545,452,1024)],
 'torso':[(125,215,387,625)],'head':[(90,0,422,300)]}
for i,d in enumerate(dirs):
 cell=sheet.crop((i*512,0,(i+1)*512,1024))
 cell.save(f'{out}/elyra_{d}_full.png'); cell.save(f'{proj}/elyra_{d}_full.png')
 print(d,cell.getbbox())
 for pname,rects in parts.items():
  mask=Image.new('L',(512,1024),0); dr=ImageDraw.Draw(mask)
  for r in rects: dr.rectangle(r,fill=255)
  mask=mask.filter(ImageFilter.GaussianBlur(2))
  p=cell.copy(); p.putalpha(Image.fromarray(np.minimum(np.array(cell)[:,:,3],np.array(mask)).astype(np.uint8)))
  p.save(f'{out}/elyra_{d}_{pname}.png'); p.save(f'{proj}/elyra_{d}_{pname}.png')
# 2D white crystal shard sprite (faceted, drawn)
S=128; sh=Image.new('RGBA',(S,S),(0,0,0,0)); dr=ImageDraw.Draw(sh)
pts=[(64,4),(92,44),(78,96),(64,124),(50,96),(36,44)]
dr.polygon(pts,fill=(242,244,255,255),outline=(170,178,220,255),width=3)
dr.polygon([(64,4),(92,44),(64,70)],fill=(255,255,255,255))
dr.polygon([(64,70),(78,96),(64,124)],fill=(205,212,240,255))
dr.polygon([(36,44),(64,70),(50,96)],fill=(225,230,250,255))
dr.line([(64,4),(64,124)],fill=(180,188,228,255),width=2)
sh.save(f'{out}/crystal_shard_2d.png'); sh.save(f'{proj}/crystal_shard_2d.png')
print('done')
