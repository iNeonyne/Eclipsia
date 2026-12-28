#!/usr/bin/env python3
"""Cycle3 placement clearance check (static, runnable anywhere).
Asserts the PLACEMENT-CYCLE3.md proposals keep clear of fixed
Briarford points, each other, the shrine ramp corridor and the
sanctuary; and that the woman/child well re-stage frees the inn.
"""
import math

PROP = {
    "shrine_keeper": (-10.8, -3.6),
    "guard_captain": (11.0, 5.2),
    "innkeeper": (5.2, 2.2),
    "scout_cartographer": (10.8, 7.8),
    "smith": (-6.4, -1.6),
    "messenger_boy": (2.2, 8.6),
}
FIXED = {
    "alba": (1.8, -6.8), "nia": (-3, -4), "maren": (-4.2, -4.6),
    "millow_repairer": (-14, 10), "ford_trader": (20.5, 2.2),
    "villager_man": (-6, 3), "well": (0, 0),
    "market_vendor": (3.4, -1.6), "repairer_vendor": (-3.6, -2.6),
    "inn_vendor": (4, 2.8), "hearth": (6.2, 4.6),
    "maren_vendor": (-9.5, -7.5), "shared_table": (-3.2, 7.2),
    "stall_e": (7.2, -0.8), "stall_w": (-7.6, 1.2),
    "stall_se": (6, 3.8), "sanctuary": (-12.2, -10.6), "spawn": (4, 22),
}
# Intended adjacencies: keeper at counter, smith at bench, scout at signpost.
INTENDED = {("innkeeper", "inn_vendor"): 1.0, ("smith", "bench"): 1.0}
FIXED["bench"] = (-5.2, -1.2)
RESTAGED = {"villager_woman": (1.7, 1.2), "villager_child": (2.5, 1.9)}


def d(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def main():
    for npc, p in PROP.items():
        for name, q in FIXED.items():
            floor = INTENDED.get((npc, name), 1.2)
            assert d(p, q) >= floor, (npc, name, d(p, q))
        # Shrine ramp corridor x=-12.6+-0.9, z -8.4..-4.8: nobody inside.
        assert not (-13.5 <= p[0] <= -11.7 and -8.4 <= p[1] <= -4.8), npc
        assert d(p, FIXED["sanctuary"]) >= 3.0, npc
    ids = list(PROP)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            assert d(PROP[ids[i]], PROP[ids[j]]) >= 2.2, (ids[i], ids[j])
    # Re-stage: well rim, clear of well/vendors, frees innkeeper.
    for name, p in RESTAGED.items():
        assert d(p, FIXED["well"]) >= 1.5, name
        assert d(p, PROP["innkeeper"]) >= 2.2, name
        assert d(p, FIXED["market_vendor"]) >= 2.2, name
    print("PASS placement cycle3: 6 proposed + 2 restaged clear")


if __name__ == "__main__":
    main()
