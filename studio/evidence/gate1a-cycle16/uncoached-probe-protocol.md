# Uncoached probe protocol + diary template (G2/G9, cycle16 maker)

> **Status: protocol only. Diary: NOT RUN.** No fresh player has run
> this; nothing here is playtest evidence. Gate 1A stays 0/2.
> Facilitator must not be the maker of the build under test
> (independent QC rule); Neonyne look/playtest verdict is separate.

## Setup (record before starting)

- Build: identified tree/APK hash, device model, marker_mode=Off,
  fresh save slot, no prior briefing beyond controls shown in game.
- Observer records timestamps; no hints, no pointing, no
  "try the gate" — interventions are logged as diary failures,
  not edited out.

## Tasks (any order after the meal opens the West)

1. Wake → first fight → shrine (marker-off legibility leg).
2. Alba's kitchen / first meal (West opens: `flag_region_west_open`).
3. Any-order West: Millow delivery, ford trader, cart — order is
   the player's choice; record the order actually taken (G1/G10).
4. Find a sanctuary and rest; find the barred orchard shortcut and
   describe what the game told you (border legibility, G2).
5. Reach Veywatch post and Aldenmere gate; describe why each is
   shut (sealed-by-story legibility). Note any walk-around on the
   bridge plain (known GAP-BRIDGE-PLAIN in the border register).
6. POI cadence: observer timestamps each new POI arrival;
   p90 inter-POI time must be ≤ 45 s to pass the G2 leg
   (geometry proxy cycle16: NN p90 6.20 s — human number owed).

## Diary template (one per tester, filed verbatim)

| Field | Entry |
|---|---|
| Tester / date / device / build hash | |
| Marker mode | Off |
| Task order actually taken | |
| Time per task + inter-POI times (s) | |
| Stuck points (where, how long, what resolved it) | |
| Border encounters (gate/shortcut/vista/bridge walk-around) | |
| Invisible-wall or walk-through-prop reports (place + prop) | |
| Placeholder sightings (match PH-id in placeholder-inventory.csv) | |
| Facilitator interventions (each = diary failure leg) | |
| Verdict per task: PASS / FAIL / NOT RUN | |

## Exit reading

G2 needs: marker-off completion + POI p90 ≤ 45 s measured on the
human run + no invisible-wall reports unexplained by the border
register. G9 needs: this diary filed + placeholder inventory
(`placeholder-inventory.csv`, 20 rows, 13 on main route,
strictly-final 0) driven to zero for shipped content at G1A-P.
Until a diary exists both stay NOT RUN.
