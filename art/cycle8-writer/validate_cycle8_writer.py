#!/usr/bin/env python3
"""Cycle8 writer validator: parse-source, read-only, mutation self-test.
Expected values are parsed from the dialogue/quest/registry files themselves,
never hardcoded counts. --mutations mutates in-memory copies; each must FAIL."""
import copy, json, pathlib, statistics, sys
ROOT = pathlib.Path.home() / "workspace/Eclipsia-Godot/data"

def load(p): return json.loads(pathlib.Path(p).read_text())

def run(main, side, trig, quest, voice):
    r = []
    def check(name, ok, detail=""):
        r.append((name, bool(ok), detail))
    seqs = main["sequences"] + side["sequences"]
    ids = [s["id"] for s in seqs]
    tids = [t["sequence_id"] for t in trig["sequences"]]
    check("trigger registry covers every sequence exactly once",
          sorted(ids) == sorted(tids) and len(tids) == len(set(tids)), f"{len(tids)}/{len(ids)}")
    src_trig = {s["id"]: s["trigger"] for s in seqs}
    check("registry source_trigger matches dialogue source",
          all(t["source_trigger"] == src_trig[t["sequence_id"]] for t in trig["sequences"]))
    check("every trigger complete (event/location/actors/repeat/retire)",
          all(t["event"] and t["location"] and t["actors_present"] and t["repeat"]
              and t["retire_at"] == "chapter1_close" and t["play_window"] == "ch1"
              for t in trig["sequences"]))
    # main chain order: each main sequence's requires are set by an earlier main sequence (or quest-open flags)
    set_so_far, order_ok = set(), True
    for t in trig["sequences"][:len(main["sequences"])]:
        if t["sequence_id"].startswith("ch1_early_"): continue
        if not set(t["requires_flags"]) <= set_so_far: order_ok = False
        set_so_far |= set(t["sets_on_finish"])
    check("main chain requires satisfied in authored order (§30)", order_ok, str(sorted(set_so_far)))
    early = {t["sequence_id"]: t for t in trig["sequences"] if "_early_" in t["sequence_id"]}
    check("early solo forbids found (nameless), escort requires found + forbids meal",
          all("flag_ch1_found_done" in t["forbids_flags"] for k, t in early.items() if k.endswith("_solo"))
          and all("flag_ch1_found_done" in t["requires_flags"] and "flag_first_meal_done" in t["forbids_flags"]
                  for k, t in early.items() if k.endswith("_escort")))
    check("early sequences set no main-chain flag",
          all(not (set(t["sets_on_finish"]) & set_so_far) for t in early.values()))
    # speakers / ledger / forbidden terms, parsed from voice ledger
    speakers = set()
    texts = []
    for s in seqs:
        for l in s["lines"]:
            if "speaker" in l: speakers.add(l["speaker"])
            if "text" in l: texts.append(l["text"])
            for o in l.get("options", []):
                speakers.add(o["speaker"]); texts.append(o["text"])
    for k in ("objectives", "barks", "journal", "reward"):
        texts += [x["text"] for x in side[k]]
    check("speakers == voice ledger (2/2, zero ambient)", speakers == set(voice["speakers"]), str(sorted(speakers)))
    blob = " ".join(texts).lower()
    hits = [t for t in voice["forbidden_in_ch1_player_text"] if t in blob]
    check("no forbidden reveal terms in Ch.1 player text", not hits, str(hits))
    alba = [l["text"].lower() for s in seqs for l in s["lines"] if l.get("speaker") == "alba"]
    leak = [t for t in alba if any(w in t for w in ("shard", "dawnbrand", "blade", "weapon", "crystal"))]
    check("Alba leak guard: no shard/weapon/origin knowledge in Alba lines", not leak, str(leak))
    # voice bands derived from source: Maren longest, Elyra shortest among main speakers
    by = {}
    for s in main["sequences"]:
        for l in s["lines"]:
            if "text" in l and l.get("speaker") not in (None, "stage"):
                by.setdefault(l["speaker"], []).append(len(l["text"].split()))
    avg = {k: statistics.mean(v) for k, v in by.items()}
    check("voice separation: Maren avg > Nia/Alba > Elyra", avg["maren"] > avg["nia"] > avg["elyra"]
          and avg["alba"] > avg["elyra"], str({k: round(v, 1) for k, v in avg.items()}))
    box=[l["text"] for s in seqs for l in s["lines"] if "text" in l]
    check("all dialogue box lines <=18 words", all(len(t.split()) <= 18 for t in box), f"max={max(len(t.split()) for t in box)}")
    # quest machine
    states = set(side["state_schema"]["state"])
    trans = quest["transitions"]
    check("quest transitions use declared states only",
          all(t["from"] in states and t["to"] in states for t in trans))
    reach, frontier = {"not_offered"}, ["not_offered"]
    while frontier:
        cur = frontier.pop()
        for t in trans:
            if t["from"] == cur and t["to"] not in reach:
                reach.add(t["to"]); frontier.append(t["to"])
    check("quest complete reachable; abandon->reaccept loop present",
          "complete" in reach and any(t["from"] == "abandoned" and t["to"] == "active" for t in trans))
    check("quest opens_after_flags == dialogue source (§31.1)",
          quest["opens_after_flags"] == side["opens_after_flags"] == ["flag_first_meal_done", "flag_region_west_open"])
    comp = [t for t in trans if t["to"] == "complete"]
    check("complete scene staging: both NPCs physically at Briarford (no teleport speakers)",
          comp and "npc_repairer_at_briarford" in comp[0]["event"] and "npc_trader_at_briarford" in comp[0]["event"])
    check("either-order deliveries (both delivery transitions from active, no order gate)",
          sum(1 for t in trans if t["from"] == "active" and ("delivered_millow" in str(t.get("sets", {}))
              or "delivered_ford" in str(t.get("sets", {})))) == 2)
    jrnl = [j["text"] for j in side["journal"] if j["id"]=="jrnl_sq_west_second_bowl_complete"][0]
    check("completion journal == §31.4 witnessed-facts wording",
          jrnl.startswith("Alba fed me before she knew whether I would stay"))
    return r

