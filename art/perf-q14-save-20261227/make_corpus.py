#!/usr/bin/env python3
"""Generate the Q-14 synthetic seed save corpus (2026-12-27).

Mirrors live code read-only:
  Assets/Core/Save/SaveData.cs       CurrentSchemaVersion=1, bounds
  Assets/Core/Save/SaveSerializer.cs envelope {schemaVersion,checksum,payload},
                                     checksum = sha256 hex of RAW payload text,
                                     canonical payload field order (WritePayload)
  Assets/Core/Save/SaveStore.cs      Loaded/LoadedFromBackup/NoSave/
                                     NoValidSave/RefusedNewerVersion, .bak,
                                     .corrupt-<ticks> quarantine
  Assets/Core/Difficulty/DifficultyPresets.cs  Story slider bundle

HONESTY: every progression-shaped case here is SYNTHETIC (hand-authored
payload, checksum recomputed). Seed design 01 §2 requires real gate saves
for progression cases; these fixtures pin format/migration/corruption
behaviour only and must be replaced/supplemented by byte-for-byte gate
saves before Q-14 can close. Deterministic: fixed ticks, no wall clock.
"""
import hashlib, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
TICKS = 638000000000000000

def dbl(v):
    s = repr(float(v))
    return s[:-2] if s.endswith(".0") else s

def payload_text(p):
    # Canonical field order = SaveSerializer.WritePayload.
    def ids(k): return "[" + ",".join(json.dumps(x) for x in p.get(k, [])) + "]"
    parts = [
        f'"chapter":{p.get("chapter",1)}',
        f'"playerLevel":{p.get("playerLevel",1)}',
        f'"experience":{p.get("experience",0)}',
        f'"crystalShards":{p.get("crystalShards",0)}',
        f'"currentStepId":{json.dumps(p.get("currentStepId",""))}',
        f'"difficultyPresetId":{json.dumps(p.get("difficultyPresetId",""))}',
        f'"difficultyDamageTaken":{dbl(p.get("difficultyDamageTaken",1.0))}',
        f'"difficultyDamageDealt":{dbl(p.get("difficultyDamageDealt",1.0))}',
        f'"difficultyEnemyHp":{dbl(p.get("difficultyEnemyHp",1.0))}',
        f'"difficultyWindup":{dbl(p.get("difficultyWindup",1.0))}',
        f'"difficultyEnemyRecovery":{dbl(p.get("difficultyEnemyRecovery",1.0))}',
        f'"difficultySoftAim":{dbl(p.get("difficultySoftAim",1.0))}',
        f'"difficultyAttackTokenDelta":{p.get("difficultyAttackTokenDelta",0)}',
        f'"lastSanctuaryId":{json.dumps(p.get("lastSanctuaryId",""))}',
        f'"discoveredSanctuaryIds":{ids("discoveredSanctuaryIds")}',
        f'"deaths":{p.get("deaths",0)}',
        f'"currentRegionId":{json.dumps(p.get("currentRegionId",""))}',
        f'"positionX":{p.get("positionX_raw", dbl(p.get("positionX",0.0)))}',
        f'"positionY":{dbl(p.get("positionY",0.0))}',
        f'"storyFlags":{ids("storyFlags")}',
        f'"collectedIds":{ids("collectedIds")}',
        f'"clearedEncounterIds":{ids("clearedEncounterIds")}',
        f'"unlockedSkillIds":{ids("unlockedSkillIds")}',
        f'"playtimeSeconds":{p.get("playtimeSeconds",0)}',
        f'"savedUtcTicks":{p.get("savedUtcTicks",TICKS)}',
    ]
    if "extra_raw" in p: parts.append(p["extra_raw"])
    return "{" + ",".join(parts) + "}"

def envelope(p, version=1, raw=None):
    raw = raw if raw is not None else payload_text(p)
    chk = hashlib.sha256(raw.encode()).hexdigest()
    return f'{{"schemaVersion":{version},"checksum":"{chk}","payload":{raw}}}'

BASE = dict(currentRegionId="western_battlefield", positionX=16.25, positionY=-3.5)
def P(**kw):
    d = dict(BASE); d.update(kw); return d

STORY = dict(difficultyPresetId="story", difficultyDamageTaken=0.55,
             difficultyDamageDealt=1.15, difficultyEnemyHp=0.85,
             difficultyWindup=1.30, difficultyEnemyRecovery=1.20,
             difficultySoftAim=1.25, difficultyAttackTokenDelta=0)
