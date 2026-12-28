#!/usr/bin/env python3
"""Elyra Ch1 8-dir 256x384 animation builder.
Body: rig-layer transforms from elyra-8dir (halo/head/scarf_cloak/torso/legs L/R split).
Shards: exactly 12 white 2D crystals, SEPARATE layer, rendered from transform data
(elyra_shard_forms.json) so runtime can assemble Dual Blades/Sword/Scythe/Ultimate.
Anti-flat: rim edge, AO gradient, contact shadow layer, emissive layer.
Honest limit: procedural rig motion, not hand-redrawn limbs per frame.
"""
import json, math, os, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

SRC = os.path.expanduser("~/workspace/your_files/elyra-8dir/rig_layers")
OUT = os.path.expanduser("~/workspace/your_files/elyra-ch1-final")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/elyra_ch1")
W, H, BASE = 256, 384, 368
DIRS = ["s","se","e","ne","n","nw","w","sw"]
FACE = {"s":(0,1),"se":(.707,.707),"e":(1,0),"ne":(.707,-.707),
        "n":(0,-1),"nw":(-.707,-.707),"w":(-1,0),"sw":(-.707,.707)}
# anim: (frames, fps, loop)
ANIMS = {
 "idle":(4,6,True), "walk":(4,8,True), "run":(4,12,True), "dash":(3,14,False),
 "hurt":(3,10,False), "talk":(4,6,True),
 "attack_dual":(4,14,False), "attack_sword":(4,11,False), "attack_scythe":(4,9,False),
 "ultimate":(6,10,False), "kneel":(3,6,False), "death":(4,6,False),
}

def layer(d, part):
    return Image.open(f"{SRC}/elyra_{d}_{part}.png").convert("RGBA")

def split_legs(img):
    l = Image.new("RGBA",(W,H)); r = Image.new("RGBA",(W,H))
    l.paste(img,(0,0)); r.paste(img,(0,0))
    # feathered vertical split at x=128 (12px blend) to avoid seam
    import numpy as np
    a = np.array(l).astype(float); b = np.array(r).astype(float)
    xs = np.arange(W)[None,:]
    wl = np.clip((140-xs)/24.0,0,1)[:,:,None]
    a[...,3:4] *= wl; b[...,3:4] *= (1-wl)
    return Image.fromarray(a.astype('uint8')), Image.fromarray(b.astype('uint8'))

def xform(img, dx=0, dy=0, rot=0, pivot=(128,368), squash=1.0, alpha=1.0):
    im = img
    if squash != 1.0:
        nh = max(1,int(H*squash))
        im2 = Image.new("RGBA",(W,H))
        resized = im.resize((W,nh), Image.LANCZOS)
        im2.paste(resized,(0,BASE-nh),resized); im = im2
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, center=pivot)
    if dx or dy:
        im2 = Image.new("RGBA",(W,H)); im2.paste(im,(int(round(dx)),int(round(dy))),im); im = im2
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v:int(v*alpha)); im.putalpha(a)
    return im

def params(anim, f, n, d):
    fx, fy = FACE[d]; t = f/max(1,n-1) if n>1 else 0; ph = 2*math.pi*f/n
    p = dict(bob=0,lean=0,squash=1,leg=0,cloak=0,head=0,flash=0,alpha=1,dx=0,shadow=1.0)
    if anim=="idle": p.update(bob=-2*math.sin(ph), cloak=2*math.sin(ph), head=1.5*math.sin(ph))
    elif anim=="walk": p.update(bob=-3*abs(math.sin(ph)), leg=4*math.sin(ph), cloak=-4*fx+2*math.sin(ph), lean=2*fx*math.sin(ph))
    elif anim=="run": p.update(bob=-6*abs(math.sin(ph)), leg=8*math.sin(ph), cloak=-10*fx, lean=7*fx, head=-3*fx, shadow=.9)
    elif anim=="dash": p.update(bob=-4, leg=6, cloak=-16*fx, lean=11*fx, dx=6*fx*t, squash=.96, shadow=.8)
    elif anim=="hurt": p.update(lean=-10*fx*(1-t*.5), dx=-8*fx*(1-t), bob=2*t, flash=[.35,.15,0][f], head=6*fx)
    elif anim=="talk": p.update(bob=-1.5*math.sin(ph), head=4*math.sin(ph), cloak=1.5*math.sin(ph))
    elif anim.startswith("attack"):
        ext=[0,.4,1,.55][f]
        p.update(lean=(3+8*ext)*fx, dx=5*ext*fx, bob=-3*ext, cloak=-8*ext*fx, leg=3*ext, head=-4*ext*fx)
    elif anim=="ultimate":
        rise=[0,-6,-16,-20,-14,-4][f]
        p.update(bob=rise, lean=-4*fx, cloak=6*math.sin(ph), head=-3, shadow=max(.45,1+rise/40))
    elif anim=="kneel": p.update(squash=1-.24*t, bob=4*t, lean=5*fx*t, head=8*t, shadow=1.1)
    elif anim=="death":
        side = 1 if fx>=0 else -1
        p.update(lean=side*50*t*t, squash=1-.1*t, alpha=1-.45*t, head=10*t*side, shadow=1+.3*t)
    return p

