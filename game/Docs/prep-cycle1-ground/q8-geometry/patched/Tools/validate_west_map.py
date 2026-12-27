#!/usr/bin/env python3
"""Headless evidence for the bigger West map greybox (ticket A, no Unity).

Parses the one-line authoring calls in Assets/Data/Gate1ALevel.cs +
Assets/Data/WestMapLevel.cs (Prop/Terrace/Stair/Zone/Edge/Poi, plus
WestMap's RemoveProp mutations of the Gate 1A opening),
then BFS-proves walkability on a 1u grid with blocking props and the
HeightField band rule simplified to cells:

- cell band = round(height): stairs interpolate, else highest terrace
  under the cell centre, else band 0 (mirrors CollisionWorld.HeightField);
- a blocking prop blocks its footprint cells when tall or on the cell's
  band (mirrors Blocker.BlocksBand);
- a move is legal when the destination is unblocked and either the band
  does not rise (same band, or a one-way terrace drop), or the current /
  destination cell is a stair cell (stairs are the only legal ascent).

That band rule is what keeps the clearing enterable only via the
causeway stairs behind the Dawnbrand resonance gate even though its
north retaining wall now has a drop exit to the Aldenmere road, and the
crater SW breach + banner road open the rest of the West. The runtime
controller enforces the same no-climb rule (height rise without stairs
slides along the edge). remnant_broken is granted on boss defeat only
(GreyboxBootstrap/ElyraController.GrantRemnantBroken), never on zone
entry; this validator asserts no zone grants it.

Checks: bounds/ids/kinds, POI count + zone containment, flag-ordered
zone graph, Ch.1 route legs with travel budgets (crater->sanctuary->
causeway->boss, sanctuary->Briarford/Millow/Veywatch), POI cadence
(BFS nearest-POI leg per POI) and dead-time coverage, one-way drop
correctness (clearing->Aldenmere road, no ascent back, return loop to
sanctuary so the drop cannot soft-lock), Aldenmere vista precinct
sealed pre-boss (checkpoint gate keyed to remnant_broken) and open
post-boss with the locked city gate never bypassable, resonance gate
sealing crater->clearing, and streaming-seam residency (every
prop/terrace/stair owner cell within the radius-1 load ring of every
cell it intersects, so no border visual pops at a seam), zone-rect
overlaps (QC-07), meaningful-POI cadence excluding road micro-pulls
(QC-02), encounter placement (QC-01/QC-02: standard-pack threat,
spawn/respawn aggro margins, pack separation beyond combined aggro,
combat-zone coverage), boss entry read (QC-04) and lane-through-prop
(P0: VisualKeyMap road centrelines sampled every 0.1u must not enter a
blocking prop footprint interior, except declared wagon/stall/well
termini).
BFS states are (resonance gate open, remnant broken). Exit 0 = PASS.
"""
import math
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def num(s):
    return float(s.rstrip("f"))


PROP_RE = re.compile(
    r'(?m)^\s+Prop\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*(\d+),\s*(true|false),\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)')
TERRACE_RE = re.compile(
    r'(?m)^\s+Terrace\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*(\d+)\)')
STAIR_RE = re.compile(
    r'(?m)^\s+Stair\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*(\d+),\s*(\d+),\s*"([xy])"\)')
ZONE_RE = re.compile(
    r'(?m)^\s+Zone\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)",\s*(?:"([^"]*)"|(ResonanceFlag))\)')
EDGE_RE = re.compile(
    r'(?m)^\s+Edge\(level,\s*"([^"]+)",\s*"([^"]+)",\s*(?:"([^"]*)"|ResonanceFlag)\)')
POI_RE = re.compile(
    r'(?m)^\s+Poi\(level,\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*"([^"]+)"\)')


def parse_props(src):
    props = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                  w=num(m.group(4)), h=num(m.group(5)), band=int(m.group(6)),
                  blocking=m.group(7) == "true", tall=m.group(8) == "true",
                  kind=m.group(10)) for m in PROP_RE.finditer(src)]
    # Gate 1A authors the resonance gate via its const id.
    for m in re.finditer(
            r'(?m)^\s+Prop\(level,\s*ResonanceGateId,\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
            r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(true|false),'
            r'\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)', src):
        props.append(dict(id="gate_resonance", x=num(m.group(1)), y=num(m.group(2)),
                          w=num(m.group(3)), h=num(m.group(4)), band=int(m.group(5)),
                          blocking=m.group(6) == "true", tall=m.group(7) == "true",
                          kind=m.group(9)))
    return props


def parse_zones(src):
    return [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                 w=num(m.group(4)), h=num(m.group(5)),
                 intensity=float(m.group(6)), beat=m.group(7),
                 grants=m.group(8) if m.group(8) is not None
                 else "dawnbrand_resonance")
            for m in ZONE_RE.finditer(src)]


def parse_edges(src):
    return [(m.group(1), m.group(2),
             m.group(3) if m.group(3) is not None else "dawnbrand_resonance")
            for m in EDGE_RE.finditer(src)]


gate_src = (ROOT / "Assets/Data/Gate1ALevel.cs").read_text()
west_src = (ROOT / "Assets/Data/WestMapLevel.cs").read_text()

props = parse_props(gate_src)
terraces = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                 w=num(m.group(4)), h=num(m.group(5)), band=int(m.group(6)))
            for m in TERRACE_RE.finditer(gate_src + west_src)]
stairs = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
               w=num(m.group(4)), h=num(m.group(5)), frm=int(m.group(6)),
               to=int(m.group(7)), axis=m.group(8))
          for m in STAIR_RE.finditer(gate_src + west_src)]
zones = parse_zones(gate_src)
edges = parse_edges(gate_src)
spawn = (float(re.search(r"SpawnX = ([-\d.]+)f", gate_src).group(1)),
         float(re.search(r"SpawnY = ([-\d.]+)f", gate_src).group(1)))

gate_clearing_grants = next(z["grants"] for z in zones if z["id"] == "clearing")
check(gate_clearing_grants == "",
      "Gate1A clearing grants '' (remnant_broken is boss-defeat only)")

