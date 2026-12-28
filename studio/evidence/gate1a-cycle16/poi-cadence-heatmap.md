# POI cadence heatmap (G2/G10, cycle16 maker)

Unique POIs n=15 (3 coincident aliases deduped in test), NN p90 6.20 s, max NN 6.80 s at 5.2 m/s authored speed (geometry proxy for POI p90 <= 45 s; marker-off human leg NOT RUN).

10 m bins; digit = POIs in bin, `.` = none. Rows z=-50 (north) to z=40 (south), cols x=-70..60.

```
z= -50 ..............
z= -40 ...........1..
z= -30 ..............
z= -20 ....12..11....
z= -10 .......1......
z=   0 ......1..3...1
z=  10 .....1.1......
z=  20 .......1......
z=  30 ..............
z=  40 ..............
```

Bins with POIs:

- x-30..-20, z-20..-10: enemy:ch1_battlefield_rusher
- x-20..-10, z-20..-10: western_shrine, briarford_sanctuary
- x-20..-10, z10..20: story:sq_second_bowl_millow
- x-10..0, z0..10: border:briarford.shortcut.orchard_gate
- x0..10, z-10..0: alba_door
- x0..10, z10..20: border:banner_road.shrine
- x0..10, z20..30: spawn
- x10..20, z-20..-10: zone:veywatch
- x20..30, z-20..-10: enemy:ch1_veywatch_caster
- x20..30, z0..10: story:sq_second_bowl_ford, story:sq_second_bowl_cart, enemy:ch1_ford_frontline
- x40..50, z-40..-30: border:veywatch.gate
- x60..70, z0..10: border:aldenmere.gate

Reading: POIs cluster on the Briarford/ford/shrine triangle; the two sealed gates (veywatch 48,-36; aldenmere 64,0) are the cadence edge (NN 6.2 s / 6.8 s) and the battlefield rusher (-30,-14) is the western edge. No NN desert >45 s exists in the authored set; empty bins north/south of town are dressing/outskirts, not authored POI space. Whether a marker-off player *finds* these is the uncoached probe (NOT RUN).
