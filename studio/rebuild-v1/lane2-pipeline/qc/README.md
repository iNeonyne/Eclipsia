# QC ledger — rules

One row per asset in `qc_ledger.csv`. Status flow:
`candidate -> qc_pass -> integrated -> device_proven -> final`.
Nothing skips a stage; candidate is never shown as done.

- QC bar: **>=75/100 to move on, everywhere** (one bar). Style-fit
  below 75 blocks at any total.
- Maker never self-QCs; `qc_reviewer` is a named independent reviewer.
- FAIL redoes the failing axis only, not the whole asset.
- `final` requires ALL of: validator PASS, independent QC PASS,
  integration, device proof for its class, **user look verdict**.
  The user's verdict is final over QC scores.
- `device_proof` stays `NOT RUN` until POCO FPS/thermal/touch is
  actually measured. Headless PASS never moves a gate.
- Candidates/legacy are excluded from exports; old differing versions
  are kept as variants (`variant_of`), never deleted on vague instruction.