# Apply WestMap mutations, then its authored additions.
removed = re.findall(r'(?m)^\s+RemoveProp\(level,\s*"([^"]+)"\)', west_src)
props = [p for p in props if p["id"] not in removed]
for zone_id, flag in re.findall(
        r'(?m)^\s+SetGrantsFlag\(level,\s*"([^"]+)",\s*"([^"]+)"\)', west_src):
    for z in zones:
        if z["id"] == zone_id:
            z["grants"] = flag
props += parse_props(west_src)
zones += parse_zones(west_src)
edges += parse_edges(west_src)
pois = [dict(id=m.group(1), name=m.group(2), kind=m.group(3),
             x=num(m.group(4)), y=num(m.group(5)), zone=m.group(6))
        for m in POI_RE.finditer(west_src)]

check('RegionId = "west"' in west_src, "WestMapLevel.RegionId == west")
check("new Rect2(-64f, -64f, 128f, 128f)" in west_src,
      "GroundBounds expanded to Rect2(-64,-64,128,128)")
check(sorted(removed) == ["approach_pool", "cause_column", "cause_wall_s",
                          "clear_pool_a", "clear_pool_b", "clear_wall_n",
                          "crater_pool_b", "crater_rim_s", "crater_rim_w",
                          "sanct_wall_e"],
      f"opening walls replaced + combat pools re-anchored: {sorted(removed)}")
prop_ids = [p["id"] for p in props]
check(len(set(prop_ids)) == len(prop_ids), f"prop ids unique ({len(props)} props)")
# cause_column is removed from the lane and re-authored in the bay
# corner under the same id; every other removed prop stays absent.
check(not ((set(removed) - {"cause_column", "clear_pool_a", "clear_pool_b",
                             "crater_pool_b", "approach_pool"}) & set(prop_ids)),
      "removed opening walls absent (cause_column + pools re-authored)")
for needed in ("gate_resonance", "remnant_boss", "shrine", "shrine_banner_road",
               "gate_aldenmere_vista", "gate_aldenmere_checkpoint",
               "marker_alba", "marker_tomas", "marker_vey"):
    check(needed in prop_ids, f"prop present: {needed}")
check("gate_aldenmere_road" not in prop_ids,
      "no unwired gate_aldenmere_road prop (checkpoint gate is the wired one)")
edge_segments = [i for i in prop_ids if i.startswith("west_edge_")]
check(len(edge_segments) == 61,  # Q-8: 16 segments, diegetic sub-props (mouths are crossing_* props)
      f"boundary sub-props authored per streaming cell: {len(edge_segments)}")
for _cid in ("crossing_a2_corruption_seal", "crossing_s2_deep_marsh",
             "crossing_s1_flood", "crossing_e2_deep_marsh",
             "crossing_e1_cordon", "gate_aldenmere_vista"):
    check(_cid in prop_ids, f"Q-8 crossing closure present: {_cid}")
_generic_wall = [p["id"] for p in props if p["id"].startswith("west_edge_")
                 and p["kind"] == "wall"
                 and not p["id"].startswith(("west_edge_n_1", "west_edge_n_2"))]
check(not _generic_wall,
      f"Q-8 no generic perimeter wall outside retaining/city n_1/n_2: {_generic_wall}")

PROP_KINDS = {"wall", "column", "shrine", "banner", "pool", "rubble",
              "crystal", "marker", "boss", "gate",
              "house", "tree", "grave", "signpost",
              "wagon", "bush", "well", "stall"}
bad_kinds = sorted({p["kind"] for p in props} - PROP_KINDS)
check(not bad_kinds, f"prop kinds supported: bad={bad_kinds}")
outside = [p["id"] for p in props
           if p["x"] < -64 or p["y"] < -64
           or p["x"] + p["w"] > 64 or p["y"] + p["h"] > 64]
check(not outside, f"all props inside 128x128 bounds: outside={outside}")

# Streaming-seam residency (logic): CellPartition owns each item by its
# footprint-centre cell and keeps it whole; the load ring is radius 1
# (StreamingConfig). An item intersecting a cell whose owner is >1 ring
# away would pop out while in camera view at that seam (the old single
# 128u boundary walls did exactly this at map corners).
def seam_violations(items):
    bad = []
    for it in items:
        owner = (math.floor((it["x"] + it["w"] / 2) / 32),
                 math.floor((it["y"] + it["h"] / 2) / 32))
        for cx in range(math.floor(it["x"] / 32),
                        math.floor((it["x"] + it["w"] - 1e-6) / 32) + 1):
            for cy in range(math.floor(it["y"] / 32),
                            math.floor((it["y"] + it["h"] - 1e-6) / 32) + 1):
                if max(abs(cx - owner[0]), abs(cy - owner[1])) > 1:
                    bad.append(it["id"])
    return sorted(set(bad))

for label, items in (("props", props), ("terraces", terraces),
                     ("stairs", stairs)):
    bad = seam_violations(items)
    check(not bad, f"seam residency: every {label[:-1]} owner cell within "
                   f"load ring 1 of all cells it intersects: bad={bad}")

zone_by_id = {z["id"]: z for z in zones}
check(len(zone_by_id) == len(zones), f"zone ids unique ({len(zones)} zones)")
expected_zones = {"crater", "approach", "sanctuary", "causeway", "clearing",
                  "banner_road", "briarford", "millow", "veywatch",
                  "aldenmere_approach", "graves", "corruption_front",
                  "west_wilds"}
check(set(zone_by_id) == expected_zones,
      f"zone set: {sorted(zone_by_id)}")
check(zone_by_id["sanctuary"]["grants"] == "dawnbrand_resonance",
      "sanctuary grants dawnbrand_resonance (Ch.1 intact)")
check(zone_by_id["clearing"]["grants"] == "",
      "clearing grants nothing on entry in WestMap (boss-defeat grant)")
check(not any(z["grants"] == "remnant_broken" for z in zones),
      "no zone grants remnant_broken on entry")
check(("clearing", "aldenmere_approach", "remnant_broken") in edges,
      "edge clearing->aldenmere_approach requires remnant_broken")
check(not any(f == "aldenmere_approach" and t == "clearing"
              for f, t, _ in edges),
      "no aldenmere_approach->clearing edge (one-way drop)")

# Flag-ordered zone graph reachability (mirrors LevelGraphValidator).
held, reached, progressed = set(), set(), True
while progressed:
    progressed = False
    for z in zones:
        if z["id"] in reached:
            continue
        if z["id"] == "crater" or any(
                to == z["id"] and frm in reached and (not req or req in held)
                for frm, to, req in edges):
            reached.add(z["id"])
            progressed = True
            if z["grants"]:
                held.add(z["grants"])
