# 135 — Motion Take Ledger (Light)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: motion reference takes + take ledger for the 2D cast — walk/attack/hurt takes, naming, timing record, accept/reject bookkeeping. Cast contract = 121, weapon/shard layer = 123, video-watch review = 130, art review protocol = 126, combat feel/timing = 25/07, verdict system = 58. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = motion-take maker; unblock = body evidence (moving captures, §9).

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

## 1. Purpose — light version, one gap

Sprite owners decide what a frame must be (`121` cell/directions/state sets, `120` cleanup, `31` identity, `123` weapon layer, `25`/`07` combat timing). Nobody owned the **reference take**: the short moving candidate — walk cycle, attack swing, hurt flinch — that proves a set of stills actually moves, nor the ledger that stops take 3 quietly replacing take 2 with nobody able to say which one Neonyne saw.

This file is that bookkeeping, deliberately light: one ledger, one naming rule, one timing record per take. It defines no new look, frame count, or damage window; owner files govern their subjects under
`../studio/OPERATING-CONTRACT.md` §1 (7-step order). A take is **reference evidence**, not a shipped asset: accepting a take (§7) means "animate/produce against this motion", never "these pixels are final" and never a device/playtest verdict.

Scope: idle (A/B/C context idles, D20), walk, attack, hurt
takes for Elyra, named/background NPCs, enemies, elites, bosses. Idle/run/cast/death reuse the same ledger format when produced, but are not owed by this file. Out of scope: 3D rig takes (`05`), cutscene staging (`55`), VFX construction (`15`), audio sync (`14`), and any claim from stills about motion.

## 2. What a take is

- **Take** = one immutable moving candidate for one character × one state, covering its full direction set (§5), at a recorded frame count and playback timing (§3), shown as video/GIF + contact sheet (§6). Change any pixel, frame, or timing and it is a **new take** with a new number — takes are never edited in place.
- **Reference take** = a take Neonyne has verdict-passed (§7) as the motion to match. Production frames register to it; it does not replace `121` validation of the produced frames.
- One take, one state. A walk+attack combo clip is two takes (the transition is reviewed in-game, not smuggled into either ledger row)
- Source may be hand-drawn frames, cleaned AI frames (`120`), Pixelorama sheet playback (`127`), or in-engine capture (`128`); the ledger records the source, the verdict judges the motion.
**Provenance per direction/frame is mandatory:** hand /
derived / mirrored / transform- or procedurally-generated,
named in the row — derived diagonals or procedural
attack/hurt (cycle-20 Elyra candidate limits) must never be
ledgered or verdict-claimed as hand-authored turnaround.
That candidate set is validator-PASS, look NOT RUN, not a
reference take and not integrated until Neonyne passes it (§7).

## 3. Timing and frame counts

Frame counts per direction are `121` §3 `[Proposal]` counts — this file records timing against them, it does not re-decide them:

| Cast | Walk | Attack | Hurt |
|---|---|---|---|
| Elyra | walk 6 (run 6 separate take) | light 5, heavy 6 | 2 |
| Named NPC | 6 | — (hurt/flee 2 if combat-adjacent) | 2 |
| Background NPC | 4 | — | — |
| Standard enemy / elite | walk/chase 6 | 5 (telegraph pose held ≥0.45 s — timing, not frames) | 2 |
| Small enemy | move 4 | 4 | 1 |
| Boss | move 6 | A/B/C 6 each | 2 |

Timing record per take `[Proposal]` defaults, overridden only by the owner (`25` combat feel, `07` windows) and then recorded, not assumed:

- **Walk:** seamless loop; default 6 frames @ 10 fps = 0.60 s/cycle (4-frame background walk @ 8 fps = 0.50 s). Foot-contact frames are named in the ledger (default contacts = frames 1 and 4 of 6) and stride must match ground speed — foot-slide is a defect (§8), and the fix is stride/timing, never per-frame bounding-box scaling (`121` §1). Head height and sole line register every frame (±2 px).
- **Attack:** non-looping; ledger records phase frames — windup / contact / recovery (e.g. light 5 = windup 1–2, contact 3, recovery 4–5) — plus total duration and the contact timestamp. Telegraph holds, hitstop, cancel windows belong to `25`/`07`/`70`; the take must *show* them at the recorded timing, and a take played at the wrong speed is not evidence for any of them.
- **Hurt:** 2 frames (1 small enemy) = flinch + settle; ledger records hold duration and return-to-idle/walk behaviour. Hurt flash (≤0.1 s tint) is a material state (`121` §4), not extra frames, and RED stays reserved for telegraphs — a hurt take must not read as one.
- Every take states fps **and** per-frame holds if uneven; "looks fine in the editor" without recorded timing is not a take.

