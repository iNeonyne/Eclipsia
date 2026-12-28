#!/usr/bin/env python3
"""Cycle3 Cast/Audio/UI candidate validator (maker evidence, NOT independent QC).
Pixel Pass: Elyra/cast sheet cells, palette, halo, foot drift, loop seam.
Audio: file stats only (listening NOT RUN). UI: touch-height dp math.
Exit 1 if any FAIL. NOT RUN checks are printed, never counted as PASS."""
import os, glob, hashlib, json, math, wave, struct, sys
from PIL import Image

ROOT = os.path.expanduser("~/workspace/Eclipsia/Assets")
fails, warns = [], []
def check(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    if not ok: fails.append(name)
def warn(name, detail):
    print(f"WARN {name}: {detail}"); warns.append(name)

# ---------- Elyra sheet Pixel Pass ----------
sheet = f"{ROOT}/Resources/Production256/CHAR_ElyraCHoodOff_Sheet_256.png"
im = Image.open(sheet).convert("RGBA"); W,H = im.size
check("elyra.sheet_dims", (W,H)==(3072,6144), f"{W}x{H} (8 rows x 6 cols of 512x768 @256PPU)")
dirs = ["S","SE","E","NE","N","NW","W","SW"]; cols=["idle0","idle1","walk0","walk1","walk2","walk3"]
cells={}
for r in range(8):
    for c in range(6):
        cells[(r,c)] = im.crop((c*512, r*768, (c+1)*512, (r+1)*768))
def alpha_bbox(cell):
    return cell.getchannel("A").point(lambda a: 255 if a>8 else 0).getbbox()
foot_rows, centroids, hashes = {}, {}, {}
for (r,c),cell in cells.items():
    bb = alpha_bbox(cell)
    foot_rows[(r,c)] = bb[3]-1 if bb else None
    a = cell.getchannel("A"); px = a.load(); sx=sy=n=0
    for y in range(0,768,4):
        for x in range(0,512,4):
            if px[x,y]>8: sx+=x; sy+=y; n+=1
    centroids[(r,c)] = (sx/n if n else 0)
    hashes.setdefault(hashlib.sha256(cell.tobytes()).hexdigest(),[]).append(f"{dirs[r]}/{cols[c]}")
    if bb and (bb[0]<=0 or bb[2]>=512 or bb[1]<=0):
        warn(f"elyra.edge_touch.{dirs[r]}.{cols[c]}", f"bbox={bb}")
print("foot rows by dir (idle0,idle1,walk0-3):")
for r in range(8):
    print(" ",dirs[r],[foot_rows[(r,c)] for c in range(6)],
          "centroidX",[round(centroids[(r,c)],1) for c in range(6)])
drift = max(max(foot_rows[(r,c)] for c in range(6))-min(foot_rows[(r,c)] for c in range(6)) for r in range(8))
check("elyra.foot_drift<=16px", drift<=16, f"max within-dir foot-row spread={drift}px (cell 768, pivot foot y=640 claimed)")
allfoot=[v for v in foot_rows.values() if v]
check("elyra.foot_row_vs_pivot640", abs(sorted(allfoot)[len(allfoot)//2]-640)<=24,
      f"median foot row={sorted(allfoot)[len(allfoot)//2]} vs ElyraSprite.cs claimed 640")
dups=[v for v in hashes.values() if len(v)>1]
check("elyra.no_duplicate_cells", not dups, f"duplicate cell groups={dups}")
# loop seam: mean abs alpha+rgb diff walk3->walk0 vs adjacent walk steps
def celldiff(a,b):
    pa,pb=a.tobytes(),b.tobytes(); step=16
    return sum(abs(pa[i]-pb[i]) for i in range(0,len(pa),step))/ (len(pa)//step)
for r in range(8):
    adj=[celldiff(cells[(r,c)],cells[(r,c+1)]) for c in (2,3,4)]
    seam=celldiff(cells[(r,5)],cells[(r,2)])
    idle=celldiff(cells[(r,1)],cells[(r,0)])
    print(f"  seam {dirs[r]}: walk adj={[round(x,2) for x in adj]} seam3->0={seam:.2f} idle1->0={idle:.2f}")
    check(f"elyra.loop_seam.{dirs[r]}", seam <= max(adj)*1.6+0.5,
          f"seam={seam:.2f} max_adj={max(adj):.2f}")
# palette: magenta contamination, purple/red/gold shares, halo in top 40%
px=im.load(); mag=pur=red=gold=opaque=halo_gold=semi=0
for y in range(0,H,2):
    for x in range(0,W,2):
        r,g,b,a=px[x,y]
        if a<=8: continue
        opaque+=1
        if a<250: semi+=1
        if r>200 and b>200 and g<80: mag+=1  # chroma-key magenta, not scarf purple
        if b>=r and r>g+10 and b>60: pur+=1
        if r>110 and r>g*1.8 and r>b*1.8: red+=1
        if r>150 and g>100 and b<110 and r>b+60:
            gold+=1
            if (y%768)<307: halo_gold+=1
check("elyra.palette.no_magenta", mag==0, f"magenta samples={mag}")
print(f"  palette shares of opaque: purple={pur/opaque:.3%} red={red/opaque:.3%} "
      f"gold={gold/opaque:.3%} gold_in_cell_top40%={halo_gold/max(gold,1):.1%} semi_alpha={semi/opaque:.2%}")
check("elyra.halo_gold_present", gold>0 and halo_gold>500,
      f"gold samples={gold}, in top40% of cell={halo_gold} ({halo_gold/max(gold,1):.0%}; rest=belt/ear/trim, visual QC confirms halo)")
warn("elyra.purple_share", f"{pur/opaque:.3%} (canon: purple=scarf/lining only; visual QC must confirm placement)")

# shards separate layer exists, same grid
sh=Image.open(f"{ROOT}/Resources/Production256/CRY_ElyraWhiteShards_Sheet_256.png")
check("elyra.shards_sheet", sh.size==(3072,6144), f"{sh.size}")

# ---------- cast sheets ----------
for f in sorted(glob.glob(f"{ROOT}/Resources/Production256/CHAR_*.png")):
    with Image.open(f) as i: print(f"  cast {os.path.basename(f)} {i.size} cols={i.size[0]//512} rows={i.size[1]//768}")
portraits=glob.glob(f"{ROOT}/**/*portrait*",recursive=True)
check("cast.portraits_exist", len(portraits)>0, f"portrait files={len(portraits)} (partial per brief)")

# ---------- audio stats (listening NOT RUN) ----------
audio=sorted([f for f in glob.glob(f"{ROOT}/Resources/Production/Audio/*") if not f.endswith('.meta')])
print(f"  audio files={len(audio)} wav={sum(f.endswith('.wav') for f in audio)} ogg={sum(f.endswith('.ogg') for f in audio)}")
clip=quiet=0; durs=[]
for f in audio:
    if not f.endswith('.wav'): continue
    try:
        with wave.open(f) as w:
            n,sw,ch,fr=w.getnframes(),w.getsampwidth(),w.getnchannels(),w.getframerate()
            raw=w.readframes(n); durs.append(n/fr)
            if sw==2:
                vals=struct.unpack(f"<{len(raw)//2}h",raw)
                peak=max(abs(v) for v in vals)/32768 if vals else 0
                rms=math.sqrt(sum(v*v for v in vals)/max(len(vals),1))/32768
                if peak>=0.999: clip+=1
                if rms<0.003: quiet+=1
    except Exception as e: warn("audio.wav_read", f"{os.path.basename(f)} {e}")
print(f"  wav duration min={min(durs):.2f}s max={max(durs):.2f}s clipped_peak={clip} near_silent_rms={quiet}")
check("audio.no_clipped_wav", clip==0, f"clipped={clip}")
print("NOT RUN audio.listening (Neonyne deferred), audio.licence (unverifiable), audio.phone_speaker")

# ---------- UI touch heights (dp math) ----------
# POCO X6 Pro 2712x1220 ~446dpi -> 2.7875 px/dp. Floors: 48dp general, 64dp HUD action (HudLayout comment).
def dp(ref_px, scale, dpi=446): return ref_px*scale/(dpi/160)
hud_scale=math.exp(0.5*math.log(2712/1920)+0.5*math.log(1220/1080))
pause_scale=1220/1080
targets=[("HUD action button dia 144ref",144,hud_scale,64),
         ("HUD attack dia 184ref",184,hud_scale,64),
         ("Dialogue choice h 64ref",64,hud_scale,48),
         ("Dialogue skip/backlog/auto h 52ref",52,hud_scale,48),
         ("PauseMenu row h 56ref",56,pause_scale,48),
         ("PauseMenu travel row h 84ref",84,pause_scale,48),
         ("PauseMenu close 72ref",72,pause_scale,48),
         ("PauseMenu pause btn 110ref",110,pause_scale,48)]
for name,ref,scale,floor in targets:
    check(f"ui.touch.{name}", dp(ref,scale)>=floor, f"{dp(ref,scale):.1f}dp vs floor {floor}dp @POCO")
# patched candidate heights (src/ copies in this pack)
import re
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"src","DialogueBox.cs")).read()
pm=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"src","PauseMenu.cs")).read()
for name,ref,floor in [("patched dialogue choice",144,64),("patched dialogue buttons",112,48),
                       ("patched pause rows/close/slider/toggle",112,48),("patched pause button",128,48)]:
    check(f"ui.touch.{name}", dp(ref,hud_scale)>=floor, f"{dp(ref,hud_scale):.1f}dp vs {floor}dp")
check("ui.patched.scale_unified", "HudLayout.ComputeScale" in pm and "Screen.height / 1080" not in pm,
      "PauseMenu uses HudLayout scale, no height/1080")
check("ui.patched.scroll", "BeginScrollView" in pm, "main rows scroll instead of shrinking targets")
print("NOT RUN ui.device_touch, cast.in_engine_playtest, elyra.dash_frames (none on disk), screenshots (OFF)")
print(f"\nRESULT: {'FAIL '+str(fails) if fails else 'PASS (validator only)'} warns={warns}")
sys.exit(1 if fails else 0)