check(reached == set(zone_by_id),
      f"every zone reachable in graph (flags held: {sorted(held)})")

# Linear story + branches (gdd §29): only the sanctuary spine beat
# grants a story flag in the zone graph; branch zones grant none, and
# the boss/Aldenmere progression flags are never zone-granted.
branch_zones = {"banner_road", "millow", "veywatch", "graves",
                "corruption_front", "west_wilds"}
check(all(zone_by_id[z]["grants"] == "" for z in branch_zones),
      "branch zones grant no story flags (linear spine + branches)")
check({z["id"] for z in zones if z["grants"]} == {"sanctuary"},
      "only sanctuary zone grants a story flag in West graph")

# POIs.
POI_KINDS = {"sanctuary", "village", "boss", "landmark", "secret", "road", "ruin"}
check(14 <= len(pois) <= 18, f"POI count {len(pois)} in 14..18")
check(len({p["id"] for p in pois}) == len(pois), "POI ids unique")
check(all(p["kind"] in POI_KINDS for p in pois),
      f"POI kinds valid: {sorted({p['kind'] for p in pois})}")
counts = {k: sum(1 for p in pois if p["kind"] == k) for k in POI_KINDS}
check(counts["sanctuary"] == 2 and counts["village"] == 3 and counts["boss"] == 1,
      f"sanctuary/village/boss POIs: {counts} (caps 3/region, <=4/region, no new boss)")
check(any(p["id"] == "sanctuary_banner_road" and p["kind"] == "sanctuary"
          for p in pois), "sanctuary_banner_road POI present")
_shrine_prop = next(p for p in props if p["id"] == "shrine_banner_road")
_shrine_poi = next(p for p in pois if p["id"] == "sanctuary_banner_road")
_west_touch = (_shrine_prop["x"] - 0.3, _shrine_prop["y"] + _shrine_prop["h"] / 2)
check(math.dist(_west_touch, (_shrine_poi["x"], _shrine_poi["y"])) <= 3.0,
      f"banner shrine west-side touch {_west_touch} within 3u rest "
      f"radius of POI ({_shrine_poi['x']}, {_shrine_poi['y']})")
check(not (_shrine_prop["x"] <= _shrine_poi["x"]
           <= _shrine_prop["x"] + _shrine_prop["w"]
           and _shrine_prop["y"] <= _shrine_poi["y"]
           <= _shrine_prop["y"] + _shrine_prop["h"]),
      "banner shrine POI/respawn outside shrine prop footprint")
poi_bad_zone = []
for p in pois:
    z = zone_by_id.get(p["zone"])
    if z is None or not (z["x"] <= p["x"] <= z["x"] + z["w"]
                         and z["y"] <= p["y"] <= z["y"] + z["h"]):
        poi_bad_zone.append(p["id"])
check(not poi_bad_zone, f"every POI inside its zone rect: bad={poi_bad_zone}")
# POI cadence is BFS-proved below (walkable legs, not Euclidean).

# ---- BFS on 1u grid with blocking props + band rule ----
def height_at(x, y):
    for s in stairs:
        if s["x"] <= x <= s["x"] + s["w"] and s["y"] <= y <= s["y"] + s["h"]:
            t = (x - s["x"]) / s["w"] if s["axis"] == "x" else (y - s["y"]) / s["h"]
            return s["frm"] + (s["to"] - s["frm"]) * max(0.0, min(1.0, t))
    band = 0
    for t in terraces:
        if t["x"] <= x <= t["x"] + t["w"] and t["y"] <= y <= t["y"] + t["h"]:
            band = max(band, t["band"])
    return float(band)


def on_stair(x, y):
    return any(s["x"] <= x <= s["x"] + s["w"] and s["y"] <= y <= s["y"] + s["h"]
               for s in stairs)


CELLS = [(x, y) for x in range(-63, 64) for y in range(-63, 64)]
BAND = {c: round(height_at(*c)) for c in CELLS}
STAIR_CELL = {c: on_stair(*c) for c in CELLS}


def blocked_cells(resonance_open, remnant_broken):
    blocked = set()
    for p in props:
        if not p["blocking"]:
            continue
        if resonance_open and p["id"] == "gate_resonance":
            continue
        if remnant_broken and p["id"] == "gate_aldenmere_checkpoint":
            continue
        for x in range(math.ceil(p["x"]), math.floor(p["x"] + p["w"]) + 1):
            for y in range(math.ceil(p["y"]), math.floor(p["y"] + p["h"]) + 1):
                if -63 <= x <= 63 and -63 <= y <= 63 and \
                        (p["tall"] or p["band"] == BAND[(x, y)]):
                    blocked.add((x, y))
    return blocked


# States: (resonance_open, remnant_broken). Pre-boss exploration is
# (True, False) once Dawnbrand resonance is held; (False, False) is the
# fresh spawn; (True, True) is post-boss.
BLOCKED = {(r, b): blocked_cells(r, b)
           for r in (False, True) for b in (False, True)}


def bfs(start, resonance_open, remnant_broken=False):
    start = (round(start[0]), round(start[1]))
    dist = {start: 0}
    queue = deque([start])
    blocked = BLOCKED[(resonance_open, remnant_broken)]
    while queue:
        cx, cy = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cx + dx, cy + dy)
            if n in dist or n in blocked:
                continue
            if not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63):
                continue
            # Band rule: same band or drop is fine; ascent only on stairs.
            if BAND[n] > BAND[(cx, cy)] and not (STAIR_CELL[(cx, cy)]
                                                 or STAIR_CELL[n]):
                continue
            dist[n] = dist[(cx, cy)] + 1
            queue.append(n)
    return dist


poi_at = {p["id"]: (round(p["x"]), round(p["y"])) for p in pois}
for pid, cell in poi_at.items():
    check(cell not in BLOCKED[(True, True)], f"POI cell walkable: {pid} {cell}")

fresh = bfs(spawn, False, False)          # no resonance, boss alive
pre_boss = bfs(spawn, True, False)        # resonance held, boss alive
post_boss = bfs(spawn, True, True)        # remnant broken


def leg(dist, pid):
    return dist.get(poi_at[pid])


