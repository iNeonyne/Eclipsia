#!/usr/bin/env python3
"""Reusable writer-pack validator template (Eclipsia, Cycle 6 lead).

Copy into a cycle pack, edit CONFIG only. Checks candidate text
files; a PASS here is scripted evidence, never independent QC,
never final. NOT RUN != PASS: missing files fail loudly.
"""
import pathlib, re, sys

CONFIG = {
    # Files (relative to this script) whose text is player-facing.
    "player_text_files": ["../main/01-main-dialogue-text.md"],
    "speakers_allowed": {"elyra", "nia", "maren", "alba", "stage"},
    "max_chars": 90, "max_words": 15,
    # Early-reveal / scope breaks: must not appear in player text.
    "forbidden": ["aevon created", "seraphine protects", "respawn",
                  "cinder halo", "umbral lance", "eclipse requiem",
                  "tomas reed"],
    # §32 solid-weapon phrasing (silhouette names alone are legal).
    "forbidden_solid_weapon": ["blades hold", "blades sing",
        "looked at the blades", "her sword", "grips the", "hilt",
        "sheath", "scabbard", "draws her blade"],
    # Anchors that must survive polish (id -> substring).
    "required_anchors": {"ch1_sanc_009": "gaps between them",
                         "ch1_close_005": "my shards"},
    "require_play_window": False,  # True for side/lore string packs
}

def main():
    base = pathlib.Path(__file__).parent
    checks = []
    def ck(name, cond): checks.append((name, bool(cond)))
    text = ""
    for rel in CONFIG["player_text_files"]:
        p = base / rel
        ck(f"file present: {rel}", p.is_file())
        if p.is_file(): text += p.read_text() + "\n"
    low = text.lower()
    ids = re.findall(r"#id:([\w]+)", text)
    ck("unique dialogue IDs", len(ids) == len(set(ids)) and bool(ids))
    speakers = set(re.findall(r"#speaker:(\w+)", text))
    ck("speaker allowlist", speakers <= CONFIG["speakers_allowed"])
    lines = [l.split("#speaker:")[0].strip()
             for l in text.splitlines() if "#speaker:" in l]
    ck("box contract chars/words",
       all(len(l) <= CONFIG["max_chars"] and
           len(l.split()) <= CONFIG["max_words"] for l in lines))
    # Scan dialogue lines only: delta tables legitimately quote the
    # "before" text being removed.
    dialogue = " ".join(lines).lower()
    for bad in CONFIG["forbidden"]:
        ck(f"no early-reveal/scope: {bad}", bad not in dialogue)
    for bad in CONFIG["forbidden_solid_weapon"]:
        ck(f"§32 no solid weapon: {bad}", bad not in dialogue)
    for anchor_id, needle in CONFIG["required_anchors"].items():
        ck(f"anchor {anchor_id}", anchor_id in text and needle in low)
    if CONFIG["require_play_window"]:
        ck("play_window present", "play_window" in text)
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
    print(f"{len(checks)-len(failed)}/{len(checks)} checks PASS")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
