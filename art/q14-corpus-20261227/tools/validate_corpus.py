#!/usr/bin/env python3
"""Validate Q-14 corpus pack: manifest, hashes, JSON, envelope checksums,
bounds (mirroring SaveData.Validate), expected-outcome consistency.
Intentionally-corrupt files are checked to be corrupt for the stated reason.
Exit 0 = PASS. Writes VALIDATION.md beside manifest."""
import hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails, notes = [], []
def check(cond, msg):
    if not cond: fails.append(msg)
    return cond

man = json.load(open(os.path.join(ROOT, "manifest.json")))
cases = man["cases"]
check(man["caseCount"] == 38 and len(cases) == 38, "case count != 38")
check(len({c["id"] for c in cases}) == 38, "duplicate case ids")
check([c["caseNumber"] for c in cases] == list(range(1, 39)), "case numbers not 1..38")

IDRE = re.compile(r"^[a-z][a-z0-9_.\-]*$")
SLIDERS = {"difficultyDamageTaken":(.40,1.50),"difficultyDamageDealt":(.70,1.40),
 "difficultyEnemyHp":(.70,1.40),"difficultyWindup":(.85,1.60),
 "difficultyEnemyRecovery":(.80,1.40),"difficultySoftAim":(.75,1.40)}
def bounds(p):
    e = []
    if not 1 <= p.get("chapter",1) <= 20: e.append("chapter")
    if not 1 <= p.get("playerLevel",1) <= 50: e.append("playerLevel")
    for k,(lo,hi) in SLIDERS.items():
        if not lo-1e-9 <= p.get(k,1.0) <= hi+1e-9: e.append(k)
    for k in ["discoveredSanctuaryIds","storyFlags","collectedIds","clearedEncounterIds","unlockedSkillIds"]:
        v = p.get(k, [])
        if len(v) > 4096: e.append(k+" too long")
        if len(set(v)) != len(v): e.append(k+" duplicate")
        if any(not IDRE.match(x) or len(x) > 96 for x in v): e.append(k+" non-stable")
    return e

def parse_envelope(text):
    """Return (status, payload_dict_or_None): ok/corrupt/newer, mirroring SaveSerializer."""
    if not text: return "corrupt:empty", None
    try: root = json.loads(text)
    except Exception: return "corrupt:json", None
    if not isinstance(root, dict): return "corrupt:root", None
    if "schemaVersion" not in root: return "corrupt:missing-version", None
    if "checksum" not in root: return "corrupt:missing-checksum", None
    if "payload" not in root: return "corrupt:missing-payload", None
    if root["schemaVersion"] > 1: return "newer", None
    # raw payload span: payload is last member in every generated file
    i = text.index('"payload":') + len('"payload":')
    raw = text[i:-1]
    if hashlib.sha256(raw.encode()).hexdigest() != root["checksum"]:
        return "corrupt:checksum", None
    errs = bounds(root["payload"])
    if errs: return "corrupt:bounds:"+",".join(errs), None
    return "ok", root["payload"]

# files expected to parse ok vs corrupt, by case id / suffix
CORRUPT_PRIMARY = {"truncated-primary","checksum-tamper","impossible-values","duplicate-ids",
 "non-stable-id","oversized-list","empty-file","garbage-bytes","missing-checksum-version","all-corrupt"}
nfiles = nok = ncorrupt = 0
for c in cases:
    exp = json.load(open(os.path.join(ROOT, c["expectedFile"])))
    check(exp["id"] == c["id"] and exp["expected"] == c["expected"],
          f"{c['id']}: expected file != manifest")
    for rel in c["files"]:
        nfiles += 1
        path = os.path.join(ROOT, rel)
        if not check(os.path.isfile(path), f"{rel}: missing"): continue
        data = open(path, "rb").read()
        check(hashlib.sha256(data).hexdigest() == c["sha256"][rel], f"{rel}: sha256 mismatch")
        if rel.endswith((".fault.json", "README.txt")):
            if rel.endswith(".json"): json.loads(data)
            continue
        status, _ = parse_envelope(data.decode("utf-8", "replace"))
        is_bak = rel.endswith(".bak")
        if c["id"] == "v2-newer":
            check(status == "newer", f"{rel}: expected newer, got {status}"); ncorrupt += 1
        elif c["id"] in CORRUPT_PRIMARY and not is_bak:
            check(status.startswith("corrupt"), f"{rel}: expected corrupt, got {status}"); ncorrupt += 1
        elif c["id"] == "all-corrupt" and is_bak:
            check(status.startswith("corrupt"), f"{rel}: backup expected corrupt, got {status}"); ncorrupt += 1
        elif "corrupt-primary-variant/save_slot0.json" in rel and not is_bak:
            check(status.startswith("corrupt"), f"{rel}: expected corrupt, got {status}"); ncorrupt += 1
        else:
            check(status == "ok", f"{rel}: expected ok, got {status}"); nok += 1
    # expected status vocabulary
    check(c["expected"]["status"] in
          {"Loaded","LoadedFromBackup","RefusedNewerVersion","NoValidSave","NoSave"},
          f"{c['id']}: bad expected status")

# spot invariants
by = {c["id"]: c for c in cases}
check(by["oversized-list"]["files"], "oversized present")
p = json.load(open(os.path.join(ROOT, by["oversized-list"]["files"][0])))["payload"]
check(len(p["collectedIds"]) == 4097, "oversized list != 4097")
check(os.path.getsize(os.path.join(ROOT, "derived/empty-file/save_slot0.json")) == 0, "empty file not 0 bytes")
a = json.load(open(os.path.join(ROOT,"schema-v1/c1-manual-vs-autosave/a-autosave-newer/autosave.json")))["payload"]
b = json.load(open(os.path.join(ROOT,"schema-v1/c1-manual-vs-autosave/a-autosave-newer/save_slot0.json")))["payload"]
check(a["savedUtcTicks"] > b["savedUtcTicks"], "case14a ticks order wrong")

verdict = "PASS" if not fails else "FAIL"
report = [f"# Q-14 corpus validation — {verdict}", "",
 f"- Cases: {len(cases)} (unique ids, numbered 1-38)",
 f"- Case files hashed+checked: {nfiles}; envelope-ok: {nok}; intentionally corrupt/newer: {ncorrupt}",
 "- Checks: manifest/expected JSON parses, sha256 per file, envelope checksum over raw payload,",
 "  SaveData bounds mirror, corrupt cases corrupt for stated class, status vocabulary, spot invariants.",
 "- NOT RUN: Unity/C# corpus runner, real-build seeding, device leg, independent QC. "
   "Python mirror validation is not gate evidence.", ""]
if fails: report += ["## Failures"] + [f"- {f}" for f in fails]
open(os.path.join(ROOT, "VALIDATION.md"), "w").write("\n".join(report) + "\n")
print(verdict, f"cases={len(cases)} files={nfiles} ok={nok} corrupt={ncorrupt} fails={len(fails)}")
for f in fails: print("FAIL:", f)
sys.exit(0 if not fails else 1)
