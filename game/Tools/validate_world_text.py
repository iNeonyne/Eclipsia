"""Ch1 world-text validator: source doc vs runtime catalog vs wiring.

- chapter1-world-text.md: 41 strings (9 spine / 6 branch / 19 env /
  4 codex / 3 bestiary), unique IDs, <=100 chars, char counts in
  the doc match the strings.
- Assets/Gameplay/Content/WorldText.cs catalog carries exactly the
  same ID -> text pairs (no drift, no invented strings).
- Runtime wiring references exist: Chapter1Slice objectives are
  catalog spine IDs, branch/sign resolvers name real catalog IDs,
  sign prop IDs exist in WestMapLevel/Gate1ALevel, journal unlock
  IDs are codex/bestiary entries.
Exit 0 pass, 1 fail.
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validator_common import Reporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOC = (pathlib.Path.home() / "workspace" / "ruinlight-design"
       / "content" / "dialogue" / "chapter1-world-text.md")
CATALOG = ROOT / "Assets" / "Gameplay" / "Content" / "WorldText.cs"


def main() -> int:
    r = Reporter("world text (Ch1)")
    doc = DOC.read_text(encoding="utf-8")
    rows, section = [], ""
    for line in doc.splitlines():
        if line.startswith("## "):
            section = line[3:]
        m = re.match(r"\| `([a-z0-9_]+)` \| ([^|]+) \| ([^|]+) "
                     r"\| (\d+) \|", line)
        if m:
            rows.append((section, m.group(1), m.group(3).strip(),
                         int(m.group(4))))
    r.check("doc has 41 strings", len(rows) == 41, str(len(rows)))
    kinds = {}
    for sec, _i, _t, _c in rows:
        key = ("branch" if "branches" in sec else
               "spine" if "spine" in sec else
               "env" if "Environmental" in sec else
               "codex" if "Item" in sec else "bestiary")
        kinds[key] = kinds.get(key, 0) + 1
    r.check("kind counts 9/6/19/4/3",
            kinds == {"spine": 9, "branch": 6, "env": 19,
                      "codex": 4, "bestiary": 3}, str(kinds))
    r.check("unique IDs, <=100 chars, doc char counts exact",
            len({i for _s, i, _t, _c in rows}) == 41
            and all(len(t) <= 100 and len(t) == c
                    for _s, _i, t, c in rows))

    catalog = CATALOG.read_text(encoding="utf-8")
    entries = dict(re.findall(
        r'E\("([a-z0-9_]+)", WorldTextKind\.\w+,\s*"[^"]*",\s*'
        r'"((?:[^"\\]|\\.)*)"\)', catalog, re.S))
    entries = {k: v.replace('\\"', '"') for k, v in entries.items()}
    doc_map = {i: t for _s, i, t, _c in rows}
    r.check("catalog == doc ID->text (41, no drift)",
            entries == doc_map,
            f"catalog {len(entries)}; "
            f"missing={sorted(set(doc_map) - set(entries))} "
            f"extra={sorted(set(entries) - set(doc_map))} "
            f"changed={[i for i in doc_map if i in entries and entries[i] != doc_map[i]]}")

    slice_cs = (ROOT / "Assets/Gameplay/Content"
                / "Chapter1Slice.cs").read_text()
    step_ids = re.findall(r'"(obj_ch1_[a-z0-9_]+)"', slice_cs)
    r.check("chain step objectives are catalog spine IDs",
            bool(step_ids) and all(
                i in doc_map and i.startswith("obj_ch1_0")
                for i in step_ids), ",".join(step_ids))

    resolver_ids = set(re.findall(
        r'return "(obj_ch1_b_[a-z_]+|env_ch1_[a-z0-9_]+)"', catalog))
    r.check("branch/sign resolver IDs exist in catalog",
            bool(resolver_ids) and resolver_ids <= set(doc_map),
            ",".join(sorted(resolver_ids)))
    props = set(re.findall(r'case "([a-z0-9_]+)":\s*\n?\s*return "env_',
                           catalog))
    props |= set(re.findall(r'case "([a-z0-9_]+)": return "env_',
                            catalog))
    level_text = ""
    for name in ("WestMapLevel.cs", "Gate1ALevel.cs"):
        level_text += (ROOT / "Assets/Data" / name).read_text()
    missing_props = [p for p in props if f'"{p}"' not in level_text]
    r.check("sign prop IDs exist in level data",
            not missing_props, ",".join(sorted(missing_props)))

    unlock_ids = set(re.findall(
        r'case "((?:item|best)_ch1_[a-z_]+)":', catalog))
    r.check("journal unlock IDs are all 7 codex/bestiary entries",
            unlock_ids == {i for i in doc_map
                           if i.startswith(("item_", "best_"))},
            ",".join(sorted(unlock_ids)))
    print(r.render())
    return 0 if r.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
