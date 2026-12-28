# Elyra cycle17 integration prep (code-only, NOT adopted)

Date: 2026-12-28. **Prep only.** No assets copied into `game/`, no shipped
asset adoption, no git/commit/push, `workflows/` untouched, controller
unchanged. Every source set is a candidate with the user's look/identity
verdict owed; adoption needs the user's explicit go.

## Deliverables (this folder)

- `spriteframes-manifest.json` — schema `elyra-spriteframes-manifest/v1`:
  41 animations / 211 frames, each frame with evidence cell+master paths,
  SHA-256, byte size, dims, alpha bbox, layer paths, provenance, fps/loop,
  residency class, and proposed atlas page/col/row/region.
- `build_manifest_cycle17.py` — reproducible builder + dry-run
  (`python3 build_manifest_cycle17.py`, ~30 s, writes only this folder).
- `dry-run-report.md/.json` — loader-contract simulation: **PASS 47/47**
  (coverage, region bounds, uniqueness). Engine playback **NOT RUN**.
- `elyra_cycle17_loader.gd` — manifest-driven SpriteFrames builder
  prototype (evidence only, not wired). Takes already-loaded page
  textures (residency stays with controller/adapter), returns
  body/weapon/trail/halo SpriteFrames + errors/warnings, and fails
  closed to current art if manifest/pages are absent.

## Source sets mapped

| Animations | Source | Frames | Provenance |
|---|---|---|---|
| `idle_{a,b,c}_{s,n,w}` | `elyra-idlefix-cycle16` | 3 poses × 3 dirs × 4 | grounded cardinals, tear fix |
| `idle_{a,b,c}_{se,e,ne,nw,sw}` | `elyra-8dir-cycle16/idle` | 3 × 5 × 4 | DERIVED-3/4 / mirror (e), cycle15 base |
| `walk_{s,n,w,e}` | `elyra-final-cycle15/walk` | 4 × 8 | procedural warp; e = mirror. No cycle16 cardinal walk exists |
| `walk_{se,sw,ne,nw}` | `elyra-8dir-cycle16/walk` | 4 × 8 | DERIVED-3/4 |
| `attack_dual` + `_weapon` + `_trail` | `elyra-final-cycle15/weapon-dual` | 11 each | single 3/4-front dir. **No cycle16 weapon set exists** — latest available, labelled cycle15 |
| `static_{s,n,w}`, `halo_damage_{s,n,w}` (h0–h4) | `elyra-final-cycle16/layers` | 3 + 15 | registered semantic layers (skirt→body→scarf→core-glow→halo) |
| colour-lane static views | `elyra-final-cycle16/colour` | 3 | **alternate only**, see blocker 2 |

Timing proposals (not locks): idle 6 fps loop (matches controller),
walk 8 fps loop × 8f, attack_dual 12 fps × 11f ≈ 0.92 s chain
(hit frames f02/f05/f08/f09), static/halo 1 fps non-loop (frame-index
selection). Trail blanks on non-hit frames become a generated
transparent frame in the loader, keeping phase lock.

## Loader wiring plan (when/if user gives the go)

1. **Decide first** (blockers below): look (colour vs layers), idle pose
   A/B/C, feet-line unification, shard-layer reconciliation.
2. Pack adopted cells into the manifest's proposed atlas pages under
   `res://assets/characters/elyra_cycle17/atlas/` (grid col=frame,
   row=dir8 `s,se,e,ne,n,nw,w,sw` — same convention as today's
   `elyra_hd2d_controller.gd` `_add_layer_anims`, so AtlasTexture
   region logic is reused). Copy the manifest beside them; verify
   SHA-256 of every source frame against the manifest before packing.
3. Move `elyra_cycle17_loader.gd` to `game/scripts/hd2d/`, behind a
   default-off flag in the controller. Resident: one idle pose + walk
   (+static/halo); streamed: attack pages on combat entry, released on
   exit (existing residency groups). Other idle poses load on demand
   only — all-pages VRAM est. 105.5 MiB RGBA8+mips vs 57.0 resident +
   16.5 streamed (dry-run report; ETC2/ASTC import cuts ~4×).
4. Controller spec changes owed at wiring time: `walk` 4→8 frames,
   `attack_dual` 4f@14 → 11f@12 and front34-only coverage handling,
   `idle_<dir>` alias resolved from the chosen pose. Actions with no
   candidate set (run/dash/hurt/talk/kneel/death/ultimate, sword/scythe)
   stay on current `elyra_ch1` art — mixed look until those sets exist.
5. Composite-first runtime: one body AnimatedSprite3D + weapon/trail
   overlays in combat. Layered scarf/skirt/halo/core runtime is **not**
   wired by this prep: layer taxonomy differs per set (idle
   body/scarf/halo/core; walk skirt/body/scarf; static
   skirt/body/scarf/core-glow/halo_h0–h4) and runtime cell layers exist
   only for static + weapon (idle/walk/trail layers are master-only;
   downscale step owed if layered runtime is ever approved).
6. Independent code QC of loader + wiring (maker ≠ QC), then in-engine
   capture/playback, device and look verdicts — all **NOT RUN** here.

## Blockers / gaps (also in manifest `blockers_and_gaps`)

1. **Look verdict owed** on all candidate sets; strictly-final art = 0.
2. **Colour vs layers divergence**: cycle16 colour lane (crimson eyes,
   desaturated purple, shortened scarf, black lift, spine channel,
   124-col palette, composites only) and layers lane (registration +
   semantic split, shared-128 palette, pre-colour-fix colours) are
   divergent edits of cycle15. Neither contains the other; adopting a
   look requires merging/re-splitting the other lane first.
3. **Registration mismatch** (measured, dry-run report): static/layers
   cell feet bottom = 368 = controller pivot; idle bottoms 374–375,
   walk 369–378, attack composite 367–370. Unify to one feet line
   before adoption or accept per-action pivot offsets (visible pop on
   idle↔walk switches otherwise).
4. **Palette**: idlefix masters FAIL `--elyra-final` vs shared-128
   (off-palette, remap owed); 8-dir idle derived from pre-idlefix
   cycle15 base, so the tear fix is not in the diagonal base.
5. **Halo damage** (h0–h4) is static-view only and halo is baked into
   idle/walk composites — overlaying double-draws. Needs per-frame halo
   separation or h0–h4 composite variants.
6. **Weapon** single-direction, cycle15 body poses (pre-registration/
   colour), placeholder-remnant artefacts noted in its README.
7. **Shard reconciliation**: direction lock + controller show 12 white
   shards as separate sprites; candidate bodies bake zero crystals and
   the weapon is held daggers. Adoption must state how the 12-shard
   layer poses over new bodies (metadata re-author owed).
8. **Derived dirs** (diagonals, east mirror) are remap/mirror
   candidates, not authored turnaround.

## Verdicts

- Manifest built from on-disk files, hashes/dims verified: **PASS**
- Loader-contract dry-run (Python simulation): **PASS 47/47**
- GDScript prototype parse (Blazium 0.9.149 headless --check-only,
  isolated /tmp project): **PASS** (`gdscript-check.txt`)
- Engine integration/playback, device, playtest, listening: **NOT RUN**
- Independent code QC: **NOT RUN** (owed; maker conformance only)
- User look/identity verdict + adoption go: **NOT RUN / owed**
