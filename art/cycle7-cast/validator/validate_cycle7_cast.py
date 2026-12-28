#!/usr/bin/env python3
"""Cycle 7 cast validator — hardened against Cycle 6 QC semantic holes.

Cycle 6 validator was JSON arithmetic + spec token presence; independent QC
caught 13/18 extra mutations. Missed: renaming dawnbrand_arc, rest_min >
rest_max, opaque-smear token in JSON, skill basics change, and appending
contradictory solid-hilt/echo sentences to spec.md.

Hardening (this file):
 1. Strict schema: exact key sets at every level, exact types (bool != int),
    duplicate JSON keys rejected. Any injected token/key fails.
 2. Exact registry: every state/skill id maps to its exact form, counts,
    size split, gap, detail string, basics enum. Renames/swaps fail even
    when arithmetic still sums to 12.
 3. Template parse of the spec source: headings, skill table, morph table,
    pool/gap/palette/buffer/smear sentences are PARSED into values and
    cross-checked against allocations.json. Mutating either source alone
    fails; token presence alone never passes.
 4. Contradiction scan: clause-level scan of spec.md AND every JSON string
    for affirmative forbidden claims (solid hilt, echo shards, opaque
    smear, 6-pool, purple mass, mirrored, ...). Negation only exempts when
    it governs the clause; "no longer ... but ..." tricks do not exempt.
 5. Invariants kept from Cycle 6 (conservation, ordering, floors, shrink).

Status: candidate_not_final. This proves spec/JSON internal consistency
only — no art, pixel, in-engine, or device claim. Exit 0 = PASS.
Usage: validate_cycle7_cast.py [--allocations P] [--spec P]
"""
import argparse, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent

# ---------------------------------------------------------------- registry
# state id -> (form, kind, weapon, orbit, enhancement, min_gap, detail|None,
#              overlap_exception|None, sizes weapon/orbit/enhancement)
STATES = {
 "orbit_idle":        ("none","idle",0,12,0,8,None,None,
                       ({},{"L":4,"M":5,"S":3},{})),
 "morph_mid_orbit":   ("switching","morph",0,12,0,8,None,None,
                       ({},{"L":4,"M":5,"S":3},{})),
 "dual_idle":         ("dual","idle",8,4,0,8,"4+4",None,
                       ({"L":2,"M":4,"S":2},{"L":2,"M":1,"S":1},{})),
 "dual_attack_active":("dual","attack",8,4,0,6,"4+4",None,
                       ({"L":2,"M":4,"S":2},{"L":2,"M":1,"S":1},{})),
 "dual_ultimate":     ("dual","ultimate",8,0,4,8,
                       "4+4 primary, 2+2 phantom/wing",None,
                       ({"L":2,"M":4,"S":2},{},{"L":2,"M":1,"S":1})),
 "sword_idle":        ("sword","idle",9,3,0,8,
                       "7 blade + 2 shard crossguard, telekinetic grip gap",None,
                       ({"L":3,"M":4,"S":2},{"L":1,"M":1,"S":1},{})),
 "sword_attack_active":("sword","attack",9,3,0,6,
                       "7 blade + 2 shard crossguard",None,
                       ({"L":3,"M":4,"S":2},{"L":1,"M":1,"S":1},{})),
 "sword_ultimate":    ("sword","ultimate",9,0,3,8,
                       "7 blade + 2 guard + 1 greatblade extension + 2 wing",None,
                       ({"L":3,"M":4,"S":2},{},{"L":1,"M":1,"S":1})),
 "scythe_idle":       ("scythe","idle",10,2,0,8,
                       "6 crescent (authored overlap) + 4 segmented shaft",
                       "crescent_only",
                       ({"L":3,"M":4,"S":3},{"L":1,"M":1},{})),
 "scythe_attack_active":("scythe","attack",10,2,0,6,
                       "6 crescent + 4 shaft","crescent_only",
                       ({"L":3,"M":4,"S":3},{"L":1,"M":1},{})),
 "scythe_ultimate":   ("scythe","ultimate",10,0,2,8,
                       "6 crescent + 4 shaft + 1 crescent extension + 1 wing accent",
                       "crescent_only",
                       ({"L":3,"M":4,"S":3},{},{"L":1,"M":1})),
}
# skill id -> (spec display name, form, used, waiting, basics, waiting_detail|None)
SKILLS = {
 "dawnbrand_arc":   ("Dawnbrand Arc","dual",8,4,"after_return",None),
 "twinfall_cross":  ("Twinfall Cross","dual",8,4,"after_return",None),
 "radiant_waltz":   ("Radiant Waltz","dual",8,4,"unavailable_during",None),
 "emberfall_cleave":("Emberfall Cleave","sword",9,3,"after_return",None),
 "cinder_halo":     ("Cinder Halo","sword",7,5,"unavailable_until_restack",
                     "2 guard at hand + 3 orbit"),
 "forgeheart_aegis":("Forgeheart Aegis","sword",12,0,"unavailable_during",
                     "all 12 dome plates, continuous shield volume, gapped "
                     "plates, true-radius edge ring"),
 "umbral_lance":    ("Umbral Lance","scythe",6,6,"provisional_reduced_candidate",
                     "4 shaft + 2 orbit; provisional regrowth from 2 orbit + 2 "
                     "lent shaft shards until lance shards return"),
 "grave_orbit":     ("Grave Orbit","scythe",6,6,"unavailable_during",
                     "4 shaft + 2 orbit"),
 "reapers_toll":    ("Reaper's Toll","scythe",10,2,"after_return",None),
}
TOP_KEYS = {"buffer_order","elyra_identity","gaps_source_px","morph_ticks_60hz",
  "morph_total_s","palette","pool_sizes","pool_total","ppu","pure_2d",
  "readability","shard_ids","skills","solid_furniture","states","status",
  "switch_cooldown_s"}
