#!/usr/bin/env python3
"""Validate the Q-14 seed save corpus against manifest.json.

Independent Python mirror of the live C# save path (read-only source):
  SaveSerializer.Deserialize - envelope, sha256 of RAW payload text,
    newer-version refusal before checksum, v0->v1 migration, unknown
    fields ignored, missing fields default.
  SaveData.Validate          - identical bounds / stable-ID / slider rules.
  SaveStore.Load             - primary -> backup -> quarantine
    (.corrupt-<ticks>, never delete); newer refused untouched; NoSave /
    NoValidSave. Simulated on temp copies; corpus files never modified.

NOT verified here (NOT_RUN, see manifest): GameSaveSession restore
reconciliation, fault injection, device leg, Unity/C# execution.
Exit 0 = all cases match expected; 1 = mismatch.
"""
import hashlib, json, math, os, re, shutil, sys, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
CURRENT = 1
ID_RE = re.compile(r"^[a-z][a-z0-9_.\-]*$")
SLIDERS = {"difficultyDamageTaken": (0.40, 1.50), "difficultyDamageDealt": (0.70, 1.40),
           "difficultyEnemyHp": (0.70, 1.40), "difficultyWindup": (0.85, 1.60),
           "difficultyEnemyRecovery": (0.80, 1.40), "difficultySoftAim": (0.75, 1.40)}
ID_LISTS = ["discoveredSanctuaryIds", "storyFlags", "collectedIds",
            "clearedEncounterIds", "unlockedSkillIds"]
DEFAULTS = dict(chapter=1, playerLevel=1, experience=0, crystalShards=0,
                currentStepId="", difficultyPresetId="", deaths=0,
                lastSanctuaryId="", currentRegionId="", positionX=0.0,
                positionY=0.0, difficultyAttackTokenDelta=0,
                playtimeSeconds=0, savedUtcTicks=0,
                **{k: 1.0 for k in SLIDERS}, **{k: [] for k in ID_LISTS})

def valid_id(s):
    return isinstance(s, str) and 0 < len(s) <= 96 and bool(ID_RE.match(s))

def validate(d):
    e = []
    def rng(field, lo, hi):
        v = d[field]
        if not isinstance(v, (int, float)) or isinstance(v, bool) or \
           (isinstance(v, float) and (math.isnan(v) or math.isinf(v))) or v < lo or v > hi:
            e.append(f"{field} out of range: {v}")
    rng("chapter", 1, 20); rng("playerLevel", 1, 50)
    rng("experience", 0, 100000000); rng("crystalShards", 0, 100000000)
    rng("deaths", 0, 1000000); rng("playtimeSeconds", 0, 315576000)
    rng("positionX", -100000.0, 100000.0); rng("positionY", -100000.0, 100000.0)
    rng("difficultyAttackTokenDelta", 0, 1)
    for f in ("lastSanctuaryId", "currentRegionId", "currentStepId"):
        if d[f] and not valid_id(d[f]): e.append(f"{f} is not a stable id: {d[f]}")
    if d["difficultyPresetId"] not in ("", "story", "standard", "hard", "custom"):
        e.append(f"difficultyPresetId unknown: {d['difficultyPresetId']}")
    for f, (lo, hi) in SLIDERS.items():
        v = d[f]
        if not isinstance(v, (int, float)) or math.isnan(v) or math.isinf(v) \
           or v < lo - 1e-9 or v > hi + 1e-9:
            e.append(f"{f} out of range: {v}")
    for f in ID_LISTS:
        ids = d[f]
        if len(ids) > 4096: e.append(f"{f} too long: {len(ids)}")
        seen = set()
        for i, x in enumerate(ids):
            if not valid_id(x): e.append(f"{f}[{i}] is not a stable id: {x}")
            elif x in seen: e.append(f"{f} has duplicate id: {x}")
            seen.add(x)
    return e

def raw_payload(text):
    """Raw payload span as stored (C# JsonParser RawStart/RawLength).
    Envelope writer puts payload last; locate its opening brace."""
    m = re.search(r'"payload"\s*:\s*', text)
    if not m: return None
    start = text.find("{", m.end())
    if start < 0: return None
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        c = text[i]
        if in_str:
            if esc: esc = False
            elif c == "\\": esc = True
            elif c == '"': in_str = False
        elif c == '"': in_str = True
        elif c == "{": depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0: return text[start:i + 1]
    return None

