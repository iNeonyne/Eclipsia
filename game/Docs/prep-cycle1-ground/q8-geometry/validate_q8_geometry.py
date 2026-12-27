#!/usr/bin/env python3
"""Q-8 geometry maker sim: BFS + hug + cadence + route graph (prep only).

Parses patched/ tree in this dir (Gate1ALevel + WestMapLevel +
WestEncounterPlacement + TiledWestMap). Cell model mirrors
Tools/validate_west_map.py: 1u cells, blocking prop blocks footprint
cells when tall or on cell band, band rise only via stair cells.
States: fresh (resonance closed, remnant not broken; checkpoint arch
open by data), pre-boss (resonance open), post-boss.
NOT RUN items are printed, never counted as PASS. Maker evidence only.
Writes route-graph-fixed.csv, border-crossing-register.csv,
encounter-pockets.csv, cadence-recompute.json beside this script.
"""
import csv, json, math, os, pathlib, re, sys
from collections import deque

HERE = pathlib.Path(__file__).resolve().parent
# QC finding 8: ROOT parameterised so post-integration runs validate the
# integrated tree, not prep patched/. Usage:
#   validate_q8_geometry.py [ROOT] [--out-dir DIR]
#   Q8_ROOT=~/workspace/Eclipsia Q8_OUT_DIR=/tmp/q8 validate_q8_geometry.py
# Default (no args/env) remains prep patched/ + outputs beside script.
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
_out = None
for _i, _a in enumerate(sys.argv):
    if _a == "--out-dir" and _i + 1 < len(sys.argv): _out = sys.argv[_i + 1]
ROOT = pathlib.Path(os.environ.get("Q8_ROOT") or (_args[0] if _args else HERE / "patched")).expanduser()
OUT = pathlib.Path(os.environ.get("Q8_OUT_DIR") or _out or HERE).expanduser()
OUT.mkdir(parents=True, exist_ok=True)
print(f"INFO validating ROOT={ROOT} outputs->{OUT}")
FAIL = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: FAIL.append(msg)
def num(s): return float(s.rstrip("f"))

PROP = re.compile(r'(?m)^\s+Prop\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(true|false),\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)')
TERR = re.compile(r'(?m)^\s+Terrace\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+)\)')
STAIR = re.compile(r'(?m)^\s+Stair\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(\d+),\s*"([xy])"\)')
ZONE = re.compile(r'(?m)^\s+Zone\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)",\s*(?:"([^"]*)"|ResonanceFlag)\)')
EDGE = re.compile(r'(?m)^\s+Edge\(level,\s*"([^"]+)",\s*"([^"]+)",\s*(?:"([^"]*)"|ResonanceFlag)\)')
POI = re.compile(r'(?m)^\s+Poi\(level,\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)"\)')
ADD = re.compile(r'(?m)^\s+Add\(packs,\s*"([^"]+)",\s*"([^"]+)",\s*EnemyRole\.(\w+),\s*([-\d.]+)f,\s*([-\d.]+)f\);')
VISIBLE = {"wall","column","shrine","banner","pool","rubble","crystal","marker","boss","gate","house","tree","grave","signpost","wagon","bush","well","stall"}
RUN, WALK = 5.2, 3.2

gate = (ROOT/"Assets/Data/Gate1ALevel.cs").read_text()
west = (ROOT/"Assets/Data/WestMapLevel.cs").read_text()
tiled = (ROOT/"Assets/Data/TiledWestMap.cs").read_text()
enc = (ROOT/"Assets/Gameplay/Enemies/WestEncounterPlacement.cs").read_text()
role_src = (ROOT/"Assets/Gameplay/Enemies/EnemyRole.cs").read_text()
tele_src = (ROOT/"Assets/Core/Combat/TelegraphRules.cs").read_text()
vk_src = (ROOT/"Assets/Data/VisualKeyMap.cs").read_text()
vkt_src = (ROOT/"Assets/Data/VisualKeySelfTests.cs").read_text()
est_src = (ROOT/"Assets/Gameplay/Enemies/EnemySelfTests.cs").read_text()

def parse_props(src):
    return [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)), w=num(m.group(4)),
                 h=num(m.group(5)), band=int(m.group(6)), blocking=m.group(7)=="true",
                 tall=m.group(8)=="true", height=num(m.group(9)), kind=m.group(10))
            for m in PROP.finditer(src)]

