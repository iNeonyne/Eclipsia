#!/usr/bin/env python3
import json, pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw
spec=json.loads(pathlib.Path(__file__).with_name("icon-spec.json").read_text())
pal=[tuple(int(h[i:i+2],16) for i in (1,3,5)) for h in spec["master_palette"]]
def icon(path, colour, box=(12,12,116,116)):
    im=Image.new("RGBA",(128,128),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle(box,radius=16,fill=colour+(255,),outline=pal[0]+(255,),width=4); im.save(path)
with tempfile.TemporaryDirectory() as td:
    td=pathlib.Path(td); icon(td/"a.png",pal[5]); icon(td/"b.png",pal[8])
    r=subprocess.run([sys.executable,str(pathlib.Path(__file__).with_name("icon_consistency.py")),str(td)],capture_output=True,text=True)
    assert r.returncode==0, r.stdout
    icon(td/"c.png",(1,2,3))  # off-palette
    r=subprocess.run([sys.executable,str(pathlib.Path(__file__).with_name("icon_consistency.py")),str(td)],capture_output=True,text=True)
    assert r.returncode==1 and "off master palette" in r.stdout, r.stdout
print("PASS icon consistency tests 2/2")
