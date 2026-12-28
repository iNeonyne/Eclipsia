import colorsys,json,os
from PIL import Image
SW=os.path.expanduser("~/workspace/your_files/ch1-art-sweep"); ROOT=os.path.expanduser("~/workspace/Eclipsia")
man=json.load(open(f"{SW}/manifest.json"))
GLOW=("ambient_dust","ambient_hearth","night_","contact_shadow","occluder")
for name,m in man.items():
    if name in ("west_map_fragment_hd","night_grade_overlay_hd"): continue
    p=f"{SW}/out/{name}.png"; im=Image.open(p).convert("RGBA"); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a==0: continue
            if a<36: px[x,y]=(0,0,0,0); continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255); deg=h*360
            if 255<=deg<=330 and s>=0.40 and v>0.22: # vivid purple -> desat shadow
                s=0.22; r2,g2,b2=colorsys.hsv_to_rgb(h,s,v); px[x,y]=(int(r2*255),int(g2*255),int(b2*255),a); continue
            if not name.startswith(GLOW) and (deg>=340 or deg<=30) and s>0.52 and v>0.38:
                # mute wood/roof/cross red-orange below bright-red signal (keep hue/value)
                s=0.50; r2,g2,b2=colorsys.hsv_to_rgb(h,s,v); px[x,y]=(int(r2*255),int(g2*255),int(b2*255),a)
    im.save(p)
    for d in [f"{ROOT}/Assets/Presentation/Production/{m['category']}",f"{ROOT}/Assets/Resources/Production"]:
        im.save(f"{d}/{name}.png")
    # remeasure
    pur=red=navy=opaque=semi=0
    for r,g,b,a in im.getdata():
        if a==255: opaque+=1
        elif a>0: semi+=1
        if a<200: continue
        h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255); deg=h*360
        if 255<=deg<=330 and s>=0.45 and v>0.25: pur+=1
        if (deg>=345 or deg<=12) and s>0.55 and v>0.40: red+=1
        if 210<=deg<=255 and s>=0.45 and v<=0.55: navy+=1
    pct=lambda n: round(100*n/max(opaque,1),3)
    m["semiAlphaPx"]=semi; m["palettePct"]={"vividPurple":pct(pur),"brightRed":pct(red),"vividNavy":pct(navy)}
    print(name,m["palettePct"],"semi",semi)
json.dump(man,open(f"{SW}/manifest.json","w"),indent=1)