props = []
for line in gate.splitlines():
    mm = PROP.match(line)
    if mm:
        props.append(dict(id=mm.group(1), x=num(mm.group(2)), y=num(mm.group(3)), w=num(mm.group(4)),
                          h=num(mm.group(5)), band=int(mm.group(6)), blocking=mm.group(7)=="true",
                          tall=mm.group(8)=="true", height=num(mm.group(9)), kind=mm.group(10)))
        continue
    mm = re.match(r'\s+Prop\(level,\s*ResonanceGateId,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(true|false),\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)', line)
    if mm:
        props.append(dict(id="gate_resonance", x=num(mm.group(1)), y=num(mm.group(2)), w=num(mm.group(3)),
                          h=num(mm.group(4)), band=int(mm.group(5)), blocking=mm.group(6)=="true",
                          tall=mm.group(7)=="true", height=num(mm.group(8)), kind=mm.group(9)))
removed = re.findall(r'(?m)^\s+RemoveProp\(level,\s*"([^"]+)"\)', west)
props = [p for p in props if p["id"] not in removed] + parse_props(west)
by_id = {p["id"]: p for p in props}
check(len(by_id) == len(props), f"prop ids unique ({len(props)} props)")
terr = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)), w=num(m.group(4)), h=num(m.group(5)), band=int(m.group(6))) for m in TERR.finditer(gate+west)]
stairs = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)), w=num(m.group(4)), h=num(m.group(5))) for m in STAIR.finditer(gate+west)]
zones = [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)), w=num(m.group(4)), h=num(m.group(5)),
              intensity=float(m.group(6)), beat=m.group(7)) for m in ZONE.finditer(gate+west)]
pois = [dict(id=m.group(1), name=m.group(2), kind=m.group(3), x=num(m.group(4)), y=num(m.group(5)), zone=m.group(6)) for m in POI.finditer(west)]
homes = [dict(pack=m.group(1), zone=m.group(2), role=m.group(3), x=num(m.group(4)), y=num(m.group(5))) for m in ADD.finditer(enc)]

# ---- Tiled mirror sequence equality (WestMapSelfTests index compare) ----
tiled_props = parse_props(tiled)
west_seq = [(p["id"], p["kind"], p["band"], p["blocking"], p["tall"], p["x"], p["y"], p["w"], p["h"]) for p in props]
tiled_seq = [(p["id"], p["kind"], p["band"], p["blocking"], p["tall"], p["x"], p["y"], p["w"], p["h"]) for p in tiled_props]
check(west_seq == tiled_seq, f"TiledWestMap prop sequence == WestMapLevel runtime ({len(tiled_seq)} vs {len(west_seq)})"
      + ("" if west_seq == tiled_seq else f" first diff: {next((i for i,(a,b) in enumerate(zip(west_seq,tiled_seq)) if a!=b), 'len')}"))
tiled_pois = [(m.group(1), m.group(3)) for m in POI.finditer(tiled)]
check(tiled_pois == [(p["id"], p["kind"]) for p in pois], "TiledWestMap POI id/kind sequence == WestMapLevel")

