#!/usr/bin/env python3
"""Read-only Addressables audit for Eclipsia Q-12. Parses YAML assets,
scene files and existing bundle outputs. Writes nothing outside stdout
(caller redirects to JSON). Never invokes Unity (that would mutate Library/).
Enum maps (Unity Addressables 2.7.x BundledAssetGroupSchema):
  BundlePackingMode: 0=PackTogether 1=PackSeparately 2=PackTogetherByLabel
  CompressionMode:   0=Uncompressed 1=LZ4 2=LZMA
Verify enum maps against the installed package before gating on them.
"""
import json, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/workspace/Eclipsia")

def read(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as f: return f.read()
    except OSError: return ""
def size(p):
    try: return os.path.getsize(p)
    except OSError: return None

out = {"project": ROOT, "checks": []}
def check(cid, verdict, detail):
    out["checks"].append({"id": cid, "verdict": verdict, "detail": detail})

# --- groups ---
groups_dir = os.path.join(ROOT, "Assets/AddressableAssetsData/AssetGroups")
groups = {}
for fn in sorted(os.listdir(groups_dir)) if os.path.isdir(groups_dir) else []:
    if fn.endswith(".asset"):
        txt = read(os.path.join(groups_dir, fn))
        name = (re.search(r"m_GroupName: (.+)", txt) or [None, fn])[1].strip()
        entries = re.findall(r"m_Address: (.+)", txt)
        labels = re.findall(r"m_SerializedLabels:\s*\n\s*- (.+)", txt)
        groups[name] = {"file": fn, "entries": entries, "labels": sorted(set(labels))}
out["groups"] = groups
west = groups.get("WestCells", {})
check("westcells_entries", "PASS" if len(west.get("entries", [])) == 16 else "FAIL",
      f"WestCells entries={len(west.get('entries', []))}/16 addresses={west.get('entries')}")
check("default_group_empty", "PASS" if not groups.get("Default Local Group", {}).get("entries") else "FAIL",
      f"Default Local Group entries={groups.get('Default Local Group', {}).get('entries')}")

# --- schema ---
sch = read(os.path.join(groups_dir, "Schemas/WestCells_BundledAssetGroupSchema.asset"))
def field(name):
    m = re.search(rf"{name}: (-?\d+)", sch); return int(m.group(1)) if m else None
out["westcells_schema"] = {
    "bundle_mode_raw": field("m_BundleMode"),
    "bundle_mode": {0: "PackTogether", 1: "PackSeparately", 2: "PackTogetherByLabel"}.get(field("m_BundleMode")),
    "compression_raw": field("m_Compression"),
    "compression": {0: "Uncompressed", 1: "LZ4", 2: "LZMA"}.get(field("m_Compression")),
    "include_in_build": field("m_IncludeInBuild"), "use_crc": field("m_UseAssetBundleCrc"),
    "asset_load_mode_raw": field("m_AssetLoadMode")}
check("westcells_pack_separately", "PASS" if field("m_BundleMode") == 1 else "FAIL",
      f"BundleMode={out['westcells_schema']['bundle_mode']} (target PackSeparately for per-cell unload/update granularity)")
check("westcells_lz4", "PASS" if field("m_Compression") == 1 else "FAIL",
      f"Compression={out['westcells_schema']['compression']} (target LZ4)")

# --- settings ---
st = read(os.path.join(ROOT, "Assets/AddressableAssetsData/AddressableAssetSettings.asset"))
def sfield(name):
    m = re.search(rf"{name}: (-?\d+)", st); return int(m.group(1)) if m else None
out["settings"] = {k: sfield(k) for k in
    ["m_BuildRemoteCatalog", "m_BuildAddressablesWithPlayerBuild",
     "m_ActivePlayerDataBuilderIndex", "m_OptimizeCatalogSize"]}
check("remote_catalog_off", "PASS" if sfield("m_BuildRemoteCatalog") == 0 else "FAIL",
      "m_BuildRemoteCatalog=0 (local-first, correct)")

# --- package ---
man = read(os.path.join(ROOT, "Packages/manifest.json"))
m = re.search(r'"com\.unity\.addressables": "([^"]+)"', man)
out["addressables_package"] = m.group(1) if m else None

# --- scenes ---
scenes = {}
sd = os.path.join(ROOT, "Assets/Scenes/WestCells")
for fn in sorted(os.listdir(sd)) if os.path.isdir(sd) else []:
    if fn.endswith(".unity"): scenes[fn] = size(os.path.join(sd, fn))
out["west_cell_scenes"] = scenes
check("west_cell_scenes_16", "PASS" if len(scenes) == 16 else "FAIL",
      f"{len(scenes)}/16 scene files, total_yaml_bytes={sum(scenes.values())}")

# --- bundles present (any platform) ---
bundles = {}
for base in ["Library/com.unity.addressables/aa", "ServerData"]:
    for dp, _, fns in os.walk(os.path.join(ROOT, base)):
        for fn in fns:
            p = os.path.join(dp, fn)
            bundles[os.path.relpath(p, ROOT)] = size(p)
out["bundle_outputs"] = bundles
android = [k for k in bundles if "android" in k.lower()]
check("android_bundle_present", "PASS" if android else "NOT RUN",
      f"android bundle outputs={android or 'none — no Android Addressables content build on disk'}")
check("content_state_android", "NOT RUN",
      "only Assets/AddressableAssetsData/Linux/addressables_content_state.bin present"
      if os.path.exists(os.path.join(ROOT, "Assets/AddressableAssetsData/Linux/addressables_content_state.bin"))
      else "no content-state file found")

# --- Resources (ships whether loaded or not) ---
res = {}
rd = os.path.join(ROOT, "Assets/Resources")
for name in sorted(os.listdir(rd)) if os.path.isdir(rd) else []:
    p = os.path.join(rd, name)
    if os.path.isdir(p):
        total = sum(size(os.path.join(dp, f)) or 0 for dp, _, fs in os.walk(p) for f in fs if not f.endswith(".meta"))
        res[name] = total
out["resources_source_bytes"] = res
check("resources_near_empty", "FAIL" if sum(res.values()) > 5_000_000 else "PASS",
      f"Resources source bytes={sum(res.values())} by dir={res} (target: boot only, production in Addressables groups)")

print(json.dumps(out, indent=2, sort_keys=True))
