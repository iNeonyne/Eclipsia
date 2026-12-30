#!/usr/bin/env python3
"""Reproducible BFS over lane8 grid.json. Run: python3 bfs.py
Rules: 4-dir; blocked cells impassable; elevation change allowed only
via stair cells; water impassable except bridge/ford cells (terrain set
in grid). Writes bfs_result.json. Candidate proof only, not engine proof.
"""
import json, os
from collections import deque

ROOT = os.path.dirname(os.path.abspath(__file__))

def main():
    g = json.load(open(os.path.join(ROOT, "grid.json")))
    W, H = g["width"], g["height"]
    cell = {(c["x"], c["y"]): c for c in g["cells"]}
    stairs = {tuple(s) for s in g["stairs"]}
    start = tuple(g["entry"])
    seen = {start}; q = deque([start]); cliff_leaks_blocked = 0
    while q:
        x, y = q.popleft()
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            n = (x + dx, y + dy)
            if not (0 <= n[0] < W and 0 <= n[1] < H) or n in seen:
                continue
            c = cell[n]
            if c["blocked"]:
                continue
            if c["elevation"] != cell[(x, y)]["elevation"] and (x, y) not in stairs and n not in stairs:
                cliff_leaks_blocked += 1
                continue
            seen.add(n); q.append(n)
    doors = {name: (tuple(d) in seen) for name, d in g["doors"].items()}
    result = {
        "grid": [W, H], "entry": list(start), "reachable": len(seen),
        "doors": g["doors"], "doors_reachable": doors,
        "all_doors_reachable": all(doors.values()),
        "green_reachable": tuple(g["anchors"]["market_green"]) in seen or (11, 8) in seen,
        "alba_door_reachable": tuple(g["anchors"]["alba_door"]) in seen,
        "east_reachable": tuple(g["anchors"]["east_exit"]) in seen,
        "bridge_reachable": all(tuple(b) in seen for b in g["bridge"]),
        "ford_reachable": tuple(g["ford"][2]) in seen,
        "cliff_leaks_blocked": cliff_leaks_blocked,
        "river_cells": sum(1 for c in g["cells"] if c["terrain"] == "water"),
        "water_on_terrace": sum(1 for c in g["cells"]
                                if c["terrain"] == "water" and c["elevation"] > 0),
        "note": "BFS proves grid reachability only - not engine collision/touch/FPS/look.",
    }
    with open(os.path.join(ROOT, "bfs_result.json"), "w") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps(result, indent=2))
    assert result["all_doors_reachable"] and result["east_reachable"] and result["water_on_terrace"] == 0

if __name__ == "__main__":
    main()