# ---- Border coverage + mouth geometry ----
SEGMENTS = {
    "west_edge_n_0": ("x", -64, -32), "west_edge_n_1": ("x", -32, 0),
    "west_edge_n_2": ("x", 0, 32), "west_edge_n_3": ("x", 32, 64),
    "west_edge_s_0": ("x", -64, -32), "west_edge_s_1": ("x", -32, 0),
    "west_edge_s_2": ("x", 0, 32), "west_edge_s_3": ("x", 32, 64),
    "west_edge_w_0": ("y", -63, -31.5), "west_edge_w_1": ("y", -31.5, 0),
    "west_edge_w_2": ("y", 0, 31.5), "west_edge_w_3": ("y", 31.5, 63),
    "west_edge_e_0": ("y", -63, -31.5), "west_edge_e_1": ("y", -31.5, 0),
    "west_edge_e_2": ("y", 0, 31.5), "west_edge_e_3": ("y", 31.5, 63),
}
MOUTHS = {  # crossing -> (segment, closure id, axis span, apron cell, closure read)
    "A2": ("west_edge_n_0", "crossing_a2_corruption_seal", (-38, -34), (-36, 59), "corruption/resonance seal on aqueduct breach"),
    "S2": ("west_edge_s_0", "crossing_s2_deep_marsh", (-54, -50), (-55, -60), "broken footbridge over deep marsh + tendril"),
    "S1": ("west_edge_s_3", "crossing_s1_flood", (40, 44), (42, -60), "flooded causeway + church barrier"),
    "E2": ("west_edge_e_0", "crossing_e2_deep_marsh", (-44, -41), (59, -43), "broken planks over deep marsh, south-of-orchard lane"),
    "E1": ("west_edge_e_3", "crossing_e1_cordon", (34, 38), (61, 36), "church cordon on east-postern ridge lane"),
}
border_line = [p for p in props if p["id"].startswith(("west_edge_", "crossing_"))]
check(len([p for p in border_line if p["id"].startswith("west_edge_")]) == 61, "61 west_edge_* sub-props")
for seg, (axis, lo, hi) in SEGMENTS.items():
    pieces = []
    for p in border_line:
        # piece belongs to segment if its span intersects and it sits on that edge line
        if seg[10] == "n" and not (p["y"] == 63): continue
        if seg[10] == "s" and not (p["y"] == -64): continue
        if seg[10] == "w" and not (p["x"] == -64): continue
        if seg[10] == "e" and not (p["x"] == 63): continue
        a, b = (p["x"], p["x"]+p["w"]) if axis == "x" else (p["y"], p["y"]+p["h"])
        if a >= lo - 1e-9 and b <= hi + 1e-9:
            pieces.append((a, b, p["id"]))
    pieces.sort()
    covered, ok = lo, True
    for a, b, _ in pieces:
        if abs(a - covered) > 1e-9: ok = False
        covered = max(covered, b)
    check(ok and abs(covered - hi) < 1e-9,
          f"{seg} continuous coverage {lo}..{hi} ({len(pieces)} pieces, no gap/overlap)")
for cid, (seg, closure, span, apron, read) in MOUTHS.items():
    p = by_id.get(closure)
    axis = SEGMENTS[seg][0]
    got = (p["x"], p["x"]+p["w"]) if axis == "x" else (p["y"], p["y"]+p["h"]) if p else None
    check(p is not None and p["blocking"] and got == span,
          f"{cid} mouth on {seg} span {span} closure {closure} kind={p['kind'] if p else 'MISSING'}")
check("gate_e1_postern_cordon" not in by_id and "gate_a2_aqueduct_seal" not in by_id,
      "rejected lead insets absent (E1 52,61.2 north edge; A2 -14,61.2 n_1 wall)")
generic = [p["id"] for p in border_line if p["kind"] == "wall" and not p["id"].startswith(("west_edge_n_1", "west_edge_n_2"))]
check(not generic, f"no generic perimeter wall outside retaining/city n_1/n_2: {generic}")
inv = [p["id"] for p in props if p["blocking"] and (p["kind"] not in VISIBLE or p["height"] <= 0)]
check(not inv, f"zero literal invisible walls (all blocking props visible kind, height>0): {inv}")
marsh_dressing = [i for i in ("bush_border_s3_a","bush_border_s2_a","bush_border_s0_a","bush_border_w0_a","bush_border_e0_a","bush_border_e1_a","tree_border_e1_a","bush_e2_marsh_reeds") if i in by_id]
check(len(marsh_dressing) == 8, f"marsh/thicket dressing insets present ({len(marsh_dressing)}/8); final water key = Q-2")

# ---- Visual-key coverage mirror (QC findings 1,2,4,5,9) ----
# Python mirror of VisualKeyMap.PropKeyFor/ZoneIdAt, tied to the patched
# C# source by anchor checks below so mirror and source cannot drift
# silently. In-engine VisualKeySelfTests remain NOT RUN (no compile).
def zone_at(cx, cy):
    best, best_area = "", float("inf")
    for z in zones:
        if z["x"] <= cx <= z["x"]+z["w"] and z["y"] <= cy <= z["y"]+z["h"]:
            area = z["w"]*z["h"]
            if area < best_area: best, best_area = z["id"], area
    return best