def secs(steps):
    # 4-dir BFS steps overestimate diagonal travel; run speed 5.2u/s.
    return f"{steps} steps (~{steps / 5.2:.0f}s at run, Manhattan)"


# --- Ch.1 spine readability: crater -> sanctuary -> causeway -> boss ---
d = leg(fresh, "sanctuary_awakening")
check(d is not None and d <= 45,
      f"route crater -> sanctuary (fresh spawn): {secs(d) if d else d}")
check(leg(fresh, "remnant_clearing") is None,
      "resonance gate closed: clearing unreachable from spawn "
      "(SW breach / banner road / north drop give no alternate entry)")
check(fresh.get((5, 16)) is None, "resonance gate closed: causeway sealed")
from_sanctuary = bfs(poi_at["sanctuary_awakening"], True, False)
d = leg(from_sanctuary, "remnant_clearing")
check(d is not None and d <= 45,
      f"route sanctuary -> causeway -> boss (resonance open): "
      f"{secs(d) if d else d}")

# --- Sanctuary spokes: Briarford / Millow / Veywatch all readable ---
for pid, budget in (("briarford", 90), ("veywatch_post", 70),
                    ("sanctuary_banner_road", 60)):
    d = leg(from_sanctuary, pid)
    check(d is not None and d <= budget,
          f"route sanctuary -> {pid}: {secs(d) if d else d} (budget {budget})")
# Millow reads via the crater SW breach, not the banner road.
d = bfs(poi_at["awakening_crater"], False, False).get(poi_at["millow"])
check(d is not None and d <= 80,
      f"route crater -> Millow (SW breach): {secs(d) if d else d}")
d = leg(from_sanctuary, "millow")
check(d is not None and d <= 130,
      f"route sanctuary -> Millow (loop either way round): "
      f"{secs(d) if d else d}")
for a, b, budget in (("briarford", "millow", 120),
                     ("briarford", "veywatch_post", 90)):
    d = bfs(poi_at[a], True, False).get(poi_at[b])
    check(d is not None and d <= budget,
          f"route {a} -> {b}: {secs(d) if d else d} (budget {budget})")

# --- Pre-boss exploration: settlements/secrets/approach open, vista not
for pid in ("briarford", "millow", "veywatch_post", "aldenmere_road",
            "graves_secret", "corruption_front_secret"):
    check(leg(pre_boss, pid) is not None,
          f"pre-boss explorable: spawn -> {pid}")
check(leg(fresh, "aldenmere_gate_vista") is not None
      and leg(pre_boss, "aldenmere_gate_vista") is not None,
      "Q-8b Aldenmere vista open pre-boss (teaser shelf); city gate A1 locked")

# --- Post-boss: drop -> road -> checkpoint -> vista; city stays shut ---
from_clearing = bfs(poi_at["remnant_clearing"], True, True)
d = leg(from_clearing, "aldenmere_road")
check(d is not None and d <= 30,
      f"one-way drop clearing -> Aldenmere road: {secs(d) if d else d} "
      "(short = drop exit, not the long way round)")
d = leg(from_clearing, "aldenmere_gate_vista")
check(d is not None and d <= 60,
      f"post-boss clearing -> vista via drop + checkpoint: "
      f"{secs(d) if d else d}")
check(leg(post_boss, "aldenmere_gate_vista") is not None,
      "post-boss spawn -> vista reachable (checkpoint open)")
for label, dist in (("pre-boss", pre_boss), ("post-boss", post_boss)):
    check(dist.get((16, 58)) is None,
          f"{label}: behind locked Aldenmere city gate unreachable "
          "(gate line pylon-to-wall, no walk-around)")

# --- One-way drop correctness: no ascent back, but no soft-lock ---
# Direct ascent back up the drop is impossible; with the resonance gate
# shut there is no path from the drop landing into the clearing at all.
# (Post-resonance the long loop road->Veywatch->sanctuary->causeway
# re-enters legitimately — that is the return loop proved next.)
d = bfs((0, 36), False, False).get(poi_at["remnant_clearing"])
check(d is None,
      "drop landing -> clearing impossible without resonance "
      "(band-2 ascent without stairs; no alternate boss entry)")
d = bfs(poi_at["aldenmere_road"], True, True).get(poi_at["sanctuary_awakening"])
check(d is not None and d <= 130,
      f"drop landing -> sanctuary return loop (Veywatch/banner road): "
      f"{secs(d) if d else d} (drop cannot soft-lock)")
d = leg(from_clearing, "sanctuary_awakening")
check(d is not None and d <= 60,
      f"clearing -> sanctuary back via causeway: {secs(d) if d else d}")

# --- Branch overlooks (verticality): stairs up, signposted drop loop ---
# East ruin (band 1 over the Veywatch ridge lane) and south ruin (band 1
# over the graves memorial lane): top reachable pre-boss via stairs,
# far-edge drop is a short one-way exit looping back to a road, and the
# drop face itself cannot be climbed (band rise with no stair cell).
check(len(terraces) == 12 and len(stairs) == 11,
      f"terraces={len(terraces)} stairs={len(stairs)} "
      "(opening 3/3 + east/south ruin + wilds spire overlooks "
      "+ causeway bay + Aldenmere vista shelf + Millow mill bank "
      "+ orchard east bank + Veywatch shoulder + corruption ridge)")
for name, top, foot, drop_top, landing in (
        ("east ruin", (58, 44), (58, 34), (54, 45), (52, 45)),
        ("south ruin", (12, -52), (10, -61), (9, -49), (9, -47)),
        ("wilds spire", (-30, 8), (-41, 8), (-31, 4), (-30, 2)),
        ("millow mill bank", (-56, -37), (-54, -29), (-54, -37),
         (-53, -37)),
        ("orchard east bank", (58, -37), (58, -30), (56, -37),
         (55, -37)),
        ("veywatch shoulder", (57, 31), (57, 23), (55, 31),
         (54, 31)),
        ("corruption ridge", (-57, 57), (-57, 47), (-54, 56),
         (-51, 56))):
    check(BAND[top] == 1 and pre_boss.get(top) is not None,
          f"{name} overlook top {top} band 1 reachable pre-boss")
    d = bfs(foot, True, False).get(top)
    check(d is not None and d <= 20,
          f"{name} stairs foot {foot} -> top {top}: "
          f"{secs(d) if d else d}")
    d = bfs(drop_top, True, False).get(landing)
    check(d is not None and d <= 4,
          f"{name} one-way drop {drop_top} -> landing {landing}: "
          f"{secs(d) if d else d} (short = drop, not the long way round)")
    check(BAND[landing] == 0 and BAND[drop_top] == 1
          and not STAIR_CELL[landing] and not STAIR_CELL[drop_top],
          f"{name} drop face unclimbable: landing band "
          f"{BAND[landing]} -> top band {BAND[drop_top]}, no stair cell")
    d = bfs(landing, True, False).get(poi_at["sanctuary_awakening"])
    check(d is not None,
          f"{name} drop landing loops back to sanctuary: "
          f"{secs(d) if d else d} (no soft-lock)")

