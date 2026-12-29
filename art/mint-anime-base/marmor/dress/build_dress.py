import math, os
ROOT=os.path.dirname(os.path.abspath(__file__))
# profile: z, half-width rx, front depth |y_front|, back depth y_back, back-opening half-angle
PROFILE=[  # v5 corset: sharper waist min ~1.12, stronger bust/hip contrast
(.84,.196,.088,.114,.10),(.88,.194,.092,.116,.14),(.92,.188,.086,.122,.20),
(.96,.180,.087,.123,.26),(1.00,.162,.100,.122,.32),(1.05,.143,.092,.110,.38),
(1.10,.127,.086,.106,.44),(1.13,.123,.085,.106,.47),(1.17,.125,.090,.112,.52),
(1.20,.124,.104,.118,.55),
(1.25,.147,.152,.121,.58),(1.30,.149,.149,.134,.60),(1.35,.138,.098,.137,.62),
(1.40,.124,.042,.122,.64)]
def prof(z):
    if z<=PROFILE[0][0]: return PROFILE[0][1:]
    for a,b in zip(PROFILE,PROFILE[1:]):
        if a[0]<=z<=b[0]:
            t=(z-a[0])/(b[0]-a[0]); return tuple(a[i]+(b[i]-a[i])*t for i in range(1,5))
    return PROFILE[-1][1:]
def bodice_point(a,z,off=0.0):
    rx,fd,bd,op=prof(z)
    # superellipse-ish flattening: widen sides, keep front/back
    x=rx*math.copysign(abs(math.sin(a))**0.82,math.sin(a))
    c=math.cos(a); d=fd if c>=0 else bd
    y=-(math.copysign(abs(c)**(0.68 if c>=0 else 0.72),c))*d + .010*(math.sin(a)**2)
    # two bust lobes + gentle cloth undulation low on bodice
    bust=.021*math.exp(-((abs(x)-.056)/.045)**2)*math.exp(-((z-1.265)/.055)**2)*max(0,c)
    y-=bust
    wave=1+.010*math.sin(a*12+z*5)*max(0,1.16-z)  # vertical corset folds
    x*=wave; y*=wave
    cinch=math.exp(-((z-1.125)/.062)**2)  # concave corset waist
    x*=1-.020*cinch; y*=1-.030*cinch
    if off:
        # push radially out from torso axis (approx normal)
        l=math.hypot(x,y) or 1; x+=x/l*off; y+=y/l*off
    return (round(x,4),round(y,4),round(z,4))
def bottom_z(a):
    # high-cut leg openings at sides, lower front/back coverage
    return .940-.085*(abs(math.sin(a))**2)+.165*(abs(math.sin(a))**12)+.020*max(0,-math.cos(a))
def top_z(a):
    # sleeveless: neckline front, armhole dip at sides, higher back straps
    return 1.398-.058*(abs(math.sin(a))**4)+.014*max(0,-math.cos(a))
def bodice_grid(off=0.0,rows=20,cols=57):
    grid=[]
    for i in range(rows):
        t=i/(rows-1); row=[]
        for j in range(cols):
            # opening varies with height; use mid opening for column mapping, edges converge at back
            a=-2.62+5.24*j/(cols-1)
            z=bottom_z(a)+(top_z(a)-bottom_z(a))*t
            row.append(bodice_point(a,z,off))
        grid.append(row)
    return grid
def side_panel(sign,inner=0.0):
    rows,cols=22,31; grid=[]
    for i in range(rows):
        v=i/(rows-1); row=[]
        for j in range(cols):
            u=j/(cols-1); phi=1.22+1.33*u  # front-side -> back
            top=.995-.035*u
            bottom=.54-.34*u+.055*math.sin(u*17+sign*2)+.028*math.sin(u*29+sign)  # tattered points
            bottom=max(.20,bottom)
            z=top+(bottom-top)*v
            rx=.172+.108*v-inner; ry=.108+.092*v-inner; cy=.015+.078*v
            fold=1+(.015+.055*v)*math.sin(phi*7+v*4.0+sign*1.7)+.022*v*math.sin(phi*13-v*6+sign)
            x=sign*rx*math.sin(phi)*fold+sign*.018*v*math.sin(u*6+sign)
            y=cy-ry*math.cos(phi)*fold-inner*.5
            y-=.035*v*max(0,1-u*6)**2+.040*v*max(0,(u-.85)*6)**2  # edges curl out
            row.append((round(x,4),round(y,4),round(z,4)))
        grid.append(row)
    return grid