def prop_key(p):
    pid, kind = p["id"], p["kind"]
    zone = zone_at(p["x"]+p["w"]/2, p["y"]+p["h"]/2)
    simple = {"column":"prop_column","banner":"prop_banner","shrine":"prop_sanctuary_shrine",
              "pool":"prop_corruption_pool","boss":"boss_remnant","grave":"prop_grave",
              "signpost":"prop_signpost","wagon":"prop_wagon","bush":"prop_bush","well":"prop_well",
              "stall":"prop_stall_market","gate":"prop_gate_marble","rubble":"prop_rubble"}
    if kind in simple: return simple[kind]
    if kind == "tree":
        return "prop_tree_dead" if zone in ("graves","corruption_front") or "corruption" in pid or "graves" in pid else "prop_tree"
    if kind == "house":
        if zone == "millow" or pid.startswith("house_millow"): return "prop_house_millow"
        if zone == "veywatch" or pid.startswith("house_vey"): return "prop_house_veywatch"
        return "prop_house_briarford"
    if kind == "wall":
        return "prop_fence_wood" if "fence" in pid else "prop_wall_marble"
    if kind == "crystal":
        if "secret" in pid: return "prop_white_crystal_secret"
        if (zone == "corruption_front" or "corruption" in pid
                or pid.startswith("west_edge_n_0") or pid.startswith("west_edge_w_3")
                or pid.startswith("crystal_a2") or pid in ("crystal_s2_tendril","crystal_border_w3_a")):
            return "prop_crystal_corruption"
        return "prop_white_crystal_cluster"
    if kind == "marker":
        cast = {"marker_nia":"cast_nia","marker_maren":"cast_maren","marker_alba":"cast_alba",
                "marker_vey":"cast_vey","marker_tomas":"cast_tomas"}
        if pid in cast: return cast[pid]
        if "secret" in pid or "cache" in pid or "_lore" in pid:
            return "prop_white_crystal_secret"
        return None
    return None
null_keys = [p["id"] for p in props if prop_key(p) is None]
check(not null_keys, f"visual-key coverage: all {len(props)} props resolve non-null (null={null_keys})")
ridge = [p["id"] for p in props if p["kind"] == "crystal" and (
    p["id"].startswith(("west_edge_n_0","west_edge_w_3","crystal_a2"))
    or p["id"] in ("crystal_s2_tendril","crystal_border_w3_a","crossing_a2_corruption_seal"))]
check(len(ridge) == 11 and all(prop_key(by_id[i]) == "prop_crystal_corruption" for i in ridge),
      f"corruption-ridge crystals key prop_crystal_corruption (purple, existing registry key), not Elyra-white: {ridge}")
lore = ["marker_millow_road_lore","marker_south_memorial_lore","marker_veywatch_scout_lore"]
check(all(prop_key(by_id[i]) == "prop_white_crystal_secret" for i in lore),
      f"lore markers key prop_white_crystal_secret (existing glint key): {lore}")
check('id.StartsWith("west_edge_n_0"' in vk_src and 'id.IndexOf("_lore"' in vk_src,
      "patched VisualKeyMap.cs contains border-crystal + lore-marker cases (mirror anchored to source)")
check('"west_edge_n_2_a", "prop_wall_marble"' in vkt_src
      and '"west_edge_n_0", "prop_wall_marble"' not in vkt_src
      and '"west_edge_n_0_a"' in vkt_src and '"marker_millow_road_lore"' in vkt_src,
      "patched VisualKeySelfTests: deleted west_edge_n_0 expectation gone, surviving wall + corruption/lore assertions present")
check("packs.Count == 7" in est_src and "packs.Count == 5" not in est_src,
      "patched EnemySelfTests asserts packs.Count == 7")
marsh = [p for p in border_line if p["kind"] == "pool"]
check(len(marsh) == 25 and all(p["tall"] and p["height"] == 0.05 and p["blocking"] for p in marsh),
      f"Q-2 CONDITION (not visual pass): {len(marsh)} border marsh pools tall-flag/blocking but height 0.05, "
      "pool kind renders prop_corruption_pool; diegetic marsh read unproven until Q-2 water/marsh key + dressing")
check(prop_key(by_id["crossing_e1_cordon"]) == "prop_gate_marble"
      and prop_key(by_id["gate_s1_causeway_barrier"]) == "prop_gate_marble",
      "Q-2/Phase-B READ DEBT labelled: crossing_e1_cordon + gate_s1_causeway_barrier key prop_gate_marble (Aldenmere read) for church cordon/flood barrier; acceptable greybox only")

