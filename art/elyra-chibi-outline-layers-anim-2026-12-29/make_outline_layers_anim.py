#!/usr/bin/env python3
"""Outline + layers + procedural walk/run start for chibi Elyra 8-dir sheet.
Candidate only. Whole-sprite transforms (bob/sway/squash/lower-body shift),
NOT true limb animation. Source: elyra-chibi-sprite-sheet-8dir-2026-12-29 cells.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(ROOT), "elyra-chibi-sprite-sheet-8dir-2026-12-29", "cells")
DIRS = ["S","SE","E","NE","N","NW","W","SW"]
CELL = (512,768); PIVOT=(256,744)
OUTLINE=(26,10,48,255)  # deep violet-black

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()

def add_outline(im, radius=6):
    im=im.convert("RGBA")
    a=im.getchannel("A").point(lambda v: 0 if v<40 else v)
    im.putalpha(a)
    mask=a.point(lambda v: 255 if v>40 else 0)
    dil=mask.filter(ImageFilter.MaxFilter(radius*2+1))
    band=Image.composite(Image.new("L",CELL,255), Image.new("L",CELL,0), dil)
    # band = dilated minus original
    import numpy as np
    d=np.array(dil).astype(int); m=np.array(mask).astype(int)
    band_arr=((d>0)&(m==0)).astype('uint8')*255
    outline=Image.new("RGBA",CELL,OUTLINE)
    outline.putalpha(Image.fromarray(band_arr))
    out=Image.alpha_composite(outline, im)
    return out

def transform(im, phase, mode):
    # split upper/lower with gradient blend for stride illusion
    if mode=="walk":
        bob=-abs(math.sin(phase))*8; sway=math.sin(phase)*4
        rot=math.sin(phase)*1.4; squash=1+math.cos(phase*2)*0.012
        lower_dx=math.sin(phase)*10; upper_dx=-math.sin(phase)*3
    else: # run
        bob=-abs(math.sin(phase))*26; sway=math.sin(phase)*7
        rot=math.sin(phase)*2.6; squash=1+math.cos(phase*2)*0.025
        lower_dx=math.sin(phase)*18; upper_dx=-math.sin(phase)*5
    # squash anchored at pivot
    w,h=CELL; nh=int(h*squash)
    scaled=im.resize((w,nh), Image.LANCZOS)
    canvas=Image.new("RGBA",CELL,(0,0,0,0))
    canvas.alpha_composite(scaled,(0,PIVOT[1]-int(PIVOT[1]*squash)))
    # upper/lower shift blend
    upper=Image.new("RGBA",CELL,(0,0,0,0)); upper.alpha_composite(canvas,(int(round(upper_dx)),0))
    lower=Image.new("RGBA",CELL,(0,0,0,0)); lower.alpha_composite(canvas,(int(round(lower_dx)),0))
    import numpy as np
    grad=np.zeros((CELL[1],CELL[0]),dtype='uint8')
    y0,y1=500,610
    for y in range(CELL[1]):
        grad[y,:]=0 if y<y0 else 255 if y>y1 else int(255*(y-y0)/(y1-y0))
    body=Image.composite(lower,upper,Image.fromarray(grad))
    body=body.rotate(rot, resample=Image.BICUBIC, center=PIVOT)
    out=Image.new("RGBA",CELL,(0,0,0,0))
    out.alpha_composite(body,(int(round(sway)),int(round(bob))))
    return out

def shadow_layer():
    im=Image.new("RGBA",CELL,(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse([PIVOT[0]-135,PIVOT[1]-24,PIVOT[0]+135,PIVOT[1]+20],fill=(0,0,0,110))
    return im.filter(ImageFilter.GaussianBlur(8))

def dagger(cx,cy,flip):
    im=Image.new("RGBA",CELL,(0,0,0,0)); d=ImageDraw.Draw(im); s=flip
    # crystal blade pointing down-out, gold guard, dark grip
    d.polygon([(cx,cy),(cx+34*s,cy+120),(cx+8*s,cy+190),(cx-22*s,cy+100)],fill=(150,220,255,235),outline=(40,20,80,255),width=4)
    d.polygon([(cx,cy),(cx+12*s,cy+115),(cx+8*s,cy+190),(cx-6*s,cy+90)],fill=(220,245,255,220))
    d.line([(cx-28*s,cy-6),(cx+30*s,cy+10)],fill=(212,175,55,255),width=10)
    d.line([(cx-4*s,cy-8),(cx-16*s,cy-52)],fill=(30,20,50,255),width=13)
    d.ellipse([cx-24*s-9,cy-66,cx-24*s+9,cy-48],fill=(150,80,255,255),outline=(40,20,80,255),width=3)
    return im

def weapon_layer():
    im=Image.new("RGBA",CELL,(0,0,0,0))
    im.alpha_composite(dagger(105,470,-1)); im.alpha_composite(dagger(407,470,1))
    return im

def vfx_layer():
    im=Image.new("RGBA",CELL,(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,(col,wd) in enumerate([((170,80,255,120),34),((220,160,255,170),20),((255,255,255,220),9)]):
        off=i*10
        d.arc([60+off,180+off,452-off,620-off],start=300,end=105,fill=col,width=wd)
    return im.filter(ImageFilter.GaussianBlur(2))

def afterimage_layer(body):
    import numpy as np
    a=np.array(body.getchannel("A"))
    im=Image.new("RGBA",CELL,(170,80,255,0))
    im.putalpha(Image.fromarray((a.astype(float)*0.35).astype('uint8')))
    return im

def sheet(frames_by_row, path):
    rows=len(frames_by_row); cols=max(len(r) for r in frames_by_row)
    sh=Image.new("RGBA",(cols*CELL[0],rows*CELL[1]),(0,0,0,0))
    for r,row in enumerate(frames_by_row):
        for c,f in enumerate(row): sh.alpha_composite(f,(c*CELL[0],r*CELL[1]))
    sh.save(path); return sh

def main():
    bodies={}
    for i,dn in enumerate(DIRS,1):
        src=Image.open(os.path.join(SRC,f"{i}_{dn}_512x768.png"))
        body=add_outline(src); bodies[dn]=body
        body.save(os.path.join(ROOT,"cells_outline",f"{i}_{dn}_outline_512x768.png"))
    sheet([[bodies[d] for d in DIRS]], os.path.join(ROOT,"elyra_chibi_8dir_outline_512x768.png"))
    # layers
    layers=[("0_shadow",shadow_layer()),("1_dash_afterimage_S",afterimage_layer(bodies["S"])),
            ("2_body_outline_8dir",None),("3_weapon_daggers_separate",weapon_layer()),
            ("4_vfx_slash_arc_separate",vfx_layer())]
    for name,im in layers:
        if im is not None: im.save(os.path.join(ROOT,"layers",name+".png"))
    # animation rows: S first, then all directions
    anim={}
    for mode,n,ms in [("walk",6,120),("run",8,80)]:
        rows=[]
        for dn in DIRS:
            row=[transform(bodies[dn], 2*math.pi*k/n, mode) for k in range(n)]
            rows.append(row)
            if dn=="S":
                sheet([row], os.path.join(ROOT,"anim",f"S_{mode}_{n}frames_512x768.png"))
                # gif preview single scale on dark bg
                gif=[]
                for f in row:
                    bg=Image.new("RGBA",CELL,(86,104,78,255)); bg.alpha_composite(shadow_layer()); bg.alpha_composite(f)
                    gif.append(bg.convert("RGB").resize((256,384),Image.LANCZOS))
                gif[0].save(os.path.join(ROOT,"anim",f"S_{mode}_preview.gif"),save_all=True,append_images=gif[1:],duration=ms,loop=0)
        sheet(rows, os.path.join(ROOT,"anim",f"elyra_chibi_{mode}_8dir_{n}frames_512x768.png"))
        anim[mode]={"frames":n,"ms_per_frame":ms,"rows":DIRS,
                    "sheet":f"anim/elyra_chibi_{mode}_8dir_{n}frames_512x768.png",
                    "S_row":f"anim/S_{mode}_{n}frames_512x768.png",
                    "S_preview_gif":f"anim/S_{mode}_preview.gif"}
    manifest={"cell":CELL,"pivot_in_cell":PIVOT,"baseline_y":744,"directions":DIRS,
      "outline":{"color_rgba":OUTLINE,"radius_master_px":6,"note":"external silhouette band, alpha<40 cleaned"},
      "layers_order":["0_shadow","1_dash_afterimage_S","2_body_outline_8dir","3_weapon_daggers_separate","4_vfx_slash_arc_separate"],
      "layers_note":"weapon/VFX/shadow separate, never baked into body; weapon not in idle",
      "animation":anim,
      "method":"procedural whole-sprite bob/sway/rotation/squash + lower-body shift; NOT true limb redraw",
      "status":"candidate only, not final, Gate 1A 0/18"}
    json.dump(manifest,open(os.path.join(ROOT,"manifest.json"),"w"),indent=2)
    # numbered proof, single scale, no size variants
    tw,th=256,384
    proof=Image.new("RGB",(tw*8, th*4+180),(86,104,78)); d=ImageDraw.Draw(proof)
    d.text((16,10),"1  OUTLINE 8-DIR  (S SE E NE N NW W SW)",fill=(255,255,255),font=font(30))
    for i,dn in enumerate(DIRS):
        proof.paste(bodies[dn].resize((tw,th),Image.LANCZOS),(i*tw,50),bodies[dn].resize((tw,th),Image.LANCZOS))
        d.text((i*tw+10,54),f"{i+1} {dn}",fill=(255,220,120),font=font(26))
    y=50+th+10
    d.text((16,y),"2  LAYERS  shadow / afterimage / body / weapon / VFX  ->  composite",fill=(255,255,255),font=font(30)); y+=44
    layer_ims=[shadow_layer(),afterimage_layer(bodies["S"]),bodies["S"],weapon_layer(),vfx_layer()]
    comp=Image.new("RGBA",CELL,(0,0,0,0))
    for im in layer_ims: comp.alpha_composite(im)
    for i,im in enumerate(layer_ims+[comp]):
        small=im.resize((tw,th),Image.LANCZOS); proof.paste(small,(i*tw,y),small)
        d.text((i*tw+10,y+4),str(i+1),fill=(255,220,120),font=font(26))
    y+=th+10
    for mode,n in [("walk",6),("run",8)]:
        d.text((16,y),f"{'3' if mode=='walk' else '4'}  S {mode.upper()} {n} FRAMES",fill=(255,255,255),font=font(30)); y+=44
        for k in range(n):
            f=transform(bodies["S"],2*math.pi*k/n,mode).resize((tw,th),Image.LANCZOS)
            proof.paste(f,(k*tw,y),f); d.text((k*tw+10,y+4),str(k+1),fill=(255,220,120),font=font(26))
        y+=th+10
    proof=proof.crop((0,0,tw*8,y))
    proof.save(os.path.join(ROOT,"numbered_proof_outline_layers_anim.png"))
    print("done",proof.size)

if __name__=="__main__": main()
