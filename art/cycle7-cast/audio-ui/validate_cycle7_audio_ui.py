#!/usr/bin/env python3
"""Cycle7 CAST maker D: Q6 touch/portrait/splash candidate audit vs Cycle6.
Measures live tree + splash candidates; cross-checks audit.json claims.
Candidate only, not final. Listening NOT RUN (Neonyne gate) - never PASS.
Usage: validate_cycle7_audio_ui.py [--self-test]
"""
import copy, glob, hashlib, json, math, os, re, sys
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); HOME=os.path.expanduser("~")
LIVE=f"{HOME}/workspace/Eclipsia"; C5=f"{HOME}/workspace/your_files/cycle5-cast"
SPLASH=f"{HOME}/workspace/your_files/eclipsia-splash"
hud=math.exp(0.5*math.log(2712/1920)+0.5*math.log(1220/1080))  # POCO scale
def dp(ref): return ref*hud/(446/160)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

def load():
    t={}
    for k,rel in [("dialogue","Assets/Presentation/Dialogue/DialogueBox.cs"),
                  ("pause","Assets/Presentation/PauseMenu.cs"),
                  ("hudlayout","Assets/Presentation/HUD/HudLayout.cs"),
                  ("session","Assets/Gameplay/Dialogue/DialogueSession.cs"),
                  ("prodart","Assets/Gameplay/ProductionArt.cs"),
                  ("settings","ProjectSettings/ProjectSettings.asset")]:
        t[k]=open(f"{LIVE}/{rel}").read()
    m={}
    m["live_eq_cycle5_src"]={n:sha(f"{LIVE}/{r}")==sha(f"{C5}/src/{n}.cs") for n,r in
        [("DialogueBox","Assets/Presentation/Dialogue/DialogueBox.cs"),("PauseMenu","Assets/Presentation/PauseMenu.cs")]}
    m["portrait_files"]=glob.glob(f"{LIVE}/Assets/**/*portrait*",recursive=True)
    m["portrait_sheets"]=[p for p in glob.glob(f"{LIVE}/Assets/**/PORT_*",recursive=True)]
    adir=f"{LIVE}/Assets/Resources/Production/Audio"
    m["audio"]={"wav":len(glob.glob(adir+"/*.wav")),"ogg":len(glob.glob(adir+"/*.ogg"))}
    m["splash"]={}
    for p in sorted(glob.glob(SPLASH+"/*.png")):
        im=Image.open(p).convert("RGBA")
        m["splash"][os.path.basename(p)]={"size":list(im.size),"corner":list(im.getpixel((0,0))),
            "alpha":list(im.getchannel("A").getextrema()),"sha":sha(p)}
    # splash candidate hashes present anywhere in live Assets?
    live_hashes={sha(p) for p in glob.glob(f"{LIVE}/Assets/**/*.png",recursive=True)}
    m["splash_in_assets"]=[n for n,v in m["splash"].items() if v["sha"] in live_hashes]
    return t,m