# ---- BFS ----
def band_at(x, y):
    b = 0
    for t in terr:
        if t["x"] <= x < t["x"]+t["w"] and t["y"] <= y < t["y"]+t["h"]: b = max(b, t["band"])
    return b
def on_stair(x, y): return any(s["x"] <= x < s["x"]+s["w"] and s["y"] <= y < s["y"]+s["h"] for s in stairs)
CELLS = [(x, y) for x in range(-63, 64) for y in range(-63, 64)]
BAND = {c: band_at(*c) for c in CELLS}; STAIRC = {c: on_stair(*c) for c in CELLS}
def blocked(resonance):
    out = set()
    for p in props:
        if not p["blocking"]: continue
        if resonance and p["id"] == "gate_resonance": continue
        for x in range(math.ceil(p["x"]), math.floor(p["x"]+p["w"])+1):
            for y in range(math.ceil(p["y"]), math.floor(p["y"]+p["h"])+1):
                if -63 <= x <= 63 and -63 <= y <= 63 and (p["tall"] or p["band"] == BAND[(x, y)]):
                    out.add((x, y))
    return out
def bfs(start, resonance, reverse=False, goal=None):
    blk = blocked(resonance); start = tuple(start)
    dist = {start: 0}; parent = {start: None}; q = deque([start])
    while q:
        cx, cy = q.popleft()
        if goal is not None and (cx, cy) == tuple(goal): break
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (cx+dx, cy+dy)
            if n in dist or n in blk or not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63): continue
            lo, hi = (n, (cx, cy)) if reverse else ((cx, cy), n)
            if BAND[hi] > BAND[lo] and not (STAIRC[lo] or STAIRC[hi]): continue
            dist[n] = dist[(cx, cy)] + 1; parent[n] = (cx, cy); q.append(n)
    return dist, parent
def path_to(parent, goal):
    if tuple(goal) not in parent: return None
    path, c = [], tuple(goal)
    while c is not None: path.append(c); c = parent[c]
    return path[::-1]

fresh, _ = bfs((-3, -3), False)
pre, pre_parent = bfs((-3, -3), True)
check(all((round(p["x"]), round(p["y"])) in pre for p in pois),
      f"all {len(pois)} POIs reachable pre-boss (incl. vista teaser)")
check((16, 53) in fresh, "vista shelf reachable fresh (Q-8b arch open, A1 city gate locked)")
check((16, 58) not in pre, "behind Aldenmere city gate (16,58) unreachable pre-boss")
back, _ = bfs((16, 12), True, reverse=True)
stuck = [c for c in pre if c not in back]
check(not stuck, f"no soft-lock: all {len(pre)} reachable cells return to First Sanctuary (stuck={len(stuck)})")
ring = [(x, 63) for x in range(-63, 64)] + [(x, -63) for x in range(-63, 64)] + [(-63, y) for y in range(-63, 64)] + [(63, y) for y in range(-63, 64)]
gaps = [c for c in ring if c not in blocked(True)]
check(not gaps, f"perimeter ring continuous, no walk-out gaps (gaps={gaps[:8]})")

# Crossing aprons reachable + return; mouth cells blocked
for cid, (seg, closure, span, apron, read) in MOUTHS.items():
    check(apron in pre and apron in back, f"{cid} apron {apron} reachable pre-boss + returns to sanctuary")
# E2 south lane proof: lane cells south of orchard to mouth, path audit
lane = [(x, -43) for x in range(54, 63)]
lane_blocked = [c for c in lane if c in blocked(True)]
check(all(c in pre for c in lane if c not in blocked(True)),
      f"E2 south lane y=-43 x54..62 walkable cells reachable (blocked by stub/border: {lane_blocked})")
check((63, -42) in blocked(True) and (63, -43) in blocked(True), "E2 mouth cells (63,-42/-43) blocked by crossing_e2_deep_marsh")
e2_path = path_to(pre_parent, (59, -43))
fence = by_id["orchard_fence_e"]; terrace = next(t for t in terr if t["id"] == "terrace_orchard_east_bank")
def in_rect(c, r): return r["x"] <= c[0] < r["x"]+r["w"] and r["y"] <= c[1] < r["y"]+r["h"]
check(e2_path is not None and not any(in_rect(c, fence) for c in e2_path),
      f"E2 BFS path spawn->apron ({len(e2_path) if e2_path else 0} cells) never crosses orchard_fence_e footprint")
