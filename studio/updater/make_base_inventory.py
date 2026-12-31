#!/usr/bin/env python3
"""Generate game3d/base_inventory.json to ship inside the base APK.

Bundled inventory lets the FIRST update delta against bundled content
(spec §7c). version_code 0 = bundled; the first release manifest must
set delta_from_version_code=0. Regenerate at every base-APK build;
a stale inventory only costs a bigger first delta, never correctness
(pack signature+hash still gate install).
Usage: make_base_inventory.py [game3d_dir]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from delta import inventory_tree

root = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    Path(__file__).resolve().parents[2] / "game3d"
files = inventory_tree(root)
out = {"version_code": 0, "files": files}
dest = root / "base_inventory.json"
dest.write_text(json.dumps(out, indent=1) + "\n")
print(f"{dest}: {len(files)} files, "
      f"{sum(e['size'] for e in files)} bytes")
