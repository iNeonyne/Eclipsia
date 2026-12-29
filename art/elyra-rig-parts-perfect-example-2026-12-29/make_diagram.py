from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=1800,1150
img=Image.new('RGB',(W,H),(24,22,38)); d=ImageDraw.Draw(img,'RGBA')
def font(s,b=False):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 return ImageFont.truetype(p,s)
F=lambda s,b=False:font(s,b)
# colors
skin=(245,214,190); hair=(238,238,248); black=(28,25,45); purple=(112,45,190); dpurple=(70,25,125); gold=(220,175,75); red=(190,35,55); cyan=(80,220,255); green=(90,230,150); white=(245,245,255); muted=(190,190,210)
def panel(x,y,w,h,title):
 d.rounded_rectangle([x,y,x+w,y+h],18,fill=(38,35,58),outline=(105,95,150),width=3)
 d.text((x+22,y+16),title,font=F(30,True),fill=white)
def limb(draw,a,b,w,fill,outline=(10,8,20)):
 draw.line([a,b],fill=outline,width=w+6); draw.line([a,b],fill=fill,width=w)
 for p in [a,b]:
  r=w//2; draw.ellipse([p[0]-r-3,p[1]-r-3,p[0]+r+3,p[1]+r+3],fill=outline)
  draw.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=fill)
def poly(draw,pts,fill,outline=(10,8,20),w=4): draw.polygon(pts,fill=fill,outline=outline,width=w)
def joint(p,r=13):
 d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=(80,220,255,90),outline=cyan,width=3)
 d.ellipse([p[0]-4,p[1]-4,p[0]+4,p[1]+4],fill=white)
def num(x,y,n):
 d.ellipse([x,y,x+34,y+34],fill=gold,outline=(20,15,5),width=2); d.text((x+17,y+17),str(n),font=F(19,True),fill=(25,20,5),anchor='mm')
def label(x,y,t): d.text((x,y),t,font=F(19,True),fill=white,anchor='ma')

d.text((900,28),'PERFECT RIG PARTS — ELYRA S (educational diagram)',font=F(38,True),fill=white,anchor='ma')
d.text((900,76),'Every part is complete underneath • rounded joint ends • overlap hides rotation',font=F(24),fill=muted,anchor='ma')

