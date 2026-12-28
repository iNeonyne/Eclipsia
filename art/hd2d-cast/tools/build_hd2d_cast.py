#!/usr/bin/env python3
"""Eclipsia HD-2D lane C: NPC/enemy candidate pack builder.
Reuses existing ch1 cast/enemy art (no new identity invention):
standardises to one big cell, shared palette, chunky pixel grid,
foot registration, townsfolk cloth variants, rig-ready band layers,
procedural idle/walk TEST strips, enemy emissive. Candidate only.
"""
import colorsys, csv, hashlib, json, os
from PIL import Image, ImageDraw, ImageFont

SRC = "/home/hatch/workspace/your_files/ch1-assets/cast_enemies_vfx_ui"
OUT = "/home/hatch/workspace/your_files/hd2d-cast"
CELL_W, CELL_H, FOOT_Y, PIXEL = 768, 1024, 960, 4  # texel = 4 stored px

# id, source rel, kind, sprite height px in cell, world height m (proposal), role
CAST = [
 ("nia","cast/char_nia.png","named_npc",720,1.85,"named: braid, red dress/apron"),
 ("maren","cast/char_maren.png","named_npc",800,2.10,"named: healer, staff, green scarf"),
 ("alba","cast/char_alba.png","named_npc",740,1.95,"named: elder, bread+basket"),
 ("millow_repairer","cast/char_millow_repairer.png","npc",760,1.95,"artisan, tools/apron"),
 ("ford_trader","cast/char_ford_trader.png","npc",800,2.05,"traveller, pack+scales"),
 ("villager_woman","cast/char_villager_woman.png","townsfolk",780,2.00,"basket, blue-grey dress"),
 ("villager_man","cast/char_villager_man.png","townsfolk",800,2.05,"bucket+hammer, vest"),
 ("villager_child","cast/char_villager_child.png","townsfolk",480,1.25,"child, teal shirt"),
 ("enemy_swarm_husk","enemies/enemy_swarm_husk.png","enemy",460,1.20,"quadruped husk, purple crystals"),
 ("enemy_remnant_soldier","enemies/enemy_remnant_soldier.png","enemy",800,2.10,"rusted knight, sword+round shield"),
 ("enemy_rusher","enemies/enemy_rusher.png","enemy",560,1.45,"low lunging husk, red claws"),
 ("enemy_shield_remnant","enemies/enemy_shield_remnant.png","enemy",820,2.15,"tower shield, purple cracks"),
 ("enemy_caster","enemies/enemy_caster.png","enemy",780,2.05,"hooded robe, floating shards"),
 ("enemy_bruiser","enemies/enemy_bruiser.png","enemy",780,2.25,"hulking crystal fists"),
 ("boss_corrupted_remnant","enemies/boss_corrupted_remnant.png","boss",744,2.45,"boss phase 100, banner cloak"),
 ("boss_corrupted_remnant_phase66","enemies/boss_corrupted_remnant_phase66.png","boss",744,2.45,"boss phase 66, chest core lit"),
 ("boss_corrupted_remnant_phase33","enemies/boss_corrupted_remnant_phase33.png","boss",744,2.45,"boss phase 33, corruption spread"),
]
# variant id, base id, mode, target hue deg, note. Modes select cloth pixels
# only (greenish / blue-grey / spatial brown below head, skin excluded).
VARIANTS = [
 ("townsfolk_woman_b","villager_woman","greenish",5,"dress sage -> rust red"),
 ("townsfolk_woman_c","villager_woman","greenish",215,"dress sage -> slate blue"),
 ("townsfolk_man_b","villager_man","spatial_brown",175,"vest/trousers brown -> teal"),
 ("townsfolk_man_c","villager_man","spatial_brown",285,"vest/trousers brown -> plum"),
 ("townsfolk_child_b","villager_child","greenish",45,"shirt sage -> mustard"),
 ("townsfolk_child_c","villager_child","greenish",355,"shirt sage -> brick red"),
 ("townsfolk_traveller_b","ford_trader","greenish",225,"cloak green -> navy"),
 ("townsfolk_artisan_b","millow_repairer","bluegrey",15,"apron blue-grey -> russet"),
]

