#!/usr/bin/env python3
"""Sync studio MODEL-REGISTRY.md into the project (WORLD/LEVEL lane).

Copies every registered non-character GLB (minus named duplicates) to
assets/models/registry/<id>.glb and writes data/model_catalog.json with
region assignment, LOD pairing, footprint estimate and disposition.
Idempotent: unchanged files (same size) are not recopied. Registry is
the source of truth; never edit the catalog by hand.
"""
import hashlib, json, os, re, shutil, struct, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS = os.path.dirname(ROOT)  # ~/workspace
REGISTRY = os.path.join(WS, "studio", "MODEL-REGISTRY.md")
DEST = os.path.join(ROOT, "assets", "models", "registry")
CATALOG = os.path.join(ROOT, "data", "model_catalog.json")

# Duplicates / superseded: covered by another id, not copied or placed.
EXCLUDE = {
    "house_hero": "untextured 5MB hero, superseded by cottage_a/inn",
    "tree_a_src": "source duplicate of tree_a_LOD0",
    "tree_b_src": "source duplicate of tree_b_LOD0",
    "tree_c_src": "source duplicate of tree_c_LOD0",
}
# Already in project at legacy paths (Briarford scene uses them there).
LEGACY = {
    "cottage_a_LOD0": "res://assets/models/cottage/cottage_a_LOD0.glb",
    "cottage_a_LOD1": "res://assets/models/cottage/cottage_a_LOD1.glb",
    "tree_a_LOD0": "res://assets/models/trees/tree_a_LOD0.glb",
    "tree_a_LOD1": "res://assets/models/trees/tree_a_LOD1.glb",
    "tree_b_LOD0": "res://assets/models/trees/tree_b_LOD0.glb",
    "tree_b_LOD1": "res://assets/models/trees/tree_b_LOD1.glb",
    "tree_c_LOD0": "res://assets/models/trees/tree_c_LOD0.glb",
    "tree_c_LOD1": "res://assets/models/trees/tree_c_LOD1.glb",
    "prop_briar_cottage_alba": "res://assets/models/buildings/prop_briar_cottage_alba.glb",
    "prop_briar_inn": "res://assets/models/buildings/prop_briar_inn.glb",
    "prop_briar_shrine": "res://assets/models/buildings/prop_briar_shrine.glb",
    "west_prop_banner": "res://assets/models/props/west_prop_banner.glb",
    "west_prop_crates_barrels": "res://assets/models/props/west_prop_crates_barrels.glb",
    "west_prop_fence_gate": "res://assets/models/props/west_prop_fence_gate.glb",
    "west_prop_fence_straight": "res://assets/models/props/west_prop_fence_straight.glb",
    "west_prop_lamp_post": "res://assets/models/props/west_prop_lamp_post.glb",
    "west_prop_market_stall": "res://assets/models/props/west_prop_market_stall.glb",
    "west_prop_route_marker": "res://assets/models/props/west_prop_route_marker.glb",
    "west_prop_shared_table": "res://assets/models/props/west_prop_shared_table.glb",
    "west_prop_well": "res://assets/models/props/west_prop_well.glb",
}
# Briarford widening placements live in scenes/world/briarford_models.gd;
# these ids are placed there, not in a streamed region.
BRIARFORD = {
    "briar_workshop_b6", "briar_east_gate_b8", "briar_terrace_wall_b10",
    "briar_stone_steps_b11", "briar_signpost_p19", "briar_cart_p20",
    "briar_carry_pot_p24", "briar_grave_stone_p22",
    "west_battle_shrine_b1", "west_battle_chokepoint_gate_b7",
    "west_battle_broken_wall_b9", "west_battle_crater_p1",
    "west_battle_column_intact_p2", "west_battle_column_broken_p3",
    "west_battle_column_fallen_p4", "west_battle_war_remains_p7",
    "west_battle_spear_cluster_p8", "west_battle_broken_banner_p6",
    "west_battle_corruption_spike_p9", "west_battle_rock_p11",
    "west_battle_rubble_p12", "west_veywatch_post_LOD0",
    "west_aldenmere_gate_sealed_LOD0", "west_aldenmere_vista",
    "west_prop_repair_bench", "west_prop_trader_cart", "west_prop_haystack",
}
# State pairs: only the first (authored default) is placed; the alternate
# stays catalogued for quest-state swapping, never placed side by side.
ALTERNATE_IDS = {"var_inn_sign-gold_lantern-dim", "var_inn_sign-teal_lantern-cool",
                 "var_inn_sign-teal_lantern-warm", "var_shrine_no-banner"}
ALTERNATE_SUFFIXES = ("_cleansed", "_opened", "_flowing", "_reopened",
                      "_thawed", "_receded", "_epilogue_memorial_garden",
                      "_epilogue_quiet_meal", "_frozen", "_cold", "_ruined")

def region_for(mid, path):
    if mid in BRIARFORD or mid.startswith("var_"):
        return "briarford"
    if "/models-ch2/" in path: return "ch2"
    if "/models-south/" in path: return "south"
    if "/models-east/" in path: return "east"
    if "/models-north/" in path: return "north"
    if "/models-center/" in path: return "center"
    if "/models-crossgame/" in path: return "crossgame"
    if "/ch3/" in path or mid.startswith("ch3_"): return "ch3"
    if "/ch9/" in path or mid.startswith("ch9_"): return "ch9"
    return "west_ch1"  # models-p0 / models-ch1-rest remainder (Millow/veg)


