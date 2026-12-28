from PIL import Image, ImageDraw
import os
OUT=os.path.expanduser("~/workspace/your_files/q5-vfx-fix-20261227")
# peak/state frames: (file,row,col,cw,ch,label)
items=[
 ("vfx_dawnbrand_directional_sheet.png",0,3,512,384,"dawnbrand peak"),
 ("vfx_dual_blade_distinct_sheet.png",0,3,384,320,"combo1 diag"),
 ("vfx_dual_blade_distinct_sheet.png",1,3,384,320,"combo2 mirror"),
 ("vfx_dual_blade_distinct_sheet.png",2,3,384,320,"combo3 cross"),
 ("vfx_dual_blade_distinct_sheet.png",3,3,384,320,"finisher open arcs"),
 ("vfx_hit_feedback_distinct_sheet.png",0,1,256,256,"hit fan"),
 ("vfx_hit_feedback_distinct_sheet.png",1,1,256,256,"crit broken arcs"),
 ("vfx_hit_feedback_distinct_sheet.png",2,1,256,256,"block plate"),
 ("vfx_hit_feedback_distinct_sheet.png",3,1,256,256,"hurt inward"),
 ("vfx_heal_ring_ground_sheet.png",0,0,512,320,"heal broken mint ring"),
 ("vfx_cleanse_pool_ground_sheet.png",0,3,640,384,"cleanse pool cracking"),
 ("vfx_cleanse_edge_sheet.png",0,4,640,384,"cleanse thin broken edge"),
 ("vfx_boss_telegraph_fill_sheet.png",0,2,640,384,"boss sweep fill LOCK"),
 ("vfx_boss_telegraph_edge_sheet.png",0,2,640,384,"boss sweep edge LOCK"),
 ("vfx_boss_telegraph_fill_sheet.png",1,2,640,384,"boss slam fill LOCK"),
 ("vfx_boss_impact_corruption_sheet.png",1,2,640,384,"boss impact corruption"),
 ("vfx_dash_streaks_sheet.png",0,0,512,256,"dash streaks"),
 ("element_identity_board.png",0,0,384,320,"Radiance rays"),
 ("element_identity_board.png",0,1,384,320,"Ember tongues"),
 ("element_identity_board.png",0,2,384,320,"Void collapse"),
 ("element_identity_board.png",0,3,384,320,"Corruption growth"),
]
TW,TH=320,220
for bg,name in [((245,245,248,255),"contact-white.png"),((24,20,34,255),"contact-dark.png")]:
    cols=4; rows=(len(items)+cols-1)//cols
    img=Image.new("RGBA",(cols*TW,rows*(TH+22)),bg); d=ImageDraw.Draw(img)
    for i,(f,r,c,cw,ch,label) in enumerate(items):
        fr=Image.open(os.path.join(OUT,f)).crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
        fr.thumbnail((TW-12,TH-12))
        x=(i%cols)*TW; y=(i//cols)*(TH+22)
        img.alpha_composite(fr,(x+(TW-fr.width)//2,y+(TH-fr.height)//2))
        d.text((x+8,y+TH+4),label,fill=(20,20,20,255) if bg[0]>128 else (240,240,240,255))
    img.convert("RGB").save(os.path.join(OUT,name)); print(name,img.size)
# grayscale from dark contact content (silhouette test)
g=Image.open(os.path.join(OUT,"contact-white.png")).convert("L").convert("RGB")
g.save(os.path.join(OUT,"contact-grayscale.png")); print("contact-grayscale.png")
# boss telegraph composite proof: fill+edge states row
img=Image.new("RGBA",(1280,448),(38,52,38,255)); d=ImageDraw.Draw(img)
for st in range(4):
    for f in ["vfx_boss_telegraph_fill_sheet.png","vfx_boss_telegraph_edge_sheet.png"]:
        fr=Image.open(os.path.join(OUT,f)).crop((st*640,0,(st+1)*640,384)); fr.thumbnail((320,384))
        img.alpha_composite(fr,((st)*320,20))
    d.text((st*320+8,410),["FILL","WARN","LOCK >=0.85","HOLD (variable)"][st],fill=(255,255,255,255))
img.convert("RGB").save(os.path.join(OUT,"boss-telegraph-states-composite.png")); print("boss composite")
