# §31/§32 pointer coverage (measured live 2026-12-27) + insertion proposals

Method: literal `§31` / `§32` counts per manifest-cycle7 source file.
Note: gdd-canon itself scores 0/0 because its headings are "# 31." / "# 32."
(the canon source, not a pointer gap). Proposals only — not applied live.
Audit basis: cycle6-writer/qc-continuity-audit.md D-6 (§31 missing from
master docs) + D-14 (§32 missing from acceptance surfaces).

| slug | §31 | §32 | verdict |
|---|---:|---:|---|
| readme | 0 | 1 | add §31 pointer (D-6) |
| agent | 0 | 1 | add §31 pointer (D-6) |
| master (doc 00) | 0 | 1 | add §31 pointer in story/cast area (D-6) |
| gdd-canon | 0* | 0* | canon source ("# 31."/"# 32." headings) — OK |
| lore (doc 01) | 1 | 0 | add §32 pointer (D-14) |
| story (doc 02) | 2 | 0 | add §32 pointer (D-14) |
| chapter-outlines | 0 | 0 | outline-only; pointer optional |
| voice-cards | 0 | 0 | Repairer/Trader cards exist; add §31.2 ref at those cards |
| side-quests | 2 | 0 | OK (§31.3/§31.4 applied) |
| story-asset-list | 0 | 0 | optional |
| chapter1-dialogue | 0 | 0 | add play_window/§31 header note |
| chapter1-dialogue-game-format | 0 | 0 | add §31.3 play_window ref |
| dialogue-ch1 | 0 | 0 | draft; add §31 header note |
| gameplay (doc 03) | 0 | 1 | add §31 pointer (D-6) |
| mechanics-proposal | 0 | 0 | proposal doc; optional |
| crystal-forms | 0 | 2 | OK |
| west-map | 0 | 0 | map doc; optional |
| art (doc 04) | 0 | 1 | add §31 pointer (D-6) |
| technical (doc 05) | 0 | 0 | add §31 + §32 pointers (D-6/D-14; see also audit D-7) |
| apps | 0 | 0 | tooling doc — no pointer needed |
| roadmap (doc 06) | 0 | 0 | add §31 (via D-1 row) + §32.6 acceptance check (D-14) |
| decisions-handoff (doc 07) | 0 | 0 | settled-list gains §31/§32 (D-6/D-14) |
| decisions-needed | 0 | 0 | add settled §31/§32 line |
| progress / changelog | 0 | 0 | dated logs — no pointer needed |

## Exact one-line insertions proposed (coordinator/writers apply, then re-hash)
- §31 line (readme/agent/master/gameplay/art/technical canon lists):
  `Canon §31: Second Bowl is the one Ch.1 side quest (Tomas Ch.2+ quarantined); Ch.1 speaking ledger 2/2 full (Repairer + Trader), no ambient exception; Ch.1 text play_window: ch1.`
- §32 line (lore/story/technical/decisions docs):
  `Canon §32: weapons are gapped shard arrangements that visibly assemble/scatter — never a solid held weapon; §27 kits/numbers, §32 physical identity.`
- Doc06 acceptance (D-14): add to combat checklist + CF-1:
  `§32.6 freeze-frame test: any frozen frame shows countable gapped shards; forming/scattering travel visible; no solid placeholder blade passes Gate 1A.`
- Sequencing: apply pointers + D-1 BEFORE the Docs Space embed (APPLY.md
  step 1–2) or the embedded seed ships the known gaps; re-hash every touched
  slug in manifest-cycle7.json after editing. Counts 22/3/1 vs seed 28 are
  unaffected (edited docs were already "changed"), except match-seed docs
  (chapter-outlines/dialogue-ch1/mechanics-proposal) would flip to changed
  if edited — dialogue-ch1 header note would make it 23/2/1; record that.