HEADINGS = [
 "# Eclipsia Cycle 6 — Unified Shard-Weapon Art Spec (CAST/AUDIO/UI, Q4/Q6)",
 "## 1. Resolution of 6 vs 12 — the pool is 12 total (B1)",
 "## 2. Identity invariants (unchanged, restated once)",
 "## 3. Freeze-frame countable shards — exact counts per form",
 "### 3.1 Dual Blades — Radiance, Ch.1 (Gate 1A form)",
 "### 3.2 Sword — Ember, Ch.2",
 "### 3.3 Scythe — Void, Ch.4",
 "### 3.4 Orbit / morph freeze frames",
 "## 4. Gaps — the signature, one metrics block (B6)",
 "## 5. States: idle / assemble / attack / morph / scatter (B2, B5)",
 "### 5.1 State machine (one place, binding)",
 "### 5.2 Morph (form switch) — one phase table, in ticks",
 "### 5.3 Attack — swing truth, one joint rule (B2)",
 "## 6. Ultimate — same 12 shards, no echo exception (B3)",
 "## 7. Skill allocations at 12 (B4 — every skill declares its shards)",
 "## 8. Palette — exact ramp, validator classification (B7)",
 "## 9. Readability — phone + grayscale (candidate tests, NOT RUN here)",
 "## 10. Validator criteria (maker runs; independent QC re-runs)",
 "## 11. Open / unresolved (labelled, not canon)",
]

FORBIDDEN = [  # (regex, label) — affirmative claim = contradiction
 (r"\bsolid\s+(hilt|shaft|pole|blade|weapon|ring|beam|sword|handle)\b","solid furniture"),
 (r"\bforged\s+hilt\b","forged hilt"),
 (r"\bcontinuous\s+blade\b","continuous blade"),
 (r"\bgrip\s+wrap\b","grip wrap"),
 (r"\bpommel\b","pommel"),
 (r"\bscabbard\b","scabbard"),
 (r"\bmetal\s+crossguard\b","metal crossguard"),
 (r"\becho\s+shards?\b","echo shards"),
 (r"\bopaque\b[^.;]{0,40}\b(smear|arc)\b","opaque smear"),
 (r"\b(smear|arc)\b[^.;]{0,40}\bopaque\b","opaque smear"),
 (r"\bfills?\b[^.;]{0,40}\bopaquely\b","opaque gap fill"),
 (r"\bexactly\s+6\b[^.;]{0,30}\bshards?\b","6-shard pool"),
 (r"\b6[-\s]shard\s+pool\b","6-shard pool"),
 (r"\bextra\s+shards?\s+(appear|spawn|are\s+added)\b","spawned extra shards"),
 (r"\bspawn\w*\b[^.;]{0,30}\bshards?\b","spawned shards"),
 (r"\b(purple|red|gold)\s+(shard|weapon)\s+mass\b","coloured shard mass"),
 (r"\bpurple\s+(shards?|weapon|glow)\b","purple weapon"),
 (r"\bred\s+shards?\b","red shards"),
 (r"\bgold\s+mass\b","gold mass"),
 (r"\bhandle\s+shard\b","handle shard"),
 (r"\bgrips?\s+(a|the)\s+handle\b","gripped handle"),
 (r"\bpermanently\s+in\s+(her\s+)?hand\b","permanent in-hand weapon"),
 (r"\bhood\s+(up|on)\b","hood up (identity)"),
 (r"\b128\s*PPU\b","128 PPU"),
 (r"\bmirrored\s+(directions?|frames?|sprites?)\b","mirrored frames"),
 (r"\b8\s+(directions|facings)\b","8 directions"),
]
NEG = re.compile(r"\b(no|never|not|without|deleted|superseded|must\s+not|"
                 r"is\s+raised\s+to|fail)\b", re.I)