MID = P(playerLevel=4, experience=1800, crystalShards=57, currentStepId="ch1_causeway",
        lastSanctuaryId="sanctuary", discoveredSanctuaryIds=["sanctuary"],
        deaths=2, storyFlags=["met_nia", "dawnbrand_resonance",
        "dialogue_seen.meet_nia_maren", "dialogue_seen.sanctuary_resonance"],
        collectedIds=["cache_west_01"], clearedEncounterIds=["pack_approach_01"],
        unlockedSkillIds=["dawnbrand"], playtimeSeconds=2700)
BOSS = dict(MID, playerLevel=6, experience=4200, crystalShards=110,
            currentStepId="ch1_remnant_boss", deaths=5, playtimeSeconds=5400)

cases = []  # (id, kind, files{relpath:text}, expected, mutation, notes)
def add(cid, kind, files, expected, mutation=None, notes=""):
    cases.append(dict(id=cid, kind=kind, files=files, expected=expected,
                      mutation=mutation, notes=notes))
def exp(status, step=None, boss=False, migrated=False, quarantine=False,
        unchanged=True, unknown=None, unlocks=None, continue_pick=None,
        session="NOT_RUN"):
    return dict(status=status, restoredStepId=step, bossCleared=boss,
                wasMigrated=migrated, quarantineCreated=quarantine,
                originalUnchangedAfterLoad=unchanged,
                unknownIdsPreserved=unknown or [], unlocksApplied=unlocks,
                continuePick=continue_pick, sessionRestoreCheck=session)

V1 = "schema-v1/"
# --- progression-shaped (SYNTHETIC, not gate-produced) ---
add("c1-fresh", "synthetic-progression-shaped",
    {V1+"c1-fresh.autosave.json": envelope(P(currentStepId="ch1_awakening", positionX=0, positionY=0))},
    exp("Loaded", "ch1_awakening", unlocks=[]))
add("c1-early", "synthetic-progression-shaped",
    {V1+"c1-early.json": envelope(P(currentStepId="ch1_sanctuary_nia_maren",
        lastSanctuaryId="sanctuary", discoveredSanctuaryIds=["sanctuary"],
        storyFlags=["met_nia", "dialogue_seen.meet_nia_maren"], playtimeSeconds=600))},
    exp("Loaded", "ch1_sanctuary_nia_maren", unlocks=[]))
add("c1-resonance", "synthetic-progression-shaped",
    {V1+"c1-resonance.json": envelope(P(playerLevel=3, experience=900, crystalShards=25,
        currentStepId="ch1_causeway", lastSanctuaryId="sanctuary",
        discoveredSanctuaryIds=["sanctuary"],
        storyFlags=["met_nia", "dawnbrand_resonance", "dialogue_seen.sanctuary_resonance"],
        unlockedSkillIds=["dawnbrand"], playtimeSeconds=1800))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]))
add("c1-mid", "synthetic-progression-shaped", {V1+"c1-mid.json": envelope(MID)},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]))
add("c1-pre-boss", "synthetic-progression-shaped",
    {V1+"c1-pre-boss.json": envelope(BOSS)},
    exp("Loaded", "ch1_remnant_boss", boss=False, unlocks=["dawnbrand"]))
post = dict(BOSS, currentStepId="ch1_briarford_meal",
            clearedEncounterIds=["pack_approach_01", "gate1a_remnant_boss"],
            storyFlags=MID["storyFlags"] + ["dialogue_seen.remnant_boss_outro"])
add("c1-post-boss", "synthetic-progression-shaped",
    {V1+"c1-post-boss.json": envelope(post)},
    exp("Loaded", "ch1_briarford_meal", boss=True, unlocks=["dawnbrand"]))
meal = dict(post, currentStepId="ch1_chapter_close",
            storyFlags=post["storyFlags"] + ["dialogue_seen.first_meal"])
add("c1-meal-done", "synthetic-progression-shaped",
    {V1+"c1-meal-done.json": envelope(meal)},
    exp("Loaded", "ch1_chapter_close", boss=True, unlocks=["dawnbrand"]))
done = dict(meal, currentStepId="ch1_slice_complete",
            storyFlags=meal["storyFlags"] + ["dialogue_seen.chapter1_close"])
add("c1-complete", "synthetic-progression-shaped",
    {V1+"c1-complete.json": envelope(done)},
    exp("Loaded", "ch1_slice_complete", boss=True, unlocks=["dawnbrand"]))
add("c1-sanctuary-network", "synthetic-progression-shaped",
    {V1+"c1-sanctuary-network.json": envelope(dict(MID, lastSanctuaryId="millow_shrine",
        discoveredSanctuaryIds=["sanctuary", "millow_shrine"]))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]),
    notes="Only sanctuary ids found in live code (sanctuary, millow_shrine); full Ch.1 network unverified.")
