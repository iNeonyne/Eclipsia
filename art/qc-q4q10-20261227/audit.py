#!/usr/bin/env python3
"""Independent QC recomputation Q4+Q10. Read-only vs live project."""
import json, os, re, struct, collections, math
ROOT=os.path.expanduser("~/workspace/Eclipsia/Assets")
def png_size(p):
    with open(p,'rb') as f:
        h=f.read(24)
    return struct.unpack('>II',h[16:24]) if h[:8]==b'\x89PNG\r\n\x1a\n' else None
def meta_android(p):
    """return (format,maxsize) for Android override or None"""
    try: t=open(p,errors='ignore').read()
    except: return None
    # platformSettings blocks: buildTarget: Android ... maxTextureSize / textureFormat
    m=re.search(r'buildTarget:\s*Android(.*?)(?=\n\s*- buildTarget:|\Z)',t,re.S)
    if not m: return None
    b=m.group(1)
    fmt=re.search(r'textureFormat:\s*(-?\d+)',b); mx=re.search(r'maxTextureSize:\s*(\d+)',b)
    over=re.search(r'overridden:\s*(\d+)',b)
    if over and over.group(1)=='0': return None
    return (int(fmt.group(1)) if fmt else None, int(mx.group(1)) if mx else None)
BPP={48:1.0,50:16/36,52:16/64}  # ASTC4,6,8 approx bytes/px (16B/block)
def imported(w,h,mx):
    if mx and max(w,h)>mx:
        s=mx/max(w,h); return round(w*s),round(h*s)
    return w,h
def resident_mib(w,h,fmt,mx):
    iw,ih=imported(w,h,mx)
    # ASTC block padding
    if fmt in (48,50,52):
        blk={48:4,50:6,52:8}[fmt]
        iw=math.ceil(iw/blk)*blk; ih=math.ceil(ih/blk)*blk
        return iw,ih,iw*ih*BPP[fmt]/1048576
    return iw,ih,iw*ih*4/1048576

allpng=[]; counts=collections.Counter(); rgba_total=0
for dp,_,fs in os.walk(ROOT):
    for f in fs:
        if f.lower().endswith('.png'):
            p=os.path.join(dp,f); sz=png_size(p)
            if not sz: continue
            allpng.append((p,sz)); rgba_total+=sz[0]*sz[1]*4
            a=meta_android(p+'.meta')
            counts[a]+=1
print(f"ALL_PNG count={len(allpng)} RGBA_MiB={rgba_total/1048576:.1f}")
for k,v in counts.most_common(): print("  meta",k,v)

prod=os.path.join(ROOT,"Resources/Production256")
rows=[]; tot_rgba=tot_eff=0; down=0
for f in sorted(os.listdir(prod)):
    if not f.endswith('.png'): continue
    p=os.path.join(prod,f); w,h=png_size(p); a=meta_android(p+'.meta')
    fmt,mx=a if a else (None,None)
    iw,ih,mib=resident_mib(w,h,fmt,mx)
    if (iw,ih)!=(w,h) and not (fmt in (48,50,52) and iw>=w and ih>=h): down+=1
    tot_rgba+=w*h*4/1048576; tot_eff+=mib
    rows.append(dict(file=f,w=w,h=h,fmt=fmt,max=mx,iw=iw,ih=ih,mib=round(mib,3),png_bytes=os.path.getsize(p)))
print(f"\nProduction256 sheets={len(rows)} RGBA_MiB={tot_rgba:.1f} effASTC_MiB={tot_eff:.1f} downscaled={down}")
for r in rows: print(" ",r)