## 4. Naming and ledger format

Take ID (also the evidence filename stem):

```
<char>_<state>_<takeNN>_<YYYYMMDD>     e.g. elyra_walk_t03_20261228 <char>_<state>-<variant>_<takeNN>_<YYYYMMDD>   e.g. elyra_attack-light_t02_20261228
```

`char` = stable cast slug, `state` = `121` §3 state token (`walk`, `attack-light`, `attack-heavy`, `hurt`, enemy `attack-a`…), `takeNN` counts up per char×state and is never reused, even for rejected takes. Direction is **not** in the take ID — a take covers its direction set; per-direction files append `_<dir>` (`_se`).

One ledger row per take (Markdown table or CSV, one file per character, kept with the evidence bundle):

| Field | Content |
|---|---|
| `take_id` | as above; immutable |
| `char / state / dirs` | slug, state token, direction set actually shown (`8`, subset per `121` §3, mirrors listed) |
| `source` | hand / derived / mirrored / procedural (per dir/frame) / AI-cleanup `120` / Pixelorama `127` / engine `128`; tool + version if relevant |
| `frames / timing` | frames per dir, fps, holds, loop or one-shot, total duration |
| `key_frames` | walk contacts, attack windup/contact/recovery, hurt flinch frame |
| `registration` | cell/pivot check vs `121` §1–§2 (pass/defect list, §5) |
| `weapon_sync` | layer version + anchor key check vs `123` (§5), or `n/a — no weapon state` |
| `identity_side` | PB-D2/PB-D4 side or LEDGER D24/D25 side (flag above) |
| `evidence` | path to video/GIF + contact sheet + capture notes (§6) |
| `agent_review` | `RECOMMEND` / `REJECT` + defect list (§7) — never a pass |
| `user_verdict` | Neonyne `PASS` / `FAIL` / `PENDING` + date + exact words if given |
| `status` | `candidate` / `reference` / `rejected` / `superseded-by <take_id>` |
| `supersedes / notes` | previous take replaced, known defects carried or fixed |

A row with empty `evidence`, `timing`, or `user_verdict` is an unfinished row, not an approved take. Rejected and superseded rows stay in the ledger — deleting them deletes the reason the next take exists.

## 5. Registration: 8 directions (121) and weapon layer (123)

- **Directions = `121` §2, pointer only:** guaranteed order `s se e ne n nw w sw`, 45° sectors, turn hysteresis +5°, cardinals approved before diagonals, `n` must still name the character. 16-dir is stretch only after a complete validated 8-dir set; partial 16 is forbidden. A take missing a direction is incomplete, not "front view from all angles".
- **Registration = `121` §1:** shared 256×384 cell, feet origin (128, 368), sole line y=368 ±4 px, head height ±2 px across frames and directions. Walk takes are checked at contact frames first — bob, drift, or a floating sole there fails the whole cycle.
- **Mirroring = `121` §2 mechanism:** body layer flipped about cell centre-x, logged asymmetries (scarf side, parting, weapon hand, DMG side) composited unmirrored or Neonyne's flip acceptance recorded. Byte-identical mirrored files are copies, not mirrors. The ledger lists which directions are mirrored and their overlays.
- **Weapon/shard sync = `123`, pointer only:** weapon layer is a separate sprite set on the **same timeline** as the body take — anchor keys addressed `state/dir/frame`, hand anchors read from the body frame, contact frame / lock glint / hitstop sharing one timeline (`123` §5.3–§5.4). The take is reviewed composited (behind-body → body → front, `121` §5); a body-only attack take with the weapon "to be added later" cannot be verdict-passed as an attack reference. Idle shows 0 floating crystals (D24), Dual daggers combat-only (D26); weapons never baked into the body cell.
- DMG0–DMG4 overlays (`121` §4) add no takes: a hurt/walk take is reviewed at DMG0, overlay registration defects are logged against the overlay, not fixed by redrawing the clip per stage.

## 6. Evidence and video-watch (130)

