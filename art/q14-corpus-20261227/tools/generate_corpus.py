#!/usr/bin/env python3
"""Q-14 save corpus seed generator (pack only, 2026-12-27).

Builds 38 cases per q14-save-audio design 01-save-corpus-seed-design.md.
Envelope/payload field order mirrors Assets/Core/Save/SaveSerializer.cs
(read-only audit); checksum = sha256 hex of raw payload text.
Progression files are SYNTHETIC SEED candidates, not real-build saves:
design rule is real byte-for-byte copies, so each must be replaced by a
named-build capture before any gate claim. Deterministic: fixed ticks.
"""
import hashlib, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T0 = 638000000000000000

def fmt(v):
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, int): return str(v)
    if isinstance(v, float): return str(int(v)) if v == int(v) else repr(v)
    if isinstance(v, str): return json.dumps(v)
    if isinstance(v, list): return "[" + ",".join(fmt(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join(json.dumps(k) + ":" + fmt(x) for k, x in v.items()) + "}"
    raise TypeError(v)

FIELDS = ["chapter","playerLevel","experience","crystalShards","currentStepId",
 "difficultyPresetId","difficultyDamageTaken","difficultyDamageDealt","difficultyEnemyHp",
 "difficultyWindup","difficultyEnemyRecovery","difficultySoftAim","difficultyAttackTokenDelta",
 "lastSanctuaryId","discoveredSanctuaryIds","deaths","currentRegionId","positionX","positionY",
 "storyFlags","collectedIds","clearedEncounterIds","unlockedSkillIds","playtimeSeconds","savedUtcTicks"]

def payload(**kw):
    d = dict(chapter=1, playerLevel=1, experience=0, crystalShards=0, currentStepId="",
        difficultyPresetId="standard", difficultyDamageTaken=1.0, difficultyDamageDealt=1.0,
        difficultyEnemyHp=1.0, difficultyWindup=1.0, difficultyEnemyRecovery=1.0,
        difficultySoftAim=1.0, difficultyAttackTokenDelta=0, lastSanctuaryId="",
        discoveredSanctuaryIds=[], deaths=0, currentRegionId="west", positionX=0.0, positionY=0.0,
        storyFlags=[], collectedIds=[], clearedEncounterIds=[], unlockedSkillIds=[],
        playtimeSeconds=0, savedUtcTicks=T0)
    d.update(kw)
    extra = {k: d.pop(k) for k in list(d) if k not in FIELDS}
    omit = d.pop("_omit", [])
    parts = [json.dumps(k) + ":" + fmt(d[k]) for k in FIELDS if k not in omit]
    parts += [json.dumps(k) + ":" + fmt(v) for k, v in extra.items()]
    return "{" + ",".join(parts) + "}"

def envelope(p, version=1, checksum=True):
    c = hashlib.sha256(p.encode()).hexdigest()
    s = '{"schemaVersion":%d,' % version
    if checksum: s += '"checksum":"%s",' % c
    return s + '"payload":' + p + "}"

def save(**kw): return envelope(payload(**kw))

RES = ["dawnbrand_resonance", "dialogue_seen.sanctuary_resonance"]
def prog(step, tick, **kw):
    base = dict(currentStepId=step, savedUtcTicks=T0 + tick)
    base.update(kw); return save(**base)

EARLY = dict(lastSanctuaryId="sanctuary", discoveredSanctuaryIds=["sanctuary"],
             positionX=16.0, positionY=13.0)
RESON = dict(EARLY, storyFlags=list(RES), unlockedSkillIds=["dawnbrand_arc"])
MID = dict(RESON, playerLevel=3, experience=900, crystalShards=25, deaths=2,
           collectedIds=["cache_west_01"], clearedEncounterIds=["pack_approach_01"],
           playtimeSeconds=1800)
PREBOSS = dict(MID, storyFlags=RES + ["dialogue_seen.remnant_boss_intro"],
               positionX=0.0, positionY=26.0, playtimeSeconds=2400)
POSTBOSS = dict(PREBOSS, storyFlags=RES + ["dialogue_seen.remnant_boss_intro",
                "dialogue_seen.remnant_boss_outro", "remnant_broken"],
                clearedEncounterIds=["pack_approach_01", "gate1a_remnant_boss"],
                playerLevel=4, playtimeSeconds=3000)
MEAL = dict(POSTBOSS, storyFlags=POSTBOSS["storyFlags"] + ["dialogue_seen.first_meal"],
            positionX=42.0, positionY=-32.0, playtimeSeconds=3600)
COMPLETE = dict(MEAL, storyFlags=MEAL["storyFlags"] + ["dialogue_seen.chapter1_close"],
                playtimeSeconds=3900)

CASES = []  # (id, kind, schema, files{rel:content}, mutation, notes, expected)
def exp(status="Loaded", step=None, boss=False, unlocks=None, unknown=None,
        quarantine=False, unchanged=True, migrated=False, detail="none", **kw):
    e = dict(status=status, wasMigrated=migrated, restoredStepId=step, bossCleared=boss,
             unlocksApplied=unlocks or [], unknownIdsPreserved=unknown or [],
             quarantineCreated=quarantine, originalUnchangedAfterLoad=unchanged,
             playerFacingDetailClass=detail, writesBlocked=False)
    e.update(kw); return e

def add(cid, kind, schema, files, expected, mutation=None, notes=""):
    CASES.append(dict(id=cid, kind=kind, schemaVersion=schema, files=files,
                      expected=expected, mutation=mutation, notes=notes))

SYN = "SYNTHETIC SEED candidate (schema-accurate, hand-authored from code audit); " \
      "replace byte-for-byte with named-build capture before gate use. "
add("c1-fresh","progression-synthetic-seed",1,
    {"schema-v1/c1-fresh.autosave.json": prog("ch1_awakening",1,playtimeSeconds=30)},
    exp(step="ch1_awakening"), notes=SYN+"First safe boundary, no sanctuary rested.")
add("c1-early","progression-synthetic-seed",1,
    {"schema-v1/c1-early.autosave.json": prog("ch1_dawnbrand_unlock",2,playtimeSeconds=600,**EARLY)},
    exp(step="ch1_dawnbrand_unlock"), notes=SYN+"First sanctuary discovered+rested, Dawnbrand not yet.")
add("c1-resonance","progression-synthetic-seed",1,
    {"schema-v1/c1-resonance.autosave.json": prog("ch1_causeway",3,playtimeSeconds=900,**RESON)},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"]), notes=SYN+"Dawnbrand by sanctuary resonance.")
add("c1-mid","progression-synthetic-seed",1,
    {"schema-v1/c1-mid.autosave.json": prog("ch1_causeway",4,**MID)},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"]), notes=SYN+"Cleared/collected IDs, deaths>0. Base for derived cases.")
add("c1-pre-boss","progression-synthetic-seed",1,
    {"schema-v1/c1-pre-boss.autosave.json": prog("ch1_remnant_boss",5,**PREBOSS)},
    exp(step="ch1_remnant_boss",unlocks=["dawnbrand_arc"]), notes=SYN+"At remnant boss, not cleared.")
add("c1-post-boss","progression-synthetic-seed",1,
    {"schema-v1/c1-post-boss.autosave.json": prog("ch1_briarford_meal",6,**POSTBOSS)},
    exp(step="ch1_briarford_meal",boss=True,unlocks=["dawnbrand_arc"]), notes=SYN+"gate1a_remnant_boss cleared, meal owed.")
add("c1-meal-done","progression-synthetic-seed",1,
    {"schema-v1/c1-meal-done.autosave.json": prog("ch1_chapter_close",7,**MEAL)},
    exp(step="ch1_chapter_close",boss=True,unlocks=["dawnbrand_arc"]), notes=SYN+"first_meal seen, close owed.")
add("c1-complete","progression-synthetic-seed",1,
    {"schema-v1/c1-complete.autosave.json": prog("ch1_slice_complete",8,**COMPLETE)},
    exp(step="ch1_slice_complete",boss=True,unlocks=["dawnbrand_arc"]), notes=SYN+"Close flag + complete step genuine pair.")
add("c1-sanctuary-network","progression-synthetic-seed",1,
    {"schema-v1/c1-sanctuary-network.autosave.json": prog("ch1_causeway",9,**dict(
        RESON, discoveredSanctuaryIds=["sanctuary","sanctuary_banner_road"],
        lastSanctuaryId="sanctuary_banner_road", positionX=38.15, positionY=-6.2))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"]),
    notes=SYN+"Every Ch.1 sanctuary found in code audit = 2 (sanctuary, sanctuary_banner_road); last != first. Re-check count at real seeding.")
add("c1-world-deltas","progression-synthetic-seed",1,
    {"schema-v1/c1-world-deltas.autosave.json": prog("ch1_causeway",10,**dict(
        MID, collectedIds=["cache_west_01","cache_west_02"],
        clearedEncounterIds=["pack_approach_01","pack_causeway_01"]))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"]),
    notes=SYN+"GAP: no cleansed-pool/opened-shortcut save-delta system found in audit; no fake IDs invented. Collected/cleared deltas only.")
add("c1-difficulty-custom","progression-synthetic-seed",1,
    {"schema-v1/c1-difficulty-custom.autosave.json": prog("ch1_causeway",11,**dict(
        RESON, difficultyPresetId="custom", difficultyDamageTaken=0.8, difficultyDamageDealt=1.1,
        difficultyEnemyHp=0.95, difficultyWindup=1.1, difficultyEnemyRecovery=1.05, difficultySoftAim=1.1))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],difficultyPreset="custom"),
    notes=SYN+"Non-default sliders inside legal ranges + custom preset.")
add("c1-difficulty-preset","progression-synthetic-seed",1,
    {"schema-v1/c1-difficulty-preset.autosave.json": prog("ch1_causeway",12,**dict(
        RESON, difficultyPresetId="story", difficultyDamageTaken=0.55, difficultyDamageDealt=1.15,
        difficultyEnemyHp=0.85, difficultyWindup=1.3, difficultyEnemyRecovery=1.2, difficultySoftAim=1.25))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],difficultyPreset="story"),
    notes=SYN+"Story bundle exact per DifficultyPresets.For(Story).")
add("c1-deaths-many","progression-synthetic-seed",1,
    {"schema-v1/c1-deaths-many.autosave.json": prog("ch1_causeway",13,**dict(MID,deaths=17))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],deaths=17), notes=SYN+"Death/respawn state, deaths=17.")
add("c1-manual-vs-autosave","progression-synthetic-seed",1,{
    "schema-v1/c1-manual-vs-autosave/a-autosave-newer/autosave.json": prog("ch1_causeway",100,**MID),
    "schema-v1/c1-manual-vs-autosave/a-autosave-newer/save_slot0.json": prog("ch1_dawnbrand_unlock",50,playtimeSeconds=600,**EARLY),
    "schema-v1/c1-manual-vs-autosave/b-manual-newer/autosave.json": prog("ch1_dawnbrand_unlock",50,playtimeSeconds=600,**EARLY),
    "schema-v1/c1-manual-vs-autosave/b-manual-newer/save_slot0.json": prog("ch1_causeway",100,**MID)},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],
        continuePicks={"a-autosave-newer":"autosave","b-manual-newer":"manual-slot0"}),
    notes=SYN+"Both directions in one case; continue = newest SavedUtcTicks (wall-clock risk design s6.3).")

V0P = ('{"chapter":2,"playerLevel":5,"experience":1200,"crystalShards":40,'
       '"lastSanctuaryId":"sanctuary","currentRegionId":"western_battlefield",'
       '"positionX":16,"positionY":13,"storyFlags":["met_nia"],"collectedIds":[],'
       '"unlockedSkillIds":["dawnbrand"],"playtimeSeconds":3600,"savedUtcTicks":638000000000000000}')
add("v0-legacy","version-migration",0,{"schema-v0/v0-legacy.json": envelope(V0P,0)},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],migrated=True),
    mutation="Exact FixtureV0Payload from SaveSelfTests.cs, envelope+checksum added as self-test does.",
    notes="Legacy dawnbrand alias; missing fields default; migrated flag set.")