# Cast sheets arithmetic (Q4)
print("\nQ4 arithmetic ASTC4 1B/px:")
cast={"Elyra":3072*6144,"Shards":3072*6144,"Nia":3584*6144,"Maren":3584*6144,"Alba":3584*6144}
for i in range(7): cast[f"enemy/boss{i}"]=4608*6144
fx=7*4608*6144
print(" cast_MiB",sum(cast.values())/1048576,"+FX", (sum(cast.values())+fx)/1048576)
print(" NPC split padding each: parts 3072x3072*2+3072x1536 =", (3072*3072*2+3072*1536)/1048576,"vs sheet",3584*6144/1048576)
print(" all19 split MiB", (sum(cast.values())+fx+3*1.5*1048576)/1048576)
print(" resident-now split Elyra+Shards+3NPCparts",18+18+3*22.5)
print(" capped quarter all19",481.5/4, " Q4 claimed ~119")
print(" per-encounter 3fam+FX ASTC4",3*27+3*27," 2fam",2*27+2*27," boss+FX",54)
print("\nQ10 budget arithmetic:")
print(" 18p ASTC4",18*4,"+RT32+trans16=",18*4+48,"target96 hard128")
print(" Elyra+Shards split ASTC4 MiB",36,"=2048eq pages",36/4," Q10 hero alloc 3p/12MiB")
print(" resident-now cast 103.5 vs Q10 texture subtotal72, vs total120, +RT/transient=",103.5+48)
print(" +3 enemy fam+FX(162) total cast=",103.5+162,"+RT/trans=",103.5+162+48)
print(" ASTC6 resident-now",103.5*16/36," +3famFX ASTC6",(103.5+162)*16/36)
print(" uncompressed resident-now",103.5*4)
print(" 3072 part ASTC4 MiB",3072*3072/1048576," 2048 page",4," cell512x768 ASTC4",512*768/1048576)
# ASTC results recompute from decoded PNGs
try:
    from PIL import Image
    import numpy as np
    base=os.path.expanduser("~/workspace/your_files/q10-perf-20261227/astc-trial")
    res=json.load(open(os.path.join(base,"results.json")))
    print("\nASTC recompute (src vs decoded):")
    for r in res:
        s=np.asarray(Image.open(os.path.join(base,r['sample']+"-src.png")).convert("RGBA")).astype(int)
        d=np.asarray(Image.open(os.path.join(base,f"{r['sample']}-{r['block']}-decoded.png")).convert("RGBA")).astype(int)
        if s.shape!=d.shape: print(r['sample'],r['block'],"SHAPE",s.shape,d.shape); continue
        diff=np.abs(s-d); mse=((s-d)**2).mean()
        psnr=None if mse==0 else 10*math.log10(255**2/mse)
        opaque=s[:,:,3]>10
        exact=(diff.max(axis=2)==0)
        leak=int(((s[:,:,3]==0)&(d[:,:,3]>0)).sum())
        print(f" {r['sample']} {r['block']} psnr={psnr and round(psnr,2)} claim={r['psnr_db']} mae={diff.mean():.3f}/{r['mean_abs_err']} max={diff.max()}/{r['max_err']} exactOpaque={100*exact[opaque].mean():.2f}/{r['pct_opaque_pixels_exact']} leak={leak}/{r['alpha_leak_px']}")
except Exception as e:
    print("ASTC recompute error",e)
# Trim potential: per-cell alpha bbox union area per cast sheet
try:
    from PIL import Image
    import numpy as np
    print("\nTrim potential (sum per-cell alpha>10 bbox area, ASTC4 MiB vs sheet):")
    for f in sorted(os.listdir(prod)):
        if not f.endswith('_256.png') or '_P' in f: continue
        im=Image.open(os.path.join(prod,f)); w,h=im.size
        if h!=6144: continue
        cols=w//512; a=np.asarray(im)[:,:,3]>10
        tot=0; occ=0
        for r in range(8):
            for c in range(cols):
                cell=a[r*768:(r+1)*768,c*512:(c+1)*512]; occ+=cell.sum()
                ys,xs=np.where(cell)
                if len(xs): tot+=(xs.max()-xs.min()+1)*(ys.max()-ys.min()+1)
        print(f" {f} {w}x{h} sheetMiB={w*h/1048576:.1f} trimMiB={tot/1048576:.2f} opaque%={100*occ/(w*h):.1f}")
except Exception as e:
    print("trim error",e)
json.dump(rows,open(os.path.expanduser("~/workspace/your_files/qc-q4q10-20261227/production256-audit.json"),"w"),indent=1)