def contradiction_scan(text, source, fails):
    """Clause-level: a forbidden pattern fails unless a governing negation
    precedes it in the same clause. 'no longer', 'not X but Y' and
    'instead' void the negation (they affirm the forbidden claim)."""
    t = re.sub(r"(\d)\.(\d)", r"\1·\2", text)          # protect decimals
    t = t.replace("**", "").replace("`", "")
    # join hard-wrapped lines into logical units first (a negation may sit
    # on the previous wrapped line); bullets/headings/table rows/blank
    # lines start a new unit, continuation lines append to it.
    units, cur = [], ""
    for ln in t.splitlines():
        s = ln.strip()
        if not s:
            if cur: units.append(cur); cur = ""
        elif s.startswith(("#", "|")) or re.match(r"^[-*]\s", s) \
                or re.match(r"^\d+\.\s", s):
            if cur: units.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}" if cur else s
    if cur: units.append(cur)
    clauses = [c for u in units
               for c in re.split(r"(?<=[.!?])\s+|;\s*", u)]
    for clause in clauses:
        low = clause.lower()
        for pat, label in FORBIDDEN:
            for m in re.finditer(pat, low):
                before = low[max(0, m.start()-160):m.start()]
                negs = list(NEG.finditer(before))
                exempt = False
                if negs:
                    last = negs[-1]
                    between = before[last.end():]
                    if (not re.search(r"\b(but|instead)\b", between)
                            and not before[last.start():].startswith("no longer")):
                        exempt = True
                # postposed supersession: '"exactly 6 ... " is superseded
                # and deleted as a rule' — only within the same clause
                after = low[m.end():m.end()+80]
                if re.search(r"\b(superseded|deleted as a rule)\b", after):
                    exempt = True
                if not exempt:
                    fails.append(f"contradiction.{source}: affirmative "
                                 f"'{label}' in: {clause.strip()[:110]!r}")

# ---------------------------------------------------------------- helpers
def is_int(x): return isinstance(x, int) and not isinstance(x, bool)
def is_num(x): return (isinstance(x, (int, float)) and not isinstance(x, bool))

def exact_keys(obj, keys, where, fails):
    if not isinstance(obj, dict):
        fails.append(f"schema.{where}: not an object"); return False
    if set(obj) != set(keys):
        fails.append(f"schema.{where}: keys {sorted(set(obj)^set(keys))} "
                     f"extra/missing (exact schema, no injected tokens)")
        return False
    return True