mid = dict(MID, currentStepId="ch1_causeway", savedUtcTicks=T0+20)
add("v1-unknown-fields","version-migration",1,
    {"derived/v1-unknown-fields.json": envelope(payload(**mid, futureCrystalField=7,
        futureNested={"a":1}, futureLabel="x"))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],roundTripStable=True),
    mutation="c1-mid payload + 3 unknown fields, checksum recomputed.")
add("v1-missing-fields","version-migration",1,
    {"derived/v1-missing-fields.json": envelope(payload(**dict(mid,_omit=[
        "currentStepId","difficultyPresetId","difficultyDamageTaken","difficultyDamageDealt",
        "difficultyEnemyHp","difficultyWindup","difficultyEnemyRecovery","difficultySoftAim",
        "difficultyAttackTokenDelta"])))},
    exp(step="ch1_causeway",unlocks=["dawnbrand_arc"],difficultyPreset="standard"),
    mutation="Additive step/difficulty fields removed, checksum recomputed.",
    notes="Step defaults '' then reconciles from Dawnbrand facts to ch1_causeway; Standard difficulty.")
add("v2-newer","derived-corrupt",2,
    {"derived/v2-newer.json": envelope(payload(**mid),2)},
    exp(status="RefusedNewerVersion",step=None,detail="update-game",writesBlocked=True),
    mutation="schemaVersion=current+1, checksum valid for payload.",
    notes="Refused untouched, not quarantined, byte-identical after attempt.")