def back_panel(inner=0.0,sign=1):
    rows,cols=22,37; grid=[]
    for i in range(rows):
        v=i/(rows-1); row=[]
        for j in range(cols):
            b=sign*(0.07+0.93*j/(cols-1))
            top=.985-.02*abs(b)
            bottom=.42-.20*(abs(b)**1.3)+.050*math.sin(b*13)+.025*math.sin(b*27)
            z=top+(bottom-top)*v
            width=.160+.068*v-inner
            x=b*width+.016*v*math.sin(b*5+v*2)
            y=.122+.088*v-inner-.030*(b*b)*v+.020*v*math.sin(b*11+v*3)+.009*v*math.sin(b*23-v*4)
            row.append((round(x,4),round(y,4),round(z,4)))
        grid.append(row)
    return grid
def fmt(grid): return '[\n'+',\n'.join(str(r) for r in grid)+'\n]'
def path(points): return str([(round(x,4),round(y,4),round(z,4)) for x,y,z in points])
# trim paths
waist=[bodice_point(-2.55+5.10*i/48,1.095,.005) for i in range(49)]
waist2=[bodice_point(-2.55+5.10*i/48,1.150,.005) for i in range(49)]
under=[bodice_point(-1.35+2.70*i/40,1.255-.085*i/40,.004) for i in range(41)]
neck=[bodice_point(a,top_z(a),.003) for a in [-2.62+5.24*i/56 for i in range(57)]]
hem=[bodice_point(a,bottom_z(a),.003) for a in [-2.62+5.24*i/56 for i in range(57)]]
seams=[]
for a in (-1.35,-1.05,-.72,-.38,.38,.72,1.05,1.35):
    seams.append([bodice_point(a,bottom_z(a)+.03+(top_z(a)-bottom_z(a)-.06)*i/14,.0035) for i in range(15)])
