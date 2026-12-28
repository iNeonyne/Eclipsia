# Shard-form sprite/VFX spec delta (Cycle 6) — 3 defects only

Base: `cycle5-shard-weapons/` (canon `5314a4ee…`, cast `731a6f91…`,
combat `fb48be12…`, qc `400e6e69…`). Canon §32 identity law + §27 kits
unchanged; nothing here is canon until coordinator records it. This delta
resolves QC blockers **B1, B2, B3 only**. B4 (skill allocations incl.
Dawnbrand), B5 (idle/orbit state machine), B6 (metrics block), B7
(palette ramp values) remain open — pack stays **candidate, FAIL to
build production art from** until B4–B7 + independent re-QC.

## D1 (=B1) Pool: 12 recommended — but the sheet has 3

New measured evidence (this cycle, alpha connected-components):
`Assets/Resources/Production256/CRY_ElyraWhiteShards_Sheet_256.png`
(3072×6144, sha256 `f0055db6…d666c`, byte-identical to the approved
elyra-c sheet) = 8×6 cells of 512×768, **every cell exactly 3 shards**
(component areas 987/756/404 px, identical all 48 cells — static layer,
no per-frame orbit motion). So:
- Combat's "existing idle-orbit count = 6" is false against the sheet.
- Cast's 12 (4L/5M/3S) is also not the sheet.
- §27 Dual = 3–4 segments **per blade** cannot be built from 3 total.
  The current layer is an identity candidate, not a weapon pool.

**Delta decision (coordinator to record): adopt cast's 12-pool
(4L/5M/3S)** — §32.4 Umbral regrowth + phantom/greatblade/wings need
leftover orbit shards (QC B1 reasoning stands) — **conditional on an
explicit orbit-layer re-author ticket**: 12-shard layer, same shard
family/palette/sockets, face/core never covered, phone-size clutter
test, cast side-by-side. Identity sheet is not silently overwritten;
until re-author passes QC, form art stays placeholder-only (§27.4) and
Gate 1A Dual/Dawnbrand art cannot start from this spec. If coordinator
instead picks 6 for countability, §32.4 regrowth wording + cast
lengths/allocations must be revised in the same ticket (QC condition).
Allocations at 12 (cast §4, unchanged): Dual 8 weapon + 4 orbit,
Sword 9 + 3, Scythe 10 + 2. Combat.md 6-count allocations are superseded
by this delta if 12 is recorded; combat's conservation/countability
tests re-run at 12.

## D2 (=B2) Swing truth: segmented translucent smear, shards on top

Single joint rule replacing combat §3 opaque smear **and** cast §3
ghost-only/stretch rule (both sentences deleted on unification):
- Active frames only: one translucent band **per shard path** (segmented,
  gaps between bands stay visible), rendered **under** the shard sprites
  (shards countable on top — §32.6 freeze-frame reading: smear is motion
  truth-teller, not weapon mass) and **under telegraph edges** always.
- Smear outer boundary = true hit arc (tip radius = arc radius);
  no hit in visibly empty space, no drawn danger outside the arc.
- Gap stretch at apex capped so band gaps never imply safe lanes inside
  the arc; cast's 1.6× stretch rule is deleted.
- Suppression order: smear/ghosts shed first under perf pressure;
  shard silhouettes and telegraphs never shed. If smear is cut entirely,
  gaps must close on active frames instead (combat fallback retained).
- Arbiter: combat §7.3 gap-honesty sim test (whiff-through-gap = FAIL),
  run at 16 facings when B6 lands. Alpha: smear is a VFX layer, exempt
  from sprite binary-alpha; shard sprites stay binary-alpha.

## D3 (=B3) Ultimate: same 12 shards, no echo shards

Echo shards deleted (countability + binary-alpha conflicts gone).
Ultimate = reallocation of the full pool, wider gaps, element rim:
| Form | Ult allocation (sums to 12) |
|---|---|
| Dual — Twin Seraphim | blades 3+3, phantom blades 2+2, wings 1+1 |
| Sword — Cinder Sovereign | greatblade 7, guard 1, wings 2+2 |
| Scythe — Pale Harvest | crescent 6, shaft 2, wings 2+2 |
Wings behind body silhouette, never cover face/core, telegraph edges
above ult glow. Self-damage fiction re-read: strain = holding all 12 in
maximal arrangement (no over-manifestation); cost shape unchanged
(capped, spread over 12 s, never below 1 HP, reducible) and canon
§3.4 "health **and/or repair-energy debt**" restored — HP-only
narrowing in combat §6 is withdrawn pending explicit decision.
Ultimate remains Ch.8; no Gate 1A scope change.

## Carried, not fixed here
B4 full 9-skill + 3-ult allocation table (Dawnbrand first — Gate 1A),
B5 orbit→assemble→scatter state machine, B6 single metrics block
(H in u, gap px source/world/device, morph phase table, buffer order),
B7 selout/shade ramp hex values + validator classification, Dual idle
edge (white-gold vs white). Next cycle: B4+B5 (buildability), then B6+B7.
