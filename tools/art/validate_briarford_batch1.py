#!/usr/bin/env python3
"""Validate the Briarford Batch 1 manifest before asset promotion."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "game/assets/briarford/batch1_manifest.json"

def main():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assets = data["assets"]
    assert len(assets) == 16, f"expected 16 assets, found {len(assets)}"
    ids = [asset["id"] for asset in assets]
    names = [asset["name"] for asset in assets]
    assert len(ids) == len(set(ids)), "duplicate asset IDs"
    assert len(names) == len(set(names)), "duplicate asset names"
    assert data["batch_gate"]["status"] == "BLOCKED"
    missing = [asset["runtime_path"] for asset in assets
               if not (ROOT / asset["runtime_path"]).is_file()]
    if missing:
        print(f"BLOCKED: {len(missing)} runtime PNGs are not present:")
        for path in missing:
            print(f" - {path}")
        raise SystemExit(2)
    print("PASS: manifest contains 16 unique assets and all runtime PNGs exist.")

if __name__ == "__main__":
    main()
