#!/usr/bin/env python3
"""Independent QC cycle19 (of cycle18 claims). Static recompute only;
engine/validator reruns are separate logs. Writes nothing."""
import hashlib, json, pathlib, re, sys
from collections import Counter
from PIL import Image
import numpy as np

R = pathlib.Path(__file__).resolve().parents[3]
E = R / "studio/evidence"
fails, warns, notes = [], [], []
def chk(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")
    if not cond: fails.append(name)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def arr(p): return np.asarray(Image.open(p).convert("RGBA"))

# ---- 1 residency adoption ----
split = R/"game/assets/characters/split"
pngs = sorted(split.glob("*.png")); tres = sorted(split.glob("*.tres")); imps = sorted(split.glob("*.png.import"))
print(f"NOTE residency.current_counts png={len(pngs)} tres={len(tres)} import={len(imps)} (cycle18 claim 88/46/88; cycle19 cast-integrate additions during QC)")
chk("residency.split_counts_at_least_cycle18", len(pngs)>=88 and len(tres)>=46 and len(imps)==len(pngs), f"png={len(pngs)} tres={len(tres)} import={len(imps)}")
src = E/"residency-cycle14/split"
mismatch = [p.name for p in pngs+tres if (src/p.name).exists() and sha(p)!=sha(src/p.name)]
added = [p.name for p in pngs+tres if not (src/p.name).exists()]
print(f"NOTE residency.added_since_cycle14 n={len(added)} {sorted(added)}")
placed_cycle18 = [p for p in pngs+tres if (src/p.name).exists()]
chk("residency.cycle18_placed_88png_46tres", sum(p.suffix==".png" for p in placed_cycle18)==88 and sum(p.suffix==".tres" for p in placed_cycle18)==46, f"placed={len(placed_cycle18)}")
extra_src = [p.name for p in src.iterdir() if p.suffix in (".png",".tres") and not (split/p.name).exists()]
chk("residency.hash_vs_cycle14_split", not mismatch and len(extra_src)==38 and all(("shards" in x or "phase" in x) for x in extra_src), f"mismatch={mismatch[:5]} src_not_placed={len(extra_src)} all_shards_or_bossphase={all(chr(115)+'hards' in x or 'phase' in x for x in extra_src)}")
bad_imp = []
for p in imps:
    t = p.read_text(errors="replace")
    if "compress/mode=0" not in t or "mipmaps/generate=false" not in t or "uid=" not in t: bad_imp.append(p.name)
chk("residency.import_params", not bad_imp, f"bad={bad_imp[:5]}")
chk("residency.no_shards_bossphase_placed",
    not list(split.glob("*shards*")) and not list(split.glob("*phase*")),
    f"shards={len(list(split.glob('*shards*')))} phase={len(list(split.glob('*phase*')))}")
presets = (R/"game/export_presets.cfg").read_text()
excl = re.search(r'exclude_filter="([^"]*)"', presets).group(1)
pats = [p.strip() for p in excl.split(",")]
for pat in ["*_cast8dir_atlas.png","*_core8dir_atlas.png","corrupted_remnant_boss_phases_atlas.png",
            "elyra_*_body.png","elyra_*_shards.png","elyra_body_spriteframes.tres"]:
    chk(f"residency.exclude[{pat}]", any(pat in p for p in pats))
chk("residency.split_not_excluded", "characters/split" not in excl)
chk("residency.crystal_shard_ships", "crystal_shard_2d" not in excl)
adapter = (R/"game/scripts/world/cast_residency_adapter.gd").read_text()
chk("residency.flag_default_on", "const DEFAULT_ENABLED := true" in adapter)
# loaders point at split (grep-level; behaviour = engine tests)
for f in ["game/scripts/world/cast_residency_adapter.gd"]:
    notes.append(f"{f}: split refs={len(re.findall(r'characters/split', (R/f).read_text()))}")
grep_hits = {}
for p in (R/"game/scripts").rglob("*.gd"):
    n = len(re.findall(r"characters/split", p.read_text(errors="replace")))
    if n: grep_hits[str(p.relative_to(R))] = n
print("NOTE residency.split_refs_by_file", grep_hits)
chk("residency.loaders_reference_split", sum(grep_hits.values())>=3, f"files={len(grep_hits)}")

# ---- 2 softgate ----
ms = (R/"game/scripts/world/model_streaming.gd").read_text()
ir = (R/"game/scripts/world/interactable_registry.gd").read_text()
chk("softgate.const", "const SOFT_GATING_OPEN_WORLD := true" in ms)
chk("softgate.radii_155_225", "LOAD_RADIUS := 155.0" in ms and "UNLOAD_RADIUS := 225.0" in ms)
chk("softgate.eligible_non_dormant_only",
    "return REGIONS.has(rid)" in ms and "not RegionAuthoring.is_dormant_region(rid)" in ms)
chk("softgate.eligible_no_flag_consult",
    "state_flags" not in ms.split("static func streaming_eligible")[1].split("func ")[0])
chk("softgate.locks_data", '"veywatch.gate"' in ir and '"aldenmere.gate"' in ir and "SOFT_GATE_STORY_LOCKS" in ir)
regions = re.findall(r'"(\w+)": Vector3', ms.split("const REGIONS")[1].split("}")[0])
chk("softgate.regions_9", len(regions)==9, f"{regions}")
reg_csv = E/"gate-softgate-cycle18/soft-gating-register.csv"
print("NOTE softgate.register_exists", reg_csv.exists(), reg_csv.stat().st_size if reg_csv.exists() else 0)

# ---- 3 cast fix ----
base = E/"cast-fix-cycle18/candidate/frames"
files = sorted(base.rglob("*.png"))
chk("castfix.count_448", len(files)==448, f"n={len(files)}")
semi_max=0.0; bottoms=[]; x0s=[]; x1s=[]; opaque_min=100.0; death_opaque_min=100.0
hashes=Counter(); dims=Counter(); per_set={}
for p in files:
    a=arr(p); dims[a.shape[:2]]+=1; hashes[sha(p)]+=1
    alpha=a[:,:,3]; total=alpha.size
    semi=float(((alpha>0)&(alpha<255)).sum())/total*100
    opaque=float((alpha==255).sum())/total*100
    ys,xs=np.where(alpha>16)
    semi_max=max(semi_max,semi); opaque_min=min(opaque_min,opaque)
    if "death" in p.name: death_opaque_min=min(death_opaque_min,opaque)
    bottoms.append(int(ys.max())+1)  # PIL bbox exclusive, maker convention
    x0s.append(int(xs.min())); x1s.append(int(xs.max())+1)
    s=p.parent.parent.name; per_set.setdefault(s,0); per_set[s]+=1
chk("castfix.dims_256x384", dims==Counter({(384,256):448}), f"{dict(dims)}")
chk("castfix.per_set_112", sorted(per_set.values())==[112]*4, f"{per_set}")
chk("castfix.semi_zero", semi_max==0.0, f"semi_max_pct={semi_max}")
chk("castfix.bbox_bottom_367_368", min(bottoms)>=367 and max(bottoms)<=368, f"{min(bottoms)}-{max(bottoms)}")
chk("castfix.edge_pad", min(x0s)>=2 and max(x1s)<=253, f"x0_min={min(x0s)} x1_max={max(x1s)}")
chk("castfix.opaque_min_ge_7.84ish", opaque_min>=7.8, f"opaque_min={opaque_min:.2f} death_min={death_opaque_min:.2f}")
chk("castfix.no_dup_hashes", max(hashes.values())==1, f"unique={len(hashes)}")
metrics=json.loads((E/"cast-fix-cycle18/metrics.json").read_text())
mf=sum(v2["files"] for k,v in metrics.items() if not k.startswith("_") for v2 in v.values())
chk("castfix.metrics_files_448", mf==448, f"metrics_files={mf}")
chk("castfix.metrics_no_file_fails", all(not v2["file_fails"] for k,v in metrics.items() if not k.startswith("_") for v2 in v.values()))
warn_total=sum(v2.get("warn_count",0) for k,v in metrics.items() if not k.startswith("_") for v2 in v.values())
print(f"NOTE castfix.metrics_warn_total={warn_total} (maker: boss 74)")

# ---- 4 Millow/Ford ----
audit=json.loads((E/"cast-millow-ford-cycle18/audit.json").read_text())
for cid in ["millow_repairer","ford_trader"]:
    d=E/f"cast-millow-ford-cycle18/candidate/frames/{cid}"
    fr=sorted(d.rglob("*.png"))
    chk(f"millowford.{cid}.frames80", len(fr)==80, f"n={len(fr)}")
    chk(f"millowford.{cid}.dims", all(Image.open(p).size==(256,384) for p in fr))
    atlas=E/f"cast-millow-ford-cycle18/candidate/atlases/{cid}_cast8dir_atlas.png"
    chk(f"millowford.{cid}.atlas_2048x3840", Image.open(atlas).size==(2048,3840), f"{Image.open(atlas).size} bytes={atlas.stat().st_size}")
    tres_t=(E/f"cast-millow-ford-cycle18/candidate/atlases/{cid}_cast8dir_spriteframes.tres").read_text()
    anims=len(re.findall(r'"name": &"', tres_t)) or len(re.findall(r'animations = \[', tres_t))
    names=sorted(set(re.findall(r'&"(\w+)"', tres_t)))
    print(f"NOTE millowford.{cid}.tres_anim_name_tokens={names}")
    chk(f"millowford.{cid}.anims16", len(names)>=16, f"distinct={len(names)}")
    master=R/audit[cid]["master"]
    chk(f"millowford.{cid}.master_sha", sha(master)==audit[cid]["master_sha256"])
    s0=d/f"idle8/{cid}_idle_s_0.png"
    ma,sa=arr(master),arr(s0)
    both=(ma[:,:,3]==255)&(sa[:,:,3]==255)
    identical_body = bool((ma[both]==sa[both]).all()) if both.any() else False
    # figure_px: body bbox height on master (alpha>16), excl shadow? maker 325/313
    ys,xs=np.where(ma[:,:,3]>16)
    print(f"NOTE millowford.{cid} master_bbox x{xs.min()}-{xs.max()} y{ys.min()}-{ys.max()} h={ys.max()-ys.min()+1} audit_figure={audit[cid]['figure_px_measured']} audit_bbox={audit[cid]['body_bbox']} s0_opaque_overlap_identical={identical_body} overlap_px={int(both.sum())}")
    chk(f"millowford.{cid}.s0_body_identical_opaque_overlap", identical_body)
    chk(f"millowford.{cid}.audit_frames_anims", audit[cid]["frames"]==80 and audit[cid]["anims"]==16)
    # semi share (validator FAIL class expected)
    semis=[]
    for p in fr:
        a=arr(p)[:,:,3]; semi=float(((a>0)&(a<255)).sum()); semis.append(semi/max(1,float((a==255).sum())+semi)*100)  # validator denom
    print(f"NOTE millowford.{cid} semi_pct min={min(semis):.2f} max={max(semis):.2f} over5={sum(s>5 for s in semis)}/80")
    chk(f"millowford.{cid}.semi_fail_class_present_as_claimed", all(s>5 for s in semis))
# not integrated?
# Maker claim was integration NOT RUN; cycle19 integrator landed it during QC.
for cid in ["millow_repairer","ford_trader"]:
    for suf in ["cast8dir_atlas.png","cast8dir_spriteframes.tres"]:
        cand=E/f"cast-millow-ford-cycle18/candidate/atlases/{cid}_{suf}"
        game=R/f"game/assets/characters/cast_ch1/{cid}_{suf}"
        chk(f"millowford.{cid}.integrated_cycle19_byte_identical[{suf}]", game.exists() and sha(game)==sha(cand))

# ---- 5 Elyra merge ----
em=E/"elyra-merge-cycle18"
pal=json.loads((em/"palette_cycle18.json").read_text())
cols=pal.get("colours_rgb") or pal.get("colours") or []
palset=set()
for c in cols:
    if isinstance(c,(list,tuple)): palset.add(tuple(c[:3]))
    elif isinstance(c,str):
        h=c.lstrip("#"); palset.add(tuple(int(h[i:i+2],16) for i in (0,2,4)))
chk("elyra.palette_128", len(cols)==128 and len(palset)==128, f"entries={len(cols)} distinct={len(palset)} keys={list(pal)[:6]}")
checks=json.loads((em/"checks.json").read_text())
chk("elyra.checks_palette128", checks["palette_count"]==128)
cand=sorted((em/"candidates").rglob("*.png"))
sprite=[p for p in cand if "portraits" not in str(p)]
portraits=[p for p in cand if "portraits" in str(p)]
chk("elyra.candidate_counts", len(sprite)==320 and len(portraits)==13, f"sprite={len(sprite)} portraits={len(portraits)} total={len(cand)}")
off=0; semi_px=0; dimc=Counter()
palcodes=np.array(sorted(r*65536+g*256+b for r,g,b in palset),dtype=np.int32)
for p in sprite+sorted((em/"static").glob("*.png")):
    a=arr(p); dimc[a.shape[:2]]+=1
    alpha=a[:,:,3]; semi_px+=int(((alpha>0)&(alpha<255)).sum())
    opaque=a[alpha==255][:,:3].astype(np.int32)
    codes=np.unique(opaque[:,0]*65536+opaque[:,1]*256+opaque[:,2])
    off+=int((~np.isin(codes,palcodes)).sum())
chk("elyra.off_palette_zero_sprite_static", off==0, f"off_distinct_sum={off} dims={dict(dimc)}")
chk("elyra.semi_alpha_zero_sprite_static", semi_px==0, f"semi_px={semi_px}")
# static reconstruction: skirt->body->scarf->core-glow->halo_h0 master, exact vs master?
for view in ["front","back","side"]:
    layers=["skirt","body","scarf","core-glow","halo_h0"]
    comp=np.zeros((768,512,4),dtype=np.uint8)
    for ln in layers:
        a=arr(em/f"static/elyra_{view}_{ln}_512x768.png").astype(np.float32)
        al=(a[:,:,3:4]/255.0)
        comp[:,:,:3]=(a[:,:,:3]*al+comp[:,:,:3]*(1-al)).astype(np.uint8)
        comp[:,:,3]=np.maximum(comp[:,:,3],a[:,:,3].astype(np.uint8))
    master=arr(em/f"static/elyra_{view}_master_512x768.png")
    exact=bool((comp==master).all()); diff=int((comp!=master).any(axis=2).sum())
    ys,xs=np.where(master[:,:,3]>16)
    mo=master[master[:,:,3]==255][:,:3].astype(np.int32)
    colours=len(np.unique(mo[:,0]*65536+mo[:,1]*256+mo[:,2]))
    print(f"NOTE elyra.{view} recon_exact={exact} diff_px={diff} feet_bottom={ys.max()} colours={colours} checks={checks[view]}")
    chk(f"elyra.{view}.reconstruction_exact", exact, f"diff_px={diff}")
    chk(f"elyra.{view}.feet_736", int(ys.max())+1==736, f"exclusive_bottom={int(ys.max())+1}")
    chk(f"elyra.{view}.colours_match_checks", colours==checks[view]["master_colours"], f"{colours} vs {checks[view]['master_colours']}")
# not integrated claim: no elyra-merge dir in game
chk("elyra.not_integrated_dir", not (R/"game/assets/characters/elyra_merge_cycle18").exists())
print("NOTE elyra.manifest_exists", (em/"manifest.json").exists())

print(f"\nSUMMARY fails={len(fails)} {fails}")
sys.exit(1 if fails else 0)