terr_cells = [c for c in (e2_path or []) if in_rect(c, terrace)]
check(e2_path is not None and all(BAND[c] == 1 for c in terr_cells)
      and any(STAIRC[c] for c in e2_path),
      f"E2 path enters orchard terrace only via authored stairs_orchard_bank, band-1 cells {terr_cells}, then south drop to lane (not q8a band-0 lane through fence/terrace side walls)")
check(all((x, -43) in pre for x in range(54, 61)),
      "E2 south lane contiguous x54..60 at y=-43 (south of orchard_fence_s, west of stub)")
print("INFO E2 path tail:", e2_path[-14:] if e2_path else None)
# Hug sample: interior ring offset 2u from border, every cell
hug = [(x, 61) for x in range(-61, 62)] + [(x, -61) for x in range(-61, 62)] + \
      [(-61, y) for y in range(-60, 61)] + [(61, y) for y in range(-60, 61)]
blk = blocked(True)
hug_reach = [c for c in hug if c in pre]
hug_blocked = [c for c in hug if c in blk]
hug_other = [c for c in hug if c not in pre and c not in blk]
behind_a1 = [c for c in hug_other if 4 <= c[0] <= 28 and c[1] >= 55]
hug_unexplained = [c for c in hug_other if c not in behind_a1]
check(not hug_unexplained, f"hug ring (offset 2u, {len(hug)} cells): {len(hug_reach)} reachable, {len(hug_blocked)} blocked by visible props, {len(behind_a1)} behind sealed A1 city gate (diegetic), {len(hug_unexplained)} unexplained {hug_unexplained}")

# ---- Cadence: meaningful only, micros excluded ----
meaningful = [p for p in pois if p["kind"] != "road"]
micros = [p for p in pois if p["kind"] == "road"]
check(len(pois) == 17 and len(meaningful) == 14 and len(micros) == 3,
      f"POIs total 17, meaningful 14, micro 3 (was 11/6)")
src = {(round(p["x"]), round(p["y"])): 0 for p in meaningful}
dist = dict(src); q = deque(src)
while q:
    cx, cy = q.popleft()
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        n = (cx+dx, cy+dy)
        if n in dist or n in blk or not (-63 <= n[0] <= 63 and -63 <= n[1] <= 63): continue
        if BAND[n] > BAND[(cx, cy)] and not (STAIRC[(cx, cy)] or STAIRC[n]): continue
        dist[n] = dist[(cx, cy)] + 1; q.append(n)
vals = sorted(dist.values())
def pct(v, q_): return v[min(len(v)-1, int(len(v)*q_))]
cad = {"p50_u": pct(vals, .5), "p90_u": pct(vals, .9), "max_u": vals[-1], "cells": len(vals)}
for k in ("p50", "p90", "max"):
    cad[f"{k}_run_s"] = round(cad[f"{k}_u"]/RUN, 2); cad[f"{k}_walk_s"] = round(cad[f"{k}_u"]/WALK, 2)
check(cad["p90_run_s"] <= 45, f"meaningful dead-time run p50 {cad['p50_run_s']}s p90 {cad['p90_run_s']}s max {cad['max_run_s']}s (p90<=45; vacuous at 128u, leg content discriminates)")

poi_at = {p["id"]: (round(p["x"]), round(p["y"])) for p in pois}
# QC finding 6: leg content is path-proximity proven (primary anchor
# within 8u of BFS shortest leg, every anchor within 10u; the Millow
# lore marker is a 9.8u detour off the shortest leg, disclosed), not
# merely asserted. Whether a leg *feels*
# non-empty remains a probe/playtest judgement, not a sim result.
LEGS = [("sanctuary_awakening","briarford","banner shrine (major) mid-leg + banner_road_ambush on shortcut",
         ["prop:shrine_banner_road","pack:banner_road_ambush"]),
        ("sanctuary_awakening","millow","millow_road minor + millow_road_ambush pack",
         ["prop:marker_millow_road_lore","pack:millow_road_ambush"]),
        ("briarford","millow","south_graves_road minor + south_graves_patrol pack + graves guard east",
         ["prop:marker_south_memorial_lore","pack:south_graves_patrol"]),
        ("millow","corruption_front_secret","signpost_north_road_spire pull + spire minor + corruption guard",
         ["prop:signpost_north_road_spire","pack:corruption_front_guard"]),
        ("veywatch_post","aldenmere_gate_vista","aldenmere_approach_guard + vista teaser (open pre-boss)",
         ["pack:aldenmere_approach_guard"]),
        ("sanctuary_awakening","veywatch_post","veywatch_road scout camp minor (non-combat beat)",
         ["prop:marker_veywatch_scout_lore","prop:stall_veywatch_scout_camp"])]
