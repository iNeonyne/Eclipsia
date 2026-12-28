lines=[]; n=0
def part(expr, mat, col):
    global n; n+=1
    lines.append(f'p{n} = {expr} | mat("{mat}", color={col})')
def box(sx,sy,sz,x,y,z,mat,col,rot=None):
    e=f'box({sx},{sy},{sz})'
    if rot: e+=f' | rot({rot[0]},{rot[1]},{rot[2]})'
    e+=f' | move({x},{y},{z})'
    part(e,mat,col)
def cyl(r,h,x,y,z,mat,col,rot=None,segs=16):
    e=f'cyl({r},{h},segs={segs})'
    if rot: e+=f' | rot({rot[0]},{rot[1]},{rot[2]})'
    e+=f' | move({x},{y},{z})'
    part(e,mat,col)
def sph(r,x,y,z,mat,col):
    part(f'sphere({r},segs=10,rings=8) | move({x},{y},{z})',mat,col)

STONE=(0.85,0.72,0.52); STONE2=(0.45,0.62,0.62); CREAM=(0.95,0.87,0.70)
THATCH=(0.92,0.68,0.25); THATCH2=(0.75,0.52,0.18); TIMBER=(0.42,0.25,0.12)
DOOR=(0.55,0.33,0.15); GLASS=(0.35,0.55,0.75); GREEN=(0.25,0.55,0.25)
RED=(0.85,0.25,0.25); WHITE=(0.95,0.95,0.9); TERRA=(0.75,0.35,0.2)

# bodies: main left, annex right (front = -y)
box(3.2,3.6,2.3,-0.9,0,1.15,"stone",STONE)
box(3.2,3.6,0.35,-0.9,0,0.17,"stonebase",(0.65,0.58,0.45))
box(2.1,2.9,1.7,1.75,-0.15,0.85,"stone_teal",STONE2)
# gable cream triangles front/back main
part('extrude2d([(-2.5,2.3),(0.7,2.3),(-0.9,4.35)], -2.18, -1.80, plane="xz")',"cream",CREAM)
part('extrude2d([(-2.5,2.3),(0.7,2.3),(-0.9,4.35)], 1.80, 2.18, plane="xz")',"cream_b",CREAM)
part('extrude2d([(0.7,1.7),(2.8,1.7),(1.75,3.0)], -1.88, -1.55, plane="xz")',"teal_gable",(0.35,0.55,0.55))
part('extrude2d([(0.7,1.7),(2.8,1.7),(1.75,3.0)], 1.25, 1.58, plane="xz")',"teal_gable_b",(0.35,0.55,0.55))
# roofs thatch prisms with overhang
part('extrude2d([(-2.85,2.15),(1.05,2.15),(-0.9,4.6)], -2.15, 2.15, plane="xz")',"thatch",THATCH)
part('extrude2d([(0.45,1.55),(3.05,1.55),(1.75,3.2)], -1.85, 1.55, plane="xz")',"thatch_annex",THATCH)
# thatch ridge + bands on main roof slopes (thin sloped boxes)
box(0.25,4.4,0.18,-0.9,0,4.62,"thatch_ridge",THATCH2)
import math
ang=math.degrees(math.atan2(2.45,1.95))
for t in (0.3,0.55,0.8):
    x=-2.85+1.95*t; z=2.15+2.45*t
    box(0.12,4.32,0.06,x,0,z+0.04,"thatch_band",THATCH2,rot=(0,-ang,0))
    x2=1.05-1.95*t
    box(0.12,4.32,0.06,x2,0,z+0.04,"thatch_band_r",(0.6,0.48,0.2),rot=(0,ang,0))
# chimney + pots
box(0.65,0.65,2.0,-2.0,1.15,3.9,"chimney",STONE)
box(0.85,0.85,0.18,-2.0,1.15,4.95,"chimney_cap",(0.7,0.65,0.55))
cyl(0.13,0.45,-2.15,1.15,5.25,"pot",TERRA); cyl(0.13,0.45,-1.85,1.15,5.25,"pot2",TERRA)
# timber frame front main
for x in (-2.45,-1.6,-0.2,0.65):
    box(0.16,0.1,2.3,x,-1.84,1.15,"timber",TIMBER)
box(3.3,0.1,0.18,-0.9,-1.84,2.25,"timber_h",TIMBER)
box(2.2,0.1,0.16,-0.9,-2.22,3.15,"timber_g",TIMBER)
for x in (-1.7,-0.1):
    box(0.16,0.1,0.85,x,-2.22,2.72,"timber_gv",TIMBER)
