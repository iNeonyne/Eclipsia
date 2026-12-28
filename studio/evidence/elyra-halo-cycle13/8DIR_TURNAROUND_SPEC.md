# Elyra 8-direction turnaround — spec + candidate plan (cycle13)

> **D24 update (Neonyne, 2026-12-28, cycle 14): crystal companion/shards DITCHED/PAUSED — no floating crystals in Elyra idle design (idle expectation 0); 6 faceted white variant-B ditched/paused, not a lock. Candidates here with floating idle crystals are NON-CONFORMING for idle — rebuild owed, none final/integrated. Weapon-form shard assembly is an OPEN user decision; combat not redesigned. LEDGER D24 wins on conflict; `workflows/` sync owed.**

Date: 2026-12-28. **SPEC / CANDIDATE PLAN ONLY — no turnaround art is
authored in this cycle, nothing integrated, no `git add`/commit/push,
`workflows/` not touched.** Visual: `turnaround_8dir_candidate_plan.png`
(only the S slot shows an existing candidate; other slots are labelled
OWED — no rotated/mirrored fake turnaround).

Gates still open, blocking final (not blockout): **palette PENDING**
(placeholder ramps), **scarf clarification PENDING** (D22 purple
inside lining only — purple scarf out, replacement not invented),
**Neonyne look verdict PENDING** on rebuilt A/B/C + halo H0–H4.
**D22 locks for every direction: short BLUE spine core on upper
back, 3 segments (must read in back / three-quarter-back dirs;
front dirs show no chest core); NO ear units (resolved none —
remove source gold disc); purple inside lining only; dress gold
minimal; no centre panel; blue allowed per D21.** Current A/B/C
bodies are non-conforming (chest core/ear disc/purple scarf) —
rebuild before/with turnaround. Author turnaround as candidates
on placeholder ramps; re-ramp must remain a layer-local edit.

## Scope + phasing

| Phase | Set | Layers | Reads |
|---|---|---|---|
| 1 (this spec) | Idle A-family turnaround, 8 dirs | 8 body + 8 crystals12 + 8×4 halo (H0–H3; H4 = shared empty) = **48** | 8 dirs × 5 stages = 40 composites |
| 2a | Idle B ready, 8 dirs (only if combat needs facing) | 8 body + 8 crystals12 + 32 halo = 48 | 40 |
| 2b | Idle C gentle, talk subset {s, se, sw} | 3 body + 3 crystals12 + 12 halo = 18 | 15 |
| later | walk/run/combat actions | per action: 8 dirs × F frames body; halo/crystals follow head/orbit anchors, stages derived, never re-authored per stage | — |

Rationale: A is the neutral exploration idle and nearest to a true
front read, so it anchors the turnaround; B/C are context idles
(combat/dialogue) whose directional need is a gameplay call, not
assumed here. Talk subset {s,se,sw} matches the sprite validator's
authored-subset rule for interact/talk. 16-dir remains stretch: do
not author intermediates until the 8-dir turntable passes look verdict.

Existing A is **3/4 front, not a locked S frame** (head turned,
centre cloth panel debt from source). Phase 1 step 1 is authoring a
true S from A cleanup — fixing centre panel / black hems debt rather
than propagating it around the turntable.

## Cell, anchors, naming

- Cell **256×384**, transparent bg, binary alpha (0 semi-transparent
  px), feet baseline **y=368**, horizontal centre **x=128**, feet
  centre within ±16px of 128 (ready-stance WARN class excepted),
  halo top **≥ y=24**, body bbox inside x 16–240 so scarf/skirt tails
  don't clip on rotation. Same cell + baseline every dir/stage.
- Record per dir in the set manifest: head anchor, halo ellipse
  (cx, cy, rx, ry), crystal-orbit centre, feet centre. Halo/crystal
  layers are authored in cell space (not trimmed), so compositing is
  a straight alpha-over with no offsets.
- Naming (validator direction tokens, lowercase):
  `elyra_idleA_<dir>_body_256x384.png`,
  `elyra_idleA_<dir>_crystals12_256x384.png`,
  `elyra_idleA_<dir>_halo_h<0-3>_256x384.png`,
  composite `elyra_idleA_<dir>_candidate_h<0-4>_256x384.png`,
  `<dir>` ∈ `s se e ne n nw w sw` (validator `DIRS8` order).
  A stage counts present only when **all 8 dirs** carry it (partial =
  absent, so facing changes never pop halo stage).
- Composite order: crystals (back) → body (incl. scarf/skirt until
  split) → halo → crystals (front subset, if split; total stays 12).

## Per-direction visibility (authoring checklist)

| Dir | Face / eyes | Blue spine core (upper back, 3 segments, D22) | Scarf (⚠ colour/form pending clarification; not purple) | Skirt slit / boots | Ear units |
|---|---|---|---|---|---|
| s | full face, both crimson eyes | hidden (back); **no chest core** | front wrap, tail to her left (viewer right in A) | both slits, both thigh boots | **none** |
| se | 3/4 face, both eyes, far eye narrower | hidden/edge only; no chest core | tail trails back-left | lead leg forward read | **none** |
| e | profile, one eye | edge-on/partial at upper back — do not paint through to chest | trails behind back, must not hide spine core read | profile slit, boots overlap | **none** |
| ne | back 3/4, no face/eyes | **visible, 3 segments** (partial occlusion only if authored) | over back/shoulder, must not hide spine core | back skirt, boot backs | **none** |
| n | back, no face/eyes, hair back read | **visible, 3 segments, centred on upper back** | back drape, tail centre/back, must not hide spine core | back skirt + hems, heel backs | **none** |
| nw | back 3/4, no face | **visible, 3 segments** (mirror-side of ne, re-authored) | over back/shoulder, must not hide spine core | back skirt, boot backs | **none** |
| w | profile, one eye | edge-on/partial at upper back — do not paint through to chest | trails behind back, must not hide spine core read | profile slit, boots overlap | **none** |
| sw | 3/4 face, both eyes | hidden/edge only; no chest core | tail trails back-right | lead leg forward read | **none** |