def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()

def load_cropped(rel):
    im = Image.open(os.path.join(SRC, rel)).convert("RGBA")
    return im.crop(im.getchannel("A").getbbox())

def shared_palette(crops, n=160):
    # Equal opaque-pixel sample per character (enemies' browns must not
    # starve NPC cloth colours) -> median-cut shared palette.
    import random
    rng = random.Random(7); samples = []
    for im in crops:
        px = [p[:3] for p in im.getdata() if p[3] > 128]
        samples += rng.sample(px, min(6000, len(px)))
    strip = Image.new("RGB",(len(samples),1)); strip.putdata(samples)
    q = strip.quantize(colors=n, method=Image.MEDIANCUT)
    pal = q.getpalette()[:n*3]
    return [tuple(pal[i:i+3]) for i in range(0,n*3,3)], q

def pixelize(crop, target_h, palette_img):
    """Down to native pixel grid (target_h/PIXEL), palette-lock, nearest up."""
    scale = target_h / crop.height
    w = max(1, round(crop.width*scale/PIXEL)); h = round(target_h/PIXEL)
    if w*PIXEL > CELL_W-32:  # keep inside cell, preserve aspect
        w = (CELL_W-32)//PIXEL; h = round(w*crop.height/crop.width)
    small = crop.resize((w,h), Image.LANCZOS)
    a = small.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    rgb = Image.new("RGB",(w,h),(0,0,0)); rgb.paste(small,(0,0),small)
    q = rgb.quantize(palette=palette_img, dither=Image.NONE).convert("RGB")
    small = q.convert("RGBA"); small.putalpha(a)
    return small.resize((w*PIXEL,h*PIXEL), Image.NEAREST)

