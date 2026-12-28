import pathlib, sys
H=pathlib.Path.home()
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
gdd=(H/"workspace/ruinlight-design/gdd-canon.md").read_text()
vc=(H/"workspace/ruinlight-design/content/voice-cards-core.md").read_text()
sq=(H/"workspace/ruinlight-design/content/side-quests-and-environment.md").read_text()
d1=(H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/01_LORE_WORLD_BIBLE.md").read_text()
d2=(H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/02_STORY_BIBLE.md").read_text()
pack={p.name:p.read_text() for p in (H/"workspace/your_files/cycle5-writer").glob("*.md")}
ck("gdd §31 present","# 31. CYCLE 4 WRITER CANON INTEGRATION" in gdd)
ck("gdd D-X1 + ledger 2/2","D-X1 upheld" in gdd and "cap 2/2, full" in gdd)
ck("gdd play_window ageing","play_window: ch1" in gdd)
ck("gdd journal supersession","before she knew whether" in gdd)
ck("voice cards repairer+trader","Repairer (Millow" in vc and "Trader (ford camp" in vc)
ck("side-quest journal replaced","Alba fed me before she knew whether I would stay" in sq and "before she knew my name. Today" not in sq)
ck("side-quest play window","Play window (Cycle 4/5" in sq)
ck("handoff 01 pointer","Cycle 4/5 writer integration" in d1)
ck("handoff 02 pointer","Cycle 4/5 writer integration" in d2)
deltas=[("I carried them the whole way. Alone would have been fine.",57),
("Nia. That is Maren Holt. Healer. Worrying is his work.",54),
("Memory... I cannot find it.",27),
("Two bowls. Then we push the cart home.",38),
("Cart comes home when it is fed, child.",38)]
for text,n in deltas: ck(f"delta len {n}: {text[:24]}",len(text)==n and text in pack["02-ch1-polish-deltas.md"])
ck("notice delta present","SECONDS ARE NOT A DEBT" in pack["02-ch1-polish-deltas.md"])
allpack=" ".join(pack.values())
for bad in ["Aevon created","entity wants","Seraphine protects","respawn","Cinder Halo in Chapter 1"]:
    ck(f"no reveal: {bad}",bad not in allpack)
ck("later outline no dialogue tables","no dialogue drafted" in pack["03-later-chapters-outline.md"].lower())
ck("tomas quarantined stated","quarantined" in allpack)
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{len(checks)-len(failed)}/{len(checks)} checks PASS")
sys.exit(1 if failed else 0)
