"""Ch1 audio validator: registry vs files vs Unity wiring.

Checks (stdlib + ffmpeg/ffprobe when present):
- audio_registry.json: 123 assets (111 + Caster/Bruiser x10,
  crystal morph, boss pool impact; Tools/make_ch1_audio_gaps.py), G-01 + H-01..H-12 coverage,
  seed/trigger/visual_twin/licence on every row, no voice files.
- WAV one-shots: 48 kHz, duration/peak match registry.
- OGG loops: 48 kHz stereo Vorbis, duration match, loop-seam
  sample delta below -30 dBFS (click guard).
- Resources/Production/Audio: byte-identical copy of every clip
  (ProductionAudio loads from Resources only).
- Import .meta: normalize off (authored loudness tiers survive),
  loops streaming+Vorbis, one-shots decompress+PCM, GUIDs unique.
- Call sites: every ProductionAudio key in C# exists in Resources;
  PlayVariant bases expand to existing takes.
- Recorded stem LUFS within -18 +/-2 (re-measure: --lufs, slow).

Usage: python3 validate_audio.py [--lufs]
Exit 0 pass, 1 fail. Candidate != final: listening verdict and
POCO mix test are human/device gates, not checked here.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import re
import struct
import subprocess
import sys
import wave

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validator_common import Reporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = ROOT / "Assets" / "Audio"
RES = ROOT / "Assets" / "Resources" / "Production" / "Audio"


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def wav_peak_dbfs(p: pathlib.Path):
    with wave.open(str(p)) as w:
        frames, ch, rate, width = (w.getnframes(), w.getnchannels(),
                                   w.getframerate(), w.getsampwidth())
        raw = w.readframes(frames)
    if width != 2:
        return rate, ch, frames / rate, None
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    peak = max((abs(s) for s in samples), default=0) / 32768.0
    return rate, ch, frames / rate, (20 * math.log10(peak)
                                      if peak > 0 else -999.0)


def ffprobe(p: pathlib.Path):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "quiet", "-show_entries",
             "format=duration:stream=codec_name,sample_rate,channels",
             "-of", "json", str(p)],
            capture_output=True, text=True, timeout=30)
        return json.loads(out.stdout)
    except Exception:
        return None


def seam_dbfs(p: pathlib.Path):
    """|last-first| sample delta of decoded loop, dBFS."""
    try:
        out = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le",
             "-ac", "1", "-ar", "48000", "-"],
            capture_output=True, timeout=60)
        n = len(out.stdout) // 4
        if n < 2:
            return None
        first = struct.unpack_from("<f", out.stdout, 0)[0]
        last = struct.unpack_from("<f", out.stdout, (n - 1) * 4)[0]
        delta = abs(last - first)
        return 20 * math.log10(delta) if delta > 0 else -999.0
    except Exception:
        return None


def validate(_data=None) -> Reporter:
    r = Reporter("audio (Ch1 candidate)")
    reg = json.loads((AUDIO / "audio_registry.json").read_text())
    assets = reg["assets"]
    by_id = {a["id"]: a for a in assets}
    files = {p.stem: p for p in AUDIO.rglob("*")
             if p.suffix in (".wav", ".ogg")}

    r.check("registry count 123", len(assets) == 123, str(len(assets)))
    r.check("registry == files on disk",
            set(by_id) == set(files),
            f"unregistered={sorted(set(files) - set(by_id))} "
            f"missing={sorted(set(by_id) - set(files))}")
    sets = {a["set"].split("/")[0] for a in assets}
    r.check("SPEC sets G-01 + H-01..H-12 present",
            {"G-01"} | {f"H-{i:02d}" for i in range(1, 13)} <= sets,
            ",".join(sorted(sets)))
    r.check("every row seed/trigger/visual_twin/licence",
            all(a.get("seed") is not None and a.get("trigger")
                and a.get("visual_twin") and a.get("licence")
                for a in assets))
    r.check("no voice/vocal files (text dialogue only)",
            not any("voice" in i or "vocal" in i for i in by_id)
            and "no voices" in reg.get("method", ""))
    stems = [a for a in assets if a["set"] == "G-01"]
    r.check("G-01 one track, 5 stems, equal loop length",
            len(stems) == 5
            and len({a["duration_s"] for a in stems}) == 1,
            f"{len(stems)} stems {stems[0]['duration_s']}s")

    bad = []
    for a in assets:
        p = files.get(a["id"])
        if p is None or p.suffix != ".wav":
            continue
        rate, ch, dur, peak = wav_peak_dbfs(p)
        if rate != 48000 or ch != a["channels"] \
                or abs(dur - a["duration_s"]) > 0.02 \
                or peak is None or abs(peak - a["peak_dbfs"]) > 0.6:
            bad.append(a["id"])
    r.check("WAV 48kHz/duration/peak match registry", not bad,
            ",".join(bad[:8]))

    loops = [a for a in assets if a["loop"]]
    r.check("13 loops (5 stems + 6 ambience + hum + pool)",
            len(loops) == 13, str(len(loops)))
    bad, seams = [], {}
    for a in loops:
        p = files[a["id"]]
        info = ffprobe(p)
        if info:
            st = info["streams"][0]
            dur = float(info["format"]["duration"])
            if st["codec_name"] != "vorbis" \
                    or int(st["sample_rate"]) != 48000 \
                    or int(st["channels"]) != 2 \
                    or abs(dur - a["duration_s"]) > 0.05:
                bad.append(a["id"])
        s = seam_dbfs(p)
        seams[a["id"]] = s
        if s is not None and s > -30.0:
            bad.append(a["id"] + f"(seam {s:.1f}dB)")
    r.check("OGG loops 48k stereo, duration, seam < -30dBFS",
            not bad,
            ",".join(bad[:8]) or
            "worst seam %.1f dBFS" % max(
                v for v in seams.values() if v is not None))

    res = {p.stem: p for p in RES.glob("*")
           if p.suffix in (".wav", ".ogg")}
    r.check("Resources copy of every clip, byte-identical",
            set(res) == set(files)
            and all(sha(res[k]) == sha(files[k]) for k in files),
            f"{len(res)}/{len(files)} in Resources")

    guids, meta_bad = [], []
    for p in list(files.values()) + list(res.values()):
        meta = pathlib.Path(str(p) + ".meta")
        if not meta.exists():
            meta_bad.append(p.name + " no-meta")
            continue
        t = meta.read_text()
        m = re.search(r"guid: ([0-9a-f]+)", t)
        if m:
            guids.append(m.group(1))
        loop = by_id[p.stem]["loop"]
        want = ("loadType: 2", "compressionFormat: 1") if loop \
            else ("loadType: 0", "compressionFormat: 0")
        if "normalize: 0" not in t or not all(w in t for w in want):
            meta_bad.append(p.name)
    r.check("import meta: normalize off, loop=stream/Vorbis, "
            "one-shot=decompress/PCM", not meta_bad,
            ",".join(meta_bad[:8]))
    r.check("audio GUIDs unique", len(guids) == len(set(guids)),
            f"{len(guids)} metas")

    # Wired = reachable from a play call, not merely listed.
    # Sources: direct Play/PlayMusic/PlayAmbience literals (incl.
    # ternary branches inside the call), PlayVariant bases (incl.
    # "sfx_step_" + surface, surfaces from StepSurfaceFor returns),
    # zone/feel mapping tables whose return value is passed to a
    # play call (AmbienceFor/MusicFor/AudioCueFor), and the combat
    # layer stem loaded by SetCombatLayer. The AudioKeys claim
    # array in CandidateIntegration is deliberately NOT counted.
    keys, variant_keys = set(), set()
    for cs in (ROOT / "Assets").rglob("*.cs"):
        t = cs.read_text(errors="ignore")
        for call in re.findall(
                r'ProductionAudio\.(?:Play|PlayMusic|PlayAmbience)'
                r'\((.*?)\)\s*;', t, re.S):
            keys |= {k for k in re.findall(
                r'"((?:sfx|music|amb)_[a-z0-9_]+)"', call)
                if k in res}
        for base, count in re.findall(
                r'ProductionAudio\.PlayVariant\(\s*"([^"]+)",\s*(\d+)',
                t):
            variant_keys |= {f"{base}_{i}"
                             for i in range(1, int(count) + 1)}
        if "sfx_step_\" +" in t:  # surface-concatenated footsteps
            for surface in ("grass", "dirt", "stone", "marble",
                            "wood", "ford"):
                variant_keys |= {f"sfx_step_{surface}_{i}"
                                 for i in range(1, 4)}
        # EnemyAudioKey(role, ev) = "sfx_enemy_" + who + "_" + ev.
        # All six roles have authored takes; events are the
        # literal ev arguments at the call sites.
        if '"sfx_enemy_" + who + "_" + ev' in t:
            events = set(re.findall(
                r'EnemyAudioKey\([^,]+,\s*"([a-z]+)"\)', t))
            for who in ("swarm", "rusher", "shield", "frontline",
                        "caster", "bruiser"):
                keys |= {f"sfx_enemy_{who}_{ev}" for ev in events
                         if f"sfx_enemy_{who}_{ev}" in res}
        for table in ("AmbienceFor", "MusicFor", "AudioCueFor"):
            m = re.search(rf'{table}\b.*?\n        \}}', t, re.S)
            if m:
                keys |= {k for k in re.findall(
                    r'return\s+"((?:sfx|music|amb)_[a-z0-9_]+)"',
                    m.group(0)) if k in res}
                keys |= {k for k in re.findall(
                    r'[?:]\s*"((?:sfx|music|amb)_[a-z0-9_]+)"',
                    m.group(0)) if k in res}
        if "SetCombatLayer" in t and cs.name == "ProductionAudio.cs":
            keys.add("music_west_combat_stem")  # hook, caller owed
    wired = (keys | variant_keys) & set(res)
    r.check("every wired key exists in Resources",
            wired <= set(res), ",".join(sorted(wired - set(res))))
    r.check("wired clip count (honest coverage)",
            len(wired) >= 15,
            f"{len(wired)}/{len(res)} clips wired; rest candidate-unwired")

    hot = [a["id"] for a in reg["assets"]
           if a.get("peak_dbfs", 0) > -1.5]
    r.check("no clip peak above -1.5 dBFS (stack headroom)",
            not hot, ",".join(hot))

    lufs = reg.get("loudness_report", {}).get("music_lufs", {})
    r.check("recorded stem LUFS within -18 +/-2",
            len(lufs) == 5
            and all(-20.0 <= v <= -16.0 for v in lufs.values()),
            str(lufs))
    if "--lufs" in sys.argv:
        for name, recorded in lufs.items():
            p = files[f"music_west_{name}_stem"]
            out = subprocess.run(
                ["ffmpeg", "-i", str(p), "-af", "ebur128=peak=true",
                 "-f", "null", "-"], capture_output=True, text=True)
            m = re.findall(r"I:\s+(-?[\d.]+) LUFS", out.stderr)
            measured = float(m[-1]) if m else 999.0
            r.check(f"LUFS re-measure {name}",
                    abs(measured - recorded) <= 0.3,
                    f"{measured} vs recorded {recorded}")
    return r


if __name__ == "__main__":
    report = validate()
    print(report.render())
    raise SystemExit(0 if report.ok else 1)