legs = {}
for a, b, content, anchors in LEGS:
    d, parent = bfs(poi_at[a], True)
    u = d.get(poi_at[b])
    path = path_to(parent, poi_at[b]) or []
    anchor_dist = {}
    for anchor in anchors:
        kind, aid = anchor.split(":", 1)
        if kind == "prop" and aid in by_id:
            pp = by_id[aid]; pts = [(pp["x"]+pp["w"]/2, pp["y"]+pp["h"]/2)]
        else:
            pts = [(h["x"], h["y"]) for h in homes if h["pack"] == aid]
        anchor_dist[anchor] = round(min((math.hypot(px-cx, py-cy)
                                         for px, py in pts for cx, cy in path),
                                        default=float("inf")), 1)
    legs[f"{a}->{b}"] = {"bfs_u": u, "run_s": round(u/RUN, 1) if u else None,
                         "content": content, "anchor_dist_u": anchor_dist,
                         "evidence": "primary anchor <=8u and all anchors <=10u of BFS shortest leg (Millow lore = 9.8u detour); felt non-emptiness = probe/playtest judgement"}
    check(u is not None and min(anchor_dist.values()) <= 8 and all(v <= 10 for v in anchor_dist.values()),
          f"leg {a}->{b}: {u}u {round(u/RUN,1) if u else '-'}s run, content anchors near path {anchor_dist} (primary <=8u, all <=10u): {content}")

# ---- Encounter pockets / combat zones ----
profiles = {m.group(1): int(m.group(2)) for m in re.finditer(r"new EnemyRoleProfile\(EnemyRole\.(\w+),\s*(\d+),", role_src)}
packs = {}
for h in homes: packs.setdefault(h["pack"], []).append(h)
check(len(packs) == 7 and len(homes) == 33, f"packs 7, homes 33 (was 5/23)")
token1 = int(re.search(r"AttackTokensChapter1 = (\d+)", tele_src).group(1))
maxlive = int(re.search(r"MaxLiveEnemies = (\d+)", tele_src).group(1))
check(token1 <= 3 and maxlive == 6, f"Ch.1 attack-token cap {token1} (<=3 telegraphs), MaxLiveEnemies {maxlive}")
pocket_rows = []
for pid, members in sorted(packs.items()):
    threat = sum(profiles[h["role"]] for h in members)
    roles = {}
    for h in members: roles[h["role"]] = roles.get(h["role"], 0) + 1
    ok = 8 <= threat <= 12 and len(members) <= 6 and max(roles.values()) <= 2
    check(ok, f"pack {pid} zone={members[0]['zone']} threat {threat} live {len(members)} roles {roles} telegraphs<={token1} (token cap)")
    pocket_rows.append([pid, members[0]["zone"], threat, len(members),
                        ";".join(f"{r}x{n}" for r, n in sorted(roles.items())),
                        token1, ";".join(f"({h['x']:g},{h['y']:g})" for h in members)])
zone_pack = {members[0]["zone"] for members in packs.values()}
for z in zones:
    if z["beat"] in ("combat", "climax") or z["id"] == "west_wilds":
        exempt = {"causeway": "authored build beat, no attrition pack by design",
                  "clearing": "boss arena (Remnant), no pack"}
        has = z["id"] in zone_pack or z["id"] in exempt or z["id"] in ("crater", "approach")
        check(has, f"combat zone {z['id']} {z['intensity']} {z['beat']}: "
              + ("pack(s) " + ",".join(sorted(p for p, ms in packs.items() if ms[0]['zone'] == z['id'] or (z['id'] in ('crater','approach') and p == 'spine_teach'))) if z['id'] not in exempt else exempt[z['id']]))

# ---- Route graph (fix duplicate-header / count defect) ----
edges = []
for src_name, src in (("Gate1ALevel.cs", gate), ("WestMapLevel.cs", west)):
    for m in EDGE.finditer(src):
        edges.append([m.group(1), m.group(2), m.group(3) if m.group(3) is not None else "dawnbrand_resonance", src_name])