add("v1-legacy-complete","version-migration",1,
    {"derived/v1-legacy-complete.json": prog("ch1_slice_complete",21,**POSTBOSS)},
    exp(step="ch1_briarford_meal",boss=True,unlocks=["dawnbrand_arc"]),
    mutation="Complete step + boss cleared, no chapter1_close flag (pre-closing-steps terminal).",
    notes="Demotes to meal step, never chapter complete.")

def unknown(cid, files, unknown_ids, mutation, **ekw):
    add(cid,"derived-unknown-id",1,files,
        exp(step=ekw.pop("step","ch1_causeway"),unlocks=["dawnbrand_arc"],
            unknown=unknown_ids,**ekw), mutation=mutation)
unknown("unknown-story-flag",
    {"derived/unknown-story-flag.json": prog("ch1_causeway",22,**dict(MID,storyFlags=RES+["future_story_flag_x"]))},
    ["future_story_flag_x"],"Added unknown story flag, checksum recomputed.")
unknown("unknown-collected-cleared-sanctuary",
    {"derived/unknown-collected-cleared-sanctuary.json": prog("ch1_causeway",23,**dict(MID,
        collectedIds=["cache_west_01","future_collectible_x"],
        clearedEncounterIds=["pack_approach_01","future_encounter_x"],
        discoveredSanctuaryIds=["sanctuary","future_sanctuary_x"]))},
    ["future_collectible_x","future_encounter_x","future_sanctuary_x"],
    "Unknown collected/cleared/sanctuary IDs added, checksum recomputed.")
