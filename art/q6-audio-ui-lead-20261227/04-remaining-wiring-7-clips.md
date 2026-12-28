# 04 — Exact remaining wiring list: 7 unwired clips (116/123 → 123/123)

Verified today: none of the 7 ids appears in any `.cs` under `Assets/`
(grep, read-only); all exist in `audio_registry.json` + Resources clips,
original synth, licence clean. API: `ProductionAudio.Play(key, volume)`
(+ priority duck 35% / dialogue 55% already in engine). **Rule: wire only
when the owner system lands with its visual twin — never to a proxy
event, never fake a channel.** Each row = one maker ticket + test.

| Clip (dur, peak) | Blocker / owner system needed | Exact wiring when unblocked | Visual twin (must ship same ticket) | Proof |
|---|---|---|---|---|
| `sfx_analysis_complete` 0.6 s, −10 dBFS | No analysis system (registry trigger "analysis complete") | Analysis-complete event → `Play` once, tier 3, no duck | Analysis indicator state change | Event fires once per completion; muted-play twin check |
| `sfx_repair_start` 0.7 s, −9 | Repair is instant; no channel/start state | Only if repair becomes channelled: channel-start event → `Play`; if repair stays instant, **cut clip** (tombstone registry row) instead | Repair motes + channel bar | Start cue syncs ≤1 tick with bar; interrupt stops cleanly |
| `sfx_sanctuary_repair_confirm` 1.2 s, −8 | Sanctuary rest row informational; no repair service action | Sanctuary repair-service confirm action → `Play`, distinct from heal/save cues | Service confirm state + cost/result text | Confirm only on actual repair transaction, not row focus |
| `sfx_gate_resonance_denied` 0.5 s, −8 | Gates block silently; no denied event | Gate interaction while locked → denied event → `Play`, tier 1 (denied never culled), throttle repeat bumps | Locked motif + reason text (denied shows reason, never silence) | Locked-gate bump: cue+reason same frame; open gate uses `sfx_gate_resonance_open` only |
| `sfx_pickup_material` 0.4 s, −10 | No pickup/material system | Material pickup grant event → `Play`, tier 3, retrigger cap for multi-pickup | Pickup mote + toast with material name/count | Toast and cue paired; inventory count matches grants |
| `sfx_level_up` 1.3 s, −7 | No XP/level path in Ch.1 | Level-up event (post-Ch.1 progression) → `Play`, tier 2, duck music briefly | Level-up burst + level number | Fires once per level, incl. multi-level grant = one cue |
| `sfx_skid` 0.45 s, −11 | No skid/stop-slide state in controller | Skid state entry (speed+turn threshold) → `Play`, surface variant later; exit cuts tail | Skid dust streak | No cue on normal stop/dash; dust+cue start together |

## Closure sequence (integrator, in order)

1. Fix `Tools/validate_audio.py` master paths + ledger stale
   "102 wired / 9 unwired" unit string; re-run `--lufs` green on frozen
   tree (currently NOT RUN — known crash).
2. Land owner systems above (gameplay tickets, not audio tickets);
   wire clip + visual twin + registry trigger update in same change.
3. Re-derive wired count from code (grep `Play("sfx_…")` reachability),
   update ledger; 123/123 only when all 7 rows pass proof column —
   or fewer if `sfx_repair_start` is cut (then 122/122, tombstoned).
4. Listening (01) + POCO session (Q-14 checklist 03) + independent QC
   per set before any final promotion. Wired ≠ final.