check(len(edges) == len({tuple(e[:3]) for e in edges}), f"route graph {len(edges)} directed edges, no duplicates")
gated = [e for e in edges if e[2]]
check(sorted((e[0], e[1], e[2]) for e in gated) == [("causeway","sanctuary","dawnbrand_resonance"),
      ("clearing","aldenmere_approach","remnant_broken"), ("sanctuary","causeway","dawnbrand_resonance")],
      f"gated edges exactly: {gated}")
with open(OUT/"route-graph-fixed.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["from","to","requires_flag","source_file"]); w.writerows(edges)

# ---- Register / pockets / cadence files ----
with open(OUT/"border-crossing-register.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["segment_id","span","diegetic_class","border_line_props","crossing_id","mouth_span","closure_prop","apron_cell","c1_closure_read","dependency"])
    mouth_by_seg = {v[0]: (k, v) for k, v in MOUTHS.items()}
    for seg, (axis, lo, hi) in SEGMENTS.items():
        pieces = [p["id"] for p in border_line
                  if (seg[10]=="n" and p["y"]==63 and lo <= p["x"] and p["x"]+p["w"] <= hi)
                  or (seg[10]=="s" and p["y"]==-64 and lo <= p["x"] and p["x"]+p["w"] <= hi)
                  or (seg[10]=="w" and p["x"]==-64 and lo <= p["y"] and p["y"]+p["h"] <= hi)
                  or (seg[10]=="e" and p["x"]==63 and lo <= p["y"] and p["y"]+p["h"] <= hi)]
        cls = {"n_0":"corruption ridge","n_1":"retaining wall (Phase B cliff)","n_2":"city wall","n_3":"ridge rubble",
               "s_0":"millrace marsh","s_1":"embankment rubble","s_2":"marsh flank","s_3":"marsh + flooded causeway",
               "w_0":"headwater marsh","w_1":"ridge rubble","w_2":"ridge rubble","w_3":"corruption ridge",
               "e_0":"deep marsh","e_1":"thicket/ditch","e_2":"ridge rubble","e_3":"ridge + cordon"}[seg[10:]]
        if seg in mouth_by_seg:
            cid, (_, closure, span, apron, read) = mouth_by_seg[seg]
            w.writerow([seg, f"{axis}{lo}..{hi}", cls, ";".join(pieces), cid, f"{span[0]}..{span[1]}", closure, f"{apron[0]},{apron[1]}", read, "Q-2 final read; Q-8c hazard for corruption"])
        elif seg == "west_edge_n_2":
            w.writerow([seg, f"{axis}{lo}..{hi}", cls, ";".join(pieces), "A1", "gate 12..20,54 inside", "gate_aldenmere_vista", "16,53", "sealed city gate + cordon banners; vista shelf open pre-boss", "dialogue reason ticket"])
        else:
            w.writerow([seg, f"{axis}{lo}..{hi}", cls, ";".join(pieces), "", "", "", "", "terrain/danger terminus, no road promise", "Q-2 final read"])
with open(OUT/"encounter-pockets.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["pack_id","zone_id","threat","live","roles","max_simultaneous_telegraphs_ch1_token_cap","homes"])
    w.writerows(pocket_rows)
(OUT/"cadence-recompute.json").write_text(json.dumps({
    "meaningful_definition": "minor+ kind!=road; 3 road micros excluded; total 17, meaningful 14, micro 3",
    "walkable_bfs_meaningful_14": cad, "legs_bfs": legs,
    "packs": len(packs), "homes": len(homes),
    "note": "cadence numeric pass is vacuous at 128u; leg content anchors are path-proximity checked (primary <=8u, all <=10u of BFS shortest leg; Millow lore 9.8u detour) in validator, but whether legs feel non-empty remains a probe/playtest judgement, not a sim result",
}, indent=2) + "\n")

print("NOT RUN: uncoached probe, border hug walk-test (in-engine, dash), camera-clamp corners, "
      "cliff/marsh final read (Q-2), corruption hazard (Q-8c), patrol behaviour, guard dialogue, "
      "in-engine/Unity capture, device/POCO proof. NOT RUN != PASS.")
print(f"RESULT: {'PASS (maker sim only)' if not FAIL else 'FAIL ' + str(len(FAIL))}")
sys.exit(1 if FAIL else 0)
