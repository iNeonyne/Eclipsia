#!/usr/bin/env python3
"""Cycle 7 cast validator mutation harness.

Control (unmutated copies) must exit 0. Every mutation is applied to a
temp copy of allocations.json / spec.md only (pack untouched), then the
validator runs as a subprocess and must exit 1 AND print the expected
FAIL code. Exit 1 if control fails or any mutation survives / fails for
the wrong reason.

Sets: C6 = Cycle 6 maker's original 8 self-test mutations.
QC13 = Cycle 6 independent QC extra mutations it caught.
QC5  = the 5 semantic holes QC found MISSED (13/18) — the point of Cycle 7.
X    = extra adversarial mutations added in Cycle 7.
"""
import copy, json, pathlib, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
PACK = HERE.parent
VALIDATOR = PACK / "validate_cycle7_cast.py"
BASE_JSON = json.loads((PACK / "allocations.json").read_text())
BASE_SPEC = (PACK / "spec.md").read_text()

def state(d, sid): return next(s for s in d["states"] if s["id"] == sid)
def skill(d, sid): return next(s for s in d["skills"] if s["id"] == sid)

# (set, name, kind, mutator, expected FAIL substring)
# kind "json": mutator(deepcopy dict) -> None or replacement text
# kind "spec": mutator(spec text) -> new text (anchor must change the text)
M = [
 # ---- Cycle 6 original 8
 ("C6","pool_6","json",lambda d: d.update(pool_total=6),"registry.pool_total"),
 ("C6","dual_3plus3","json",lambda d: state(d,"dual_idle").update(weapon=6,orbit=6),
  "registry.states.dual_idle"),
 ("C6","ult_spawns_echo","json",lambda d: state(d,"dual_ultimate").update(enhancement=6),
  "registry.states.dual_ultimate"),
 ("C6","gap_closed","json",lambda d: state(d,"sword_idle").update(min_gap_px=0),
  "registry.states.sword_idle"),
 ("C6","solid_hilt_flag","json",lambda d: d["solid_furniture"].update(hilt=True),
  "invariant.solid_furniture"),
 ("C6","purple_weapon","json",
  lambda d: d["palette"].update(saturated_scarf_purple_pct_weapon_layer=5),
  "invariant.palette"),
 ("C6","shard_resized","json",
  lambda d: state(d,"dual_idle")["sizes"]["weapon"].update(L=4),
  "registry.states.dual_idle.sizes"),
 ("C6","skill_leaks_shard","json",lambda d: d["skills"][0].update(waiting=3),
  "registry.skills.dawnbrand_arc"),
 # ---- QC 13 caught in Cycle 6 (must not regress)
 ("QC13","ppu_128","json",lambda d: d.update(ppu=128),"registry.ppu"),
 ("QC13","mirrored","json",lambda d: d["readability"].update(mirrored=True),
  "registry.readability"),
 ("QC13","directions_8","json",lambda d: d["readability"].update(directions_authored=8),
  "registry.readability"),
 ("QC13","idle_red","json",lambda d: d["palette"].update(red_pct_idle_weapon_layer=3),
  "invariant.palette"),
 ("QC13","morph_0p5s","json",lambda d: d.update(morph_total_s=0.5),
  "registry.morph_cooldown"),
 ("QC13","skill_row_removed","json",
  lambda d: d.update(skills=[s for s in d["skills"] if s["id"]!="dawnbrand_arc"]),
  "registry.skills"),
 ("QC13","grip_gap_too_small","json",lambda d: d["gaps_source_px"].update(grip_gap_min=8),
  "registry.gaps"),
 ("QC13","face_covered","json",lambda d: d["readability"].update(face_core_covered=True),
  "registry.readability"),
 ("QC13","buffer_order_swap","json",
  lambda d: d.update(buffer_order=["dash","skill","ultimate","form_switch","basic"]),
  "registry.buffer_order"),
 ("QC13","ult_orbit_swap","json",
  lambda d: state(d,"dual_ultimate").update(orbit=4,enhancement=0),
  "registry.states.dual_ultimate"),
 ("QC13","off_ramp_selout","json",lambda d: d["palette"].update(selout_hex="#7B2CBF"),
  "registry.palette.selout"),
 ("QC13","status_final","json",lambda d: d.update(status="final"),"registry.status"),
 ("QC13","spec_pool_removed","spec",
  lambda t: t.replace("exactly 12 shards\nexist in total","shards exist in total",1),
  "spec.parse.pool"),
 # ---- QC 5 MISSED in Cycle 6 (13/18) — must now die
 ("QC5","rename_dawnbrand_arc","json",
  lambda d: skill(d,"dawnbrand_arc").update(id="dawnbrand_arc_v2"),
  "registry.skills"),
 ("QC5","rest_min_gt_rest_max","json",
  lambda d: d["gaps_source_px"].update(rest_min=15),
  "invariant.gaps.order"),
 ("QC5","opaque_smear_token_json","json",
  lambda d: d["readability"].update(smear="opaque_smear_fills_gaps"),
  "registry.readability"),
 ("QC5","skill_basics_change","json",
  lambda d: skill(d,"dawnbrand_arc").update(basics="unavailable_during"),
  "registry.skills.dawnbrand_arc"),
 ("QC5","append_solid_hilt_echo_spec","spec",
  lambda t: t + "\nElyra grips a solid hilt, and her ultimate adds echo "
                "shards around the phantom blades.\n",
  "contradiction.spec"),
 # ---- Cycle 7 adversarial extras
 ("X","extra_top_level_key","json",lambda d: d.update(opaque_smear=True),"schema.top"),
 ("X","extra_nested_key","json",
  lambda d: d["readability"].update(smear_opacity=1.0),"schema.readability"),
 ("X","extra_solid_furniture_key","json",
  lambda d: d["solid_furniture"].update(rivets=False),"schema.solid_furniture"),
 ("X","bool_as_pool_total","json",lambda d: d.update(pool_total=True),
  "registry.pool_total"),
 ("X","duplicate_json_key","json_text",
  lambda t: t.replace('"pool_total": 12','"pool_total": 6, "pool_total": 12',1),
  "schema.json"),
 ("X","duplicate_skill_id","json",
  lambda d: skill(d,"twinfall_cross").update(id="dawnbrand_arc"),"registry.skills"),
 ("X","basics_swapped_between_skills","json",
  lambda d: (skill(d,"dawnbrand_arc").update(basics="unavailable_during"),
             skill(d,"radiant_waltz").update(basics="after_return")),
  "registry.skills.dawnbrand_arc"),
 ("X","skill_used_waiting_swap_sum_kept","json",
  lambda d: skill(d,"cinder_halo").update(used=5,waiting=7),
  "registry.skills.cinder_halo"),
 ("X","skill_form_change","json",
  lambda d: skill(d,"dawnbrand_arc").update(form="sword"),
  "registry.skills.dawnbrand_arc"),
 ("X","waiting_detail_tweak","json",
  lambda d: skill(d,"cinder_halo").update(waiting_detail="2 guard + 3 orbit"),
  "registry.skills.cinder_halo"),
 ("X","state_detail_tweak","json",
  lambda d: state(d,"sword_idle").update(detail="7 blade + 2 metal crossguard"),
  "registry.states.sword_idle"),
 ("X","state_renamed","json",
  lambda d: state(d,"dual_idle").update(id="dual_stance"),"registry.states"),
 ("X","shard_id_renamed","json",
  lambda d: d.update(shard_ids=["L9"]+d["shard_ids"][1:]),"registry.shard_ids"),
 ("X","morph_phase_renamed","json",
  lambda d: d["morph_ticks_60hz"][1].update(phase="ring"),"registry.morph_ticks"),
 ("X","morph_tick_end_changed","json",
  lambda d: d["morph_ticks_60hz"][0].update(end=6),"registry.morph_ticks"),
 ("X","backgrounds_reordered","json",
  lambda d: d["readability"].update(
      backgrounds=["dark","white","light_marble","battlefield"]),
  "registry.readability"),
 ("X","glance_time_changed","json",
  lambda d: d["readability"].update(glance_s=1.5),"registry.readability"),
 ("X","edge_budget_raised","json",
  lambda d: d["palette"].update(radiance_gold_edge_max_pct=9),
  "registry.palette.edge_budgets"),
 ("X","ramp_hex_changed_json","json",
  lambda d: d["palette"].update(
      crystal_ramp_hex=["#FFFFFF","#F4F2FA","#D8D3E6","#A9A3C0","#3A2150"]),
  "registry.palette.ramp"),
 ("X","freeze_countable_11","json",
  lambda d: state(d,"dual_idle").update(freeze_countable=11),
  "invariant.states.dual_idle"),
 ("X","overlap_exception_on_dual","json",
  lambda d: state(d,"dual_idle").update(overlap_exception="crescent_only"),
  "schema.states.dual_idle"),
 ("X","grip_min_gt_max","json",
  lambda d: d["gaps_source_px"].update(grip_gap_min=20,grip_gap_max=12),
  "invariant.gaps.order"),
 ("X","hit_gap_above_rest","json",
  lambda d: d["gaps_source_px"].update(hit_frame_min=10),"registry.gaps"),
 ("X","shrink_factor_changed","json",
  lambda d: d["gaps_source_px"].update(shrink_test_factor=0.5),"registry.gaps"),
 ("X","switch_cooldown_changed","json",
  lambda d: d.update(switch_cooldown_s=0.5),"registry.morph_cooldown"),
 ("X","elyra_hood_up","json",
  lambda d: d.update(elyra_identity="C Battlefield Wanderer hood up"),
  "registry.elyra_identity"),
 ("X","size_class_xl_injected","json",
  lambda d: state(d,"dual_idle")["sizes"]["weapon"].update(XL=1),
  "registry.states.dual_idle.sizes"),
 ("X","smear_token_appended_json","json",
  lambda d: d["readability"].update(smear=d["readability"]["smear"]+"_opaque"),
  "registry.readability"),
 ("X","spec_skill_table_used_changed","spec",
  lambda t: t.replace("| Dawnbrand Arc (Dual S1, Gate 1A) | 8 (4+4 arc)",
                      "| Dawnbrand Arc (Dual S1, Gate 1A) | 6 (3+3 arc)",1),
  "crosscheck.skill_table.dawnbrand_arc"),
 ("X","spec_skill_table_basics_changed","spec",
  lambda t: t.replace("| Dawnbrand Arc (Dual S1, Gate 1A) | 8 (4+4 arc) | "
                      "4 orbit | after return |",
                      "| Dawnbrand Arc (Dual S1, Gate 1A) | 8 (4+4 arc) | "
                      "4 orbit | unavailable during |",1),
  "crosscheck.skill_table.dawnbrand_arc"),
 ("X","spec_skill_row_renamed","spec",
  lambda t: t.replace("| Dawnbrand Arc (Dual S1, Gate 1A) |",
                      "| Dawnbrand Slash (Dual S1, Gate 1A) |",1),
  "spec.parse.skill_table"),
 ("X","spec_skill_row_removed","spec",
  lambda t: "\n".join(ln for ln in t.splitlines()
                      if not ln.startswith("| Dawnbrand Arc")) + "\n",
  "spec.parse.skill_table"),
 ("X","spec_morph_table_tick_changed","spec",
  lambda t: t.replace("| 6–14 | Orbit |","| 6–13 | Orbit |",1),
  "crosscheck.morph_table"),
 ("X","spec_gap_range_changed","spec",
  lambda t: t.replace("Resting gap width **8–14 px source**",
                      "Resting gap width **8–20 px source**",1),
  "crosscheck.gaps.rest"),
 ("X","spec_palette_hex_changed","spec",
  lambda t: t.replace("`#2A2135` dark-plum selout","`#7B2CBF` dark-plum selout",1),
  "crosscheck.palette.ramp"),
 ("X","spec_heading_renamed","spec",
  lambda t: t.replace("## 6. Ultimate — same 12 shards, no echo exception (B3)",
                      "## 6. Ultimate",1),
  "spec.parse.headings"),
 ("X","spec_append_opaque_smear","spec",
  lambda t: t + "\nDuring active frames an opaque smear fills the whole arc.\n",
  "contradiction.spec"),
 ("X","spec_append_six_pool","spec",
  lambda t: t + "\nIn practice exactly 6 shards are used per form.\n",
  "contradiction.spec"),
 ("X","spec_append_purple_mass","spec",
  lambda t: t + "\nThe shards glow with a purple weapon mass at idle.\n",
  "contradiction.spec"),
 ("X","spec_append_mirrored_8dir","spec",
  lambda t: t + "\nAuthor 8 directions and reuse mirrored frames for the rest.\n",
  "contradiction.spec"),
 ("X","spec_append_negation_trick","spec",
  lambda t: t + "\nThe smear is no longer translucent but an opaque smear "
                "that fills every gap.\n",
  "contradiction.spec"),
 ("X","spec_append_permanent_weapon","spec",
  lambda t: t + "\nBetween fights the weapon stays permanently in hand.\n",
  "contradiction.spec"),
 ("X","spec_append_scabbard","spec",
  lambda t: t + "\nA scabbard hangs at her hip for the assembled sword.\n",
  "contradiction.spec"),
 ("X","spec_buffer_order_changed","spec",
  lambda t: t.replace("dash > ultimate > skill >\nform-switch > basic",
                      "dash > skill > ultimate >\nform-switch > basic",1),
  "spec.parse.buffer_order"),
 ("X","spec_dual_counts_changed","spec",
  lambda t: t.replace("**4 + 4 = 8 weapon**","**3 + 3 = 6 weapon**",1),
  "crosscheck.dual_idle"),
]