unknown("unknown-skill-id",
    {"derived/unknown-skill-id.json": prog("ch1_causeway",24,**dict(MID,unlockedSkillIds=["dawnbrand_arc","future_skill_x"]))},
    ["future_skill_x"],"Unknown skill ID added beside known unlock, checksum recomputed.")
unknown("unknown-step-id",
    {"derived/unknown-step-id.json": prog("ch1_future_step_x",25,**MID)},
    ["ch1_future_step_x"],"currentStepId replaced with unknown stable ID, checksum recomputed.")
unknown("unknown-region-sanctuary",
    {"derived/unknown-region-sanctuary.json": prog("ch1_causeway",26,**dict(MID,
        currentRegionId="future_region_x", lastSanctuaryId="future_sanctuary_x",
        discoveredSanctuaryIds=["sanctuary","future_sanctuary_x"]))},
    ["future_region_x","future_sanctuary_x"],
    "Unknown region + last-sanctuary IDs, checksum recomputed.",
    respawnFallback="UNVERIFIED - pin behaviour (design s6.4); expected safe authored fallback, not yet proven in code.")

BAK = prog("ch1_causeway",4,**MID)  # unmodified c1-mid
def corrupt(cid, primary, mutation, notes=""):
    add(cid,"derived-corrupt",1,{
        f"derived/{cid}/save_slot0.json": primary,
        f"derived/{cid}/save_slot0.json.bak": BAK,
        f"derived/no-backup/{cid}/save_slot0.json": primary},
        exp(status="LoadedFromBackup",step="ch1_causeway",unlocks=["dawnbrand_arc"],
            quarantine=True,unchanged=False,detail="backup-restored",
            noBackupVariant=dict(status="NoValidSave",quarantineCreated=True,writesBlocked=True)),
        mutation=mutation, notes=notes+" With-backup and no-backup variants both included.")