def place(sprite):
    cell = Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
    cell.alpha_composite(sprite, ((CELL_W-sprite.width)//2, FOOT_Y-sprite.height))
    return cell

def recolor(cell, mode, target_deg):
    """Recolour cloth pixels only; operate per unique colour (palette-locked
    input => <=160 colours) with a spatial mask for brown garments."""
    bb = cell.getchannel("A").getbbox(); top,bot = bb[1],bb[3]
    head_end = top + int((bot-top)*0.30); boot_start = top + int((bot-top)*0.88)
    out = cell.copy(); px, op = cell.load(), out.load()
    cache = {}
    def mapped(rgb, y, x=9999):
        key = (rgb, y >= head_end, y >= boot_start, x < bb[0]+(bb[2]-bb[0])*0.16)
        if key in cache: return cache[key]
        r,g,b = rgb; h,sv,v = colorsys.rgb_to_hsv(r/255,g/255,b/255)
        skin = v > 0.55 and (r-b) > 55
        if mode == "greenish":
            sel = g >= r-4 and g >= b-14 and sv < 0.42 and 0.12 < v < 0.75 and not skin
        elif mode == "bluegrey":  # grey apron cloth, warm or cool
            sel = sv < 0.26 and 0.18 < v < 0.55 and y >= head_end and not skin
        else:  # spatial_brown
            sel = (10 <= h*360 <= 50 and sv > 0.22 and v < 0.62
                   and head_end <= y < boot_start and not skin and x >= bb[0]+(bb[2]-bb[0])*0.16)
        if sel:
            nr,ng,nb = colorsys.hsv_to_rgb(target_deg/360, min(0.58, sv+0.34), v)
            res = (round(nr*255),round(ng*255),round(nb*255))
        else:
            res = rgb
        cache[key] = res; return res
    for y in range(cell.height):
        for x in range(cell.width):
            r,g,b,a = px[x,y]
            if a: op[x,y] = mapped((r,g,b), y, x) + (a,)
    return out

def emissive(cell):
    """Enemies/boss: keep saturated purple + bright gold core pixels only."""
    out = Image.new("RGBA", cell.size, (0,0,0,0)); px,op = cell.load(),out.load()
    cache = {}
    for y in range(cell.height):
        for x in range(cell.width):
            r,g,b,a = px[x,y]
            if a==0: continue
            if (r,g,b) not in cache:
                h,sv,v = colorsys.rgb_to_hsv(r/255,g/255,b/255)
                cache[(r,g,b)] = ((255 <= h*360 <= 310 and sv > 0.35 and v > 0.18)
                                  or (35 <= h*360 <= 60 and sv > 0.45 and v > 0.55))
            if cache[(r,g,b)]: op[x,y] = (r,g,b,255)
    return out

def layers(cell, cid):
    """Rig-ready horizontal bands (head/torso/legs) with overlap, same cell
    coords so stacking at 0,0 reproduces the sprite; pivots in manifest."""
    bb = cell.getchannel("A").getbbox(); top,bot = bb[1],bb[3]; H = bot-top
    bands = {"head":(top, top+int(H*0.34)), "torso":(top+int(H*0.28), top+int(H*0.66)),
             "legs":(top+int(H*0.60), bot)}
    paths = {}
    for name,(y0,y1) in bands.items():
        lay = Image.new("RGBA", cell.size, (0,0,0,0))
        lay.paste(cell.crop((0,y0,CELL_W,y1)), (0,y0))
        p = f"layers/{cid}_{name}.png"; lay.save(os.path.join(OUT,p)); paths[name]=p
    return paths, {k:{"y0":v[0],"y1":v[1]} for k,v in bands.items()}

def strip(cell, kind):
    """4-frame TEST strip, half-size cells. Idle: breath bob+squash anchored
    at foot. Walk: bob + top-lean shear (foot anchored). Procedural staging
    motion only - NOT authored walk/idle art."""
    frames = []
    bb = cell.getchannel("A").getbbox()
    for i in range(4):
        f = Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
        if kind == "idle":
            dy = [0,-4,-8,-4][i]
            f.alpha_composite(cell,(0,dy))
        else:
            dy = [0,-10,0,-10][i]; lean = [-10,0,10,0][i]
            # shear: x' = x + lean*(FOOT_Y-y)/FOOT_Y  (foot stays, top sways)
            sheared = cell.transform(cell.size, Image.AFFINE,
                (1, -lean/FOOT_Y, lean, 0, 1, 0), resample=Image.NEAREST)
            f.alpha_composite(sheared,(0,dy))
        frames.append(f.resize((CELL_W//2,CELL_H//2), Image.NEAREST))
    s = Image.new("RGBA",(CELL_W//2*4, CELL_H//2),(0,0,0,0))
    for i,fr in enumerate(frames): s.alpha_composite(fr,(i*CELL_W//2,0))
    return s

def main():
    crops = {cid: load_cropped(rel) for cid,rel,_,_,_,_ in CAST}
    palette, palette_img = shared_palette(list(crops.values()))
    # palette swatch sheet + json
    sw = Image.new("RGB",(16*32,6*32))
    for i,c in enumerate(palette):
        ImageDraw.Draw(sw).rectangle([(i%16)*32,(i//16)*32,(i%16)*32+31,(i//16)*32+31],fill=c)
    sw.save(os.path.join(OUT,"palette.png"))
    json.dump({"colors":len(palette),"hex":["#%02x%02x%02x"%c for c in palette]},
              open(os.path.join(OUT,"palette.json"),"w"),indent=1)

    rows, cells = [], {}
    for cid,rel,kind,th,world_h,role in CAST:
        cell = place(pixelize(crops[cid], th, palette_img)); cells[cid]=cell
        p = f"sprites/{cid}_s.png"; cell.save(os.path.join(OUT,p))
        lay, bands = layers(cell, cid)
        for kind2 in ("idle","walk"):
            strip(cell,kind2).save(os.path.join(OUT,f"strips/{cid}_{kind2}_test.png"))
        em = None
        if kind in ("enemy","boss"):
            em = f"emissive/{cid}_emissive.png"
            emissive(cell).save(os.path.join(OUT,em))
        bb = cell.getchannel("A").getbbox()
        rows.append(dict(id=cid,kind=kind,role=role,file=p,source=rel,
            source_sha256=sha(os.path.join(SRC,rel)),sha256=sha(os.path.join(OUT,p)),
            cell=[CELL_W,CELL_H],foot_y=FOOT_Y,bbox=list(bb),
            sprite_h_px=bb[3]-bb[1],world_h_m_proposal=world_h,
            sprite3d_pixel_size=round(world_h/(bb[3]-bb[1]),6),
            direction="S (authored 3/4 front, existing art); N/E/W NOT RUN",
            layers=lay,layer_bands=bands,emissive=em,
            strips=[f"strips/{cid}_idle_test.png",f"strips/{cid}_walk_test.png"],
            status="candidate"))
    base = {r["id"]:r for r in rows}
    for vid,bid,mode,target,note in VARIANTS:
        cell = recolor(cells[bid], mode, target); cells[vid]=cell
        p = f"variants/{vid}_s.png"; cell.save(os.path.join(OUT,p))
        for kind2 in ("idle","walk"):
            strip(cell,kind2).save(os.path.join(OUT,f"strips/{vid}_{kind2}_test.png"))
        b = base[bid]; bb = cell.getchannel("A").getbbox()
        rows.append(dict(id=vid,kind="townsfolk_variant",role=note,file=p,
            source=f"variant of {bid} (cloth recolor mode={mode} target_hue={target})",
            source_sha256=b["source_sha256"],sha256=sha(os.path.join(OUT,p)),
            cell=[CELL_W,CELL_H],foot_y=FOOT_Y,bbox=list(bb),
            sprite_h_px=bb[3]-bb[1],world_h_m_proposal=b["world_h_m_proposal"],
            sprite3d_pixel_size=b["sprite3d_pixel_size"],
            direction="S (authored 3/4 front, existing art); N/E/W NOT RUN",
            layers=None,layer_bands=None,emissive=None,
            strips=[f"strips/{vid}_idle_test.png",f"strips/{vid}_walk_test.png"],
            status="candidate"))

    manifest = dict(pack="hd2d-cast lane C candidate v1",cell=[CELL_W,CELL_H],
        foot_y=FOOT_Y,pixel_texel_px=PIXEL,palette_colors=len(palette),
        direction_proposal="NPC/enemy 4-dir (S authored now; N/E/W to author, "
          "E/W mirror-flip only as travel flip, never labelled authored). "
          "MC stays 8-dir (lane A). Boss 4-dir + phase poses already have S.",
        entries=rows)
    json.dump(manifest, open(os.path.join(OUT,"manifest.json"),"w"), indent=1)
    with open(os.path.join(OUT,"manifest.csv"),"w",newline="") as fh:
        w = csv.writer(fh); w.writerow(["id","kind","file","sprite_h_px","world_h_m","pixel_size","status"])
        for r in rows: w.writerow([r["id"],r["kind"],r["file"],r["sprite_h_px"],
                                   r["world_h_m_proposal"],r["sprite3d_pixel_size"],r["status"]])
    contact(cells, rows)
    print(f"entries={len(rows)} palette={len(palette)}")

def contact(cells, rows):
    order = [r["id"] for r in rows]
    cols, cw, ch = 5, 300, 430
    rows_n = (len(order)+cols-1)//cols
    sheet = Image.new("RGB",(cols*cw, rows_n*ch),(24,24,34))
    d = ImageDraw.Draw(sheet)
    try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
    except Exception: font = ImageFont.load_default()
    for i,cid in enumerate(order):
        x,y = (i%cols)*cw,(i//cols)*ch
        if i % 2 == 0: d.rectangle([x,y,x+cw-1,y+ch-1],fill=(235,232,224))  # light/dark alternate
        im = cells[cid].copy(); im.thumbnail((cw-16,ch-46))
        sheet.paste(im,(x+(cw-im.width)//2, y+ch-40-im.height), im)
        d.rectangle([x,y+ch-38,x+cw-1,y+ch-1],fill=(16,16,24))
        d.text((x+8,y+ch-30),cid.replace("boss_corrupted_remnant_phase","boss_phase"),fill=(255,240,200),font=font)
    sheet.save(os.path.join(OUT,"contact_sheet.png"))
    print("contact",sheet.size)

if __name__ == "__main__":
    main()
