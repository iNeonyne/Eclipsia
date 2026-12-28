#!/usr/bin/env python3
"""House3 v2: base model + sculpt detail parts to match pic."""
import math, random
random.seed(7)
src=open('/home/hatch/workspace/your_files/house3-3d/make_house3.py').read()
src=src.split("open('/home/hatch")[0]
src=src.replace('mat("{mat}"','mat("{mat}_{n}"')  # unique mats: repeated names merge/lose parts
exec(src)  # defines part/box/cyl/sph, colors, builds base parts, n

BRIGHT=(0.98,0.78,0.32); MID=(0.90,0.64,0.24); DARKT=(0.55,0.42,0.20)
TEALD=(0.16,0.42,0.45)
# stepped thatch layers on main slopes (rows protruding like pic bands)
ang=math.degrees(math.atan2(2.45,1.95))
for i,t in enumerate([0.12,0.30,0.48,0.66,0.84]):
    z=2.15+2.45*t
    box(0.55,4.38,0.10,-2.85+1.95*t,0,z+0.03,"thatch_layer",BRIGHT if i%2 else MID,rot=(0,-ang,0))
    box(0.55,4.38,0.10,1.05-1.95*t,0,z+0.03,"thatch_layer_r",TEALD if i%2 else DARKT,rot=(0,ang,0))
# annex thatch layers
ang2=math.degrees(math.atan2(1.65,1.3))
for i,t in enumerate([0.15,0.4,0.65,0.88]):
    z=1.55+1.65*t
    box(0.45,3.48,0.09,0.45+1.3*t,-0.15,z+0.03,"thatch_layer_a",BRIGHT if i%2 else MID,rot=(0,-ang2,0))
    box(0.45,3.48,0.09,3.05-1.3*t,-0.15,z+0.03,"thatch_layer_ar",TEALD,rot=(0,ang2,0))
# ridge rolls
cyl(0.16,4.45,-0.9,0,4.66,"thatch_ridge_roll",MID,rot=(90,0,0),segs=12)
cyl(0.13,3.55,1.75,-0.15,3.26,"thatch_ridge_a",MID,rot=(90,0,0),segs=12)
# eave fringe rows front
for x in [i*0.28-2.7 for i in range(14)]:
    box(0.2,0.12,0.28,x,-2.18,2.02,"thatch_fringe",MID)
for x in [0.6+i*0.28 for i in range(9)]:
    box(0.2,0.12,0.24,x,-1.88,1.42,"thatch_fringe_a",MID)
# gable timber diagonals + king post
box(0.14,0.1,1.1,-0.9,-2.24,3.8,"timber_king",TIMBER)
for s in (-1,1):
    box(0.13,0.1,1.15,-0.9+s*0.55,-2.24,3.55,"timber_diag",TIMBER,rot=(0,s*42,0))
    box(0.13,0.1,0.8,-2.15 if s<0 else 0.35,-1.86,1.95,"timber_brace",TIMBER,rot=(0,s*45,0))
# annex right-side timber frame
for y in (-1.5,-0.15,1.2):
    box(0.1,0.16,1.7,2.84,y,0.85,"timber_side",TIMBER)
box(0.1,2.95,0.16,2.84,-0.15,1.62,"timber_side_h",TIMBER)
box(0.1,2.2,0.14,2.84,-0.15,2.05,"timber_side_g",TIMBER)
for s in (-1,1):
    box(0.1,0.13,0.85,2.84,-0.15+s*0.6,1.95,"timber_side_diag",TIMBER,rot=(s*45,0,0))
# stone quoins main front corners
for i in range(6):
    z=0.25+i*0.36
    box(0.34,0.14,0.3,-2.48,-1.84,z,"quoin",(0.92,0.80,0.58))
    box(0.34,0.14,0.3,0.68,-1.84,z,"quoin_r",(0.92,0.80,0.58))
# chimney stone courses + pot rims
for i in range(5):
    box(0.7,0.7,0.07,-2.0,1.15,3.25+i*0.36,"chimney_course",(0.75,0.63,0.45))
for x in (-2.15,-1.85):
    cyl(0.16,0.1,x,1.15,5.48,"pot_rim",TERRA,segs=12)
    cyl(0.09,0.06,x,1.15,5.55,"pot_hole",(0.2,0.12,0.08),segs=10)
# door planks, hinges, ring
for dx in (-0.28,0,0.28):
    box(0.07,0.05,1.5,-0.55+dx,-1.94,0.85,"door_plank",(0.42,0.24,0.10))
for z in (0.45,1.25):
    box(0.34,0.05,0.09,-0.28,-1.95,z,"hinge",(0.18,0.16,0.15))
cyl(0.09,0.05,-0.82,-1.97,0.95,"door_ring",(0.15,0.13,0.12),rot=(90,0,0),segs=12)
# lantern by door
box(0.2,0.2,0.3,-1.25,-2.0,1.72,"lantern",(0.16,0.14,0.13))
box(0.13,0.13,0.2,-1.25,-2.02,1.72,"lantern_glow",(1.0,0.75,0.35))
box(0.26,0.26,0.07,-1.25,-2.0,1.9,"lantern_cap",(0.16,0.14,0.13))
# shutter slats front windows
for (cx,cy,cz) in ((-1.95,-1.86,1.25),):
    for sx in (cx-0.6,cx+0.6):
        for i in range(5):
            box(0.3,0.04,0.07,sx,cy-0.06,cz-0.32+i*0.16,"shutter_slat",(0.40,0.23,0.10))
# log ends (light circles front)
for i in range(4):
    for j in range(3-i//2):
        cyl(0.115,0.06,1.15+j*0.28,-2.22,0.16+i*0.24,"log_end",(0.85,0.66,0.42),rot=(90,0,0),segs=10)
# barrel extra bands + tops
for (x,y) in ((0.45,-2.15),(2.35,-1.95)):
    cyl(0.275,0.06,x,y,0.16,"barrel_band2",(0.25,0.2,0.18),segs=14)
    cyl(0.24,0.05,x,y,0.64,"barrel_top",(0.68,0.45,0.24),segs=14)
# flower/ivy clusters: many small spheres
def cluster(cx,cy,cz,r,count,cols):
    for _ in range(count):
        dx,dy,dz=[random.uniform(-r,r) for _ in range(3)]
        sph(random.uniform(0.06,0.13),cx+dx,cy+dy,cz+abs(dz)*0.6,"flowers",random.choice(cols))
GREENS=[(0.20,0.52,0.22),(0.30,0.62,0.28),(0.16,0.42,0.24)]
BLOOMS=[RED,WHITE,(0.95,0.55,0.65)]
for (x,y,z) in ((-1.95,-2.1,0.62),(-0.9,-2.45,3.05),(0.72,-1.15,0.55),(2.95,-0.3,0.38),
                (-1.35,-2.15,0.55),(-2.5,-2.05,0.5),(2.9,-1.75,0.5),(0.45,-2.15,0.78)):
    cluster(x,y,z,0.28,14,GREENS); cluster(x,y-0.08,z+0.1,0.24,7,BLOOMS)
for i in range(14):  # ivy up main right corner
    sph(random.uniform(0.08,0.15),0.72+random.uniform(-0.08,0.08),-1.92,0.3+i*0.15,"ivy",random.choice(GREENS))
for i in range(8):   # ivy annex post
    sph(random.uniform(0.07,0.13),2.78,-1.7,0.3+i*0.17,"ivy_a",random.choice(GREENS))

open('/home/hatch/workspace/your_files/house3-3d/house3_v2.sculta','w').write("\n".join(lines)+"\n")
print("v2 parts",n)
