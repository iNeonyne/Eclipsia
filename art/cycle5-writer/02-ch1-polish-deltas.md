# Cycle 5 — Chapter 1 dialogue/side-quest polish deltas (candidate)

Maker: main story+dialogue writer + side-quest writer (sequential
passes, depth 2/2 — see 05 independence limit). Text only, Ch.1
only. Base text: Cycle 4 pack (02 main dialogue 122 lines/30 IDs,
03 Second Bowl, 01 lore 22 rows + 6 codex) carried forward; deltas
below are the only Cycle 5 text changes. Each delta keeps ID,
speaker, trigger/gate, and play_window: ch1; changed IDs re-flag
translations. No new speakers (ledger stays 2/2), no new beats.

## Main dialogue deltas (3)

| ID | Cycle 4 | Cycle 5 | Why |
|---|---|---|---|
| `ch1_found_016` Nia | I carried them the whole way, did I not? Alone would have been fine. | I carried them the whole way. Alone would have been fine. | "did I not?" is Maren-register formality in Nia's mouth; her pride beat (§28.4 herb run) lands plainer. 57 chars. |
| `ch1_found_020` Nia | Nia. That is Maren Holt. Healer. He worries like it is work. | Nia. That is Maren Holt. Healer. Worrying is his work. | Removes near-duplicate of cut "worries professionally" idiom; concrete work language per her card. 54 chars. |
| `ch1_wake_003` Elyra | Memory... not found. | Memory... I cannot find it. | Cycle 4 flagged OS-report register in 002 but left it in 003; Elyra literal-first-person, same fact, no system voice. 27 chars. |

All other 119 main lines retained verbatim — anchors, voice
measures (Elyra ≈5.8, Nia ≈9.3, Maren ≈10.4, Alba ≈9.1 w/l),
unsaid-sentence leaks, and guard knowledge limits unchanged.
Dawnbrand by sanctuary resonance; naming after resonance, before
meal; no "El"; Maren suspects only; crystals white, corruption
purple observed only.

## Second Bowl deltas (2)

| ID | Cycle 4 | Cycle 5 | Why |
|---|---|---|---|
| `dlg_sq_west_second_bowl_offer_08` Elyra | Two bowls. Then the cart comes home. | Two bowls. Then we push the cart home. | Elyra must not state cart-home as fact before trader agrees (§4.4 eating-first); "we push" is plan, not future knowledge. 38 chars. |
| `bark_sq_west_second_bowl_alba_active_02` Alba | Cart will come home. It always does. | Cart comes home when it is fed, child. | "always does" generalises beyond witnessed Ch.1 and pre-empts trader agency; food-first is Alba's territory. Gate unchanged: state=active, ch1. 38 chars. |

Journal/codex/bark gates, title-withholding, objective staging,
abandon/re-accept, reward (knowledge+world only) unchanged from
Cycle 4 §3–§10. Repairer/Trader speak in quest scenes only.

## Lore deltas (1)

| ID | Cycle 4 | Cycle 5 | Why |
|---|---|---|---|
| `env_ch1_notice_07` | SOUP POT SCRUBBED. SECOND HELPINGS ARE NOT A DEBT. | SOUP POT SCRUBBED. SECONDS ARE NOT A DEBT. | "Second helpings" beside quest title "The Second Bowl" reads as quest hint on a board that must offer nothing; gate after-meal · ch1 unchanged. |

22 sign/grave/notice rows + 6 codex otherwise unchanged; 38 retired
bark IDs stay retired, never reused; zero ambient speakers.

## Integration note

Apply deltas on top of Cycle 4 text when patching `chapter1.ink`
/ string tables. Validator, early-arrival matrix, ink recompile,
phone-box: NOT RUN (owed post-patch, integrator).