- Motion is judged from motion: review follows **`130` (video-watch)** — watch the full take at recorded speed first, then slow/stepped for contacts and phase frames. Stills and contact sheets support a verdict; they never substitute for watching (`126` §1.1)
- Evidence per take: playable clip (video or GIF) per direction set or one 8-dir turntable-style clip with directions labelled, contact sheet of every frame, and a note of playback fps/holds actually used. In-engine captures state scene/camera; editor previews state zoom — phone-size readability is not certified by either (device gate NOT RUN, §9)
- Timestamps in defect notes (`0:01.2 se contact — sole floats`) so Neonyne can find the exact frame without re-watching blind.

## 7. Accept / reject vs user verdict (PB-D14)

Three separate fields, never merged (`126` protocol, `58` §11A):

1. **Maker conformance** — maker checks §3/§5 against owner files before showing anything; failures are fixed or declared in `notes`.
2. **Agent review** — reviewing agent watches per `130`, writes a defect list citing locks, and records `RECOMMEND` or `REJECT` (reject = named defects to fix, with timestamps). Per PB-D14 there is **no independent art-QC gate**: an agent cannot pass, approve, or block a take on taste, and `RECOMMEND` is not approval.
3. **Neonyne verdict** — `PASS` / `FAIL` on that exact take ID, recorded verbatim with date. Only a PASS promotes `status` to `reference`. Approval covers that take only: another character, another state, or changed pixels/timing needs its own verdict (cf. Elyra-only approval scope, `126`). Authorisation to make or fix takes is not completion and does not authorise pushing or publishing 2D/3D assets.

A `REJECT` take is superseded by a new take number addressing the defect list; a `FAIL` verdict likewise. Nobody re-labels a rejected take as reference because the replacement is late.

## 8. Failure modes

| Failure | Symptom in the take | Route |
|---|---|---|
| Foot-slide | contacts move against ground speed | stride/timing fix §3; never bbox-normalise (`121` §1) |
| Bob / jitter | head height or sole line wanders >±2 px | re-register frames to pivot (`121` §1) |
| Loop pop | last→first frame jump in walk | fix seam frame/contact symmetry; re-record loop point |
| Direction drift | diagonal reads as cardinal, `n` anonymous | `121` §2; cardinals first, then diagonals |
| Mirror copy | mirrored dir byte-identical / asymmetry flipped | `121` §2 overlay mechanism; validator hash check |
| Weapon lag | shard/dagger trails or leads hand, contact frame mismatch | anchor keys vs `123` §5; one shared timeline |
| Baked weapon | weapon/shards inside body cell | split layer (`123`); take rejected, not patched |
| Telegraph read | hurt/attack flash reads as RED telegraph | RED reserved (`121` §4/§6); retint, re-time |
| Speed lie | clip shown faster/slower than recorded timing | re-export at ledger fps; verdict void for that showing |
| Silent replacement | new motion under an old take ID / deleted row | new take number + `supersedes`; ledger is append-only |
| Verdict creep | agent `RECOMMEND` quoted as approval | PB-D14 §7; only Neonyne PASS promotes to reference |
| Identity smuggle | take shows idle crystals / chest core / ear units | FAIL vs D24–D26 locks; takes never redefine identity |

## 9. Checklist and gates

Per take, before it is shown for a verdict:

- [ ] Take ID + ledger row created; previous take linked via `supersedes`
- [ ] Full direction set shown or `121` §3 subset declared; mirrors + overlays listed
- [ ] Frame count = `121` §3; fps/holds/loop/duration recorded; key frames named
- [ ] Contacts, sole line, head height registered (`121` §1); loop seam checked
- [ ] Weapon layer composited and anchor-synced (`123` §5) or `n/a` justified
- [ ] `identity_side` recorded; no baked weapon/shards; RED only as telegraph
- [ ] Clip + contact sheet in evidence; watched at speed, then stepped (`130`)
- [ ] Agent review defect list written; `RECOMMEND`/`REJECT` recorded, not a pass
- [ ] Neonyne verdict recorded verbatim on the exact take ID, or `PENDING`

| Gate | Claim | Status |
|---|---|---|
| MT1 | Elyra walk/attack-light/attack-heavy/hurt reference takes verdict-passed | NOT RUN 2026-12-28 |
| MT2 | NPC/enemy/boss walk/attack/hurt takes per §3 tiers | NOT RUN 2026-12-28 |
| MT3 | Weapon-layer sync shown composited in attack takes (`123`) | NOT RUN 2026-12-28 |
| MT4 | In-engine / on-device motion readability at phone size | NOT RUN 2026-12-28 |

Unblock for MT1–MT3 = take evidence bundles + Neonyne verdicts in the ledger; MT4 additionally needs a device run. No gate is passed by this file existing, by stills, or by an agent recommendation.
