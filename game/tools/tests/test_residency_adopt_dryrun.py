#!/usr/bin/env python3
"""Cycle16 tests for residency_adopt_dryrun (synthetic + real manifest).

Run: python3 -m pytest game/tools/tests/test_residency_adopt_dryrun.py
or plain: python3 game/tools/tests/test_residency_adopt_dryrun.py
No shipped asset is written by any test; --apply must refuse.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import residency_adopt_dryrun as adopt  # noqa: E402

MANIFEST = adopt.load_manifest(adopt.DEFAULT_SPLIT_DIR)
PLANNER = (adopt.ROOT / "scripts/world/cast_residency.gd").read_text()


def test_placement_counts_and_dedupe():
    places = adopt.placement_map(MANIFEST)
    pngs = [p for p in places if p[2] == "png"]
    tres = [p for p in places if p[2] == "tres"]
    assert len(pngs) == 112 and len(tres) == 60
    assert len({d for _, d, _ in places}) == len(places)
    assert all(d.startswith(adopt.DEST_PREFIX) for _, d, _ in places)


def test_superseded_set():
    pngs, tres = adopt.source_pages(MANIFEST)
    assert len(pngs) == 36 and len(tres) == 14
    # crystal shard live page is never a superseded source
    assert not any("crystal_shard" in p for p in pngs)


def test_excludes_cover_intended_never_dest():
    pngs, tres = adopt.source_pages(MANIFEST)
    intended = set(pngs) | set(tres)
    proposed = adopt.proposed_excludes(MANIFEST)
    cur = adopt.current_excludes()
    assert all(adopt.excluded(p, cur + proposed) for p in intended)
    for _, dest, _ in adopt.placement_map(MANIFEST):
        assert not adopt.excluded(dest, proposed)
    assert not adopt.excluded(
        "assets/characters/elyra_ch1/shards/crystal_shard_2d.png",
        cur + proposed)


def test_registration_classification():
    reg = adopt.registration_map(MANIFEST, PLANNER)
    cast = [r for r in reg if r["family"] == "cast"]
    assert len(cast) == 34
    assert all(r["registerable_today"] for r in cast)
    assert all(r["planner_cost_mib"] == r["rgba_mib"] for r in cast)
    unreg = [r for r in reg if not r["registerable_today"]]
    assert {r["family"] for r in unreg} == {"boss-phases",
                                            "elyra-shards"}
    assert len(unreg) == 14  # 2 boss-phase + 12 baked-shard groups


def test_planner_gid_mirror():
    assert adopt.planner_known_gid("cast:alba:idle", PLANNER) == 12.0
    assert adopt.planner_known_gid("elyra:ultimate", PLANNER) == 18.0
    assert adopt.planner_known_gid("boss-phase:x:p2", PLANNER) is None
    assert adopt.planner_known_gid("elyra-shards:idle", PLANNER) is None


def test_projection_arithmetic_synthetic():
    # Synthetic shipped rows: the 36 sources oversize + 1 bystander.
    pngs, _ = adopt.source_pages(MANIFEST)
    rows = [{"path": p, "w": 4096, "h": 4608, "mode": 0,
             "mips": False, "rgba_mib": 72.0, "shipped": True}
            for p in pngs]
    rows.append({"path": "assets/ui/icon.png", "w": 192, "h": 192,
                 "mode": 0, "mips": False, "rgba_mib": 0.14,
                 "shipped": True})
    # worst anchor large enough that the synthetic 36x72 source
    # set cannot drive the static projection under 512 by itself
    proj = adopt.audit_projection(rows, MANIFEST, worst_current=3000.0)
    assert proj["oversize_before"] == 36
    assert proj["oversize_after"] == 0
    assert proj["split_pages"] == 112
    assert proj["split_rgba_mib"] == 762.0
    assert proj["s2_bound_mib"] == 163.47
    assert proj["s2_headroom_vs_512_mib"] == 348.53
    scen = proj["scenarios"]
    assert scen["A_adopt_only_flag_off_lossless"][
        "runtime_credit_active_as_coded"] is False
    # The trap this lane exists to document:
    assert scen["B_adopt_flag_on_lossless"][
        "runtime_credit_active_as_coded"] is False
    assert scen["B_adopt_flag_on_lossless"][
        "runtime_bound_lossless_le_hard"] is True
    assert scen["C_adopt_flag_on_astc_allowlist"][
        "runtime_credit_active_as_coded"] is True
    assert scen["C_adopt_flag_on_astc_allowlist"][
        "worst_resident_le_hard_static"] is False


def test_dup_waste_and_scope():
    waste, groups = adopt.dup_waste(
        [("a.png", 6.0, "x"), ("b.png", 6.0, "x"), ("c.png", 1.0, "y")])
    assert waste == 6.0 and groups == 1
    pngs, _ = adopt.source_pages(MANIFEST)
    rows = [{"path": p, "w": 4096, "h": 4608, "mode": 0,
             "mips": False, "rgba_mib": 72.0, "shipped": True}
            for p in pngs]
    rec = adopt.audit_projection(
        rows, MANIFEST, worst_current=3000.0,
        families={"cast", "elyra-body"})
    assert rec["split_pages"] == 88          # 68 cast + 20 elyra-body
    assert rec["split_rgba_mib"] == 615.0    # 498 + 117
    assert rec["oversize_after"] == 0


def test_apply_refused():
    assert adopt.main(["--apply"]) == 2


def test_json_out_inside_assets_refused(tmp_path=None):
    target = str(adopt.ROOT / "assets" / "should_not_exist.json")
    assert adopt.main(["--no-audit", "--json-out", target]) == 2
    assert not pathlib.Path(target).exists()


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items())
           if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"{len(fns)}/{len(fns)} PASS")
