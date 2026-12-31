# Props + Environment Pipeline (2026-12-31)
Owner Mue2 env/art no characters, stopped until owner restart; Mue1 builds docs/tools only. GitHub centre read GITHUB-CENTER first, no forks, PR lane/mueX, Mue1 review/merge. QC lock >=85 visual+>=85 style, below85 do not show owner text only, money excluded, bans lifted merit, candidate!=done, POCO NOT RUN, Ch1 NOT READY Slice NOT PASSED final0.
## Research first
Octopath/Live A Live: sprite in lit 3D diorama, shrunk buildings, lamp pools, readability floor. Eastward/Sea of Stars: dense town detail, split pieces, normal light; reject multi-year hand scale/dynamic-light showcase. CrossCode/Chrono: town services, ledge secrets, calm ground busy objects. A Short Hike: flat masses pattern only where names material. Adopt context-first kits, fake pools, texel cohesion; reject grid arena, generic store kit final, alpha-blend foliage mass, per-prop hand normals.
## Inputs/gates
Map-planner Watabou natural adapted canon/height never grid, Azgaar region only. Briarford west ford/bridge -> curved street -> Market Green -> Alba's Hearth, terrace/stairs. Style bible 64 palette env21+reuse ramps, sprite80px/m env64px/m ratio0.8, door2m lamp3m eaves3.4/hero5 tree4-6, value character>interactive>dressing>ground, trim/shadow-gap no env shader outline.
Stages: 1 brief plot/neighbours/elevation/door-path/collision/scale/palette/light 2 layout greybox collision/nav/camera 3 taxonomy hero/modular/dressing/scatter budgets 4 block masses silhouette proof 1080 character-in-scene 5 detail 5 layers texture/trim/props/ground/light-life no noise 6 palette/atlas/merge MultiMesh chunk visibility LOD 7 day/sunset/night fake pools emissive windows temporal 8 validate tool + independent QC85 + owner + POCO.
## Prop rules
Context-first exact plot, pivot ground-centre/hinge/socket, forward -Z 1unit1m, chunky silhouette naming detail, contact shadow embed no floating, interactable accent+approach, collision proxy simpler, scatter no collision exclusion paths/doors/water, variation seed/tint/rot scale. budgets dressing50-400 scatter20-200 modular100-800 hero500-2500 tree300-1500 tris guardrail device decides. One atlas/material per kit, merge/instance draw before decimate.
## Tools free
Marmor/Python, layout-to-greybox, env_pipeline validator, Pixelorama/Krita, LDtk/Tiled, Laigter/SpriteFusion selective, Blazium, odiff, oxipng, perf-logger. Paid excluded.
## Proof
Briarford prop set manifest in studio/tools/env-pipeline/proof_briarford_props.json validate PASS mechanics, art scores text only below85, in-engine/POCO NOT RUN in this lane.