# door + arch + steps + porch awning
box(0.85,0.12,1.55,-0.55,-1.86,0.85,"door",DOOR)
cyl(0.42,0.12,-0.55,-1.86,1.62,"door_arch",DOOR,rot=(90,0,0))
box(1.5,0.7,0.14,-0.55,-2.05,2.05,"porch_thatch",THATCH,rot=(25,0,0))
box(1.1,0.5,0.18,-0.55,-2.05,0.09,"step1",STONE)
box(0.95,0.35,0.18,-0.55,-1.95,0.27,"step2",STONE)
# windows front: frame+glass+shutters+flowerbox
def window(x,y,z,w=0.7,h=0.8,side='front'):
    if side=='front':
        box(w+0.16,0.1,h+0.16,x,y,z,"win_frame",TIMBER)
        box(w,0.12,h,x,y-0.02,z,"glass",GLASS)
        box(0.06,0.14,h,x,y-0.03,z,"mullion",TIMBER)
        box(w,0.14,0.06,x,y-0.03,z,"mullion_h",TIMBER)
        box(0.32,0.08,h,x-w/2-0.25,y,z,"shutter",DOOR)
        box(0.32,0.08,h,x+w/2+0.25,y,z,"shutter2",DOOR)
        box(w+0.2,0.25,0.22,x,y-0.15,z-h/2-0.18,"flowerbox",DOOR)
        for i,dx in enumerate((-0.25,0,0.25)):
            sph(0.14,x+dx,y-0.18,z-h/2-0.02,"flowers",GREEN)
            sph(0.07,x+dx+0.06,y-0.26,z-h/2+0.06,"bloom",RED if i%2 else WHITE)
    else: # right side x+
        box(0.1,w+0.16,h+0.16,x,y,z,"win_frame_r",TIMBER)
        box(0.12,w,h,x+0.02,y,z,"glass_r",GLASS)
        box(0.08,0.32,h,x,y-w/2-0.25,z,"shutter_r",DOOR)
        box(0.08,0.32,h,x,y+w/2+0.25,z,"shutter_r2",DOOR)
        box(0.25,w+0.2,0.22,x+0.15,y,z-h/2-0.18,"flowerbox_r",DOOR)
        for i,dy in enumerate((-0.25,0,0.25)):
            sph(0.14,x+0.18,y+dy,z-h/2-0.02,"flowers_r",GREEN)
            sph(0.07,x+0.26,y+dy+0.06,z-h/2+0.06,"bloom_r",WHITE if i%2 else RED)
window(-1.95,-1.86,1.25)
window(-0.9,-2.24,3.55,0.55,0.65)
window(0.72,-0.9,1.15,0.55,0.65)  # main right wall front-ish (on annex junction, visible)
window(2.83,-0.3,1.0,0.7,0.8,side='right')
window(1.75,-1.92,2.2,0.45,0.5)
# annex timber front + log store
for x in (0.75,2.75):
    box(0.16,0.1,1.7,x,-1.64,0.85,"timber_a",TIMBER)
box(2.2,0.1,0.16,1.75,-1.64,1.62,"timber_ah",TIMBER)
for i in range(4):
    for j in range(3-i//2):
        cyl(0.13,0.9,1.15+j*0.28,-1.75,0.16+i*0.24,"log",(0.5,0.35,0.2),rot=(90,0,0),segs=10)
# barrels, stool, pots, ivy
for (x,y) in ((0.45,-2.15),(2.35,-1.95)):
    cyl(0.26,0.62,x,y,0.31,"barrel",DOOR,segs=14)
    cyl(0.27,0.07,x,y,0.45,"barrel_band",(0.25,0.2,0.18),segs=14)
box(0.45,0.4,0.4,-0.05,-2.2,0.2,"stool",TIMBER)
for (x,y) in ((-1.35,-2.15),(-2.5,-2.0),(2.9,-1.7)):
    cyl(0.17,0.3,x,y,0.15,"pot_plant",TERRA,segs=12)
    sph(0.22,x,y,0.45,"plant",GREEN)
    sph(0.09,x+0.1,y-0.12,0.58,"plant_bloom",RED)
for i in range(6):
    sph(0.13,0.68,-1.88,0.4+i*0.32,"ivy",GREEN)

open('/home/hatch/workspace/your_files/house3-3d/house3.sculta','w').write("\n".join(lines)+"\n")
print("parts",n)
