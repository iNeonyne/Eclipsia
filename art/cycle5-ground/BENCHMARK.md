# Cycle 4 Ground/Level benchmark (≥3, corrected citations)

Scope: Q-2/Q-8 ground candidate pack only. Principles only, no assets
or layouts copied. Cycle3 QC FAIL on the CrossCode citation is fixed
below: the claim is narrowed to what the cited developer source
actually supports, and the unsupported Cycle3 URL is removed.

## CrossCode — discrete height levels (developer source)
- Technique: the map is modelled at multiple discrete height levels;
  entities navigate over different height levels (jump on a container,
  jump between containers, fall down), and the pathfinding graph
  (NavMaps) is expanded per height level with explicit jump-up edges
  where level changes are possible. The developers state this
  directly in their path-finding write-up:
  https://www.moddb.com/news/path-finding-in-crosscode
- Why it matters here: height/collision truth lives in discrete
  authored levels with explicit edges, not in sprite appearance.
  Where the drawn edge and the collision edge disagree, players
  misread height (a known CrossCode platforming complaint; not
  relied on as evidence here).
- Fit: our cliff-mesh + marsh footprint rule (drawn == blocking,
  explicit footprint rects mirrored in GroundField) is the same
  discipline at ground level. Reject: jump-platforming, NavMap
  adoption.
- Cost: already paid in cliff-mesh/Cycle3 marsh packs; Cycle4 only
  fixes texture wrap so the drawn footprint is not smeared.
- NOT claimed: per-level collision rendering, wall faces under every
  platform edge, or any visual-read guarantee — the cited source
  supports height levels + per-level navigation graph only. Visual
  read remains NOT RUN (walk/phone/grayscale proof owed).

## Eastward — inhabited detail density / colour zones
- Technique: settlements read through inhabited detail density and
  colour zones per place, near-zero repeated imagery in a city.
  https://playcritically.com/2021/10/22/eastward-review/
- Fit: Briarford/Millow/Veywatch district fields + habitat dressing,
  not more signposts. Cost: HIGH (bespoke art) — apply as
  density/variation budget per camera view. Reject: detail that
  fights combat quiet ground.

## Hyper Light Drifter — palette identity, reserved accent
- Technique: region palette/silhouette identity, quiet stretches
  between arenas, reserved accent colour, wordless guidance.
  https://www.deadgoodreviews.com/walkthroughs/hyper-light-drifter/
- Fit: ground value hierarchy + purple/red/white reserved meanings
  (canon); marsh must not borrow corruption purple (Cycle3 fix) and
  must not smear into an unreadable edge (Cycle4 wrap fix).
  Cost: LOW (discipline).

## Death's Door — loops and visible closed mouths
- Technique: serpentine loops opening shortcuts back to hub doors;
  visible-but-unreachable secrets tease later routes.
  https://www.xboxtavern.com/deaths-door-review/
- Fit: Q-8 crossings A2/E2/S2 as visible closed mouths + vista shelf
  teaser; sanctuary loop-backs. Cost: MED (geometry, mostly in Q-8
  pack, not integrated).

## Unity wrap semantics (technical source, not a game benchmark)
TextureWrapMode.Repeat tiles when UV is outside 0..1;
TextureWrapMode.Clamp stretches edge pixels outside 0..1:
https://docs.unity.com/en-us/engine/7000.0/script-reference/unityengine/texturewrapmode
Marsh quad UVs reach W*0.5 / H*0.5 (>1 on segments over 2u) while
the imported marsh .meta wrapU/wrapV = 1 (Clamp), so without the
Cycle4 runtime Repeat override the edge texels smear across the
footprint. In-engine visual proof: NOT RUN.
