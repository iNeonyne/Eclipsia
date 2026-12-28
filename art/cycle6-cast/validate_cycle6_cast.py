#!/usr/bin/env python3
"""Cycle6 cast validator: countable claims of unified shard-weapon spec.
Checks allocations.json + spec.md agreement. Does NOT prove art/readability.
Exit 0 = all PASS. --self-test runs mutations, each must FAIL validation.
"""
import copy, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
EXPECTED = {  # freeze-frame exact counts: (weapon, orbit, enhancement)
 "orbit_idle": (0,12,0), "morph_mid_orbit": (0,12,0),
 "dual_idle": (8,4,0), "dual_attack_active": (8,4,0), "dual_ultimate": (8,0,4),
 "sword_idle": (9,3,0), "sword_attack_active": (9,3,0), "sword_ultimate": (9,0,3),
 "scythe_idle": (10,2,0), "scythe_attack_active": (10,2,0), "scythe_ultimate": (10,0,2),
}
def validate(d, spec):
    f = []
    def chk(cond, msg):
        if not cond: f.append(msg)
    chk(d["status"] == "candidate_not_final", "status not candidate")
    chk(d["pool_total"] == 12, "pool != 12")
    chk(d["pool_sizes"] == {"L":4,"M":5,"S":3}, "pool sizes != 4L/5M/3S")
    chk(len(d["shard_ids"]) == 12 and len(set(d["shard_ids"])) == 12, "shard ids not 12 unique")
    chk(d["ppu"] == 256 and d["pure_2d"] is True, "not 256PPU pure2D")
    chk("hood-off" in d["elyra_identity"], "Elyra C hood-off missing")
    chk(all(v is False for v in d["solid_furniture"].values()), "solid furniture allowed")
    p = d["palette"]
    chk(p["saturated_scarf_purple_pct_weapon_layer"] == 0, "scarf purple in weapon layer")
    chk(p["red_pct_idle_weapon_layer"] == 0, "red in idle weapon layer")
    chk(p["selout_hex"] in p["crystal_ramp_hex"], "selout not in allowed crystal ramp")
    chk(p["radiance_gold_edge_max_pct"] <= 8 and p["ember_orange_edge_max_pct_skill_ult_only"] <= 8
        and p["void_indigo_black_edge_max_pct"] <= 12 and p["void_white_rim_required"], "edge budgets")
    g = d["gaps_source_px"]
    chk(g["rest_min"] >= 8 and g["hit_frame_min"] >= 6, "gap floors too small")
    chk(g["rest_min"] * g["shrink_test_factor"] >= g["shrink_test_min_clear_px"], "25% shrink gap <2px")
    chk(12 <= g["grip_gap_min"] <= g["grip_gap_max"] <= 20, "grip gap out of 12-20")
    ticks = d["morph_ticks_60hz"]
    chk(ticks[0]["start"] == 0 and ticks[-1]["end"] == 21, "morph not 0-21 ticks")
    chk(all(ticks[i]["end"] + 1 == ticks[i+1]["start"] for i in range(len(ticks)-1)), "morph phases not contiguous")
    chk(abs(d["morph_total_s"] - 0.35) < 1e-9 and d["switch_cooldown_s"] == 1.0, "morph/cooldown canon drift")
    chk(d["buffer_order"] == ["dash","ultimate","skill","form_switch","basic"], "buffer order")
    seen = set()
    for s in d["states"]:
        seen.add(s["id"])
        total = s["weapon"] + s["orbit"] + s["enhancement"]
        chk(total == 12, f"{s['id']}: total {total} != 12")
        chk(s["freeze_countable"] == 12, f"{s['id']}: freeze countable != 12")
        if s["id"] in EXPECTED:
            chk((s["weapon"], s["orbit"], s["enhancement"]) == EXPECTED[s["id"]],
                f"{s['id']}: counts {(s['weapon'],s['orbit'],s['enhancement'])} != {EXPECTED[s['id']]}")
        for part in ("weapon","orbit","enhancement"):
            chk(sum(s["sizes"][part].values()) == s[part], f"{s['id']}.{part}: size sum != count")
        for size, n in d["pool_sizes"].items():
            got = sum(s["sizes"][part].get(size, 0) for part in s["sizes"])
            chk(got == n, f"{s['id']}: size {size} {got} != pool {n} (shard resized/spawned)")
        floor = 6 if s["kind"] == "attack" else 8
        chk(s["min_gap_px"] >= floor, f"{s['id']}: min gap {s['min_gap_px']} < {floor}")
        if s.get("overlap_exception"):
            chk(s["form"] == "scythe" and s["overlap_exception"] == "crescent_only",
                f"{s['id']}: overlap exception outside scythe crescent")
    chk(seen == set(EXPECTED), f"state set mismatch: {seen ^ set(EXPECTED)}")
    chk(len(d["skills"]) == 9, "skill rows != 9")
    for sk in d["skills"]:
        chk(sk["used"] + sk["waiting"] == 12, f"skill {sk['id']}: used+waiting != 12")
    r = d["readability"]
    chk(r["backgrounds"] == ["white","light_marble","dark","battlefield"], "backgrounds")
    chk(r["grayscale_form_naming_required"] and r["directions_authored"] == 16
        and r["mirrored"] is False and r["face_core_covered"] is False, "readability flags")
    # spec.md agreement + superseded claims must not stand as rules
    for needle in ["exactly 12 shards", "4 + 4 = 8 weapon", "9 weapon + 3 orbiting",
                   "10 weapon + 2 orbiting", "translucent, segmented smear",
                   "No echo shards", "grayscale", "not final", "256 PPU",
                   "hood off/down", "Dawnbrand", "Forgeheart Aegis"]:
        chk(needle in spec, f"spec.md missing: {needle}")
    chk(not re.search(r"exactly 6 primary shards(?! total\" is \*\*superseded)", spec)
        or "superseded" in spec, "6-shard rule still standing")
    chk("opaque ~50 ms arc smear fills" not in spec, "opaque smear rule still standing")
    return f