# ---------------------------------------------------------------- JSON side
def validate_json(d, fails):
    def chk(c, msg):
        if not c: fails.append(msg)
    if not exact_keys(d, TOP_KEYS, "top", fails):
        return
    chk(d["status"] == "candidate_not_final", "registry.status: not candidate_not_final")
    chk(is_int(d["pool_total"]) and d["pool_total"] == 12, "registry.pool_total: != 12")
    chk(d["pool_sizes"] == {"L":4,"M":5,"S":3}, "registry.pool_sizes: != 4L/5M/3S")
    chk(d["shard_ids"] == ["L1","L2","L3","L4","M1","M2","M3","M4","M5",
                           "S1","S2","S3"], "registry.shard_ids: exact id list changed")
    chk(is_int(d["ppu"]) and d["ppu"] == 256 and d["pure_2d"] is True,
        "registry.ppu: not 256 PPU pure 2D")
    chk(d["elyra_identity"] == "C Battlefield Wanderer hood-off/down",
        "registry.elyra_identity: exact identity string changed")
    chk(d["buffer_order"] == ["dash","ultimate","skill","form_switch","basic"],
        "registry.buffer_order: changed")
    chk(is_num(d["morph_total_s"]) and abs(d["morph_total_s"]-0.35) < 1e-9
        and is_num(d["switch_cooldown_s"]) and d["switch_cooldown_s"] == 1.0,
        "registry.morph_cooldown: 0.35s/1.0s canon drift")

    if exact_keys(d["solid_furniture"],
                  {"continuous_blade","grip_wrap","hilt","metal_crossguard",
                   "pommel","scabbard","solid_shaft"}, "solid_furniture", fails):
        chk(all(v is False for v in d["solid_furniture"].values()),
            "invariant.solid_furniture: a solid item is allowed")

    p = d["palette"]
    if exact_keys(p, {"crystal_ramp_hex","ember_orange_edge_max_pct_skill_ult_only",
                      "radiance_gold_edge_max_pct","red_pct_idle_weapon_layer",
                      "saturated_scarf_purple_pct_weapon_layer","selout_hex",
                      "void_indigo_black_edge_max_pct","void_white_rim_required"},
                  "palette", fails):
        chk(p["crystal_ramp_hex"] == ["#FFFFFF","#F4F2FA","#D8D3E6","#A9A3C0","#2A2135"],
            "registry.palette.ramp: exact crystal ramp changed")
        chk(p["selout_hex"] == "#2A2135" and p["selout_hex"] in p["crystal_ramp_hex"],
            "registry.palette.selout: not the allowed ramp selout")
        chk(p["saturated_scarf_purple_pct_weapon_layer"] == 0,
            "invariant.palette: scarf purple in weapon layer")
        chk(p["red_pct_idle_weapon_layer"] == 0,
            "invariant.palette: red in idle weapon layer")
        chk(p["radiance_gold_edge_max_pct"] == 8
            and p["ember_orange_edge_max_pct_skill_ult_only"] == 8
            and p["void_indigo_black_edge_max_pct"] == 12
            and p["void_white_rim_required"] is True,
            "registry.palette.edge_budgets: != 8/8/12 + white rim")

    g = d["gaps_source_px"]
    if exact_keys(g, {"attack_apex_multiplier","grip_gap_max","grip_gap_min",
                      "hit_frame_min","rest_max","rest_min","shrink_test_factor",
                      "shrink_test_min_clear_px"}, "gaps", fails):
        chk(all(is_num(v) for v in g.values()), "schema.gaps: non-numeric gap value")
        chk(g == {"attack_apex_multiplier":1.6,"grip_gap_max":20,"grip_gap_min":12,
                   "hit_frame_min":6,"rest_max":14,"rest_min":8,
                   "shrink_test_factor":0.25,"shrink_test_min_clear_px":2},
            "registry.gaps: exact gap metrics changed")
        # ordering invariants — the Cycle 6 hole: rest_min > rest_max passed
        chk(g["rest_min"] <= g["rest_max"],
            f"invariant.gaps.order: rest_min {g['rest_min']} > rest_max {g['rest_max']}")
        chk(g["grip_gap_min"] <= g["grip_gap_max"],
            "invariant.gaps.order: grip_gap_min > grip_gap_max")
        chk(g["hit_frame_min"] <= g["rest_min"] and g["rest_min"] >= 8
            and g["hit_frame_min"] >= 6, "invariant.gaps.floors: gap floors too small")
        chk(12 <= g["grip_gap_min"] and g["grip_gap_max"] <= 20,
            "invariant.gaps.grip: grip gap out of 12-20")
        chk(g["rest_min"] * g["shrink_test_factor"] >= g["shrink_test_min_clear_px"],
            "invariant.gaps.shrink: 25% shrink gap < 2px")

    ticks = d["morph_ticks_60hz"]
    chk(ticks == [{"end":5,"phase":"break","start":0},
                  {"end":14,"phase":"orbit","start":6},
                  {"end":19,"phase":"assemble","start":15},
                  {"end":21,"phase":"settle","start":20}],
        "registry.morph_ticks: exact phase table changed")
    if isinstance(ticks, list) and ticks and all(isinstance(t, dict) for t in ticks):
        chk(all(ticks[i]["end"]+1 == ticks[i+1]["start"]
                for i in range(len(ticks)-1)),
            "invariant.morph_ticks: phases not contiguous")

    r = d["readability"]
    if exact_keys(r, {"backgrounds","directions_authored","face_core_covered",
                      "glance_s","grayscale_form_naming_required","mirrored","smear"},
                  "readability", fails):
        chk(r == {"backgrounds":["white","light_marble","dark","battlefield"],
                  "directions_authored":16,"face_core_covered":False,
                  "glance_s":0.7,"grayscale_form_naming_required":True,
                  "mirrored":False,
                  "smear":"translucent_segmented_per_shard_path_shards_on_top_"
                          "outer_boundary_equals_hit_arc_below_telegraph_edges"},
            "registry.readability: exact readability/smear values changed "
            "(opaque-smear token or flag drift)")

    # states: exact registry + conservation
    seen = []
    for s in d["states"] if isinstance(d["states"], list) else []:
        if not isinstance(s, dict) or "id" not in s:
            fails.append("schema.states: state without id"); continue
        seen.append(s["id"])
        exp = STATES.get(s["id"])
        if exp is None:
            fails.append(f"registry.states: unknown/renamed state id {s['id']!r}")
            continue
        form, kind, w, o, e, gap, detail, overlap, sizes = exp
        want_keys = {"enhancement","form","freeze_countable","id","kind",
                     "min_gap_px","orbit","sizes","weapon"}
        if detail is not None: want_keys.add("detail")
        if overlap is not None: want_keys.add("overlap_exception")
        exact_keys(s, want_keys, f"states.{s['id']}", fails)
        got = (s.get("form"), s.get("kind"), s.get("weapon"), s.get("orbit"),
               s.get("enhancement"), s.get("min_gap_px"), s.get("detail"),
               s.get("overlap_exception"))
        chk(got == (form, kind, w, o, e, gap, detail, overlap),
            f"registry.states.{s['id']}: {got} != exact {(form,kind,w,o,e,gap,detail,overlap)}")
        chk(s.get("freeze_countable") == 12,
            f"invariant.states.{s['id']}: freeze_countable != 12")
        if isinstance(s.get("sizes"), dict):
            exact_keys(s["sizes"], {"weapon","orbit","enhancement"},
                       f"states.{s['id']}.sizes", fails)
            got_sizes = tuple(s["sizes"].get(k) for k in
                              ("weapon","orbit","enhancement"))
            chk(got_sizes == sizes,
                f"registry.states.{s['id']}.sizes: {got_sizes} != exact {sizes}")
            for part in ("weapon","orbit","enhancement"):
                sub = s["sizes"].get(part) or {}
                chk(all(k in "LMS" and len(k) == 1 and is_int(v) and v > 0
                        for k, v in sub.items()),
                    f"schema.states.{s['id']}.sizes.{part}: bad size class/count")
                chk(sum(sub.values()) == s.get(part),
                    f"invariant.states.{s['id']}.{part}: size sum != count")
            for size, n in (("L",4),("M",5),("S",3)):
                total = sum((s["sizes"].get(part) or {}).get(size, 0)
                            for part in s["sizes"])
                chk(total == n,
                    f"invariant.states.{s['id']}: size {size} {total} != pool {n} "
                    f"(shard resized/spawned)")
        if all(is_int(s.get(k)) for k in ("weapon","orbit","enhancement")):
            chk(s["weapon"]+s["orbit"]+s["enhancement"] == 12,
                f"invariant.states.{s['id']}: total != 12")
    chk(sorted(seen) == sorted(STATES) and len(seen) == len(set(seen)),
        f"registry.states: state id set mismatch {sorted(set(seen)^set(STATES))} "
        f"(missing/renamed/duplicate)")

    # skills: exact registry — rename/basics/swap all fail
    seen = []
    for sk in d["skills"] if isinstance(d["skills"], list) else []:
        if not isinstance(sk, dict) or "id" not in sk:
            fails.append("schema.skills: skill without id"); continue
        seen.append(sk["id"])
        exp = SKILLS.get(sk["id"])
        if exp is None:
            fails.append(f"registry.skills: unknown/renamed skill id {sk['id']!r} "
                         f"(e.g. dawnbrand_arc renamed)")
            continue
        _name, form, used, waiting, basics, wdetail = exp
        want_keys = {"basics","form","id","used","waiting"}
        if wdetail is not None: want_keys.add("waiting_detail")
        exact_keys(sk, want_keys, f"skills.{sk['id']}", fails)
        got = (sk.get("form"), sk.get("used"), sk.get("waiting"),
               sk.get("basics"), sk.get("waiting_detail"))
        chk(got == (form, used, waiting, basics, wdetail),
            f"registry.skills.{sk['id']}: {got} != exact "
            f"{(form,used,waiting,basics,wdetail)} (basics/allocation drift)")
        if is_int(sk.get("used")) and is_int(sk.get("waiting")):
            chk(sk["used"]+sk["waiting"] == 12,
                f"invariant.skills.{sk['id']}: used+waiting != 12")
    chk(sorted(seen) == sorted(SKILLS) and len(seen) == len(set(seen)),
        f"registry.skills: skill id set mismatch {sorted(set(seen)^set(SKILLS))} "
        f"(missing/renamed/duplicate)")

    # every JSON string through the contradiction scan
    def walk(x):
        if isinstance(x, str): yield x
        elif isinstance(x, dict):
            for v in x.values(): yield from walk(v)
        elif isinstance(x, list):
            for v in x: yield from walk(v)
    for s in walk(d):
        contradiction_scan(s.replace("_", " "), "json", fails)

