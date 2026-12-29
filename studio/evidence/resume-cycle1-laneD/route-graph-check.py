#!/usr/bin/env python3
"""Plan-graph soft-lock check for Briarford Lane D candidate.
Checks reachability + returnability; NOT in-engine collision proof."""
from collections import deque

# Undirected walkable district graph (both directions written explicitly
# in plan; east gate node 8 returns to 7/4, onward Aldenmere is diegetic lock)
EDGES = [
    (1,2),(1,3),(1,6),          # entry to green, hearth lane, ford path
    (2,3),(2,5),(2,4),          # golden path + ring
    (3,6),(3,5),                # hearth garden shortcut, back alley
    (5,7),(5,2),
    (7,8),(7,4),                # shrine steps
    (8,4),                      # east road return to craft row
    (4,6),(4,2),
    (6,1),                      # ford/west-bank rejoin
]
NODES = set(range(1,9))
adj = {n:set() for n in NODES}
for a,b in EDGES:
    adj[a].add(b); adj[b].add(a)

def reach(start):
    seen={start}; q=deque([start])
    while q:
        n=q.popleft()
        for m in adj[n]:
            if m not in seen: seen.add(m); q.append(m)
    return seen

fails=[]
for n in sorted(NODES):
    r=reach(n)
    if r!=NODES: fails.append(f"node {n} cannot reach {sorted(NODES-r)}")
    if len(adj[n])<2: fails.append(f"node {n} degree {len(adj[n])} (dead end)")
# loops: cyclomatic number
loops = len(EDGES) - len(NODES) + 1
print(f"nodes={len(NODES)} edges={len(EDGES)} independent_loops={loops}")
print("degrees:", {n:len(adj[n]) for n in sorted(NODES)})
print("reachable_from_entry_1:", sorted(reach(1)))
print("all_nodes_return_to_entry:", all(1 in reach(n) for n in NODES))
print("one_way_edges: none (all edges two-way by design)")
print("RESULT:", "FAIL "+"; ".join(fails) if fails else "PASS plan graph: no soft-lock, no dead-end district, >=3 loops" if loops>=3 else "FAIL loops<3")
