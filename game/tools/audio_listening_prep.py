#!/usr/bin/env python3
"""Cycle4 audio listening prep (no listening verdict: that gate is
Neonyne's ears). Audits REGISTRY.json against disk: missing files,
loudness outliers per tier, loop assets, duration extremes, and
emits a human checklist grouped for a single listening session.
Exit 1 only on missing/duplicate registry files."""
import json, pathlib, statistics, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REG = ROOT / "assets/audio/REGISTRY.json"
OUT = ROOT / "docs/AUDIO_LISTENING_PREP.md"


def main():
    data = json.loads(REG.read_text())
    assets = data["assets"]
    on_disk = {p.name for p in (ROOT / "assets/audio").rglob("*")
               if p.suffix in (".wav", ".ogg")}
    missing, seen, dup = [], set(), []
    for a in assets:
        if a["file"] in seen:
            dup.append(a["file"])
        seen.add(a["file"])
        if a["file"] not in on_disk:
            missing.append(a["file"])
    unregistered = sorted(on_disk - seen)
    peaks = [a["peak_dbfs"] for a in assets if "peak_dbfs" in a]
    med = statistics.median(peaks) if peaks else 0
    outliers = [a for a in assets
                if abs(a.get("peak_dbfs", med) - med) > 8]
    loops = [a for a in assets if a.get("loop")]
    lines = [
        "# Audio listening prep (Cycle4, generated)",
        "",
        "Verdict NOT RUN: listening is Neonyne's gate. This sheet",
        "only queues the session: play each group, note harsh/clip/",
        "loop-click/too-quiet, tick. Registry: "
        f"{len(assets)} assets, {len(loops)} loops, "
        f"median peak {med:.1f} dBFS.",
        "",
        f"- Missing on disk: {missing or 'none'}",
        f"- Duplicate registry files: {dup or 'none'}",
        f"- On disk, unregistered ({len(unregistered)}): "
        f"{unregistered[:8]}{'...' if len(unregistered) > 8 else ''}",
        f"- Loudness outliers (>8 dB from median): "
        f"{[a['id'] for a in outliers] or 'none'}",
        "",
        "## Session order (short to long, loops last)",
    ]
    for a in sorted(assets, key=lambda x: (bool(x.get("loop")),
                                           x.get("duration_s", 0))):
        lines.append(
            f"- [ ] `{a['id']}` {a.get('duration_s', '?')}s "
            f"peak {a.get('peak_dbfs', '?')} dBFS"
            f"{' LOOP: listen 2 cycles for click' if a.get('loop') else ''}"
            f" — {a.get('trigger', '')}")
    lines += ["", "## Checks per group",
              "- UI: tap/confirm/cancel distinct, none startling.",
              "- Combat: swing/hit/telegraph readable over music stem.",
              "- Loops: no click/gap at wrap, no obvious repeat <10s.",
              "- Ducking: dialogue/SFX over ambience (audio_duck).",
              "- Phone speaker + headphones, low volume pass."]
    OUT.write_text("\n".join(lines) + "\n")
    print(f"assets={len(assets)} loops={len(loops)} "
          f"missing={len(missing)} dup={len(dup)} "
          f"unregistered={len(unregistered)} "
          f"outliers={len(outliers)} -> {OUT.relative_to(ROOT)}")
    return 1 if missing or dup else 0


if __name__ == "__main__":
    sys.exit(main())