# Panel 1 exploded
panel(30,120,650,760,'1  EXPLODED PARTS')
# grid positions
items=[]
# halo
cx,cy=150,220; d.ellipse([cx-62,cy-24,cx+62,cy+24],outline=gold,width=8); d.polygon([(cx,cy-42),(cx+13,cy-24),(cx,cy-8),(cx-13,cy-24)],fill=purple,outline=gold); num(55,165,1); label(cx,258,'halo complete')
# head
cx,cy=340,225; d.ellipse([cx-52,cy-62,cx+52,cy+58],fill=hair,outline=(80,80,100),width=4); d.ellipse([cx-34,cy-25,cx+34,cy+48],fill=skin); d.ellipse([cx-24,cy+2,cx-8,cy+18],fill=red); d.ellipse([cx+8,cy+2,cx+24,cy+18],fill=red); limb(d,(cx,cy+42),(cx,cy+78),30,skin); num(255,165,2); label(cx,312,'head + neck painted')
# scarf
cx,cy=540,225; d.rounded_rectangle([cx-70,cy-28,cx+70,cy+28],28,fill=dpurple,outline=purple,width=5); poly(d,[(cx-45,cy+20),(cx-15,cy+20),(cx-28,cy+95),(cx-58,cy+80)],purple); num(455,165,3); label(cx,332,'scarf wrap + tail')
# torso
cx,cy=150,455; poly(d,[(cx-48,cy-78),(cx+48,cy-78),(cx+34,cy+45),(cx+52,cy+92),(cx-52,cy+92),(cx-34,cy+45)],black); d.line([(cx-42,cy-65),(cx,cy+35),(cx+42,cy-65)],fill=gold,width=5); d.polygon([(cx,cy+28),(cx+16,cy+52),(cx,cy+76),(cx-16,cy+52)],fill=purple,outline=gold); num(55,365,4); label(cx,562,'torso complete')
# arm
cx,cy=340,455; limb(d,(cx-55,cy-70),(cx-35,cy+5),34,skin); limb(d,(cx-35,cy+5),(cx+25,cy+82),38,black); d.ellipse([cx+8,cy+66,cx+48,cy+106],fill=black,outline=gold,width=4); joint((cx-55,cy-70)); joint((cx-35,cy+5)); num(255,365,5); label(cx,562,'arm round joints')
# pelvis+panel
cx,cy=540,455; poly(d,[(cx-62,cy-55),(cx+62,cy-55),(cx+48,cy+35),(cx-48,cy+35)],black); poly(d,[(cx-22,cy+20),(cx+22,cy+20),(cx+16,cy+105),(cx-16,cy+105)],(20,18,35)); d.line([(cx-55,cy-42),(cx+55,cy-42)],fill=gold,width=5); num(455,365,6); label(cx,562,'pelvis + panel')
# leg
cx,cy=150,735; limb(d,(cx-25,cy-82),(cx-15,cy-5),48,skin); limb(d,(cx-15,cy-5),(cx+5,cy+78),52,black); d.line([(cx-38,cy+15),(cx+25,cy+55)],fill=gold,width=5); d.line([(cx+25,cy+15),(cx-38,cy+55)],fill=gold,width=5); poly(d,[(cx-5,cy+72),(cx+58,cy+92),(cx+58,cy+112),(cx-18,cy+112)],black); joint((cx-25,cy-82)); joint((cx-15,cy-5)); num(55,640,7); label(cx,858,'leg round joints')
# cloak
cx,cy=340,735; poly(d,[(cx-20,cy-92),(cx+58,cy-78),(cx+72,cy+72),(cx+35,cy+38),(cx+18,cy+105),(cx-8,cy+45),(cx-38,cy+92),(cx-58,cy-35)],dpurple); poly(d,[(cx-20,cy-92),(cx+20,cy-85),(cx+5,cy+45),(cx-38,cy+92),(cx-58,cy-35)],black); num(255,640,8); label(cx,858,'cloak complete')
# overlap zoom
cx,cy=540,735; limb(d,(cx-70,cy-55),(cx,cy),58,skin); limb(d,(cx,cy),(cx+72,cy+58),62,black); joint((cx,cy),34); num(455,640,9); label(cx,812,'OVERLAP ZONE'); d.text((cx,838),'cyan = hidden joint disc',font=F(18),fill=cyan,anchor='ma')