def parse(text):
    """-> (status Ok|Corrupt|NewerVersion, data|None, was_migrated, error)"""
    if not text: return "Corrupt", None, False, "empty file"
    try:
        root = json.loads(text)
    except Exception as ex:
        return "Corrupt", None, False, f"json: {ex}"
    if not isinstance(root, dict): return "Corrupt", None, False, "root is not an object"
    version, checksum, payload = root.get("schemaVersion"), root.get("checksum"), root.get("payload")
    if not isinstance(version, (int, float)) or isinstance(version, bool):
        return "Corrupt", None, False, "missing schemaVersion"
    if not isinstance(checksum, str): return "Corrupt", None, False, "missing checksum"
    if not isinstance(payload, dict): return "Corrupt", None, False, "missing payload"
    version = int(version)
    if version > CURRENT:
        return "NewerVersion", None, False, f"save schema {version} is newer than this build ({CURRENT})"
    if version < 0: return "Corrupt", None, False, "negative schemaVersion"
    raw = raw_payload(text)
    if raw is None or hashlib.sha256(raw.encode()).hexdigest() != checksum.lower():
        return "Corrupt", None, False, "checksum mismatch"
    d = dict(DEFAULTS)
    for k in DEFAULTS:
        v = payload.get(k, DEFAULTS[k])
        if k in ID_LISTS:
            d[k] = [x for x in v if isinstance(x, str)] if isinstance(v, list) else []
        elif isinstance(DEFAULTS[k], str):
            d[k] = v if isinstance(v, str) else DEFAULTS[k]
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            d[k] = v
    migrated = version < CURRENT  # v0->v1 stamp-only migration
    errors = validate(d)
    if errors: return "Corrupt", None, migrated, "validation: " + "; ".join(errors)
    d["schemaVersion"] = CURRENT
    return "Ok", d, migrated, ""

def simulate_load(primary_path):
    """SaveStore.Load on real temp copies. Returns dict of outcomes."""
    backup_path = primary_path + ".bak"
    p_exists, b_exists = os.path.exists(primary_path), os.path.exists(backup_path)
    if not p_exists and not b_exists:
        return dict(status="NoSave", data=None, wasMigrated=False, quarantine=False)
    quarantine = False
    def quarantined(path):
        nonlocal quarantine
        os.rename(path, path + ".corrupt-638000000000000000"); quarantine = True
    if p_exists:
        status, data, mig, _ = parse(open(primary_path, encoding="utf-8", errors="replace").read())
        if status == "Ok":
            return dict(status="Loaded", data=data, wasMigrated=mig, quarantine=False)
        if status == "NewerVersion":
            return dict(status="RefusedNewerVersion", data=None, wasMigrated=False, quarantine=False)
        quarantined(primary_path)
    if b_exists:
        status, data, mig, _ = parse(open(backup_path, encoding="utf-8", errors="replace").read())
        if status == "Ok":
            return dict(status="LoadedFromBackup", data=data, wasMigrated=mig, quarantine=quarantine)
        if status == "NewerVersion":
            return dict(status="RefusedNewerVersion", data=None, wasMigrated=False, quarantine=quarantine)
        quarantined(backup_path)
    return dict(status="NoValidSave", data=None, wasMigrated=False, quarantine=quarantine)