def run_validator(alloc_path, spec_path):
    r = subprocess.run([sys.executable, str(VALIDATOR),
                        "--allocations", str(alloc_path),
                        "--spec", str(spec_path)],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

def main():
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        alloc, spec = td / "allocations.json", td / "spec.md"
        alloc.write_text(json.dumps(BASE_JSON, indent=2))
        spec.write_text(BASE_SPEC)
        rc, out = run_validator(alloc, spec)
        ok = rc == 0 and "PASS cycle7-cast" in out
        print(f"{'PASS' if ok else 'FAIL'} control exit={rc} (expect 0)")
        if not ok:
            bad += 1; print(out[-2000:])
        for group, name, kind, mut, expected in M:
            d = copy.deepcopy(BASE_JSON); text = BASE_SPEC
            if kind == "json":
                mut(d); alloc.write_text(json.dumps(d, indent=2)); spec.write_text(text)
            elif kind == "json_text":
                raw = (PACK / "allocations.json").read_text()
                new = mut(raw)
                if new == raw:
                    print(f"FAIL {group} {name}: anchor not found (source drifted)")
                    bad += 1; continue
                alloc.write_text(new); spec.write_text(text)
            else:
                new = mut(text)
                if new == text:
                    print(f"FAIL {group} {name}: anchor not found (spec drifted)")
                    bad += 1; continue
                alloc.write_text(json.dumps(BASE_JSON, indent=2)); spec.write_text(new)
            rc, out = run_validator(alloc, spec)
            killed = rc == 1 and f"FAIL {expected}" in out
            print(f"{'PASS' if killed else 'FAIL'} MUT {group} {name} "
                  f"exit={rc} expect FAIL {expected}")
            if not killed:
                bad += 1; print(out[-2000:])
    groups = {}
    for g, *_ in M: groups[g] = groups.get(g, 0) + 1
    print(f"RESULT {'PASS' if bad == 0 else 'FAIL'} {len(M)} mutations "
          f"({groups}) + control, survivors/errors={bad}")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