# Millow mill bank: candidate orchard tree stays on band-0 bank east
# of the terrace (not sunk), secret glint stands on band 1, and the
# east-drop landing loops north along the bank strip to the
# footbridge crossing cell (short loop, not around the stream source).
_bank = next(t for t in terraces if t["id"] == "terrace_millow_mill_bank")
check(not (_bank["x"] <= -53.6 <= _bank["x"] + _bank["w"]
           and _bank["y"] <= -38.2 <= _bank["y"] + _bank["h"]),
      "cand_millow_orchard (-53.6,-38.2) outside mill-bank terrace "
      "(band-0 candidate sprite not sunk)")
_secret = next(p for p in props if p["id"] == "crystal_millow_bank_secret")
check(_secret["band"] == 1, "mill-bank secret glint stands on band 1")
d = bfs((-53, -37), True, False).get((-52, -30))
check(d is not None and d <= 12,
      f"mill-bank drop landing -> footbridge loop: "
      f"{secs(d) if d else d} (bank strip, no soft-lock)")

# Orchard bank / Veywatch shoulder / corruption ridge (deferred
# #3/#4/#6, safe footprints): band-0 candidate sprites and enemy
# homes stay off the terraces (not sunk, no height combat), secret
# glints stand on band 1, re-banded trees stand on their terrace,
# and each drop landing loops short back to its branch lane.
for _tid, _pts, _label in (
        ("terrace_orchard_east_bank",
         ((52.6, -38.6), (51.2, -30.8)),
         "village-shrine/orchard candidate sprites"),
        ("terrace_veywatch_shoulder",
         ((50.9, 38.6), (51.2, 28.2)),
         "veywatch tower/palisade candidate sprites"),
        ("terrace_corruption_ridge",
         ((-45, 46.5), (-41, 41), (-48, 38), (-37.5, 43)),
         "corruption guard-pack homes")):
    _t = next(t for t in terraces if t["id"] == _tid)
    check(all(not (_t["x"] <= px <= _t["x"] + _t["w"]
                   and _t["y"] <= py <= _t["y"] + _t["h"])
              for px, py in _pts),
          f"{_label} outside {_tid} (band-0, not sunk / no height combat)")
for _sid in ("crystal_orchard_bank_secret",
             "crystal_vey_shoulder_secret",
             "crystal_corruption_ridge_secret",
             "tree_orchard_f", "tree_ridge_a"):
    _p = next(p for p in props if p["id"] == _sid)
    check(_p["band"] == 1, f"terrace prop stands on band 1: {_sid}")
for _label, _landing, _goal, _budget in (
        ("orchard bank drop -> ford", (55, -37), (51, -31), 16),
        ("veywatch shoulder drop -> east postern", (54, 31),
         (54, 35), 8),
        ("corruption ridge drop -> front secret POI", (-51, 56),
         poi_at["corruption_front_secret"], 40)):
    d = bfs(_landing, True, False).get(_goal)
    check(d is not None and d <= _budget,
          f"{_label} loop: {secs(d) if d else d} (no soft-lock)")

# --- Aldenmere vista marble shelf (verticality deferred #2) ---
# Court band 0 inside the checkpoint, stairs to a band-1 shelf carrying
# the locked city gate. Sealed pre-boss, climbable post-boss, south-edge
# drop loops back to the court, city side sealed in both states (above).
check(BAND[(16, 53)] == 1 and poi_at["aldenmere_gate_vista"] == (16, 53),
      "vista POI on marble shelf band 1 at (16, 53)")
check(pre_boss.get((16, 53)) is not None and post_boss.get((16, 53)) is not None,
      "Q-8b vista shelf reachable pre- and post-boss")
d = bfs((16, 47), True, True).get((16, 53))
check(d is not None and d <= 12,
      f"vista stairs checkpoint (16,47) -> shelf (16,53): "
      f"{secs(d) if d else d}")
d = bfs((12, 53), True, True).get((12, 51))
check(d is not None and d <= 4,
      f"vista shelf one-way drop (12,53) -> court (12,51): "
      f"{secs(d) if d else d} (short = drop, not the long way round)")
check(BAND[(12, 51)] == 0 and BAND[(12, 53)] == 1
      and not STAIR_CELL[(12, 51)] and not STAIR_CELL[(12, 53)],
      "vista shelf drop face unclimbable: court band 0 -> shelf band 1, "
      "no stair cell (stairs are the only ascent)")
d = bfs((12, 51), True, True).get((16, 53))
check(d is not None and d <= 16,
      f"vista court -> shelf return loop via stairs: "
      f"{secs(d) if d else d} (drop cannot soft-lock)")
for gid in ("vista_gate_wall_west", "vista_gate_wall_east",
            "gate_aldenmere_vista", "column_vista_pylon_w",
            "column_vista_pylon_e", "column_vista_spire_a",
            "column_vista_spire_b", "column_vista_spire_c",
            "bush_vista_reclaim_a", "bush_vista_reclaim_b"):
    _g = next(p for p in props if p["id"] == gid)
    check(_g["band"] == 1, f"shelf prop stands on band 1: {gid}")
_grave = next(p for p in props if p["id"] == "grave_vista_memorial")
check(not (14 <= _grave["x"] < 18 and 48.6 <= _grave["y"] < 52.6),
      "grave_vista_memorial clear of the shelf stair rect")