add("c1-difficulty-custom", "synthetic-progression-shaped",
    {V1+"c1-difficulty-custom.json": envelope(dict(MID, difficultyPresetId="custom",
        difficultyDamageTaken=0.8, difficultyWindup=1.1))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]))
add("c1-difficulty-preset", "synthetic-progression-shaped",
    {V1+"c1-difficulty-preset.json": envelope(dict(MID, **STORY))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]),
    notes="Story bundle copied from DifficultyPresets.For(Story).")
add("c1-deaths-many", "synthetic-progression-shaped",
    {V1+"c1-deaths-many.json": envelope(dict(MID, deaths=37))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]))
add("c1-manual-older-autosave-newer", "synthetic-progression-shaped",
    {V1+"c1-manual-older.manual0.json": envelope(dict(MID, savedUtcTicks=TICKS)),
     V1+"c1-manual-older.autosave.json": envelope(dict(post, savedUtcTicks=TICKS+10**7))},
    exp("Loaded", "ch1_briarford_meal", boss=True, unlocks=["dawnbrand"],
        continue_pick="autosave"),
    notes="Continue rule (slot0 vs autosave, newest SavedUtcTicks) checked on ticks only; session NOT_RUN.")
add("c1-manual-newer-autosave-older", "synthetic-progression-shaped",
    {V1+"c1-manual-newer.manual0.json": envelope(dict(post, savedUtcTicks=TICKS+10**7)),
     V1+"c1-manual-newer.autosave.json": envelope(dict(MID, savedUtcTicks=TICKS))},
    exp("Loaded", "ch1_briarford_meal", boss=True, unlocks=["dawnbrand"],
        continue_pick="manual0"),
    notes="Inverse pair. Wall-clock newest-wins risk: seed design 01 §6.3.")

# --- version / migration ---
V0_RAW = ('{"chapter":2,"playerLevel":5,"experience":1200,"crystalShards":40,'
          '"lastSanctuaryId":"sanctuary","currentRegionId":"western_battlefield",'
          '"positionX":16,"positionY":13,"storyFlags":["met_nia"],'
          '"collectedIds":[],"unlockedSkillIds":["dawnbrand"],'
          '"playtimeSeconds":3600,"savedUtcTicks":638000000000000000}')
add("v0-legacy", "old-version", {"schema-v0/v0-legacy.json": envelope({}, 0, V0_RAW)},
    exp("Loaded", "", migrated=True, unlocks=["dawnbrand"]),
    notes="Payload byte-identical to SaveSelfTests.FixtureV0Payload; missing fields default, v0->v1 stamp migration.")
add("v1-unknown-fields", "derived",
    {"derived/v1-unknown-fields.json": envelope(dict(MID,
        extra_raw='"futureField":{"nested":[1,2,3]},"anotherFuture":"x"'))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]),
    mutation="extra payload fields added, checksum recomputed")
add("v1-missing-fields", "derived",
    {"derived/v1-missing-fields.json": envelope({}, 1, '{"chapter":1,"playerLevel":2}')},
    exp("Loaded", "", unlocks=[]),
    mutation="all additive fields absent; defaults (empty step, Standard sliders)")
add("v2-newer", "derived",
    {"derived/v2-newer.json": envelope(MID, 2)},
    exp("RefusedNewerVersion", None, boss=None, unchanged=True, unlocks=None),
    mutation="schemaVersion=2 (current+1), checksum valid for payload",
    notes="Must be refused untouched, never quarantined (SaveStore.Refused).")
add("v1-legacy-complete", "derived",
    {"derived/v1-legacy-complete.json": envelope(dict(post, currentStepId="ch1_slice_complete"))},
    exp("Loaded", "ch1_slice_complete", boss=True, unlocks=["dawnbrand"]),
    mutation="complete step without dialogue_seen.chapter1_close/first_meal flags",
    notes="Parse-level only. Session demotion to meal step is GameSaveSession behaviour: NOT_RUN here.")

