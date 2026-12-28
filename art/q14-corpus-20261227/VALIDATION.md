# Q-14 corpus validation — PASS

- Cases: 38 (unique ids, numbered 1-38)
- Case files hashed+checked: 70; envelope-ok: 44; intentionally corrupt/newer: 22
- Checks: manifest/expected JSON parses, sha256 per file, envelope checksum over raw payload,
  SaveData bounds mirror, corrupt cases corrupt for stated class, status vocabulary, spot invariants.
- NOT RUN: Unity/C# corpus runner, real-build seeding, device leg, independent QC. Python mirror validation is not gate evidence.