# --- 256 candidate placement anchors (Docs/CH1-LEVEL-PLACEMENT-256.md) ---
# Level-verified anchors for the 13 clean unplaced Production256
# candidates: authored footprint/band/blocking the integrator overlays,
# or the walkable spot a swap-in occupies. Placement code itself is
# gameplay/presentation-owned; these checks stop the anchors drifting.
for aid, aband in (("well_briarford", 0), ("tree_wilds_e", 0),
                   ("vista_gate_wall_west", 1),
                   ("banner_briar_gate_a", 0)):
    _a = next(p for p in props if p["id"] == aid)
    check(_a["band"] == aband and _a["blocking"] and _a["tall"],
          f"256 placement anchor {aid}: band {aband}, blocking+tall "
          f"footprint {_a['w']}x{_a['h']} at ({_a['x']},{_a['y']})")
check(pre_boss.get((53, -39)) is not None
      and (53, -39) not in BLOCKED[(True, False)],
      "village shrine 256 spot (52.6,-38.6) east-bank orchard walkable, "
      "clear of blocking stream")
check(pre_boss.get((45, -27)) is not None,
      "Alba alcove 256 swap-in centre (44.75,-27.25) reachable pre-boss")

unreached = [pid for pid in poi_at if leg(post_boss, pid) is None]
check(not unreached,
      f"post-boss spawn -> every POI: unreached={unreached}")

# --- Blocking watercourses (branch walk-test F2): clean water blocks,
# crossings are exactly the authored ford / footbridge in the
# settlement reaches. Corruption pools + wilds ponds stay non-blocking
# hazard/shallow reads by design.
WATERCOURSE = ("pool_briar_stream_north", "pool_briar_stream_a",
               "pool_briar_stream_b", "pool_briar_marsh",
               "pool_millow_stream_north", "pool_millrace_a",
               "pool_millrace_b", "pool_millow_stream_south")
prop_by_id = {p["id"]: p for p in props}
check(all(prop_by_id[i]["blocking"] for i in WATERCOURSE),
      "watercourse pools block movement (ford/footbridge are real)")
check(all(not p["blocking"] for p in props if p["kind"] == "pool"
          and p["id"] not in WATERCOURSE
          and not p["id"].startswith(("west_edge_", "crossing_"))),  # Q-8 border marsh pools block
      "corruption/wilds/crater pools non-blocking (hazard/shallow read)")
for cell in ((51, -18), (51, -25), (51, -40), (51, -55),
             (-52, -12), (-52, -24), (-52, -36), (-52, -55)):
    check(cell in BLOCKED[(True, False)],
          f"wade cell blocked by watercourse: {cell}")
for cell in ((51, -31), (-52, -30)):
    check(cell not in BLOCKED[(True, False)]
          and pre_boss.get(cell) is not None,
          f"authored crossing walkable + reachable: {cell} "
          "(ford / footbridge)")


def bfs_path(start, goal, resonance_open=True):
    start, goal = tuple(start), tuple(goal)
    parent = {start: None}
    queue = deque([start])
    blocked = BLOCKED[(resonance_open, False)]
    while queue:
        cx, cy = queue.popleft()
        if (cx, cy) == goal:
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cx + dx, cy + dy)
            if n in parent or n in blocked:
                continue
            if not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63):
                continue
            if BAND[n] > BAND[(cx, cy)] and not (STAIR_CELL[(cx, cy)]
                                                 or STAIR_CELL[n]):
                continue
            parent[n] = (cx, cy)
            queue.append(n)
    if goal not in parent:
        return None
    path, cell = [], goal
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    return path[::-1]


# Shortest green->orchard route must cross the stream column at the
# ford rows; shortest yard->west-bank route at the footbridge rows.
path = bfs_path(poi_at["briarford"], (56, -31))
cross = [c for c in path if c[0] in (50, 51)] if path else []
check(bool(cross) and all(-34 <= c[1] <= -29 for c in cross),
      f"Briarford green -> orchard crosses stream only at ford rows: "
      f"{cross}")
path = bfs_path(poi_at["millow"], (-53, -30))  # west-bank lane cell (mill-bank stair wall now occupies (-55,-30))
cross = [c for c in path if c[0] in (-52, -51)] if path else []
check(bool(cross) and all(-31 <= c[1] <= -29 for c in cross),
      f"Millow yard -> west bank crosses millrace only at footbridge "
      f"rows: {cross}")

# --- Ridge-loop payoff (F3) + causeway bay (F4) ---
for needed in ("marker_ridge_scout_cache", "grave_ridge_scout",
               "signpost_ridge_bend", "signpost_footbridge_east",
               "signpost_footbridge_west"):
    check(needed in prop_ids, f"branch payoff/signpost present: {needed}")
check(pre_boss.get((55, 22)) is not None,
      "ridge-bend scout cache reachable pre-boss (east-postern loop "
      "payoff, no new POI)")
check(BAND[(5, 13)] == 1 and pre_boss.get((5, 13)) is not None,
      "causeway passing bay band 1 reachable (F4 widening)")
check(all((x, 16) not in BLOCKED[(True, False)] for x in range(1, 9)),
      "causeway main lane y=16 clear x1..8 (column moved to bay)")
_col = prop_by_id["cause_column"]
check(_col["y"] + _col["h"] <= 14,
      f"cause_column footprint south of lane: y {_col['y']}.."
      f"{_col['y'] + _col['h']}")

# --- Fresh-state gating review (F1): settlements reachable before
# Dawnbrand is intentional wide-linear design; what must hold is that
# no branch grants a story flag (checked above), Alba/Tomas/Vey markers
# are reachable but inert, and clearing/vista stay gated (checked
# above). Interaction gating lives in AlbaInteraction (named +
# remnant); Tomas/Vey have no interaction wired yet.
for pid in ("briarford", "millow", "veywatch_post"):
    check(leg(fresh, pid) is not None,
          f"fresh state (no Dawnbrand): {pid} reachable by design (F1)")
for marker, cell in (("marker_alba", (45, -28)),
                     ("marker_tomas", (-39, -29)),
                     ("marker_vey", (45, 29))):
    check(fresh.get(cell) is not None,
          f"fresh state: {marker} cell {cell} reachable (inert marker)")

# --- POI cadence / dead time (level_design: beat ~every 30s, p90 <=45s)
# Nearest-POI walkable leg from every POI (post-boss state, all open).
worst = (0, "")
for pid in poi_at:
    dist = bfs(poi_at[pid], True, True)
    nearest = min(dist[poi_at[q]] for q in poi_at if q != pid)
    if nearest > worst[0]:
        worst = (nearest, pid)