# ---------------------------------------------------------------- spec side
def norm(spec):
    return re.sub(r"\s+", " ", spec.replace("**", "").replace("`", ""))

def parse_spec(spec, d, fails):
    def chk(c, msg):
        if not c: fails.append(msg)
    headings = [ln.rstrip() for ln in spec.splitlines()
                if re.match(r"^#{1,3} ", ln)]
    chk(headings == HEADINGS,
        "spec.parse.headings: section template changed "
        f"(got {len(headings)} headings, want {len(HEADINGS)} exact)")
    n = norm(spec)

    def grab(pat, label, cast=int):
        m = re.search(pat, n)
        if not m:
            fails.append(f"spec.parse.{label}: normative sentence not found/changed")
            return None
        return tuple(cast(x) for x in m.groups())

    pool = grab(r"exactly (\d+) shards exist in total[^:]*: (\d+) Large / "
                r"(\d+) Medium / (\d+) Small", "pool")
    if pool:
        chk(pool == (12,4,5,3) and pool[0] == d.get("pool_total")
            and pool[1:] == tuple(d.get("pool_sizes", {}).get(k) for k in "LMS"),
            f"crosscheck.pool: spec {pool} != JSON 12/4L5M3S")
    counts = {
      "dual_idle":    grab(r"(\d+) \+ (\d+) = (\d+) weapon[^.]*?(\d+) orbiting",
                           "dual_counts"),
      "dual_ult":     grab(r"(\d+) primary \(\d+\+\d+\) \+ (\d+) enhancement"
                           r"[^.]*?\+ (\d+) orbit = (\d+)", "dual_ult"),
      "sword_idle":   grab(r"(\d+) weapon \+ (\d+) orbiting = (\d+)", "sword_counts"),
      "sword_ult":    grab(r"(\d+) weapon \+ (\d+) enhancement[^.]*?\+ (\d+) orbit = (\d+)",
                           "sword_ult"),
      "scythe_idle":  grab(r"(\d+) weapon \+ (\d+) orbiting = (\d+)", "scythe_counts"),
      "scythe_ult":   grab(r"(\d+) weapon \+ (\d+) enhancement[^.]*?\+ (\d+) orbit = (\d+)",
                           "scythe_ult"),
      "orbit":        grab(r"(\d+) orbiting, (\d+) weapon", "orbit_counts"),
    }
    # sword/scythe idle+ult regexes are order-sensitive: re-grab by section
    def section(start, end):
        i, j = n.find(start), n.find(end)
        return n[i:j] if 0 <= i < j else ""
    sword = section("3.2 Sword", "3.3 Scythe")
    scythe = section("3.3 Scythe", "3.4 Orbit")
    for label, sec, idle_want, ult_want in (
            ("sword", sword, (9,3,12), (9,3,0,12)),
            ("scythe", scythe, (10,2,12), (10,2,0,12))):
        m = re.search(r"(\d+) weapon \+ (\d+) orbiting = (\d+)", sec)
        chk(bool(m) and tuple(map(int, m.groups())) == idle_want,
            f"crosscheck.{label}_idle: spec counts != {idle_want}")
        m = re.search(r"(\d+) weapon \+ (\d+) enhancement[^.]*?\+ (\d+) orbit = (\d+)", sec)
        chk(bool(m) and tuple(map(int, m.groups())) == ult_want,
            f"crosscheck.{label}_ult: spec counts != {ult_want}")
    if counts["dual_idle"]:
        chk(counts["dual_idle"] == (4,4,8,4),
            f"crosscheck.dual_idle: spec {counts['dual_idle']} != (4,4,8,4)")
    if counts["dual_ult"]:
        chk(counts["dual_ult"] == (8,4,0,12),
            f"crosscheck.dual_ult: spec {counts['dual_ult']} != (8,4,0,12)")
    if counts["orbit"]:
        chk(counts["orbit"] == (12,0), "crosscheck.orbit: spec != 12 orbiting/0 weapon")

    gaps = d.get("gaps_source_px", {})
    rest = grab(r"Resting gap width (\d+)–(\d+) px", "gap_rest")
    grip = grab(r"Grip gap (\d+)–(\d+) px", "gap_grip")
    hit  = grab(r"Hit-frame minimum gap ≥(\d+) px", "gap_hit")
    if rest: chk(rest == (gaps.get("rest_min"), gaps.get("rest_max")) == (8,14),
                 f"crosscheck.gaps.rest: spec {rest} != JSON (8,14)")
    if grip: chk(grip == (gaps.get("grip_gap_min"), gaps.get("grip_gap_max")) == (12,20),
                 f"crosscheck.gaps.grip: spec {grip} != JSON (12,20)")
    if hit:  chk(hit == (gaps.get("hit_frame_min"),) == (6,),
                 f"crosscheck.gaps.hit: spec {hit} != JSON (6,)")

    morph = grab(r"(\d+\.\d+) s morph = (\d+) ticks @60 Hz, (\d+\.\d+) s switch cooldown",
                 "morph", cast=float)
    if morph:
        chk(morph == (0.35,21.0,1.0), f"crosscheck.morph: spec {morph} != 0.35/21/1.0")
    chk("dash > ultimate > skill > form-switch > basic" in n,
        "spec.parse.buffer_order: normative order sentence changed")
    chk(re.search(r"translucent, segmented smear.*?outer boundary equals the "
                  r"hit arc.*?countable on top.*?telegraph edges render above", n)
        is not None,
        "spec.parse.smear: translucent segmented smear rule changed/missing")
    chk("CANDIDATE SPEC ONLY — not final" in n,
        "spec.parse.status: candidate/not-final status line changed")
    chk("hood off/down" in n and "256 PPU" in n and "16 directions, never mirrored" in n,
        "spec.parse.identity: hood-off/256PPU/16-direction rule changed")

    # palette: parse §8 hexes + budgets, cross-check JSON
    sec8 = section("## 8. Palette", "## 9. Readability")
    hexes = re.findall(r"#[0-9A-Fa-f]{6}", sec8)[:5]
    chk([h.upper() for h in hexes] ==
        [h.upper() for h in d.get("palette", {}).get("crystal_ramp_hex", [])]
        == ["#FFFFFF","#F4F2FA","#D8D3E6","#A9A3C0","#2A2135"],
        f"crosscheck.palette.ramp: spec §8 hexes {hexes} != JSON ramp")
    for pat, want, label in (
            (r"Radiance white-gold edge ≤(\d+)%", 8, "radiance"),
            (r"Ember orange-red edge ≤(\d+)%", 8, "ember"),
            (r"Void indigo-black edge ≤(\d+)%", 12, "void")):
        m = re.search(pat, sec8)
        chk(bool(m) and int(m.group(1)) == want,
            f"crosscheck.palette.{label}: spec budget != {want}%")

    # morph table: parse rows, cross-check JSON ticks
    rows = []
    in_morph = False
    for ln in spec.splitlines():
        if ln.startswith("### 5.2"): in_morph = True
        elif ln.startswith("### 5.3"): in_morph = False
        elif in_morph and ln.startswith("|") and "---" not in ln and "Ticks" not in ln:
            cells = [c.strip() for c in ln.strip("|").split("|")]
            m = re.match(r"(\d+)–(\d+)$", cells[0]) if cells else None
            if m and len(cells) >= 2:
                rows.append((int(m.group(1)), int(m.group(2)), cells[1].lower()))
    want_rows = [(t["start"], t["end"], t["phase"])
                 for t in d.get("morph_ticks_60hz", []) if isinstance(t, dict)]
    chk(rows == want_rows == [(0,5,"break"),(6,14,"orbit"),(15,19,"assemble"),
                              (20,21,"settle")],
        f"crosscheck.morph_table: spec rows {rows} != JSON ticks {want_rows}")

    # skill table §7: parse name/used/waiting/basics, cross-check registry+JSON
    name2id = {v[0]: k for k, v in SKILLS.items()}
    parsed = {}
    in_skills = False
    for ln in spec.splitlines():
        if ln.startswith("## 7."): in_skills = True
        elif ln.startswith("## 8."): in_skills = False
        elif in_skills and ln.startswith("|") and "---" not in ln and "Skill |" not in ln:
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if len(cells) != 4:
                fails.append(f"spec.parse.skill_table: row not 4 cells: {ln[:90]!r}")
                continue
            name = re.sub(r"\s*\(.*\)\s*$", "", cells[0]).strip()
            used_m = re.match(r"(\d+)", cells[1])
            waiting = sum(int(x) for x in re.findall(r"\d+", cells[2]))
            basics_cell = cells[3].lower()
            if basics_cell.startswith("after return"): basics = "after_return"
            elif basics_cell.startswith("unavailable until restack"):
                basics = "unavailable_until_restack"
            elif basics_cell.startswith("unavailable during"):
                basics = "unavailable_during"
            elif basics_cell.startswith("provisional candidate") \
                    and "reduced basics" in basics_cell:
                basics = "provisional_reduced_candidate"
            else:
                basics = f"UNPARSED:{cells[3][:40]}"
            if name not in name2id:
                fails.append(f"spec.parse.skill_table: unknown/renamed skill {name!r}")
                continue
            parsed[name2id[name]] = (int(used_m.group(1)) if used_m else None,
                                     waiting, basics)
    chk(set(parsed) == set(SKILLS),
        f"spec.parse.skill_table: parsed ids {sorted(parsed)} != 9 registry skills")
    json_skills = {s.get("id"): s for s in d.get("skills", [])
                   if isinstance(s, dict)}
    for sid, (used, waiting, basics) in parsed.items():
        _n, _f, w_used, w_wait, w_basics, _wd = SKILLS[sid]
        chk((used, waiting, basics) == (w_used, w_wait, w_basics),
            f"crosscheck.skill_table.{sid}: spec {(used,waiting,basics)} != "
            f"registry {(w_used,w_wait,w_basics)}")
        js = json_skills.get(sid, {})
        chk((used, waiting, basics) ==
            (js.get("used"), js.get("waiting"), js.get("basics")),
            f"crosscheck.skill_table.{sid}: spec table != allocations.json")

    contradiction_scan(spec, "spec", fails)