def main():
    docs = [load(ROOT / "dialogue_ch1_main.json"), load(ROOT / "dialogue_sq_west_second_bowl.json"),
            load(ROOT / "dialogue/triggers_ch1.json"), load(ROOT / "quests/sq_west_second_bowl.json"),
            load(ROOT / "dialogue/voice_knowledge_ch1.json")]
    if "--mutations" in sys.argv:
        muts = []
        d = copy.deepcopy(docs); d[2]["sequences"].pop(); muts.append(("drop trigger", d))
        d = copy.deepcopy(docs); d[0]["sequences"][0]["lines"][1]["text"] = "Aevon created me."; muts.append(("forbidden reveal", d))
        d = copy.deepcopy(docs); next(l for s in d[0]["sequences"] for l in s["lines"] if l.get("speaker")=="alba")["text"]="Your shards, child."; muts.append(("alba leak line", d))
        d = copy.deepcopy(docs); d[3]["transitions"] = [t for t in d[3]["transitions"] if t["to"] != "complete"]; muts.append(("quest never completes", d))
        d = copy.deepcopy(docs); d[2]["sequences"][10]["forbids_flags"] = []; muts.append(("early solo ungated", d))
        ok = True
        for name, d in muts:
            fails = [n for n, p, _ in run(*d) if not p]
            print(f"{'PASS' if fails else 'FAIL'} mutation[{name}] detected by {fails}")
            ok &= bool(fails)
        return 0 if ok else 1
    r = run(*docs)
    for n, p, det in r: print(f"{'PASS' if p else 'FAIL'} {n} {det}")
    print(f"{sum(p for _, p, _ in r)}/{len(r)} PASS")
    return 0 if all(p for _, p, _ in r) else 1

if __name__ == "__main__": sys.exit(main())