check(worst[0] <= 30 * 5.2,
      f"POI cadence: longest nearest-POI leg {worst[1]} {secs(worst[0])} "
      "(target <=30s of route travel)")
# Dead-time coverage: multi-source BFS from all POIs over walkable cells
# (direction-agnostic approximation; drops only shorten real routes).
coverage = {poi_at[pid]: 0 for pid in poi_at}
queue = deque(coverage)
blocked = BLOCKED[(True, True)]
while queue:
    cx, cy = queue.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (cx + dx, cy + dy)
        if n in coverage or n in blocked:
            continue
        if not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63):
            continue
        if BAND[n] > BAND[(cx, cy)] and not (STAIR_CELL[(cx, cy)]
                                             or STAIR_CELL[n]):
            continue
        coverage[n] = coverage[(cx, cy)] + 1
        queue.append(n)
vals = sorted(coverage.values())
p90 = vals[int(len(vals) * 0.9)]
check(p90 <= 45 * 5.2 and vals[-1] <= 45 * 5.2,
      f"dead-time coverage: p90 {secs(p90)}, max {secs(vals[-1])} "
      "from nearest POI (p90 target <=45s; corners are boundary wilds)")

# --- Zone overlaps (QC-07): only the west_wilds fallback may overlap ---
overlaps = []
for i, a in enumerate(zones):
    for b in zones[i + 1:]:
        if "west_wilds" in (a["id"], b["id"]):
            continue
        ox = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
        oy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
        if ox > 0 and oy > 0:
            overlaps.append(f"{a['id']}/{b['id']} {ox:.0f}x{oy:.0f}")
check(not overlaps, f"zone rects overlap only via west_wilds: {overlaps}")

# --- Meaningful POI cadence (QC-02): road POIs are micro-pulls and do
# not reset the ~30s beat clock, so re-run cadence/coverage without them.
meaningful = [p for p in pois if p["kind"] != "road"]
worst_m = (0, "")
for p in meaningful:
    dist = bfs(poi_at[p["id"]], True, True)
    nearest = min(dist[poi_at[q["id"]]] for q in meaningful
                  if q["id"] != p["id"])
    if nearest > worst_m[0]:
        worst_m = (nearest, p["id"])
check(worst_m[0] <= 30 * 5.2,
      f"meaningful POI cadence (road excluded): longest nearest leg "
      f"{worst_m[1]} {secs(worst_m[0])} (target <=30s)")
coverage_m = {poi_at[p["id"]]: 0 for p in meaningful}
queue = deque(coverage_m)
while queue:
    cx, cy = queue.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (cx + dx, cy + dy)
        if n in coverage_m or n in blocked:
            continue
        if not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63):
            continue
        if BAND[n] > BAND[(cx, cy)] and not (STAIR_CELL[(cx, cy)]
                                             or STAIR_CELL[n]):
            continue
        coverage_m[n] = coverage_m[(cx, cy)] + 1
        queue.append(n)
vals_m = sorted(coverage_m.values())
p90_m = vals_m[int(len(vals_m) * 0.9)]
check(p90_m <= 45 * 5.2,
      f"meaningful dead-time coverage (road excluded): p90 "
      f"{secs(p90_m)}, max {secs(vals_m[-1])} (p90 target <=45s)")

# --- Encounter placement (QC-01/QC-02) ---
role_src = (ROOT / "Assets/Gameplay/Enemies/EnemyRole.cs").read_text()
profiles = {}
for m in re.finditer(
        r"new EnemyRoleProfile\(EnemyRole\.(\w+),\s*(\d+),\s*"
        r"[\d.]+f,\s*([\d.]+)f,", role_src):
    profiles[m.group(1)] = (int(m.group(2)), float(m.group(3)))
check(len(profiles) == 10, f"enemy role profiles parsed: {len(profiles)}")
placement_src = (ROOT / "Assets/Gameplay/Enemies/"
                 "WestEncounterPlacement.cs").read_text()
homes = [dict(pack=m.group(1), zone=m.group(2), role=m.group(3),
              x=num(m.group(4)), y=num(m.group(5)))
         for m in re.finditer(
             r'(?m)^\s+Add\(packs,\s*"([^"]+)",\s*"([^"]+)",\s*'
             r'EnemyRole\.(\w+),\s*([-\d.]+)f,\s*([-\d.]+)f\);',
             placement_src)]
packs = {}
for h in homes:
    packs.setdefault(h["pack"], []).append(h)
check(len(packs) == 7 and len(homes) == 33,  # Q-8d +2 cadence packs
      f"encounter packs/homes authored: {len(packs)} packs, "
      f"{len(homes)} homes")
check(any(h["zone"] == "west_wilds" for h in homes),
      "Q-8d west_wilds (0.25 connective) holds cadence packs")
for pack_id, members in sorted(packs.items()):
    threat = sum(profiles[m["role"]][0] for m in members)
    roles = [m["role"] for m in members]
    check(8 <= threat <= 12 and len(members) <= 6
          and all(roles.count(r) <= 2 for r in set(roles)),
          f"pack {pack_id}: threat {threat} in 8..12, "
          f"{len(members)} live, roles {roles}")
banner_respawn = (38.15, -6.2)
sanctuary_respawn = (16.0, 11.0)
for h in homes:
    aggro = profiles[h["role"]][1]
    who = f"{h['pack']} {h['role']} ({h['x']},{h['y']})"
    check(math.dist((h["x"], h["y"]), spawn) > aggro + 1.5,
          f"{who} cannot aggro spawn (QC-01)")
    check(math.dist((h["x"], h["y"]), banner_respawn) > aggro + 1.5,
          f"{who} cannot camp banner respawn")
    check(math.dist((h["x"], h["y"]), sanctuary_respawn) > aggro,
          f"{who} outside sanctuary respawn aggro")
    containing = [z for z in zones
                  if z["x"] <= h["x"] <= z["x"] + z["w"]
                  and z["y"] <= h["y"] <= z["y"] + z["h"]]
    smallest = min(containing, key=lambda z: z["w"] * z["h"])
    check(smallest["id"] == h["zone"],
          f"{who} home zone {smallest['id']} == authored {h['zone']}")
    cell = (round(h["x"]), round(h["y"]))
    inside_prop = [p["id"] for p in props if p["blocking"]
                   and p["x"] <= h["x"] <= p["x"] + p["w"]
                   and p["y"] <= h["y"] <= p["y"] + p["h"]]
    check(cell not in BLOCKED[(True, True)] and not inside_prop,
          f"{who} home walkable, not in blocking prop {inside_prop}")