# --- unknown IDs (valid shape, checksum recomputed) ---
add("unknown-story-flag", "derived",
    {"derived/unknown-story-flag.json": envelope(dict(MID,
        storyFlags=MID["storyFlags"] + ["unknown_future_flag"]))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"], unknown=["unknown_future_flag"]),
    mutation="unknown story flag appended")
add("unknown-collected-cleared-sanctuary", "derived",
    {"derived/unknown-ids.json": envelope(dict(MID,
        collectedIds=["cache_west_01", "unknown_cache_99"],
        clearedEncounterIds=["pack_approach_01", "unknown_encounter_99"],
        discoveredSanctuaryIds=["sanctuary", "unknown_shrine_99"]))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"],
        unknown=["unknown_cache_99", "unknown_encounter_99", "unknown_shrine_99"]),
    mutation="unknown collected/cleared/sanctuary ids appended")
add("unknown-skill-id", "derived",
    {"derived/unknown-skill-id.json": envelope(dict(MID,
        unlockedSkillIds=["dawnbrand", "unknown_skill_99"]))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand", "unknown_skill_99"],
        unknown=["unknown_skill_99"]),
    mutation="unknown skill id appended; known unlock still present in data",
    notes="unlocksApplied = ids in data; not-applied-in-game is session behaviour NOT_RUN.")
add("unknown-step-id", "derived",
    {"derived/unknown-step-id.json": envelope(dict(MID, currentStepId="ch1_unknown_future_step"))},
    exp("Loaded", "ch1_unknown_future_step", unlocks=["dawnbrand"],
        unknown=["ch1_unknown_future_step"]),
    mutation="currentStepId replaced with unrecognised stable id",
    notes="Chain reconciliation from harder facts is session behaviour: NOT_RUN.")
add("unknown-region-sanctuary", "derived",
    {"derived/unknown-region-sanctuary.json": envelope(dict(MID,
        currentRegionId="unknown_region_99", lastSanctuaryId="unknown_shrine_99"))},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"],
        unknown=["unknown_region_99", "unknown_shrine_99"]),
    mutation="unknown region + last sanctuary",
    notes="Respawn fallback unverified in live code (seed 01 §6.4): NOT_RUN.")