Identity locks every dir: combat gown high-slit layered skirt,
armoured thigh boots, black cloth gloves gold trim, **dress gold
minimal**, **purple inside lining only <15%** opaque (purple scarf
out, ⚠ scarf clarification owed), black hems (no white/grey
lining), white hair, crimson eyes only where face visible,
**exactly 12 white crystals** separate layer (never purple, never
baked into body), **short blue spine core (upper back, 3 segments)
in back dirs, no chest core, no ear units, no centre panel**. Colour budget ≤64 opaque/composite (A/B/C candidate
level), placeholder ramps until palette pick.

## Halo per direction

- Halo is a world-horizontal ring: ellipse **shape stays near-constant**
  across dirs (fixed camera), centre follows head anchor; front arc
  (theta ≈ +60..+120 in cycle13 convention) is hair-occluded in front
  dirs and becomes the visible far arc in back dirs — author the full
  ring per dir, let hair occlusion come from layer order (halo behind
  hair mass where the arc passes behind the head; split halo back/front
  only if a dir needs the front arc over hair).
- **Crack azimuth is fixed in halo-local space** (cycle13 pattern:
  primary P, secondaries S1/S2, H3 missing segment — see README.md),
  so its apparent position rotates around the ellipse as she turns:
  plan schematic on `turnaround_8dir_candidate_plan.png` (shift +45°
  per dir step s→se→e→…). **Sign convention is a plan, not locked:**
  confirm rotation direction on the first authored se/sw pair against
  scarf-side asymmetry, then freeze it in the manifest — a mirrored
  crack is the classic turnaround defect.
- Derive H1–H3 per dir from that dir's H0 with the cycle13 theta
  method (recolour/remove only, on-ramp colours); never hand-redraw
  cracks per stage. H4 = empty layer, no file needed per dir beyond
  the shared empty.
- Stage is story-permanent/monotonic (D17): turnaround must read
  H0→H4 as humanity progression in every dir; no dir may look
  "more broken" than its stage (e.g. occlusion hiding the ring in
  back dirs must not fake H3/H4).

## Mirror policy

**No blind mirroring.** Scarf tail side, skirt slit, blue core,
ear unit and halo crack azimuth are asymmetric; the validator also
FAILs identical bytes serving two directions. Mirrored blockout is
allowed as a starting silhouette for se↔sw, e↔w, ne↔nw **only** if
then re-authored: scarf side, crack azimuth, core placement, hair
parting and trim corrected, and the pair passes the flip test below
as two distinct authored frames.

## Candidate production order

1. True **s** from idle A cleanup (fix centre panel, black hems;
   keep blue core, reduced gold, placeholder ear disc).
2. **se + sw pair** — lock crack-azimuth sign + scarf-side convention.
3. **e + w profiles** — hardest silhouette/core-occlusion read.
4. **ne + nw**, then **n** back read (hair/scarf/hems carry identity
   with no face/core).
5. Halo H1–H3 derived per dir (cycle13 method); crystals12 orbit
   per dir (6L/6R default front, orbit continues around back dirs —
   count stays exactly 12, component-verified on the layer).
6. Turntable contact sheet (8 dirs × H0, plus H3 row) dark 1x/2x +
   checkerboard; validator + metrics; **Neonyne look verdict**.
7. Only after verdict: B 8-dir / C subset / walk sets, integration.

Method per frame = same cleanup pipeline as A/B/C (generated
turnaround reference → background removal → **Unfaker** downscale/
quantize to placeholder ramps → cleanup → layer split).
**Pixel Snapper BANNED.** Generated sheets are reference only;
identity drift between dirs is the known failure mode — check
against A/B/C candidates, not against the generated sheet.

## Acceptance (maker conformance; look verdict is Neonyne's)

- [ ] 8/8 dirs present per layer/stage (validator `--directions 8`
      PASS, no duplicate-hash across dirs); B feet-centre WARN class
      documented if present, no FAIL
- [ ] Cell/baseline/anchors per above; halo top ≥ y=24 all dirs
- [ ] Exactly 12 crystal components per crystals12 layer; purple
      <15%; ≤64 colours; 0 semi-transparent px
- [ ] Flip test: adjacent dirs read as 45° rotation steps, no dir
      duplicates a neighbour, scarf/crack side consistent all the way
      around (full 360° loop back to s)
- [ ] H0 composite per dir == body+crystals+halo_h0 exactly;
      alpha monotonic H0=H1>H2>H3>H4 empty per dir
- [ ] Readable at 1x on dark + checkerboard; back dirs identifiable
      as Elyra without face (spine core read in back dirs)
- [ ] Palette + scarf clarification flagged pending in manifest (ear resolved none, D22); spine core 3 segments in back dirs, no chest core/ear disc/purple scarf;
      no integration / asset push without explicit approval

## Owed / NOT RUN

- All 7 non-s dirs + true s: **NOT AUTHORED** (plan only)
- B 8-dir, C subset, walk/action sets, 16-dir: **NOT RUN**
- Palette pick, scarf clarification, look verdict on rebuilt bodies: **PENDING user** (ear resolved none, D22)
- Integration: **NOT RUN** (explicit approval required)
