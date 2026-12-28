#!/usr/bin/env python3
"""Ch1 map v2 walk-test diagram from authored data (WestMapLevel.cs via
Tools/validate_west_map.py parser/BFS model). Planning diagram, top-down,
NOT a Unity screenshot. PIL only."""
import math
from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path.home()/"workspace/Eclipsia"
src = (ROOT/"Tools/validate_west_map.py").read_text().split("poi_at =")[0]
src = src.replace('def check(cond, msg):\n    print(("PASS " if cond else "FAIL ") + msg)\n    if not cond:\n        FAIL.append(msg)', 'def check(cond,msg):\n    pass')
g = {'__file__': str(ROOT/'Tools'/'validate_west_map.py')}
exec(src, g)
props, pois, spawn, BLOCKED, BAND, STAIR = g['props'], g['pois'], g['spawn'], g['BLOCKED'], g['BAND'], g['STAIR_CELL']

def path(a, b, rem=False):
    blocked = BLOCKED[(True, rem)]; start = (round(a[0]), round(a[1])); goal = (round(b[0]), round(b[1]))
    prev = {start: None}; q = deque([start])
    while q:
        cx, cy = q.popleft()
        if (cx, cy) == goal: break
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (cx+dx, cy+dy)
            if n in prev or n in blocked or not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63): continue
            if BAND[n] > BAND[(cx,cy)] and not (STAIR[(cx,cy)] or STAIR[n]): continue
            prev[n] = (cx,cy); q.append(n)
    if goal not in prev: return []
    p=[]; n=goal
    while n: p.append(n); n=prev[n]
    return p[::-1]

S=11; W=H=128*S; img=Image.new('RGB',(W,H+100),(24,28,24)); d=ImageDraw.Draw(img)
def px(x,y): return ((x+64)*S,(64-y)*S)
blocked=BLOCKED[(True,True)]
for x in range(-63,64):
    for y in range(-63,64):
        c=(58,66,52) if (x,y) not in blocked else (30,30,34)
        if BAND[(x,y)]==1: c=(74,80,58) if (x,y) not in blocked else c
        if BAND[(x,y)]==2: c=(92,92,70) if (x,y) not in blocked else c
        a=px(x,y+1); d.rectangle([a,(a[0]+S,a[1]+S)],fill=c)
for p in props:  # water/corruption pools + houses
    if p['kind']=='pool':
        a=px(p['x'],p['y']+p['h']); b=px(p['x']+p['w'],p['y'])
        d.rectangle([a,b],fill=(70,110,160) if 'stream' in p['id'] or 'mill' in p['id'] else (110,60,150))
    if p['kind']=='house':
        a=px(p['x'],p['y']+p['h']); b=px(p['x']+p['w'],p['y']); d.rectangle([a,b],fill=(170,130,90),outline=(60,40,20))
SPINE=[((2,-3),(16,12),False),((16,12),(0,27),False),((0,27),(16,50),True),((16,50),(42,-30),True)]
BRANCH=[((16,12),(42,-30),False),((42,-30),(59,-31),False),((16,12),(44,30),False),((44,30),(43,15),False),
        ((52,35),(43,15),False),((2,-3),(-42,-30),False),((-42,-30),(42,-30),False),((-42,-30),(-55,-30),False),
        ((38,-6),(16,12),False),((6,-29),(6,-38),False),((-30,8),(-44,42),False),((44,30),(0,44),False)]
for a,b,r in BRANCH:
    pts=[px(x,y) for x,y in path(a,b,r)]
    if len(pts)>1: d.line(pts,fill=(60,200,190),width=4)
for a,b,r in SPINE:
    pts=[px(x,y) for x,y in path(a,b,r)]
    if len(pts)>1: d.line(pts,fill=(250,200,60),width=6)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); Fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
except: F=Fs=ImageFont.load_default()
for p in pois:
    a=px(p['x'],p['y']); d.ellipse([a[0]-7,a[1]-7,a[0]+7,a[1]+7],fill=(255,255,255),outline=(0,0,0))
    d.text((a[0]+10,a[1]-12),p['id'],font=Fs,fill=(255,255,240),stroke_width=3,stroke_fill=(0,0,0))
for c in [(13,7),(37,40),(39,40),(51,39)]:
    a=px(*c); d.ellipse([a[0]-9,a[1]-9,a[0]+9,a[1]+9],outline=(255,80,80),width=3)
d.rectangle([0,H,W,H+100],fill=(16,16,16))
d.text((16,H+8),'Eclipsia Ch1 map v2 WALK-TEST (authored data, top-down, north up)',font=F,fill=(255,255,255))
d.text((16,H+42),'gold=story spine  teal=optional branches  blue=stream/millrace (non-blocking)  violet=corruption  red rings=only dead-end cells',font=Fs,fill=(220,220,220))
d.text((16,H+66),'Planning diagram from WestMapLevel.cs BFS model — NOT a Unity screenshot / production art / device evidence.',font=Fs,fill=(180,180,180))
out=Path(__file__).parent/'ch1-map-v2-walktest.png'; img.save(out); print(out, img.size)
