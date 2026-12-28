#!/usr/bin/env python3
"""Cycle 6 LORE validator: checks player-facing strings in strings.json
(not designer prose, fixing the Cycle 5 shallow-scan finding)."""
import json, pathlib, re, sys
H = pathlib.Path.home()
pack = H / "workspace/your_files/cycle6-writer/lore"
data = json.loads((pack / "strings.json").read_text())
md = (pack / "01-ch1-lore-polished.md").read_text()
gdd = (H / "workspace/ruinlight-design/gdd-canon.md").read_text()
env, codex = data["env"], data["codex"]
checks = []
def ck(name, cond): checks.append((name, bool(cond)))

ck("canon §31 present", "# 31. CYCLE 4 WRITER CANON INTEGRATION" in gdd)
ck("canon §32 shard law present", "# 32. SHARD-ASSEMBLED WEAPONS" in gdd)
ck("counts env=22 codex=7", len(env) == 22 and len(codex) == 7)
ids = [s["id"] for s in env + codex]
ck("IDs unique, env_/codex_ch1_ scheme",
   len(set(ids)) == len(ids) and all(re.fullmatch(r"(env|codex)_ch1_[a-z0-9_]+", i) for i in ids))
ck("no retired bark IDs", not any(i.startswith("bark_") for i in ids))
ck("all play_window ch1", all(s["play_window"] == "ch1" for s in env + codex))
ck("env gates in enum", all(s["gate"] in {"any", "pre-boss", "post-boss", "after-meet", "after-meal"} for s in env))
ck("env single line <100 chars", all("\n" not in s["text"] and len(s["text"]) < 100 for s in env))
ck("codex single line <160 chars", all("\n" not in s["text"] and len(s["text"]) < 160 for s in codex))
ck("every string verbatim in polished md", all(s["text"] in md for s in env + codex))

player = " ".join(s["text"] for s in env + codex)
# Guarded reveals / later-chapter content must not appear player-facing.
for bad in ["Aevon", "Seraphine", "Cinder Halo", "Umbral", "Eclipse Requiem",
            "Tomas", "respawn", "sanctuary will", "created me", "my creator"]:
    ck(f"no reveal/later content: {bad}", bad.lower() not in player.lower())
# §32: shards never read as a solid held weapon in player-facing lore.
for bad in ["sword", "blade", "scythe", "hilt", "grip", "sheath", "wield", "weapon"]:
    ck(f"§32 no solid-weapon wording: {bad}", bad not in player.lower())
shards = next(s for s in codex if s["id"] == "codex_ch1_shards")
ck("shard codex: white + gaps + scatter + not held",
   all(w in shards["text"] for w in ["White shards", "gaps", "scatter", "do not hold"]))
pools = next(s for s in codex if s["id"] == "codex_ch1_pools")
ck("pools codex: purple vs white shards distinct",
   "Purple" in pools["text"] and "shards stayed white" in pools["text"])
# Second Bowl consistency (lore side).
ck("no env text says 'second bowl' (title withheld)",
   "second bowl" not in " ".join(s["text"] for s in env).lower())
ck("notice_07 cycle5 wording, after-meal gate",
   next(s for s in env if s["id"] == "env_ch1_notice_07")["text"]
   == "SOUP POT SCRUBBED. SECONDS ARE NOT A DEBT.")
ck("notice_12 names no unmet person (no Alba pre-meal)",
   "alba" not in next(s for s in env if s["id"] == "env_ch1_notice_12")["text"].lower())
ck("Alba named only in after-meal codex",
   [s["id"] for s in env + codex if "alba" in s["text"].lower()] == ["codex_ch1_briarford"])
ck("pre/post-boss causeway notices are distinct gated rows",
   {s["id"]: s["gate"] for s in env if s["id"] in
    ("env_ch1_notice_11", "env_ch1_notice_12", "env_ch1_notice_13")}
   == {"env_ch1_notice_11": "post-boss", "env_ch1_notice_12": "pre-boss",
       "env_ch1_notice_13": "pre-boss"})
ck("briarford codex claims no register / no quest outcome",
   "register" not in next(s for s in codex if s["id"] == "codex_ch1_briarford")["text"].lower())
ck("veywatch codex claims no scout/orders knowledge",
   all(w not in next(s for s in codex if s["id"] == "codex_ch1_veywatch")["text"].lower()
       for w in ["scout", "orders", "captain"]))

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
print(f"{len(checks) - len(failed)}/{len(checks)} checks PASS")
sys.exit(1 if failed else 0)