def main():
    d = json.loads((HERE / "allocations.json").read_text())
    spec = (HERE / "spec.md").read_text()
    fails = validate(d, spec)
    for msg in fails: print("FAIL", msg)
    print(f"{'FAIL' if fails else 'PASS'} cycle6-cast spec validation ({len(d['states'])} states, {len(d['skills'])} skills, pool=12)")
    if "--self-test" in sys.argv:
        muts = []
        def mut(name, fn):
            m = copy.deepcopy(d); fn(m); muts.append((name, validate(m, spec)))
        mut("pool 6", lambda m: m.update(pool_total=6))
        mut("dual 3+3", lambda m: [s.update(weapon=6, orbit=6) for s in m["states"] if s["id"]=="dual_idle"])
        mut("ult spawns echo", lambda m: [s.update(enhancement=6) for s in m["states"] if s["id"]=="dual_ultimate"])
        mut("gap closed", lambda m: [s.update(min_gap_px=0) for s in m["states"] if s["id"]=="sword_idle"])
        mut("solid hilt", lambda m: m["solid_furniture"].update(hilt=True))
        mut("purple weapon", lambda m: m["palette"].update(saturated_scarf_purple_pct_weapon_layer=5))
        mut("shard resized", lambda m: [s["sizes"]["weapon"].update(L=4) for s in m["states"] if s["id"]=="dual_idle"])
        mut("skill leaks shard", lambda m: m["skills"][0].update(waiting=3))
        bad = [n for n, r in muts if not r]
        for n, r in muts: print(f"mutation {n}: {'caught' if r else 'MISSED'} ({len(r)} fails)")
        if bad: print("FAIL self-test missed:", bad); return 1
        print(f"PASS self-test {len(muts)}/{len(muts)} mutations caught")
    return 1 if fails else 0
if __name__ == "__main__":
    sys.exit(main())
