#!/usr/bin/env python3
"""Generate Q14 Blazium save corpus fixtures + manifest (deterministic)."""
import hashlib, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CORPUS = ROOT / "tests/corpus"
BASE = {"schema_version":1,"chapter":1,"sanctuary_id":"western_awakening",
 "sanctuary_pos":[292.0,416.0],"hp":100.0,"max_hp":100.0,"form":"dual_blades",
 "quest_flags":{},"quests":{"sq_west_second_bowl":{"state":"not_offered",
 "objective_index":0,"delivered_millow":False,"delivered_ford":False,
 "cart_home":False,"pot":"kitchen"}},"seen_dialogue":[],"playtime_sec":0.0,
 "saved_at_unix":0}
def v(**kw):
    d=json.loads(json.dumps(BASE)); d.update(kw); return d
# (id, raw_text_or_obj, expect_ok, expect_subset_of_state)
CASES=[
 ("01_fresh", v(), True, {"chapter":1,"form":"dual_blades","hp":100.0}),
 ("02_mid_briarford", v(sanctuary_id="briarford",hp=42.0,quest_flags={"flag_first_meal_done":True}), True, {"sanctuary_id":"briarford","hp":42.0}),
 ("03_post_boss", v(hp=17.0,quest_flags={"flag_remnant_defeated":True,"flag_dawnbrand":True},seen_dialogue=["ch1_intro","ch1_boss"]), True, {"hp":17.0}),
 ("04_quest_complete", v(quests={"sq_west_second_bowl":{"state":"complete","objective_index":4,"delivered_millow":False,"delivered_ford":False,"cart_home":False,"pot":"returned"}}), True, {}),
 ("05_v0_migrate", {"schema_version":0,"hp":5.0,"flags":{"flag_region_west_open":True}}, True, {"form":"dual_blades","hp":5.0}),
 ("06_newer_schema_refused", v(schema_version=99), False, {"chapter":1}),
 ("07_missing_version", {"hp":50.0}, False, {"chapter":1}),
 ("08_corrupt_truncated", "{ truncated corrupt", False, {}),
 ("09_non_dict", "[1,2,3]", False, {}),
 ("10_unknown_form", v(form="laser"), True, {"form":"dual_blades"}),
 ("11_hp_clamped", v(hp=99999.0), True, {"hp":100.0}),
 ("12_bad_flag_types", v(quest_flags={"good":True,"bad":"yes"}), True, {}),
 ("13_seen_dedupe", v(seen_dialogue=["a","a","b",7]), True, {}),
 ("14_empty_sanctuary", v(sanctuary_id="  "), True, {"sanctuary_id":"western_awakening"}),
 ("15_bad_quest_fields", v(quests={"sq_west_second_bowl":{"state":"bogus","objective_index":99,"pot":"moon"}}), True, {}),
 ("16_chapter_clamped", v(chapter=500), True, {"chapter":99}),
 ("17_unknown_keys_dropped", v(cheat_gold=9999), True, {}),
 ("18_negative_playtime", v(playtime_sec=-5.0), True, {"playtime_sec":0.0}),
]
CORPUS.mkdir(parents=True, exist_ok=True)
manifest={"corpus":"eclipsia-blazium-q14","corpusVersion":1,"schemaVersion":1,
 "status":"candidate","seededFrom":"authored-fixtures (not real-build seeding)",
 "cases":[]}
for cid, raw, ok, subset in CASES:
    text = raw if isinstance(raw,str) else json.dumps(raw,indent=1,sort_keys=True)
    p = CORPUS/f"{cid}.json"; p.write_text(text+"\n")
    manifest["cases"].append({"id":cid,"file":f"{cid}.json","expect_ok":ok,
      "expect_subset":subset,
      "sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
(CORPUS/"manifest.json").write_text(json.dumps(manifest,indent=1)+"\n")
print(f"corpus: {len(CASES)} cases")