def body_frame(d, anim, f, n, cache):
    p = params(anim,f,n,d); fx,fy = FACE[d]
    cloak, legL, legR, torso, head, halo = cache[d]
    im = Image.new("RGBA",(W,H))
    parts = [
        xform(cloak, dx=p["cloak"], dy=p["bob"]*.6),
        xform(legL, dy=-max(0,p["leg"]), dx=-p["leg"]*.4*fx),
        xform(legR, dy=-max(0,-p["leg"]), dx=p["leg"]*.4*fx),
        xform(torso, dy=p["bob"]),
        xform(head, dy=p["bob"]*1.15, rot=p["head"], pivot=(128,100)),
        xform(halo, dy=p["bob"]*1.3-2*math.sin(2*math.pi*f/n), rot=p["head"]*.7, pivot=(128,55)),
    ]
    for part in parts: im.alpha_composite(part)
    if anim.startswith("attack") or anim=="dash":
        small=im.resize((int(W*.9),int(H*.9)),Image.LANCZOS)
        canvas=Image.new("RGBA",(W,H)); canvas.paste(small,((W-small.width)//2,BASE-small.height+16),small); im=canvas
    if p["squash"]!=1 or p["lean"] or p["dx"] or p["alpha"]<1:
        im = xform(im, dx=p["dx"]- (18 if anim=="death" else 0)*(1 if FACE[d][0]>=0 else -1), rot=-p["lean"], squash=p["squash"], alpha=p["alpha"])
    # AO: darken toward feet / under cloak hem
    import numpy as np
    a = np.array(im).astype(float)
    grad = np.linspace(1.0,0.78,H)[:,None,None]
    a[...,:3] *= grad
    im = Image.fromarray(np.clip(a,0,255).astype('uint8'))
    # rim light: inner edge, warm gold top / violet sides approximated single warm rim
    alpha = im.getchannel("A")
    eroded = alpha.filter(ImageFilter.MinFilter(5))
    import numpy as np
    edge = np.clip(np.array(alpha).astype(int)-np.array(eroded).astype(int),0,255).astype('uint8')
    rim = Image.new("RGBA",(W,H),(255,214,150,0))
    rim.putalpha(Image.fromarray((edge*.55).astype('uint8')))
    im.alpha_composite(rim)
    if p["flash"]:
        flash = Image.new("RGBA",(W,H),(255,60,70,0))
        flash.putalpha(alpha.point(lambda v:int(v*p["flash"])))
        im.alpha_composite(flash)
    return im, p

# ---------- shards: exactly 12 ----------
def shard_sprite(size=44):
    s=size; im=Image.new("RGBA",(s,s*2)); dr=ImageDraw.Draw(im)
    cx=s/2
    pts=[(cx,2),(s-4,s*.75),(cx,s*2-2),(4,s*.75)]
    dr.polygon(pts, fill=(248,250,255,255), outline=(150,160,190,255))
    dr.polygon([(cx,2),(s-4,s*.75),(cx,s*.95)], fill=(214,224,242,255))
    dr.polygon([(cx,s*.95),(s-4,s*.75),(cx,s*2-2)], fill=(196,208,232,255))
    dr.line([(cx,2),(cx,s*2-2)], fill=(255,255,255,255), width=2)
    return im

def orbit_pos(i,f,n,rx=100,ry=124,cy=192,spin=1):
    ang = 2*math.pi*i/12 + spin*2*math.pi*f/(n*3)
    return (128+rx*math.cos(ang), cy+ry*math.sin(ang), math.degrees(ang)+90, 0.75+0.35*abs(math.sin(ang)))

def form_pos(form,i,d,ext):
    fx,fy = FACE[d]; px,py = -fy,fx  # perpendicular
    cx,cy = 128,185
    if form=="dual":
        side = -1 if i<6 else 1; k=i%6; along=(k-2.5)/2.5
        x = cx + side*58*px + along*52*fx + side*18*fx
        y = cy + side*58*py + along*52*fy + side*18*fy - 10
        rot = math.degrees(math.atan2(fy,fx))+90
        return (x,y,rot,1.15-0.13*abs(k-2.5))
    if form=="sword":
        k=(i-5.5)/5.5
        x = cx + fx*(30+k*78) + px*k*10; y = cy-14 + fy*(30+k*78) + py*k*10
        rot = math.degrees(math.atan2(fy,fx))+90
        return (x,y,rot,1.25-0.45*abs(k))
    if form=="scythe":
        ang = math.radians(-82 + i*(164/11))
        base = math.atan2(fy,fx)
        x = cx + 102*math.cos(base+ang); y = cy-8 + 102*math.sin(base+ang)*.92
        return (x,y,math.degrees(base+ang)+90,1.1-0.35*abs(i-5.5)/5.5)
    raise ValueError(form)

def shard_transforms(anim,f,n,d):
    fx,fy=FACE[d]; t=f/max(1,n-1)
    out=[]
    for i in range(12):
        o = orbit_pos(i,f,n)
        if anim.startswith("attack"):
            form=anim.split("_")[1]; ext=[0,.45,1,.6][f]
            fp=form_pos(form,i,d,ext)
            # strike frame pushes form outward
            push = 26 if f==2 else 0
            fp=(fp[0]+fx*push, fp[1]+fy*push, fp[2], fp[3])
            dr=((fp[2]-o[2]+180)%360)-180; pos=(o[0]+(fp[0]-o[0])*ext,o[1]+(fp[1]-o[1])*ext,o[2]+dr*ext,o[3]+(fp[3]-o[3])*ext)
        elif anim=="ultimate":
            r=[70,88,108,118,108,92][f]; ang=2*math.pi*i/12+ f*.35
            pos=(128+r*math.cos(ang),178+r*math.sin(ang)*.95,math.degrees(ang)+90,1.15)
        elif anim=="dash":
            pos=(o[0]-fx*(30+8*(i%4)), o[1]-fy*24+ (i%3-1)*8, math.degrees(math.atan2(fy,fx))+90, .95)
        elif anim=="hurt":
            pos=(o[0]+(o[0]-128)*.35*(1-t*.6), o[1]+(o[1]-192)*.3*(1-t*.6), o[2]+30*(1-t), o[3])
        elif anim=="kneel":
            pos=orbit_pos(i,f,n,rx=72,ry=80,cy=250)
        elif anim=="death":
            pos=(34+i*17, 348-10*math.sin(i*1.7)*(1-t), 90+ (i%5-2)*18, .8)
            pos=(o[0]+(pos[0]-o[0])*t, o[1]+(pos[1]-o[1])*t, pos[2], pos[3])
        elif anim in ("walk","run"):
            pos=(o[0]-fx*(6 if anim=="walk" else 14), o[1]+3*math.sin(2*math.pi*f/n+i), o[2], o[3])
        else:
            pos=o
        out.append({"i":i,"x":round(pos[0],1),"y":round(pos[1],1),
                    "rot_deg":round(pos[2]%360,1),"scale":round(pos[3],2)})
    return out

def shard_frame(anim,f,n,d,base_shard,alpha=1.0):
    im=Image.new("RGBA",(W,H)); trs=shard_transforms(anim,f,n,d)
    # glow pass
    for tr in trs:
        s=max(8,int(19*tr["scale"])); sp=base_shard.resize((s,s*2),Image.LANCZOS)
        sp=sp.rotate(-tr["rot_deg"],resample=Image.BICUBIC,expand=True)
        im.alpha_composite(sp,(int(tr["x"]-sp.width/2),int(tr["y"]-sp.height/2)))
    glow=im.filter(ImageFilter.GaussianBlur(4))
    out=Image.new("RGBA",(W,H)); out.alpha_composite(glow); out.alpha_composite(im)
    if alpha<1:
        out.putalpha(out.getchannel("A").point(lambda v:int(v*alpha)))
    return out, trs

def emissive_of(body, shards):
    import numpy as np
    a=np.array(body).astype(int)
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    gold=(r>150)&(g>90)&(g<190)&(b<110)
    red=(r>140)&(g<90)&(b<110)
    mask=((gold|red)&(al>40)).astype('uint8')*255
    em=np.zeros_like(a,dtype='uint8'); em[...,:3]=a[...,:3]; em[...,3]=mask
    im=Image.fromarray(em).filter(ImageFilter.GaussianBlur(1.2))
    im.alpha_composite(shards)
    return im

def shadow_frame(p):
    im=Image.new("RGBA",(W,H)); dr=ImageDraw.Draw(im)
    s=p["shadow"]; rx,ry=62*s,15*s
    dr.ellipse([128-rx,BASE-ry,128+rx,BASE+ry],fill=(8,6,18,int(120*min(1,s))))
    return im.filter(ImageFilter.GaussianBlur(6))

def main():
    for sub in ["atlas","shards","emissive","shadow","rig_layers","frames_preview"]:
        os.makedirs(f"{OUT}/{sub}",exist_ok=True)
    cache={}
    for d in DIRS:
        legL,legR=split_legs(layer(d,"legs"))
        cache[d]=(layer(d,"scarf_cloak"),legL,legR,layer(d,"torso"),layer(d,"head"),layer(d,"halo"))
        for part in ["halo","head","scarf_cloak","torso","legs","shards"]:
            shutil.copy(f"{SRC}/elyra_{d}_{part}.png", f"{OUT}/rig_layers/elyra_{d}_{part}.png")
        legL.save(f"{OUT}/rig_layers/elyra_{d}_leg_l.png"); legR.save(f"{OUT}/rig_layers/elyra_{d}_leg_r.png")
    base_shard=shard_sprite(); base_shard.save(f"{OUT}/shards/crystal_shard_2d.png")
    manifest={"cell":[W,H],"baseline_y":BASE,"pivot_feet":[128,BASE],"dirs":DIRS,
              "anims":{k:{"frames":v[0],"fps":v[1],"loop":v[2]} for k,v in ANIMS.items()},
              "shard_count":12,"layers":["body","shards","emissive","shadow"],
              "atlas_layout":"per-action atlas: columns=frames, rows=8 dirs (s,se,e,ne,n,nw,w,sw)"}
    shard_data={}
    previews={}
    for anim,(n,fps,loop) in ANIMS.items():
        atlases={k:Image.new("RGBA",(W*n,H*8)) for k in ["body","shards","emissive","shadow"]}
        for ri,d in enumerate(DIRS):
            for f in range(n):
                body,p=body_frame(d,anim,f,n,cache)
                alpha = p["alpha"] if anim=="death" else 1.0
                sh,trs=shard_frame(anim,f,n,d,base_shard,alpha)
                shard_data[f"{anim}_{d}_{f}"]=trs
                atlases["body"].paste(body,(f*W,ri*H),body)
                atlases["shards"].paste(sh,(f*W,ri*H),sh)
                em=emissive_of(body,sh); atlases["emissive"].paste(em,(f*W,ri*H),em)
                sd=shadow_frame(p); atlases["shadow"].paste(sd,(f*W,ri*H),sd)
                if d=="se":
                    comp=Image.new("RGBA",(W,H),(24,20,38,255))
                    comp.alpha_composite(sd); comp.alpha_composite(body); comp.alpha_composite(sh)
                    previews.setdefault(anim,[]).append(comp)
        atlases["body"].save(f"{OUT}/atlas/elyra_{anim}_body.png", optimize=True)
        for k,sub in [("shards","shards"),("emissive","emissive"),("shadow","shadow")]:
            atlases[k].quantize(colors=128, method=Image.FASTOCTREE).save(f"{OUT}/{sub}/elyra_{anim}_{sub}.png", optimize=True)
        print(anim, atlases["body"].size)
    json.dump(manifest,open(f"{OUT}/manifest.json","w"),indent=1)
    json.dump(shard_data,open(f"{OUT}/elyra_shard_forms.json","w"),indent=1)
    # rig json
    rig={"character":"elyra","cell":[W,H],"baseline_y":BASE,"pivot_feet":[128,BASE],
         "dirs":DIRS,"layers_per_dir":["scarf_cloak(z0)","leg_l/leg_r(z10)","torso(z20)","head(z30)","halo(z35)","shards_separate(z40)"],
         "bones":["root","legs","torso","scarf_cloak","head","halo","shards_orbit"],
         "shards":{"count":12,"separate_layer":True,"forms":["orbit","dual","sword","scythe","ultimate_ring"],
                   "data":"elyra_shard_forms.json","sprite":"shards/crystal_shard_2d.png"},
         "notes":"Procedural rig-layer animation from elyra-8dir cutouts; leg L/R feather split. Painted-under joints/arm split still owed for large rotations."}
    json.dump(rig,open(f"{OUT}/elyra_rig.json","w"),indent=1)
    # SpriteFrames tres (body + shards), res paths for project copy
    def tres(kind, folder, suffix):
        ext=[]; subs=[]; anims=[]; idx=0
        for anim,(n,fps,loop) in ANIMS.items():
            idx+=1
            ext.append(f'[ext_resource type="Texture2D" path="res://assets/characters/elyra_ch1/{folder}/elyra_{anim}_{suffix}.png" id="{idx}"]')
            for ri,d in enumerate(DIRS):
                frames=[]
                for f in range(n):
                    sid=f"AT_{anim}_{d}_{f}"
                    subs.append(f'[sub_resource type="AtlasTexture" id="{sid}"]\natlas = ExtResource("{idx}")\nregion = Rect2({f*W}, {ri*H}, {W}, {H})\n')
                    frames.append('{"duration": 1.0, "texture": SubResource("%s")}'%sid)
                anims.append('{"frames": [%s], "loop": %s, "name": &"%s_%s", "speed": %s}'%(
                    ", ".join(frames), str(loop).lower(), anim, d, float(fps)))
        txt=f'[gd_resource type="SpriteFrames" load_steps={len(ext)+len(subs)+1} format=3]\n\n'+"\n".join(ext)+"\n\n"+"\n".join(subs)+'\n[resource]\nanimations = ['+", ".join(anims)+']\n'
        open(f"{OUT}/elyra_{kind}_spriteframes.tres","w").write(txt)
    tres("body","atlas","body"); tres("shards","shards","shards")
    # preview montage: SE all anims + 8dir idle
    rows=[]
    for anim,frames in previews.items():
        row=Image.new("RGBA",(W*len(frames),H),(24,20,38,255))
        for i,fr in enumerate(frames): row.paste(fr,(i*W,0))
        rows.append((anim,row))
    pw=max(r.width for _,r in rows); ph=sum(r.height for _,r in rows)
    sheet=Image.new("RGBA",(pw,ph),(24,20,38,255)); y=0
    for anim,row in rows: sheet.paste(row,(0,y)); y+=row.height
    sheet.thumbnail((1400,4200)); sheet.convert("RGB").save(f"{OUT}/elyra_ch1_preview.png")
    # gifs SE walk/run/attacks
    for anim in ["walk","run","attack_dual","attack_sword","attack_scythe","ultimate","idle"]:
        fr=[im.convert("RGB") for im in previews[anim]]
        fr[0].save(f"{OUT}/frames_preview/elyra_{anim}_se.gif",save_all=True,append_images=fr[1:],
                   duration=int(1000/ANIMS[anim][1]),loop=0)
    # copy to project (disjoint folder only)
    for sub in ["atlas","shards","emissive","shadow","rig_layers"]:
        dst=f"{PROJ}/{sub}"; os.makedirs(dst,exist_ok=True)
        for fn in os.listdir(f"{OUT}/{sub}"): shutil.copy(f"{OUT}/{sub}/{fn}",f"{dst}/{fn}")
    for fn in ["manifest.json","elyra_shard_forms.json","elyra_rig.json",
               "elyra_body_spriteframes.tres","elyra_shards_spriteframes.tres","elyra_ch1_preview.png"]:
        shutil.copy(f"{OUT}/{fn}",f"{PROJ}/{fn}")
    print("DONE frames total", sum(v[0] for v in ANIMS.values())*8)

if __name__=="__main__": main()