# ---------------------------------------------------------------- main
def load_allocations(path, fails):
    def no_dupes(pairs):
        obj = {}
        for k, v in pairs:
            if k in obj:
                fails.append(f"schema.json: duplicate key {k!r}")
            obj[k] = v
        return obj
    try:
        return json.loads(pathlib.Path(path).read_text(),
                          object_pairs_hook=no_dupes)
    except Exception as exc:  # unreadable/malformed source must FAIL, not crash-pass
        fails.append(f"schema.json: cannot parse allocations: {exc}")
        return {}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--allocations", default=str(HERE / "allocations.json"))
    ap.add_argument("--spec", default=str(HERE / "spec.md"))
    a = ap.parse_args()
    fails = []
    d = load_allocations(a.allocations, fails)
    try:
        spec = pathlib.Path(a.spec).read_text()
    except Exception as exc:
        spec = ""
        fails.append(f"spec.parse.read: cannot read spec: {exc}")
    if isinstance(d, dict) and d:
        validate_json(d, fails)
        parse_spec(spec, d, fails)
    elif not fails:
        fails.append("schema.json: allocations is not a non-empty object")
    for msg in fails:
        print("FAIL", msg)
    n_states = len(d.get("states", [])) if isinstance(d, dict) else 0
    n_skills = len(d.get("skills", [])) if isinstance(d, dict) else 0
    print(f"{'FAIL' if fails else 'PASS'} cycle7-cast hardened validation "
          f"({n_states} states, {n_skills} skills, pool=12, "
          f"candidate_not_final, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