pack_ids = sorted(packs)
for i, a in enumerate(pack_ids):
    for b in pack_ids[i + 1:]:
        worst_sep = min(
            math.dist((x["x"], x["y"]), (y["x"], y["y"]))
            - profiles[x["role"]][1] - profiles[y["role"]][1]
            for x in packs[a] for y in packs[b])
        check(worst_sep > 0,
              f"packs {a}/{b} separated beyond combined aggro "
              f"(margin {worst_sep:.1f}u, one token pool engages)")
covered_zones = {h["zone"] for h in homes}
for z in zones:
    if z["beat"] == "combat" and z["intensity"] >= 0.30:
        check(z["id"] in covered_zones or z["id"] == "causeway",
              f"combat zone {z['id']} {z['intensity']} has a pack "
              "(causeway exempt: authored build beat)")

# --- Boss entry read (QC-04) + arena signposting props ---
boss_src = (ROOT / "Assets/Gameplay/Enemies/BossRemnant.cs").read_text()
aggro_range = float(re.search(r"AggroRange = ([\d.]+)f", boss_src).group(1))
boss_prop = next(p for p in props if p["id"] == "remnant_boss")
boss_home = (boss_prop["x"] + boss_prop["w"] / 2,
             boss_prop["y"] + boss_prop["h"] / 2)
crest = (1.0, 22.0)
check(math.dist(boss_home, crest) > aggro_range,
      f"boss home {boss_home} does not first-engage at stair crest "
      f"{crest} (dist {math.dist(boss_home, crest):.1f} > aggro "
      f"{aggro_range}, QC-04)")
for needed in ("signpost_clear_north_inside", "banner_clear_south_a",
               "banner_clear_south_b", "signpost_clear_south",
               "signpost_sanct_west", "cause_banner_north",
               "banner_spine_m_a", "banner_shortcut_a"):
    check(needed in prop_ids, f"signposting prop present: {needed}")


# --- Lane-through-prop (P0): road centrelines vs blocking props ---
# VisualKeyMap paints road ribbons on authored centrelines; a
# centreline through a blocking footprint paints the lane under a
# house/wagon/wall the player cannot walk through. Sample every
# centreline at 0.1u and fail on any sample strictly inside a
# blocking footprint (0.02u interior shrink, so grazing a face is
# legal). Declared termini: a desire/service lane may END at a
# wagon/stall/well face; samples inside that prop are exempt only
# within 1.6u of the declared terminus point, so a lane crossing
# through a declared prop elsewhere still fails. Props are never
# moved for a lane -- reroute the centreline in VisualKeyMap.cs.
LANE_TERMINI = {
    "wagon_graves": (9.5, -41.5),        # graves spur ends at wagon
    "stall_pilgrim_camp": (29.5, 17.3),  # pilgrim desire, stall face
    "well_veywatch": (48.25, 25.4),      # barracks service, well apron
}
check(all(pid in prop_by_id and prop_by_id[pid]["blocking"]
          for pid in LANE_TERMINI),
      f"lane termini are blocking props: {sorted(LANE_TERMINI)}")
_vk_src = (ROOT / "Assets/Data/VisualKeyMap.cs").read_text()
_road_block = _vk_src.split("RoadSegments =", 1)[1].split("};", 1)[0]
road_segments = [(num(m.group(1)), num(m.group(2)),
                  num(m.group(3)), num(m.group(4)), m.group(5))
                 for m in re.finditer(
                     r"\{\s*([-\d.]+)f,\s*([-\d.]+)f,\s*"
                     r"([-\d.]+)f,\s*([-\d.]+)f,\s*(Road\w+)\s*\}",
                     _road_block)]
check(len(road_segments) >= 100,
      f"road centrelines parsed from VisualKeyMap.cs: "
      f"{len(road_segments)} segments")
_blocking = [q for q in props if q["blocking"]]
_lane_hits = {}
_lane_samples = 0
_lane_exempt = 0
for _si, (_ax, _ay, _bx, _by, _cls) in enumerate(road_segments):
    _near = [q for q in _blocking
             if q["x"] - 0.1 <= max(_ax, _bx)
             and q["x"] + q["w"] + 0.1 >= min(_ax, _bx)
             and q["y"] - 0.1 <= max(_ay, _by)
             and q["y"] + q["h"] + 0.1 >= min(_ay, _by)]
    _steps = max(1, math.ceil(math.hypot(_bx - _ax, _by - _ay) / 0.1))
    for _ti in range(_steps + 1):
        _px = _ax + (_bx - _ax) * _ti / _steps
        _py = _ay + (_by - _ay) * _ti / _steps
        _lane_samples += 1
        for q in _near:
            if (q["x"] + 0.02 < _px < q["x"] + q["w"] - 0.02
                    and q["y"] + 0.02 < _py < q["y"] + q["h"] - 0.02):
                _term = LANE_TERMINI.get(q["id"])
                if _term is not None and math.dist(
                        (_px, _py), _term) <= 1.6:
                    _lane_exempt += 1
                else:
                    _lane_hits.setdefault(q["id"], []).append(
                        f"seg{_si} {_cls} ({_ax},{_ay})->({_bx},{_by}) "
                        f"at ({_px:.1f},{_py:.1f})")
_lane_detail = "; ".join(
    f"{pid} x{len(v)} e.g. {v[0]}"
    for pid, v in sorted(_lane_hits.items()))
check(not _lane_hits,
      f"no road centreline sample inside a blocking prop interior "
      f"({len(road_segments)} segments, {_lane_samples} samples, "
      f"{_lane_exempt} declared-terminus samples exempt)"
      + (f": {_lane_detail}" if _lane_detail else ""))

print(f"INFO walkable cells fresh={len(fresh)} pre-boss={len(pre_boss)} "
      f"post-boss={len(post_boss)} props={len(props)} zones={len(zones)} "
      f"pois={len(pois)} stairs={len(stairs)}")

print("\n" + ("ALL PASS" if not FAIL else f"{len(FAIL)} FAILURES"))
sys.exit(1 if FAIL else 0)