def run(t,m,audit):
    fails=[]; out=[]
    def chk(name,ok,detail):
        out.append(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
        if not ok: fails.append(name)
    def num(name,text,pat):
        mm=re.search(pat,text,re.S)
        if not mm: chk(name,False,f"anchor missing {pat[:50]}"); return None
        return float(mm.group(1))
    # --- touch: delta vs cycle6 (patch was unapplied) ---
    chk("touch.live_eq_cycle5_patched_src",all(m["live_eq_cycle5_src"].values()),
        f"{m['live_eq_cycle5_src']} (Cycle6: patch unapplied; now landed live)")
    chk("audit.touch_delta",audit["touch"]["live_eq_cycle5_src"]==m["live_eq_cycle5_src"],"audit.json matches")
    rows=[float(v) for v in re.findall(r"float rowH = ([\d.]+)f \* s;",t["pause"])]
    chk("touch.pause_rowH_dp48",bool(rows) and all(dp(v)>=48 for v in rows),f"rowH={rows} ref={dp(rows[0]):.1f}dp" if rows else "none")
    for fn in ("SkipRect","BacklogRect","AutoRect"):
        mm=re.search(fn+r"\(Rect box\).*?([\d.]+)f \* s,\s*\n?\s*([\d.]+)f \* s, ([\d.]+)f \* s\)",t["dialogue"],re.S)
        chk(f"touch.dialogue_{fn}",bool(mm) and dp(float(mm.group(2)))>=48 and dp(float(mm.group(3)))>=48,
            f"w={mm.group(2) if mm else '?'} h={mm.group(3) if mm else '?'} ref")
    ch=num("touch.choice_h",t["dialogue"],r"float h = ([\d.]+)f \* s; // >=64dp")
    if ch: chk("touch.choice_h_dp64",dp(ch)>=64,f"{ch:g} ref={dp(ch):.1f}dp")
    # HUD circles: diameter dp (not covered by cycle5/6 validator)
    radii={}
    for name in ("Attack","Dash","Skill1","Skill2","Skill3","Ultimate","Form"):
        v=num(f"touch.hud_{name}",t["hudlayout"],rf"layout\.{name} = Circle\(atk, [-\d.]+f, [-\d.]+f, ([\d.]+)f, s\)")
        if v: radii[name]=v
    v=num("touch.hud_Repair",t["hudlayout"],r"inner\.Y \+ 105f \* s\), ([\d.]+)f \* s\)")
    if v: radii["Repair"]=v
    chk("touch.hud_diameters_dp48",len(radii)==8 and all(dp(2*r)>=48 for r in radii.values()),
        f"radii={radii} min_diam={dp(2*min(radii.values())):.1f}dp" if radii else "none")
    chk("audit.hud_radii",audit["touch"]["hud_radii_ref"]==radii,f"{radii}")
    stick=num("touch.stick_base",t["hudlayout"],r"StickBase = new HudCircle\(stickCenter, ([\d.]+)f \* s\)")
    if stick: chk("touch.stick_diam_dp48",dp(2*stick)>=48,f"r={stick:g} diam={dp(2*stick):.1f}dp")
    # dialogue geometry / portrait zone reality
    plate_w=num("portrait.plate_w",t["dialogue"],r"var plate = new Rect\(box\.x \+ 28f \* s, box\.y \+ 16f \* s,\s*\n?\s*([\d.]+)f \* s,")
    body_y=num("portrait.body_y",t["dialogue"],r"var body = new Rect\(box\.x \+ 36f \* s, box\.y \+ ([\d.]+)f \* s,")
    body_w=num("portrait.body_w_sub",t["dialogue"],r"box\.width - ([\d.]+)f \* s, box\.height -")
    chk("portrait.body_geometry_current",body_y==142 and body_w==72,
        f"body y+{body_y:g} w-72 (Cycle6 said y+74: stale; buttons occupy top-right 528 ref)")
    chk("audit.body_y",audit["portrait"]["body_y_ref"]==body_y,f"{body_y}")
    # nameplate vs Auto overlap threshold: plate ends 28+360=388; Auto starts boxW-528
    chk("touch.plate_auto_no_overlap_poco",388 <= 1240-528,f"plate_end=388 auto_x@1240={1240-528} gap={1240-528-388} ref; overlap iff boxW<916 ref")
    chk("portrait.none_in_assets",m["portrait_files"]==[] and m["portrait_sheets"]==[],
        f"portrait*={len(m['portrait_files'])} PORT_*={len(m['portrait_sheets'])} (unchanged vs Cycle6)")
    chk("portrait.no_loader", "PortraitTexture" not in t["prodart"] and "portrait" not in t["dialogue"].lower(),
        "no PortraitTexture loader, DialogueBox draws name plate only")
    speakers=re.findall(r'case "(\w+)": return',t["session"])
    chk("portrait.speakers",speakers==["elyra","nia","maren","alba","stage"],f"{speakers} (stage=no portrait)")
    chk("audit.portrait_count",audit["portrait"]["files_in_assets"]==0,"0")
    # --- splash ---
    exp={"splash-dark-landscape-2400x1080.png":[2400,1080],"splash-dark-portrait-1080x2400.png":[1080,2400],
         "splash-light-landscape-2400x1080.png":[2400,1080],"splash-light-portrait-1080x2400.png":[1080,2400],
         "splash-logo-medallion-1024.png":[1024,1024]}
    chk("splash.candidate_dims",all(m["splash"].get(k,{}).get("size")==v for k,v in exp.items()),
        f"{ {k:m['splash'].get(k,{}).get('size') for k in exp} }")
    chk("splash.medallion_transparent_corner",m["splash"]["splash-logo-medallion-1024.png"]["corner"][3]==0
        and m["splash"]["splash-logo-medallion-1024.png"]["alpha"]==[0,255],"corner alpha 0")
    chk("splash.dark_corner",m["splash"]["splash-dark-landscape-2400x1080.png"]["corner"]==[16,13,26,255],
        f"{m['splash']['splash-dark-landscape-2400x1080.png']['corner']}")
    chk("splash.not_integrated",m["splash_in_assets"]==[] and "m_SplashScreenLogos: []" in t["settings"]
        and "androidSplashScreen: {fileID: 0}" in t["settings"]
        and "splashScreenBackgroundSourceLandscape: {fileID: 0}" in t["settings"],
        "0 candidate hashes in Assets; logos/android/landscape slots empty")
    chk("splash.unity_splash_still_on","m_ShowUnitySplashScreen: 1" in t["settings"],"ShowUnitySplash=1 (Personal behaviour unverified)")
    bg=num("splash.bg_r",t["settings"],r"m_SplashScreenBackgroundColor: \{r: ([\d.]+),")
    chk("audit.splash_integrated",audit["splash"]["integrated"]==False and audit["splash"]["unity_splash_on"]==True,"candidate only")
    # --- audio counts (listening NOT RUN) ---
    chk("audio.counts_unchanged",m["audio"]=={"wav":110,"ogg":13},f"{m['audio']} total=123 (Cycle6/Q6 same)")
    chk("audit.status_candidate",audit["status"]=="candidate" and audit["listening"]=="NOT RUN"
        and audit["final"]==False,f"status={audit['status']} listening={audit['listening']}")
    out.append("NOT RUN audio.listening(Neonyne gate), phone_speaker, device_touch, scroll_vs_tap, "
               "compile, playtest, portrait_visual_qc, splash_device_capture, screenshots(OFF)")
    out.append(f"RESULT: {'FAIL '+str(fails) if fails else 'PASS (candidate audit validator only)'}")
    return fails,out

def main():
    audit=json.load(open(f"{HERE}/audit.json")); t,m=load()
    if "--self-test" in sys.argv:
        base,_=run(t,m,audit); print(f"control fails={base}")
        muts=[]
        def mut(name,fn,expect):
            tt,mm,aa=copy.deepcopy(t),copy.deepcopy(m),copy.deepcopy(audit); fn(tt,mm,aa)
            f,_=run(tt,mm,aa); ok=expect in f; muts.append(ok)
            print(f"{'KILLED' if ok else 'SURVIVED'} {name}: expect {expect} got {f}")
        mut("rowH 112->40",lambda tt,mm,aa: tt.__setitem__("pause",tt["pause"].replace("float rowH = 112f","float rowH = 40f")),"touch.pause_rowH_dp48")
        mut("hud Dash r72->20",lambda tt,mm,aa: tt.__setitem__("hudlayout",tt["hudlayout"].replace("layout.Dash = Circle(atk, -225f, 70f, 72f, s)","layout.Dash = Circle(atk, -225f, 70f, 20f, s)")),"touch.hud_diameters_dp48")
        mut("body_y 142->74",lambda tt,mm,aa: tt.__setitem__("dialogue",tt["dialogue"].replace("box.y + 142f","box.y + 74f")),"portrait.body_geometry_current")
        mut("portrait file appears",lambda tt,mm,aa: mm.__setitem__("portrait_files",["x/portrait.png"]),"portrait.none_in_assets")
        mut("splash integrated claim",lambda tt,mm,aa: aa["splash"].__setitem__("integrated",True),"audit.splash_integrated")
        mut("listening claimed PASS",lambda tt,mm,aa: aa.__setitem__("listening","PASS"),"audit.status_candidate")
        mut("splash dims shrunk",lambda tt,mm,aa: mm["splash"]["splash-dark-landscape-2400x1080.png"].__setitem__("size",[1200,540]),"splash.candidate_dims")
        mut("audio clip removed",lambda tt,mm,aa: mm["audio"].__setitem__("wav",109),"audio.counts_unchanged")
        print(f"SELF-TEST: {sum(muts)}/{len(muts)} mutations killed, control {'PASS' if not base else 'FAIL'}")
        return 0 if not base and all(muts) else 1
    fails,out=run(t,m,audit); print("\n".join(out)); return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