def main():
    manifest = json.load(open(os.path.join(ROOT, "manifest.json")))
    failures, lines = [], []
    # No unlisted fixture files, no missing listed files.
    listed = {f for c in manifest["cases"] for f in c["files"]}
    on_disk = set()
    for sub in ("schema-v0", "schema-v1", "derived"):
        d = os.path.join(ROOT, sub)
        if os.path.isdir(d):
            on_disk |= {f"{sub}/{n}" for n in os.listdir(d)}
    for f in sorted(listed - on_disk): failures.append(f"manifest file missing on disk: {f}")
    for f in sorted(on_disk - listed): failures.append(f"unlisted fixture file: {f}")

    for case in manifest["cases"]:
        cid, exp, problems = case["id"], case["expected"], []
        for rel, want in case["sha256"].items():
            got = hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()
            if got != want: problems.append(f"sha256 mismatch {rel}")
        with tempfile.TemporaryDirectory() as tmp:
            # Primary = first non-.bak/.tmp file; manual/autosave pairs pick by ticks.
            primaries = [f for f in case["files"]
                         if not f.endswith(".bak") and ".tmp-" not in f]
            for rel in case["files"]:
                shutil.copy(os.path.join(ROOT, rel), os.path.join(tmp, os.path.basename(rel)))
            if exp.get("continuePick"):
                ticks = {}
                for rel in primaries:
                    _, data, _, _ = parse(open(os.path.join(ROOT, rel)).read())
                    ticks["autosave" if "autosave" in rel else "manual0"] = data["savedUtcTicks"]
                pick = max(ticks, key=ticks.get)
                if pick != exp["continuePick"]:
                    problems.append(f"continuePick {pick} != {exp['continuePick']}")
                primary_rel = [r for r in primaries
                               if ("autosave" in r) == (pick == "autosave")][0]
            elif primaries:
                primary_rel = primaries[0]
            elif case["files"]:  # backup-only case
                primary_rel = case["files"][0][:-len(".bak")]
            else:
                primary_rel = "derived/no-save.json"
            primary_tmp = os.path.join(tmp, os.path.basename(primary_rel))
            before = {n: open(os.path.join(tmp, n), "rb").read() for n in os.listdir(tmp)}
            result = simulate_load(primary_tmp)
            after_names = set(os.listdir(tmp))
            if result["status"] != exp["status"]:
                problems.append(f"status {result['status']} != {exp['status']}")
            if result["wasMigrated"] != exp["wasMigrated"]:
                problems.append(f"wasMigrated {result['wasMigrated']} != {exp['wasMigrated']}")
            if result["quarantine"] != exp["quarantineCreated"]:
                problems.append(f"quarantine {result['quarantine']} != {exp['quarantineCreated']}")
            unchanged = all(n in after_names and
                            open(os.path.join(tmp, n), "rb").read() == b
                            for n, b in before.items())
            if unchanged != exp["originalUnchangedAfterLoad"]:
                problems.append(f"originalUnchanged {unchanged} != {exp['originalUnchangedAfterLoad']}")
            data = result["data"]
            if exp["status"] in ("Loaded", "LoadedFromBackup"):
                if data is None:
                    problems.append("expected data, got None")
                else:
                    if data["currentStepId"] != exp["restoredStepId"]:
                        problems.append(f"step {data['currentStepId']!r} != {exp['restoredStepId']!r}")
                    boss = "gate1a_remnant_boss" in data["clearedEncounterIds"]
                    if exp["bossCleared"] is not None and boss != exp["bossCleared"]:
                        problems.append(f"bossCleared {boss} != {exp['bossCleared']}")
                    if exp["unlocksApplied"] is not None and \
                       data["unlockedSkillIds"] != exp["unlocksApplied"]:
                        problems.append(f"unlocks {data['unlockedSkillIds']} != {exp['unlocksApplied']}")
                    present = set()
                    for f in ID_LISTS: present |= set(data[f])
                    present |= {data["currentStepId"], data["currentRegionId"], data["lastSanctuaryId"]}
                    for u in exp["unknownIdsPreserved"]:
                        if u not in present: problems.append(f"unknown id not preserved: {u}")
            elif data is not None:
                problems.append("data present for refused/corrupt case")
        verdict = "PASS" if not problems else "FAIL"
        if problems: failures += [f"{cid}: {p}" for p in problems]
        lines.append(f"{verdict}  {cid:<38} expected={exp['status']}"
                     + ("" if not problems else "  " + "; ".join(problems)))
    print("\n".join(lines))
    print(f"\n{len(manifest['cases'])} cases: "
          f"{len(manifest['cases']) - len({f.split(':')[0] for f in failures})} pass, "
          f"{len(failures)} failure(s)")
    for f in failures: print("FAILURE:", f)
    print("NOT_RUN: " + "; ".join(manifest["notRun"]))
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
