#!/usr/bin/env python3
"""Cycle 6 main-dialogue candidate checks. Dialogue lines only."""
import re, pathlib, sys
p = pathlib.Path(__file__).with_name("01-main-dialogue-text.md")
ink = re.search(r"```ink\n(.*?)```", p.read_text(), re.S).group(1)
rows=[]
for l in ink.splitlines():
    m=re.match(r"(?:- )?(.*?) #speaker:(\w+) #id:(\S+)(?: #trigger:(\S+))?$",l.strip())
    if m: rows.append(m.groups())  # text, speaker, id, trigger
checks=[]
def ck(name,ok): checks.append((name,bool(ok)))
ck("122 lines, unique IDs", len(rows)==122 and len({r[2] for r in rows})==122)
ck("speakers only elyra/nia/maren/alba/stage (cap: no new speaker)",
   {r[1] for r in rows}=={"elyra","nia","maren","alba","stage"})
ck("Tomas/Vey/Repairer/Trader silent in main spine",
   not any(re.search(r"\b(Tomas|Vey|Repairer|Trader)\b",r[0]) for r in rows))
ck("box contract: every line <=90 chars and <=15 words",
   all(len(r[0])<=90 and len(r[0].split())<=15 for r in rows))
banned=["Aevon","Seraphine","entity","creator","created you","divine weapon",
        "abomination","Cinder Halo","Umbral","respawn","sanctuary secured"," El "]
ck("no future-knowledge / early-reveal phrases in dialogue",
   not any(b.lower() in (" "+r[0]+" ").lower() for r in rows for b in banned))
ck("section32: no solid-weapon phrasing (blades hold/sing/looked at the blades)",
   not any(x in r[0] for r in rows for x in
           ["blades hold","blades sing","looked at the blades","her sword","grip","hilt"]))
ck("section32: gaps + formation + pieces staged/heard",
   all(any(x in r[0] for r in rows) for x in
       ["gaps between them","in formation","in pieces","hold their shape","snap into formation"]))
ids=[r[2] for r in rows]
ck("order: Dawnbrand resonance < naming < first meal",
   ids.index("ch1_sanc_012")<ids.index("ch1_name_003")<ids.index("ch1_meal_001"))
ck("Dawnbrand spoken once, by Maren, fallible ('may not fit')",
   [r[1] for r in rows if "Dawnbrand" in r[0]]==["maren"] and
   any("may not fit" in r[0] for r in rows))
ck("boss lead-in: Maren weak-point shout, Nia silent in intro",
   any(r[2]=="ch1_boss_003" and "corruption gathers" in r[0] for r in rows) and
   not any(r[1]=="nia" and r[2] in {f"ch1_boss_00{i}" for i in range(1,6)} for r in rows))
ck("guards: no Elyra/Dawnbrand/blades in escort guards",
   not any(re.search(r"Elyra|Dawnbrand|blade",r[0]) for r in rows if "early" in r[2] and "escort" in r[2]))
ck("Cycle5 deltas applied", all(any(x==r[0] for r in rows) for x in
   ["Memory... I cannot find it.",
    "I carried them the whole way. Alone would have been fine.",
    "Nia. That is Maren Holt. Healer. Worrying is his work."]))
for name,ok in checks: print(("PASS " if ok else "FAIL ")+name)
from collections import defaultdict
w=defaultdict(list)
for t,s,i,_ in rows:
    if s!="stage": w[s].append(len(t.split()))
print("voice words/line:",{k:round(sum(v)/len(v),1) for k,v in sorted(w.items())},
      "| max chars:",max(len(r[0]) for r in rows))
print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
sys.exit(0 if all(ok for _,ok in checks) else 1)