corrupt("truncated-primary", BAK[:len(BAK)//2], "Primary truncated to 50% of bytes; backup = unmodified c1-mid.")
corrupt("checksum-tamper", BAK.replace('"crystalShards":25','"crystalShards":99999'),
        "One payload value flipped, checksum left stale.")
corrupt("impossible-values", prog("ch1_causeway",27,**dict(MID,playerLevel=9999,chapter=0,difficultyDamageTaken=9.9)),
        "level 9999 + chapter 0 + slider 9.9 with VALID checksum; bounds must refuse, fields named.")
corrupt("duplicate-ids", prog("ch1_causeway",28,**dict(MID,collectedIds=["cache_west_01","cache_west_01"])),
        "Duplicate collected ID, valid checksum.")
corrupt("non-stable-id", prog("ch1_causeway",29,**dict(MID,collectedIds=["Bad Id"])),
        "Uppercase/space ID, valid checksum.")
corrupt("oversized-list", prog("ch1_causeway",30,**dict(MID,
        collectedIds=["future_id_%04d"%i for i in range(4097)])),
        "4097 collected IDs (>4096 cap), valid checksum.")
corrupt("empty-file", "", "Zero-byte primary.")
corrupt("garbage-bytes", "not json at all \x00\x01\x02 {{{", "Non-JSON garbage bytes.")
add("missing-checksum-version","derived-corrupt",1,{
    "derived/missing-checksum-version/save_slot0.json": envelope(payload(**mid),1,checksum=False),
    "derived/missing-checksum-version/save_slot0.json.bak": BAK,
    "derived/no-backup/missing-checksum-version/save_slot0.json":
        '{"checksum":"%s","payload":%s}' % (hashlib.sha256(payload(**mid).encode()).hexdigest(), payload(**mid))},
    exp(status="LoadedFromBackup",step="ch1_causeway",unlocks=["dawnbrand_arc"],quarantine=True,
        unchanged=False,detail="backup-restored",
        noBackupVariant=dict(status="NoValidSave",quarantineCreated=True,writesBlocked=True,
                             subvariant="missing schemaVersion")),
    mutation="With-backup primary lacks checksum; no-backup variant lacks schemaVersion.")
add("all-corrupt","derived-corrupt",1,{
    "derived/all-corrupt/save_slot0.json": BAK[:len(BAK)//2],
    "derived/all-corrupt/save_slot0.json.bak": BAK.replace('"crystalShards":25','"crystalShards":99999')},
    exp(status="NoValidSave",quarantine=True,unchanged=False,detail="no-valid-save",writesBlocked=True),
    mutation="Primary truncated + backup checksum-tampered.",
    notes="Both quarantined not deleted; never silently start over the slot.")
add("no-save","derived-corrupt",1,
    {"derived/no-save/README.txt":"Intentionally empty save directory: no autosave.json, no save_slot0.json, no .bak.\n"},
    exp(status="NoSave",detail="fresh-start"), mutation="Empty directory (marker file only, not a save).",
    notes="Fresh start allowed; first autosave creates file.")

OLD = prog("ch1_dawnbrand_unlock",50,playtimeSeconds=600,**EARLY)
NEW = prog("ch1_causeway",100,**MID)
CORRUPT = BAK[:len(BAK)//2]
def fault(cid, files, spec, expected):
    files = dict(files); files[f"fault/{cid}.fault.json"] = json.dumps(spec, indent=2) + "\n"
    add(cid,"fault-interruption",1,files,expected,mutation=spec["fault"],
        notes="Fault-injected FS spec; run against copies, never the corpus originals.")
fault("interrupt-after-temp",
    {"fault/interrupt-after-temp/save_slot0.json": OLD,
     "fault/interrupt-after-temp/save_slot0.json.tmp-1": NEW},
    dict(fault="Kill after temp write, before backup rotation.",
         setup="old primary + complete new temp file present", assertLoads="old primary"),
    exp(step="ch1_dawnbrand_unlock",leftoverTempIgnored=True))
fault("interrupt-after-backup-rotation",
    {"fault/interrupt-after-backup-rotation/save_slot0.json": OLD,
     "fault/interrupt-after-backup-rotation/save_slot0.json.bak": OLD,
     "fault/interrupt-after-backup-rotation/save_slot0.json.tmp-1": NEW,
     "fault/interrupt-after-backup-rotation/corrupt-primary-variant/save_slot0.json": CORRUPT,
     "fault/interrupt-after-backup-rotation/corrupt-primary-variant/save_slot0.json.bak": BAK},
    dict(fault="Kill after backup rotation, before primary rename. Variant: primary already corrupt before save (design s6.1) - backup must still hold last-good; current code rotates unvalidated primary, so variant is expected to EXPOSE the bug until fixed.",
         setup="old primary copied to .bak, new temp present, rename not done",
         assertLoads="old primary or backup, never torn",
         corruptPrimaryVariant="backup remains last-good c1-mid; FAIL against current WriteAtomic is the pinned defect"),
    exp(step="ch1_dawnbrand_unlock",neverTorn=True,
        corruptPrimaryVariant=dict(status="LoadedFromBackup",step="ch1_causeway",
            knownDefect="s6.1 unvalidated backup rotation")))
fault("interrupt-after-rename",
    {"fault/interrupt-after-rename/save_slot0.json": NEW,
     "fault/interrupt-after-rename/save_slot0.json.bak": OLD,
     "fault/interrupt-after-rename/save_slot0.json.tmp-1": NEW},
    dict(fault="Kill during/after primary rename; plus storage-full on temp write; plus mid-load kill (incl. interrupted quarantine).",
         setup="new primary renamed in, old backup, leftover temp",
         assertLoads="new primary; leftover .tmp ignored",
         storageFull="IO error on temp write: previous save intact, plain error, retry next boundary, combat/quit never blocked",
         midLoad="relaunch loads cleanly; interrupted quarantine must not lose backup"),
    exp(step="ch1_causeway",boss=False,unlocks=["dawnbrand_arc"],leftoverTempIgnored=True,
        storageFull=dict(previousSaveIntact=True,retryAtNextBoundary=True),
        midLoad=dict(relaunchLoadsCleanly=True,backupPreserved=True)))

def main():
    assert len(CASES) == 38, len(CASES)
    for d in ["schema-v0","schema-v1","derived","expected","fault"]:
        p = os.path.join(ROOT, d)
        if os.path.isdir(p): shutil.rmtree(p)
    manifest_cases = []
    for i, c in enumerate(CASES, 1):
        hashes = {}
        for rel, content in c["files"].items():
            path = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f: f.write(content)
            hashes[rel] = hashlib.sha256(content.encode()).hexdigest()
        exp_rel = "expected/%02d-%s.json" % (i, c["id"])
        exp_doc = dict(caseNumber=i, id=c["id"], kind=c["kind"], expected=c["expected"])
        os.makedirs(os.path.join(ROOT, "expected"), exist_ok=True)
        with open(os.path.join(ROOT, exp_rel), "w") as f:
            json.dump(exp_doc, f, indent=2, sort_keys=True); f.write("\n")
        manifest_cases.append(dict(
            caseNumber=i, id=c["id"], kind=c["kind"], schemaVersion=c["schemaVersion"],
            files=sorted(c["files"]), sha256=hashes, expectedFile=exp_rel,
            expected=c["expected"], mutation=c["mutation"], notes=c["notes"],
            producedBy=("synthetic seed script tools/generate_corpus.py (NOT a real build)"
                        if "synthetic" in c["kind"] else "derived/fault script tools/generate_corpus.py"),
            tombstoned=False))
    manifest = dict(
        corpusVersion=1, caseCount=38, date="2026-12-27",
        status="candidate-seed-pack; progression cases are synthetic placeholders pending real-build capture; NOT gate evidence",
        authority="your_files/q14-save-audio-20261227/01-save-corpus-seed-design.md (38 numbered cases; variants folded into their case)",
        seededFrom=dict(buildId=None, commit=None, seededBy="generate_corpus.py (synthetic)",
                        reviewedBy=None, schemaVersion=1),
        cases=manifest_cases)
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2, sort_keys=True); f.write("\n")
    print("wrote 38 cases,", sum(len(c['files']) for c in CASES), "case files")

if __name__ == "__main__": main()
