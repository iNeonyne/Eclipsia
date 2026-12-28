#!/usr/bin/env python3
import json, os
from PIL import Image, ImageDraw, ImageFont
SW=os.path.expanduser("~/workspace/your_files/ch1-art-sweep")
man=json.load(open(f"{SW}/manifest.json"))
names=sorted(man)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",17)
except: font=ImageFont.load_default()
for bg_name,bg in [("white",(255,255,255)),("dark",(24,18,34)),("marble",(232,226,212)),("battlefield",(96,78,58))]:
    cols=8; cell=300; rows=(len(names)+cols-1)//cols
    sheet=Image.new("RGB",(cols*cell,rows*(cell+24)),bg); d=ImageDraw.Draw(sheet)
    for i,n in enumerate(names):
        im=Image.open(f"{SW}/out/{n}.png").convert("RGBA")
        im.thumbnail((cell-16,cell-16),Image.LANCZOS)
        x,y=(i%cols)*cell,(i//cols)*(cell+24)
        sheet.paste(im,(x+(cell-im.width)//2,y+cell-im.height),im)
        d.text((x+6,y+cell+3),n[:38],font=font,fill=(200,60,60) if bg_name!="white" else (30,20,40))
    sheet.save(f"{SW}/contact-{bg_name}.png")
    print(bg_name,sheet.size)
# QC summary
fails=[]
for n,m in man.items():
    dens=m["effectiveDensityPxPerUnit"]
    if not m["softAlphaGlowException"] and m["semiAlphaPx"]!=0: fails.append((n,"semi-alpha",m["semiAlphaPx"]))
    if not (110<=dens<=240) and "tile_" not in n and "map" not in n and "grade" not in n: fails.append((n,"density",dens))
    if m["palettePct"]["vividPurple"]>0.1 and "west_map" not in n: fails.append((n,"purple%",m["palettePct"]["vividPurple"]))
    if m["palettePct"]["brightRed"]>2.0: fails.append((n,"brightRed%",m["palettePct"]["brightRed"]))
print("assets",len(man),"qc-fails",fails)
json.dump({"assets":len(man),"fails":fails},open(f"{SW}/qc-summary.json","w"),indent=1)