def glb_stats(path):
    """Enrichment (audit order4): tris/materials/collision/sha from the
    GLB JSON chunk; no engine needed. Collision = COL* or *-colonly /
    *-convcolonly node names (importer suffix convention)."""
    try:
        d = open(path, "rb").read()
        ln = struct.unpack("<I", d[12:16])[0]
        g = json.loads(d[20:20 + ln])
        tris = 0
        for m in g.get("meshes", []):
            for pr in m.get("primitives", []):
                if pr.get("mode", 4) != 4:
                    continue
                if "indices" in pr:
                    tris += g["accessors"][pr["indices"]]["count"] // 3
                else:
                    tris += g["accessors"][pr["attributes"]["POSITION"]]["count"] // 3
        names = [n.get("name", "") for n in g.get("nodes", [])]
        col = [n for n in names if n.startswith("COL")
               or n.endswith(("-colonly", "-convcolonly"))]
        return {"tris": tris, "materials": len(g.get("materials", [])),
                "collision_nodes": len(col),
                "sha256_16": hashlib.sha256(d).hexdigest()[:16]}
    except Exception:
        return {"tris": None, "materials": None, "collision_nodes": None,
                "sha256_16": None}

def footprint(path):
    """Raw POSITION accessor extent (node transforms ignored): spacing
    estimate only, capped. Returns [x, y, z] metres."""
    try:
        d = open(path, "rb").read(1 << 20)
        ln = struct.unpack("<I", d[12:16])[0]
        g = json.loads(d[20:20 + ln])
        mn, mx = [1e9] * 3, [-1e9] * 3
        for m in g.get("meshes", []):
            for pr in m["primitives"]:
                a = g["accessors"][pr["attributes"]["POSITION"]]
                for i in range(3):
                    mn[i] = min(mn[i], a["min"][i]); mx[i] = max(mx[i], a["max"][i])
        return [round(min(mx[i] - mn[i], 30.0), 2) for i in range(3)]
    except Exception:
        return [4.0, 4.0, 4.0]

def main():
    rows = []
    for line in open(REGISTRY):
        m = re.match(r"\| ([^|]+) \| `([^`]+)` \| (\d+)", line)
        if m:
            rows.append((m.group(1).strip(), m.group(2), int(m.group(3))))
    os.makedirs(DEST, exist_ok=True)
    ids = {r[0] for r in rows}
    entries, copied, total = [], 0, 0
    for mid, rel, size in rows:
        src = os.path.join(WS, rel)
        e = {"id": mid, "bytes": size, "region": region_for(mid, rel)}
        if mid in EXCLUDE:
            e.update(disposition="excluded", note=EXCLUDE[mid], status="candidate", placed=False); entries.append(e); continue
        if not rel.endswith(".glb"):
            e.update(disposition="texture", status="candidate", placed=False, path="res://assets/models/registry/" + os.path.basename(rel))
            dst = os.path.join(DEST, os.path.basename(rel))
            if not os.path.exists(dst) or os.path.getsize(dst) != size:
                shutil.copyfile(src, dst); copied += 1
            entries.append(e); continue
        if mid in LEGACY:
            e["path"] = LEGACY[mid]
        else:
            e["path"] = "res://assets/models/registry/%s.glb" % mid
            dst = os.path.join(DEST, mid + ".glb")
            # Audit order4 guard: never overwrite an existing project
            # GLB (it may be packed/stylized smaller than the source;
            # size-diff recopy silently reverted 515 files 2026-12-28).
            if not os.path.exists(dst):
                shutil.copyfile(src, dst); copied += 1
        total += size
        e["footprint"] = footprint(src)
        if mid.endswith("_LOD1"):
            e["disposition"] = "lod1"
            e["lod0"] = mid[:-5] + "_LOD0" if mid[:-5] + "_LOD0" in ids else mid[:-5]
        elif mid in ALTERNATE_IDS or any(mid.endswith(s) for s in ALTERNATE_SUFFIXES) and \
                not mid.endswith(("_LOD0",)):
            e["disposition"] = "state_alternate"
        else:
            e["disposition"] = "placed"
            lod1 = (mid[:-5] + "_LOD1") if mid.endswith("_LOD0") else (mid + "_LOD1")
            if lod1 in ids:
                e["lod1"] = lod1
        e.update(glb_stats(src))
        e["status"] = "candidate"  # registry status; 0 gated/final
        e["placed"] = e["disposition"] in ("placed", "lod1", "state_alternate")
        entries.append(e)
    # Identical-file variants (audit order4): byte-identical GLBs are
    # material-override candidates, not distinct meshes. Keep files
    # (placed scenes reference the ids); record duplicate_of so a
    # future placement pass can instance the base + override instead.
    seen = {}
    for e in entries:
        sha = e.get("sha256_16")
        if sha and e.get("placed"):
            if sha in seen:
                e["duplicate_of"] = seen[sha]
                e["dedupe"] = "material_override_candidate"
            else:
                seen[sha] = e["id"]
    # LOD1 whose base has no _LOD0 suffix: attach to base entry.
    by_id = {e["id"]: e for e in entries}
    for e in entries:
        if e["disposition"] == "lod1" and e.get("lod0") in by_id:
            by_id[e["lod0"]].setdefault("lod1", e["id"])
    json.dump({"source": "studio/MODEL-REGISTRY.md", "entries": entries},
              open(CATALOG, "w"), indent=1)
    from collections import Counter
    print("entries", len(entries), Counter(e["disposition"] for e in entries))
    print("regions", Counter(e["region"] for e in entries if e["disposition"] == "placed"))
    print("copied", copied, "model MB", round(total / 1e6, 1))

if __name__ == "__main__":
    main()