# --- corrupt / tamper / edge ---
mid_text = envelope(MID)
add("truncated-primary", "derived-corrupt",
    {"derived/truncated-primary.json": mid_text[:len(mid_text)//2],
     "derived/truncated-primary.json.bak": envelope(dict(MID, crystalShards=10))},
    exp("LoadedFromBackup", "ch1_causeway", quarantine=True, unchanged=False,
        unlocks=["dawnbrand"]),
    mutation="primary truncated to 50% bytes; .bak = valid earlier save")
add("truncated-no-backup", "derived-corrupt",
    {"derived/truncated-no-backup.json": mid_text[:40]},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="primary truncated to 40 bytes, no .bak")
tampered = mid_text.replace('"crystalShards":57', '"crystalShards":99999')
assert tampered != mid_text
add("checksum-tamper", "derived-corrupt",
    {"derived/checksum-tamper.json": tampered,
     "derived/checksum-tamper.json.bak": mid_text},
    exp("LoadedFromBackup", "ch1_causeway", quarantine=True, unchanged=False,
        unlocks=["dawnbrand"]),
    mutation="one payload value flipped, checksum NOT recomputed")
for cid, mut_p, note in [
    ("impossible-level", dict(MID, playerLevel=9999), "playerLevel 9999, valid checksum"),
    ("impossible-chapter", dict(MID, chapter=0), "chapter 0, valid checksum"),
    ("impossible-slider", dict(MID, difficultyDamageTaken=9.9), "slider out of range, valid checksum"),
    ("impossible-negative-shards", dict(MID, crystalShards=-5), "crystalShards -5, valid checksum"),
    ("duplicate-ids", dict(MID, storyFlags=["met_nia", "met_nia"]), "duplicate story flag"),
    ("non-stable-id", dict(MID, lastSanctuaryId="Scene/Path With Spaces"), "non-stable sanctuary id"),
    ("oversized-list", dict(MID, collectedIds=[f"cache_{i:05d}" for i in range(4097)]),
     "4097 collected ids (> MaxIdListLength 4096)"),
    ("nan-position", dict(MID, positionX_raw="NaN"), "positionX NaN literal"),
]:
    add(cid, "derived-corrupt", {f"derived/{cid}.json": envelope(mut_p)},
        exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
        mutation=note)
add("empty-file", "derived-corrupt", {"derived/empty-file.json": ""},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="zero bytes")
add("garbage-bytes", "derived-corrupt",
    {"derived/garbage-bytes.json": "not json at all\x00\x01{{{"},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="non-JSON bytes")
add("missing-checksum", "derived-corrupt",
    {"derived/missing-checksum.json": '{"schemaVersion":1,"payload":{"chapter":1}}'},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="checksum field removed")
add("missing-version", "derived-corrupt",
    {"derived/missing-version.json": '{"checksum":"' + "0"*64 + '","payload":{"chapter":1}}'},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="schemaVersion field removed")
add("all-corrupt", "derived-corrupt",
    {"derived/all-corrupt.json": "not json at all",
     "derived/all-corrupt.json.bak": '{"schemaVersion":1}'},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="primary and backup both corrupt; both quarantined, never silently overwritten")
add("no-save", "derived", {},
    exp("NoSave", None, boss=None, unlocks=None),
    notes="Empty slot dir simulated by validator; fresh start allowed.")
add("primary-missing-backup-valid", "derived-corrupt",
    {"derived/primary-missing.json.bak": mid_text},
    exp("LoadedFromBackup", "ch1_causeway", quarantine=False, unchanged=True,
        unlocks=["dawnbrand"]),
    mutation="primary absent, valid .bak present",
    notes="Verify against SaveStore.Load: backup tried when primary missing.")
add("leftover-tmp", "derived",
    {"derived/leftover-tmp.json": mid_text,
     "derived/leftover-tmp.json.tmp-0": mid_text[:30]},
    exp("Loaded", "ch1_causeway", unlocks=["dawnbrand"]),
    mutation="torn .tmp-0 beside valid primary (kill after temp write)",
    notes="Tmp ignored by load. True fault-injection (kill points, storage-full) NOT_RUN.")
add("boundary-valid", "edge",
    {"derived/boundary-valid.json": envelope(P(chapter=20, playerLevel=50,
        experience=100000000, crystalShards=100000000, deaths=1000000,
        currentStepId="ch1_slice_complete", difficultyPresetId="custom",
        difficultyDamageTaken=0.40, difficultyDamageDealt=1.40,
        difficultyEnemyHp=0.70, difficultyWindup=1.60,
        difficultyEnemyRecovery=0.80, difficultySoftAim=1.40,
        difficultyAttackTokenDelta=1, positionX=100000, positionY=-100000,
        collectedIds=[f"cache_{i:05d}" for i in range(4096)],
        playtimeSeconds=315576000))},
    exp("Loaded", "ch1_slice_complete", unlocks=[]),
    mutation="every bound exactly at its SaveData limit incl. 4096-id list")
add("boundary-over-level", "edge",
    {"derived/boundary-over-level.json": envelope(dict(MID, playerLevel=51))},
    exp("NoValidSave", None, boss=None, quarantine=True, unchanged=False, unlocks=None),
    mutation="playerLevel 51 (MaxPlayerLevel+1)")

def main():
    manifest_cases = []
    for c in cases:
        hashes = {}
        for rel, text in c["files"].items():
            path = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f: f.write(text)
            hashes[rel] = hashlib.sha256(text.encode()).hexdigest()
        manifest_cases.append(dict(
            id=c["id"], kind=c["kind"], files=sorted(c["files"]),
            schemaVersion=0 if c["id"] == "v0-legacy" else (2 if c["id"] == "v2-newer" else 1),
            producedBy="synthetic seed generator make_corpus.py (NOT a gate build)",
            mutation=c["mutation"], expected=c["expected"], sha256=hashes,
            tombstoned=False, notes=c["notes"]))
    manifest = dict(
        corpusVersion=1,
        seededFrom=dict(date="2026-12-27", buildId=None, commit=None,
                        seededBy="perf-q14-save-20261227 synthetic seed",
                        reviewedBy=None, schemaVersion=1),
        provenance="SYNTHETIC SEED ONLY. Progression-shaped cases are hand-authored "
                   "payloads, not byte-for-byte gate saves (seed design 01 §2). "
                   "Q-14 does not close on this corpus alone.",
        liveCodeReadOnly=["Assets/Core/Save/SaveData.cs (CurrentSchemaVersion=1)",
                          "Assets/Core/Save/SaveSerializer.cs",
                          "Assets/Core/Save/SaveStore.cs",
                          "Assets/Core/Save/SaveSelfTests.cs (v0 fixture)",
                          "Assets/Core/Difficulty/DifficultyPresets.cs (Story bundle)"],
        notRun=["real gate-produced progression saves",
                "GameSaveSession restore reconciliation (legacy-complete demotion, unknown step/region fallback)",
                "fault injection: kill after temp/rotation/rename, storage-full, mid-load kill",
                "POCO device save leg (force-stop, upgrade install)",
                "Unity/C# execution of SaveSelfTests against this corpus"],
        cases=manifest_cases)
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2, sort_keys=True); f.write("\n")
    print(f"wrote {len(manifest_cases)} cases, "
          f"{sum(len(c['files']) for c in manifest_cases)} files")

if __name__ == "__main__":
    main()