side_hems=[side_panel(s)[-1] for s in (-1,1)]; back_hems=[back_panel(0,-1)[-1],back_panel(0,1)[-1]]
lines=[]
lines.append('# Elyra dress mesh, Marmor, grey only. Candidate only; look verdict pending.')
lines.append('# Sleeveless fitted bodice, open back (spine cores stay visible), high-cut hips,')
lines.append('# long tattered side/back skirt panels, NO centre front panel. Separate parts.')
lines.append(f'dress_bodice = sheet({fmt(bodice_grid())}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
lines.append(f'dress_skirt_left = sheet({fmt(side_panel(-1))}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
lines.append(f'dress_skirt_right = sheet({fmt(side_panel(1))}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
lines.append(f'dress_skirt_back_left = sheet({fmt(back_panel(0,-1))}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
lines.append(f'dress_skirt_back_right = sheet({fmt(back_panel(0,1))}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
lines.append(f'dress_lining_left = sheet({fmt(side_panel(-1,.017))}, t=0.004) | smooth(48) | mat("lining_grey", color=(0.16,0.16,0.19), roughness=0.95)')
lines.append(f'dress_lining_right = sheet({fmt(side_panel(1,.017))}, t=0.004) | smooth(48) | mat("lining_grey", color=(0.16,0.16,0.19), roughness=0.95)')
lines.append(f'dress_lining_back_left = sheet({fmt(back_panel(.017,-1))}, t=0.004) | smooth(48) | mat("lining_grey", color=(0.16,0.16,0.19), roughness=0.95)')
lines.append(f'dress_lining_back_right = sheet({fmt(back_panel(.017,1))}, t=0.004) | smooth(48) | mat("lining_grey", color=(0.16,0.16,0.19), roughness=0.95)')
for _sign,_nm in ((-1,'left'),(1,'right')):
    _strap=[[( _sign*(.082+.018*math.sin(math.pi*j/8)), -.075+.165*j/8, 1.392+.030*math.sin(math.pi*j/8)-.006*abs(k-1)) for j in range(9)] for k in range(3)]
    # widen strap across x by offsetting rows
    _strap=[[(x+_sign*(k-1)*.016,y,z) for x,y,z in row] for k,row in enumerate(_strap)]
    lines.append(f'dress_strap_{_nm} = sheet({fmt(_strap)}, t=0.006) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
trim=[]
trim.append(f'tube({path(waist)}, r=0.006, segs=8)')
trim.append(f'tube({path(waist2)}, r=0.005, segs=8)')
for _i in range(5):  # front corset lacing crosses at waist
    _z0=1.045+_i*.026
    trim.append(f'tube({path([bodice_point(-.22,_z0,.003),bodice_point(.22,_z0+.026,.003)])}, r=0.0028, segs=6)')
    trim.append(f'tube({path([bodice_point(.22,_z0,.003),bodice_point(-.22,_z0+.026,.003)])}, r=0.0028, segs=6)')
trim.append(f'tube({path(under)}, r=0.0045, segs=8)')
trim.append(f'tube({path(neck)}, r=0.004, segs=8)')
trim.append(f'tube({path(hem)}, r=0.004, segs=8)')
for s in seams: trim.append(f'tube({path(s)}, r=0.0034, segs=6)')
for h in side_hems+back_hems: trim.append(f'tube({path(h)}, r=0.0035, segs=6)')
for _sign,_nm in ((-1,'left'),(1,'right')):
    _flap=[[( _sign*(.105+.055*j/6), -.085+.075*j/6, .985-.075*(j/6)**2-.010*k) for j in range(7)] for k in range(3)]
    _flap=[[(x,y,z-.055*(1-abs(j-3)/3)) for j,(x,y,z) in enumerate(row)] if k==2 else row for k,row in enumerate(_flap)]
    lines.append(f'dress_hip_flap_{_nm} = sheet({fmt(_flap)}, t=0.005) | smooth(48) | mat("dress_grey", color=(0.30,0.30,0.33), roughness=0.9)')
    _chain=[(_sign*(.158+.045*math.sin(math.pi*i/10)), -.030+.095*i/10, .975-.260*i/10-.035*math.sin(math.pi*i/10)) for i in range(11)]
    trim.append(f'tube({path(_chain)}, r=0.0028, segs=6)')
    for _cp in _chain[::2]: trim.append(f'sphere(0.0055,segs=8,rings=6) | move({_cp[0]:.4f},{_cp[1]:.4f},{_cp[2]:.4f})')
expr=trim[0]
for t in trim[1:]: expr+=f' | add({t})'
lines.append(f'dress_trim = {expr} | mat("trim_grey", color=(0.56,0.56,0.59), roughness=0.65, metallic=0.35)')
lines.append('dress_clasp = box(0.030,0.006,0.022) | bevel(0.003,segs=2) | move(0,-0.101,1.105) | mat("trim_grey", color=(0.56,0.56,0.59), roughness=0.65, metallic=0.35)')
dress='\n'.join(lines)+'\n'
open(os.path.join(ROOT,'elyra_dress.marmor'),'w').write(dress)
base=open(os.path.join(ROOT,'..','elyra_clean_scarf_halo_stomachfix.marmor')).read().replace('load("elyra_base_stomachfix.glb")','load("../elyra_base_stomachfix.glb")')
open(os.path.join(ROOT,'elyra_dress_assembly.marmor'),'w').write(base+'\n'+dress)
print('wrote',len(dress),'chars')