# Panel2 assembled
panel(710,120,500,760,'2  REASSEMBLED')
def figure(cx,base,scale=1,arm=0,leg=0,cloak=0,show_joints=True):
 s=scale
 def P(x,y): return (cx+x*s,base+y*s)
 # cloak
 for side in [-1,1]:
  poly(d,[P(side*38,-430),P(side*(118+cloak),-300),P(side*(105+cloak),-55),P(side*72,-105),P(side*48,-35),P(side*28,-150)],dpurple)
  poly(d,[P(side*38,-430),P(side*82,-320),P(side*62,-80),P(side*28,-150)],black)
 # legs rotated around hip
 for side in [-1,1]:
  hip=P(side*34,-285); knee=(hip[0]+side*leg*s,hip[1]+105*s); ankle=(knee[0]-side*leg*0.35*s,knee[1]+112*s)
  limb(d,hip,knee,int(42*s),skin); limb(d,knee,ankle,int(46*s),black)
  poly(d,[(ankle[0]-18*s,ankle[1]),(ankle[0]+42*s,ankle[1]+24*s),(ankle[0]+42*s,ankle[1]+38*s),(ankle[0]-22*s,ankle[1]+38*s)],black)
 # pelvis torso panel
 poly(d,[P(-58,-330),P(58,-330),P(46,-250),P(-46,-250)],black)
 poly(d,[P(-20,-285),P(20,-285),P(15,-130),P(-15,-130)],(18,16,32))
 poly(d,[P(-46,-435),P(46,-435),P(34,-320),P(-34,-320)],black)
 d.line([P(-40,-425),P(0,-350),P(40,-425)],fill=gold,width=max(3,int(5*s)))
 d.polygon([P(0,-355),P(15,-332),P(0,-308),P(-15,-332)],fill=purple,outline=gold)
 # arms
 joints=[]
 for side in [-1,1]:
  sh=P(side*52,-420); el=(sh[0]+side*(28+arm)*s,sh[1]+82*s); hand=(el[0]+side*(18-arm*0.4)*s,el[1]+82*s)
  limb(d,sh,el,int(30*s),skin); limb(d,el,hand,int(34*s),black); joints += [sh,el]
 # scarf head halo
 d.rounded_rectangle([P(-62,-478)[0],P(-62,-478)[1],P(62,-432)[0],P(62,-432)[1]],int(24*s),fill=dpurple,outline=purple,width=max(3,int(5*s)))
 hx,hy=P(0,-520); d.ellipse([hx-52*s,hy-62*s,hx+52*s,hy+58*s],fill=hair,outline=(80,80,100),width=max(2,int(4*s))); d.ellipse([hx-34*s,hy-25*s,hx+34*s,hy+48*s],fill=skin); d.ellipse([hx-24*s,hy+2*s,hx-8*s,hy+18*s],fill=red); d.ellipse([hx+8*s,hy+2*s,hx+24*s,hy+18*s],fill=red)
 d.ellipse([hx-62*s,hy-92*s,hx+62*s,hy-48*s],outline=gold,width=max(4,int(8*s))); d.polygon([(hx,hy-108*s),(hx+13*s,hy-88*s),(hx,hy-70*s),(hx-13*s,hy-88*s)],fill=purple,outline=gold)
 if show_joints:
  for p in joints+[P(-34,-285),P(34,-285),P(-30,-180),P(30,-180)]: joint(p,int(15*s))
figure(960,815,1.05)
d.text((960,850),'cyan discs stay hidden under parts',font=F(20,True),fill=cyan,anchor='ma')

# Panel3 rotation
panel(1240,120,530,760,'3  ROTATION EXTREMES')
figure(1345,610,.72,arm=-42,leg=-28,cloak=-18)
figure(1510,610,.72,arm=0,leg=0,cloak=0)
figure(1675,610,.72,arm=48,leg=30,cloak=24)
for x,t in [(1345,'arms/legs in'),(1510,'neutral'),(1675,'arms/legs out')]: label(x,640,t)
# bad vs good inset
d.rounded_rectangle([1280,690,1730,850],16,fill=(28,25,45),outline=(105,95,150),width=2)
d.text((1505,705),'JOINT ENDS',font=F(24,True),fill=white,anchor='ma')
# bad flat cut
limb(d,(1330,790),(1405,790),42,skin); d.rectangle([1405,765,1470,815],fill=black,outline=red,width=4); d.line([(1405,758),(1405,822)],fill=red,width=6); d.text((1400,832),'BAD flat cut = gap',font=F(19,True),fill=(255,120,120),anchor='ma')
# good round
limb(d,(1560,790),(1635,790),42,skin); limb(d,(1635,790),(1705,790),46,black); joint((1635,790),28); d.text((1635,832),'GOOD round overlap',font=F(19,True),fill=green,anchor='ma')

# bottom rules
d.rounded_rectangle([30,905,1770,1115],18,fill=(38,35,58),outline=(105,95,150),width=3)
d.text((60,925),'RULES',font=F(30,True),fill=gold)
rules=['1. Paint the FULL part, even the part hidden under cloak / scarf / glove / boot.','2. Shoulder, elbow, hip, knee ends are ROUND discs — never flat slices, spikes, or hollow holes.','3. Neighbour parts OVERLAP at the pivot. When rotated, the disc covers the joint: no skin/background gap.','4. No neighbour pieces stuck on a part (no hair on halo, no cloak slice on arm). Crystal / weapon = separate layer.']
for i,r in enumerate(rules): d.text((60,970+i*36),r,font=F(24),fill=white)
out=os.path.join(os.path.dirname(__file__),'elyra_perfect_rig_parts_example.png'); img.save(out); print(out)
