"""Ch1 audio validator: registry vs files vs Unity wiring.

Canonical clip tree (coordinator decision 2026-12-27, single-tree):
Assets/Resources/Production/Audio is the ONLY clip tree -- it is what
ProductionAudio loads at runtime. The former duplicate masters under
Assets/Audio/<set>/ were removed and must NOT be restored; this
validator FAILs if clip files reappear there. The registry itself
stays at Assets/Audio/audio_registry.json.

Robustness contract: a missing/corrupt file, malformed registry row
or failed probe is a [FAIL] check line, never a crash -- a traceback
here previously masked every other core validator in run_validators.

Checks (stdlib + ffmpeg/ffprobe when present):
- audio_registry.json: 123 assets (111 + Caster/Bruiser x10,
  crystal morph, boss pool impact; Tools/make_ch1_audio_gaps.py), G-01 + H-01..H-12 coverage,
  seed/trigger/visual_twin/licence on every row, no voice files.
- Registry ids == canonical clips on disk, expected extension per
  row (loops ship .ogg, one-shots .wav), no duplicate ids/stems.
- WAV one-shots: 48 kHz, duration/peak match registry.
- OGG loops: 48 kHz stereo Vorbis, duration match, loop-seam
  sample delta below -30 dBFS (click guard). Missing ffprobe/
  ffmpeg is a FAIL (check not run != pass), not a silent skip.
- Import .meta: normalize off (authored loudness tiers survive),
  loops streaming+Vorbis, one-shots decompress+PCM, GUIDs unique.
- Call sites: every ProductionAudio key in C# exists in the
  canonical tree; PlayVariant bases expand to existing takes.
- Recorded stem LUFS within -18 +/-2 (re-measure: --lufs, slow).

Usage: python3 validate_audio.py [--lufs]
Exit 0 pass, 1 fail. Candidate != final: listening verdict and
POCO mix test are human/device gates, not checked here.
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import wave

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validator_common import Reporter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = ROOT / "Assets" / "Audio"
RES = ROOT / "Assets" / "Resources" / "Production" / "Audio"
REGISTRY = AUDIO / "audio_registry.json"


def rel(p: pathlib.Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def wav_peak_dbfs(p: pathlib.Path):
    with wave.open(str(p)) as w:
        frames, ch, rate, width = (w.getnframes(), w.getnchannels(),
                                   w.getframerate(), w.getsampwidth())
        raw = w.readframes(frames)
    if width != 2 or rate <= 0:
        return rate, ch, (frames / rate if rate else 0.0), None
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


def _validate(r: Reporter) -> None:
    try:
        reg = json.loads(REGISTRY.read_text())
    except Exception as exc:  # missing/corrupt registry: FAIL, no crash
        r.check("audio registry readable", False,
                f"{rel(REGISTRY)}: {type(exc).__name__}: {exc}")
        return
    if not isinstance(reg, dict) or not isinstance(reg.get("assets"), list):
        r.check("audio registry readable", False,
                "registry has no 'assets' list")
        return
    assets = [a for a in reg["assets"] if isinstance(a, dict)]
    r.check("registry rows all objects with id",
            len(assets) == len(reg["assets"])
            and all(a.get("id") for a in assets),
            f"{len(assets)}/{len(reg['assets'])} usable rows")
    assets = [a for a in assets if a.get("id")]
    by_id = {a["id"]: a for a in assets}
    r.check("registry ids unique", len(by_id) == len(assets),
            f"{len(by_id)} unique / {len(assets)} rows")

    # Canonical single tree: Resources/Production/Audio only.
    files: dict[str, pathlib.Path] = {}
    dup_stems = []
    if RES.is_dir():
        for p in sorted(RES.rglob("*")):
            if p.is_file() and p.suffix in (".wav", ".ogg"):
                if p.stem in files:
                    dup_stems.append(p.stem)
                files.setdefault(p.stem, p)
    r.check("canonical tree present, no duplicate clip stems",
            RES.is_dir() and not dup_stems,
            f"{rel(RES)}: {len(files)} clips"
            + (f"; duplicates={sorted(set(dup_stems))}" if dup_stems else ""))
    stray = sorted(str(rel(p)) for p in AUDIO.rglob("*")
                   if p.is_file() and p.suffix in (".wav", ".ogg")) \
        if AUDIO.is_dir() else []
    r.check("no duplicate clip masters under Assets/Audio (single-tree)",
            not stray, ",".join(stray[:8]))

    r.check("registry count 123", len(assets) == 123, str(len(assets)))
    r.check("registry == files on disk",
            set(by_id) == set(files),
            f"canonical={rel(RES)} "
            f"unregistered={sorted(set(files) - set(by_id))} "
            f"missing={sorted(set(by_id) - set(files))}")
    bad_ext = [a["id"] for a in assets
               if a["id"] in files
               and files[a["id"]].suffix
               != (".ogg" if a.get("loop") else ".wav")]
    r.check("clip extension matches row (loop=.ogg, one-shot=.wav)",
            not bad_ext, ",".join(bad_ext[:8]))
    sets = {str(a.get("set", "")).split("/")[0] for a in assets}
    r.check("SPEC sets G-01 + H-01..H-12 present",
            {"G-01"} | {f"H-{i:02d}" for i in range(1, 13)} <= sets,
            ",".join(sorted(sets)))
    r.check("every row seed/trigger/visual_twin/licence",
            all(a.get("seed") is not None and a.get("trigger")
                and a.get("visual_twin") and a.get("licence")
                for a in assets))
    r.check("no voice/vocal files (text dialogue only)",
            not any("voice" in i or "vocal" in i for i in by_id)
            and "no voices" in str(reg.get("method", "")))
    stems = [a for a in assets if a.get("set") == "G-01"]
    r.check("G-01 one track, 5 stems, equal loop length",
            len(stems) == 5
            and len({a.get("duration_s") for a in stems}) == 1,
            f"{len(stems)} stems "
            f"{stems[0].get('duration_s') if stems else 'none'}s")

    bad = []
    for a in assets:
        if a.get("loop"):
            continue
        p = files.get(a["id"])
        if p is None:
            bad.append(a["id"] + "(missing)")
            continue
        if p.suffix != ".wav":
            continue  # extension check above already FAILs this row
        try:
            rate, ch, dur, peak = wav_peak_dbfs(p)
        except Exception as exc:
            bad.append(f"{a['id']}({type(exc).__name__})")
            continue
        if rate != 48000 or ch != a.get("channels") \
                or not isinstance(a.get("duration_s"), (int, float)) \
                or abs(dur - a["duration_s"]) > 0.02 \
                or peak is None \
                or not isinstance(a.get("peak_dbfs"), (int, float)) \
                or abs(peak - a["peak_dbfs"]) > 0.6:
            bad.append(a["id"])
    r.check("WAV 48kHz/duration/peak match registry", not bad,
            ",".join(bad[:8]))

    loops = [a for a in assets if a.get("loop")]
    r.check("13 loops (5 stems + 6 ambience + hum + pool)",
            len(loops) == 13, str(len(loops)))
    have_probe = shutil.which("ffprobe") is not None
    have_ffmpeg = shutil.which("ffmpeg") is not None
    bad, seams = [], {}
    if not have_probe:
        bad.append("ffprobe-not-found(check-not-run)")
    if not have_ffmpeg:
        bad.append("ffmpeg-not-found(seam-check-not-run)")
    for a in loops:
        p = files.get(a["id"])
        if p is None:
            bad.append(a["id"] + "(missing)")
            continue
        if have_probe:
            info = ffprobe(p)
            try:
                st = info["streams"][0]
                dur = float(info["format"]["duration"])
                ok = st["codec_name"] == "vorbis" \
                    and int(st["sample_rate"]) == 48000 \
                    and int(st["channels"]) == 2 \
                    and isinstance(a.get("duration_s"), (int, float)) \
                    and abs(dur - a["duration_s"]) <= 0.05
            except Exception:
                ok = False
            if not ok:
                bad.append(a["id"])
        if have_ffmpeg:
            s = seam_dbfs(p)
            seams[a["id"]] = s
            if s is None:
                bad.append(a["id"] + "(seam-unmeasurable)")
            elif s > -30.0:
                bad.append(a["id"] + f"(seam {s:.1f}dB)")
    measured = [v for v in seams.values() if v is not None]
    r.check("OGG loops 48k stereo, duration, seam < -30dBFS",
            not bad,
            ",".join(bad[:8]) or
            ("worst seam %.1f dBFS" % max(measured) if measured
             else "no seams measured"))

    guids, meta_bad = [], []
    for stem, p in sorted(files.items()):
        meta = pathlib.Path(str(p) + ".meta")
        if not meta.exists():
            meta_bad.append(p.name + " no-meta")
            continue
        try:
            t = meta.read_text(errors="ignore")
        except Exception as exc:
            meta_bad.append(f"{p.name}({type(exc).__name__})")
            continue
        m = re.search(r"guid: ([0-9a-f]+)", t)
        if m:
            guids.append(m.group(1))
        else:
            meta_bad.append(p.name + " no-guid")
        row = by_id.get(stem)
        if row is None:
            meta_bad.append(p.name + " unregistered")
            continue
        want = ("loadType: 2", "compressionFormat: 1") if row.get("loop") \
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
    # Keys are NOT filtered to existing clips before the existence
    # check -- filtering first made that check tautological.
    keys, variant_keys = set(), set()
    for cs in (ROOT / "Assets").rglob("*.cs"):
        t = cs.read_text(errors="ignore")
        for call in re.findall(
                r'ProductionAudio\.(?:Play|PlayMusic|PlayAmbience)'
                r'\((.*?)\)\s*;', t, re.S):
            keys |= set(re.findall(
                r'"((?:sfx|music|amb)_[a-z0-9_]+)"', call))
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
                keys |= {f"sfx_enemy_{who}_{ev}" for ev in events}
        for table in ("AmbienceFor", "MusicFor", "AudioCueFor"):
            m = re.search(rf'{table}\b.*?\n        \}}', t, re.S)
            if m:
                keys |= set(re.findall(
                    r'return\s+"((?:sfx|music|amb)_[a-z0-9_]+)"',
                    m.group(0)))
                keys |= set(re.findall(
                    r'[?:]\s*"((?:sfx|music|amb)_[a-z0-9_]+)"',
                    m.group(0)))
        if "SetCombatLayer" in t and cs.name == "ProductionAudio.cs":
            keys.add("music_west_combat_stem")  # hook, caller owed
    wired_raw = keys | variant_keys
    wired = wired_raw & set(files)
    r.check("every wired key exists in Resources",
            wired_raw <= set(files),
            ",".join(sorted(wired_raw - set(files))))
    r.check("wired clip count (honest coverage)",
            len(wired) >= 15,
            f"{len(wired)}/{len(files)} clips wired; rest candidate-unwired")

    hot = [a["id"] for a in assets
           if isinstance(a.get("peak_dbfs"), (int, float))
           and a["peak_dbfs"] > -1.5]
    r.check("no clip peak above -1.5 dBFS (stack headroom)",
            not hot, ",".join(hot))

    loudness = reg.get("loudness_report")
    lufs = loudness.get("music_lufs", {}) if isinstance(loudness, dict) else {}
    if not isinstance(lufs, dict):
        lufs = {}
    r.check("recorded stem LUFS within -18 +/-2",
            len(lufs) == 5
            and all(isinstance(v, (int, float)) and -20.0 <= v <= -16.0
                    for v in lufs.values()),
            str(lufs))
    if "--lufs" in sys.argv:
        for name, recorded in lufs.items():
            p = files.get(f"music_west_{name}_stem")
            if p is None or not have_ffmpeg:
                r.check(f"LUFS re-measure {name}", False,
                        "stem missing" if p is None else "ffmpeg not found")
                continue
            try:
                out = subprocess.run(
                    ["ffmpeg", "-i", str(p), "-af", "ebur128=peak=true",
                     "-f", "null", "-"], capture_output=True, text=True,
                    timeout=120)
                m = re.findall(r"I:\s+(-?[\d.]+) LUFS", out.stderr)
                measured_lufs = float(m[-1]) if m else 999.0
            except Exception as exc:
                r.check(f"LUFS re-measure {name}", False,
                        f"{type(exc).__name__}: {exc}")
                continue
            r.check(f"LUFS re-measure {name}",
                    isinstance(recorded, (int, float))
                    and abs(measured_lufs - recorded) <= 0.3,
                    f"{measured_lufs} vs recorded {recorded}")


def validate(_data=None) -> Reporter:
    r = Reporter("audio (Ch1 candidate)")
    try:
        _validate(r)
    except Exception as exc:  # last-resort guard: FAIL line, never crash
        r.check("audio validator completed without crash", False,
                f"{type(exc).__name__}: {exc}")
    return r


if __name__ == "__main__":
    report = validate()
    print(report.render())
    raise SystemExit(0 if report.ok else 1)
