#!/usr/bin/env python3
"""Generate Blazium SpriteFrames .tres (body + shards) from elyra_manifest.json.
AtlasTexture regions over the per-action sheets. Anim names: <action>_<dir>."""
import json, os
WS=os.path.expanduser("~/workspace")
OUT=f"{WS}/your_files/ch1-assets/elyra"; PROJ=f"{WS}/Eclipsia-Godot/assets/characters/elyra"
man=json.load(open(f"{OUT}/elyra_manifest.json"))
CW,CH=man["cell"]; DIRS=man["directions"]

def make(layer, fname):
    # layer: 'body' -> elyra_<action>.png ; 'shards' -> elyra_shards_<action>.png
    ext=[]; sub=[]; anims=[]; eid=0; sid=0
    tex_id={}
    for action in man["actions"]:
        fn = f"elyra_{action}.png" if layer=="body" else f"elyra_shards_{action}.png"
        eid+=1; tex_id[action]=f"{eid}_tex"
        ext.append(f'[ext_resource type="Texture2D" path="res://assets/characters/elyra/{fn}" id="{eid}_tex"]')
    for action,info in man["actions"].items():
        for di,d in enumerate(DIRS):
            frames=[]
            for fi in range(info["frames"]):
                sid+=1; rid=f"AtlasTexture_{sid}"
                sub.append(f'[sub_resource type="AtlasTexture" id="{rid}"]\n'
                           f'atlas = ExtResource("{tex_id[action]}")\n'
                           f'region = Rect2({fi*CW}, {di*CH}, {CW}, {CH})\n')
                frames.append('{\n"duration": 1.0,\n"texture": SubResource("%s")\n}'%rid)
            loop = "true" if action in ("idle","walk","run") else "false"
            anims.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_%s",\n"speed": %s\n}'
                         % (", ".join(frames), loop, action, d.lower(), float(info["fps"])))
    body = (f'[gd_resource type="SpriteFrames" load_steps={eid+sid+1} format=3]\n\n'
            + "\n".join(ext) + "\n\n" + "\n".join(sub)
            + '\n[resource]\nanimations = [' + ", ".join(anims) + ']\n')
    for dest in (OUT, PROJ):
        open(f"{dest}/{fname}","w").write(body)
    print(fname, "anims", len(anims), "regions", sid)

make("body","elyra_spriteframes.tres")
make("shards","elyra_shards_spriteframes.tres")
