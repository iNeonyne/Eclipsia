import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from PIL import Image, ImageDraw
import concept_character as cc

def sprite(tmp):
    img=Image.new("RGBA",(160,160),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rectangle([55,16,105,144],fill=(180,60,200,255))
    d.rectangle([70,30,90,50],fill=(240,220,200,255))
    p=tmp/"s.png"; img.save(p); return p

def test_anchor(tmp_path):
    spec=cc.anchor_sheet(3.7,tmp_path/"a.png",tmp_path/"a.json","elyra")
    assert spec["head_px"]>34 and "halo" in spec["zones_sprite_px"]
    assert Image.open(tmp_path/"a.png").size==(640,640)

def test_sprite_pass_fail(tmp_path):
    assert cc.sprite_check(sprite(tmp_path))["pass"]
    bad=Image.new("RGBA",(64,64),(255,0,0,128)); bad.save(tmp_path/"b.png")
    assert not cc.sprite_check(tmp_path/"b.png")["pass"]

def test_simplify_flags_dark(tmp_path):
    img=Image.new("RGBA",(200,400),(10,10,14,255)); img.save(tmp_path/"d.png")
    r=cc.simplify_check(tmp_path/"d.png"); assert not r["pass"] and r["dark_share"]>0.9

def test_variant_and_routes(tmp_path):
    made=cc.variant(sprite(tmp_path),tmp_path/"v",count=3); assert len(made)==3
    r=cc.compare_routes({"2d":{"identity":8,"consistency_8dir":5,"animation_ease":4,"variants":9,"normal_quality":5},
                         "3d":{"identity":4,"consistency_8dir":9,"animation_ease":8,"variants":7,"normal_quality":9}})
    assert r["recommended"] in ("2d","3d") and r["scores"]["2d"]>0
