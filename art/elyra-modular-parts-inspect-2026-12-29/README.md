# Elyra Modular Art Parts zip — inspection 2026-12-29

**Verdict: DOES NOT WORK as delivered — zip is truncated/incomplete. Re-upload the full zip. Candidate reference only, not final, Gate 1A 0/18.**

## Evidence
- File: `workspace/user/files/Elyra_Modular_Art_Parts-1_22_2fu6.zip`, 407,404 bytes.
- No end-of-central-directory: standard unzip/Python zipfile reject it ("not a zip file" / no central directory). No code in the zip was executed; parsing/extraction done in sandbox.
- Salvaged local headers: `Elyra_Modular_Art/`, `Elyra_Modular_Art/Reference/`, then first real file `Elyra_Modular_Art/Reference/elyra_modular_parts_atlas.png` — declared compressed 2,871,716 B / uncompressed 2,885,012 B, but only 407,127 compressed bytes present (~14%). Everything after that file (presumably the actual part PNGs, pivots/manifest) is missing.
- Partial PNG recovered: 1536x1024 RGBA, top ~137 rows only (alpha bbox y 0-136). C2PA chunk says ChatGPT / gpt-image, created 2026-12-29.

## Recovered top strip (numbered contact: contact/numbered_recovered_parts.png)
1. Front head + halo + scarf top, larger than the rest.
2. Front head + halo, smaller (duplicate front, different scale).
3-7. Faceless white hair shells (back/side-ish variants), hollow black under hair.
8. Side hair mass. 9. Tiny fragment. 10. Hair tail piece + separate ornate halo + purple cloak tips (merged in crop, no clean gap).

## Alpha / pivots / painted-under
- Alpha present but dirty: max alpha 254 (never fully opaque), ~50k low-alpha (1-99) fringe pixels vs ~74k strong (>=200) in recovered strip — soft glow/matting fringe will halo on dark backgrounds; needs cleanup/threshold.
- No pivot data, manifest, part list, or direction labels recoverable — all after the truncated atlas. Directions count, part separation list, pivots: NOT VERIFIABLE.
- Painted-under FAIL in recovered heads 3-7: hollow black void under hair, no face/neck/shoulders painted under; rotating/lifting hair would expose void. No neck on heads 2-8.

## Vs locked design
- Match: white/silver bob, crimson eyes, purple present.
- Conflict: halo is brown rope-like tilted oval, no diamond at top (lock: complete thin gold halo, diamond top centre). Separate halo in 10 is eye-shaped with purple gems + dangling crystal (lock: no floating crystals; halo thin gold). Face younger/cuter, large eyes. Duplicate front heads at two scales; hair length/volume drifts between pieces. Body/cloak/scarf/boots/gloves/gold trim: not present in recovered data, cannot judge.

## Rig usability
- As-is: NO. Only a reference atlas fragment; no separable body parts, no pivots, no directions set, dirty alpha, painted-under voids.
- If full zip re-uploaded: re-inspect part list/directions/alpha/pivots/painted-under, then cleanup (alpha fringe, halo redesign to lock, painted-under neck/face) before rig test. Head pieces ~110px wide in atlas are usable master scale for ~150px-tall game character if cleaned.

## Files
- contact/numbered_recovered_parts.png — numbered recovered pieces.
- contact/partial_atlas_top220.png — recovered strip on checker.
- salvage_manifest.json — salvaged header manifest.
- extracted/ — partial atlas PNG only.
