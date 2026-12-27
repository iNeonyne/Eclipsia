#!/usr/bin/env python3
"""OW-7 early-arrival matrix + Chapter 1 chain regression (content).

Parses chapter1.ink beside this file and asserts the staging spec in
GAME-FORMAT.md ("Early arrival"): for every place x phase cell the
selected guard knot exists, is DONE-terminated, uses only speakers
who can be present in that phase, and contains no early reveal.
Also asserts the 9-knot spine chain is unchanged in order/triggers
and that guard knots grant nothing (no choices, no spine triggers).

Phases: solo = meet unseen; escort = meet seen, remnant not broken
(covers pre/post Dawnbrand and naming, so no name/blades in lines);
post-boss = no guard knot may be selected (meal/branch instead) --
asserted here as: no guard trigger names a post-boss variant.

Run: python3 test_early_arrival_matrix.py [chapter1.ink]
Exit 0 pass, 1 fail. Stdlib only.
"""
import pathlib
import re
import sys

INK = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path(__file__).resolve().parent / "chapter1.ink")

SPINE = [  # knot -> trigger, authored order; regression anchor
    ("ch1_wake", "game_start"),
    ("ch1_first_fight", "first_combat"),
    ("ch1_found", "meet_nia_maren"),
    ("ch1_sanctuary", "sanctuary_resonance"),
    ("ch1_naming", "name_accept"),
    ("ch1_boss_intro", "remnant_boss_intro"),
    ("ch1_boss_outro", "remnant_boss_outro"),
    ("ch1_briarford", "first_meal"),
    ("ch1_close", "chapter1_close"),
]
PLACES = ["briarford", "millow", "veywatch"]
PHASES = ["solo", "escort"]  # post-boss selects no guard (spec)
# Speakers who can be present: solo = Elyra alone; escort = + Nia/Maren.
# Alba/Tomas/Vey never speak early (no new Ch.1 speaking cast).
SPEAKERS = {"solo": {"stage", "elyra"},
            "escort": {"elyra", "nia", "maren"}}
# Forbidden in every guard line (canon-guardrails hint tier):
FORBIDDEN_ALL = ["dawnbrand", "aevon", "entity", "divine weapon",
                 "abomination", "church", "respawn", "creator",
                 "god-kill", "kill gods", "elyra"]  # name: pre-naming safe
# Additionally forbidden solo (people/places she has not met/learned):
FORBIDDEN_SOLO = ["nia", "maren", "alba", "sanctuary", "herb run",
                  "register", "aunt"]


def parse(text):
    knots, order, current = {}, [], None
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"^===\s*(\w+)\s*===$", line)
        if m:
            current = m.group(1)
            knots[current] = {"lines": [], "trigger": None,
                              "done": False, "choices": 0}
            order.append(current)
            continue
        if current is None or not line or line.startswith("//"):
            continue
        if line == "-> DONE":
            knots[current]["done"] = True
        elif re.match(r"^[*+]\s", line):
            knots[current]["choices"] += 1
        elif "#speaker:" in line:
            body = line.split("#", 1)[0].strip()
            tags = dict(re.findall(r"#(\w+):([^\s#]+)", line))
            knots[current]["lines"].append((tags.get("speaker"), body))
            if "trigger" in tags:
                knots[current]["trigger"] = tags["trigger"]
    return knots, order


def main():
    knots, order = parse(INK.read_text(encoding="utf-8"))
    fails = []

    def check(name, ok, detail=""):
        print(f"[{'PASS' if ok else 'FAIL'}] {name}"
              + (f" -- {detail}" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    # Spine regression: first 9 knots, order + triggers unchanged.
    check("spine order unchanged (9 knots)",
          order[:9] == [k for k, _ in SPINE], str(order[:9]))
    check("spine triggers unchanged",
          all(knots[k]["trigger"] == t for k, t in SPINE))
    check("spine knots DONE-terminated, 104 spine lines",
          all(knots[k]["done"] for k, _ in SPINE)
          and sum(len(knots[k]["lines"]) for k, _ in SPINE) == 104)

    # Matrix: every place x phase cell selects exactly its guard knot.
    for place in PLACES:
        for phase in PHASES:
            knot = f"ch1_early_{place}_{phase}"
            k = knots.get(knot)
            check(f"matrix {place}/{phase} knot exists", k is not None)
            if k is None:
                continue
            check(f"matrix {place}/{phase} trigger",
                  k["trigger"] == f"early_{place}_{phase}")
            check(f"matrix {place}/{phase} DONE, 3 lines, no choice/effect",
                  k["done"] and len(k["lines"]) == 3 and k["choices"] == 0)
            check(f"matrix {place}/{phase} speakers present in phase",
                  {s for s, _ in k["lines"]} <= SPEAKERS[phase],
                  str({s for s, _ in k["lines"]}))
            body = " ".join(t for _, t in k["lines"]).lower()
            bad = [w for w in FORBIDDEN_ALL if w in body]
            if phase == "solo":
                bad += [w for w in FORBIDDEN_SOLO if w in body]
            check(f"matrix {place}/{phase} no early reveal", not bad,
                  f"forbidden: {bad}")

    # Post-boss / completeness: no extra knots beyond spine + matrix,
    # so no guard can be selected after the remnant is broken.
    expected = {k for k, _ in SPINE} | {
        f"ch1_early_{p}_{ph}" for p in PLACES for ph in PHASES}
    check("no knots beyond spine + 6 guards (post-boss: no guard)",
          set(order) == expected, str(sorted(set(order) ^ expected)))
    triggers = [knots[k]["trigger"] for k in order]
    check("all 15 triggers unique", len(set(triggers)) == 15)

    print(f"-- early-arrival matrix: "
          f"{'PASS' if not fails else 'FAIL ' + str(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
