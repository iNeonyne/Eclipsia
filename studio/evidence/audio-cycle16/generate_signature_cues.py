#!/usr/bin/env python3
"""Audio cycle16: generate Q-9 Signature candidate cues (original synth).

Gap: the boss Signature (ring/annulus, 1.05 s windup, sole band above
heavy) reused the ordinary slam telegraph + slam impact, so it had no
unique sound cue (doc06 Q-9 requires unique pose/shape/colour/SOUND).

Two deterministic candidate cues, 48 kHz 16-bit mono WAV like the rest
of the pack, no samples/voices:
  sfx_boss_telegraph_signature.wav (seed 1601, 1.05 s = exact windup)
    Five accelerating white-crystal pulses (A5 C6 E6 G6 C7, inharmonic
    partials) over a rising 196->392 Hz body sweep; final pulse at
    0.94 s leaves a short gap before the strike lands at 1.05 s.
    Pulsed/high identity vs sustained-low slam, mid sweep, low pool.
  sfx_boss_signature_strike.wav (seed 1602, 0.90 s)
    Sub drop 98->36 Hz + lowpassed noise boom + crystal cluster, with
    a second annulus crack at 0.16 s (ring, not filled circle).
Peak-normalised to the boss tier (telegraph -2.0, impact -1.5 dBFS).
Candidate only: listening/mix/phone-speaker verdict NOT RUN.

Writes the WAVs + .import files into game/assets/audio/sfx/ and
inserts REGISTRY.json entries idempotently. Run from repo root:
  python3 studio/evidence/audio-cycle16/generate_signature_cues.py
"""
import hashlib
import json
import math
import pathlib
import wave

import numpy as np

SR = 48000
ROOT = pathlib.Path(__file__).resolve().parents[3]
SFX = ROOT / "game/assets/audio/sfx"
REGISTRY = ROOT / "game/assets/audio/REGISTRY.json"


def _env(n, attack_s=0.003, release_s=0.03):
    e = np.ones(n)
    a = max(1, int(attack_s * SR))
    r = max(1, int(release_s * SR))
    e[:a] *= np.linspace(0.0, 1.0, a)
    e[-r:] *= np.linspace(1.0, 0.0, r) ** 1.5
    return e


def _pulse(x, start_s, freq, amp, decay_s):
    i = int(start_s * SR)
    n = len(x) - i
    if n <= 0:
        return
    t = np.arange(n) / SR
    env = np.exp(-t / decay_s) * _env(n, 0.002, 0.02)
    tone = (np.sin(2 * np.pi * freq * t)
            + 0.45 * np.sin(2 * np.pi * freq * 2.76 * t + 0.7)
            + 0.18 * np.sin(2 * np.pi * freq * 5.40 * t + 1.9)
            + 0.55 * np.sin(2 * np.pi * freq * 0.5 * t))
    x[i:] += amp * env * tone


def telegraph_signature():
    rng = np.random.default_rng(1601)
    dur = 1.05  # SIGNATURE_TELEGRAPH windup, exact
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    # Rising body sweep (phone-speaker audible fundamental + fifth),
    # swelling through the windup, cut clean at the strike.
    phase = 2 * np.pi * np.cumsum(196.0 * 2.0 ** (t / dur)) / SR
    swell = 0.25 + 0.75 * (t / dur) ** 1.5
    x += 0.55 * swell * np.sin(phase)
    x += 0.26 * swell * np.sin(1.5 * phase + 0.4)
    # Breath/hiss rising with the ring (differenced noise = bright).
    hiss = np.diff(rng.standard_normal(n + 1))
    x += 0.09 * swell ** 2 * hiss / np.max(np.abs(hiss))
    # Accelerating crystal motif: the unique rhythmic identity.
    for start, freq, amp in [(0.00, 880.0, 0.55), (0.30, 1046.5, 0.65),
                             (0.56, 1318.5, 0.75), (0.78, 1568.0, 0.85),
                             (0.94, 2093.0, 0.95)]:
        _pulse(x, start, freq, amp, 0.17)
    x *= _env(n, 0.003, 0.025)
    x = np.tanh(1.15 * x)  # soft saturation: pulsed motif, tier RMS
    return x, -2.0


def signature_strike():
    rng = np.random.default_rng(1602)
    dur = 0.90
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    # Sub drop + boom (annulus eruption, heavier than slam tier).
    freq = 36.0 + 62.0 * np.exp(-t / 0.10)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    x += 0.95 * np.exp(-t / 0.42) * np.sin(phase)
    noise = rng.standard_normal(n)
    kernel = np.exp(-np.arange(240) / 60.0)
    boom = np.convolve(noise, kernel / kernel.sum())[:n]
    x += 1.6 * np.exp(-t / 0.30) * boom / np.max(np.abs(boom))
    # Crystal cluster at impact, second crack = the ring's far edge.
    for start, base, amp in [(0.0, 1568.0, 0.50), (0.16, 1174.7, 0.42),
                             (0.34, 880.0, 0.22)]:
        for mult in (1.0, 1.335, 1.682, 2.245):
            _pulse(x, start, base * mult, amp / mult, 0.13)
        i = int(start * SR)
        m = n - i
        crack = np.diff(rng.standard_normal(m + 1))
        x[i:] += (amp * 0.35 * np.exp(-np.arange(m) / SR / 0.03)
                  * crack / np.max(np.abs(crack)))
    x *= _env(n, 0.002, 0.04)
    x = np.tanh(0.55 * x)  # soft saturation to impact-tier RMS
    return x, -1.5


CUES = [
    ("sfx_boss_telegraph_signature", telegraph_signature, 1601,
     "uid://ctflo21gxwfme",
     "boss Signature (Q-9 ring) telegraph, 1.05s windup (candidate, "
     "cycle16; listening NOT RUN)", "Signature annulus telegraph shape"),
    ("sfx_boss_signature_strike", signature_strike, 1602,
     "uid://ctflo21gxweme",
     "boss Signature (Q-9 ring) strike impact (candidate, cycle16; "
     "listening NOT RUN)", "Signature annulus strike + recovery window"),
]


def write_wav(path, x, peak_dbfs):
    x = x - np.mean(x)  # no DC offset (sub drop + saturation)
    peak = np.max(np.abs(x))
    x = x * (10 ** (peak_dbfs / 20.0) / peak)
    pcm = np.clip(np.round(x * 32767), -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    rms = float(np.sqrt(np.mean((pcm.astype(float) / 32768) ** 2)))
    return {"duration_s": round(len(x) / SR, 3), "channels": 1,
            "peak_dbfs": peak_dbfs,
            "rms_dbfs": round(20 * math.log10(rms), 2)}


def write_import(name, uid):
    rel = f"assets/audio/sfx/{name}.wav"
    digest = hashlib.md5(f"res://{rel}".encode()).hexdigest()
    (SFX / f"{name}.wav.import").write_text(f"""[remap]

importer="wav"
type="AudioStreamWAV"
uid="{uid}"
path="res://.godot/imported/{name}.wav-{digest}.sample"

[deps]

source_file="res://{rel}"
dest_files=["res://.godot/imported/{name}.wav-{digest}.sample"]

[params]

force/8_bit=false
force/mono=false
force/max_rate=false
force/max_rate_hz=44100
edit/trim=false
edit/normalize=false
edit/loop_mode=0
edit/loop_begin=0
edit/loop_end=-1
compress/mode=2
""")


def registry_entry(name, seed, trigger, twin, stats):
    return ("  {\n"
            f'   "id": "{name}",\n'
            f'   "file": "{name}.wav",\n'
            '   "set": "H-07",\n'
            f'   "trigger": "{trigger}",\n'
            f'   "seed": {seed},\n'
            f'   "duration_s": {stats["duration_s"]},\n'
            '   "channels": 1,\n'
            f'   "peak_dbfs": {stats["peak_dbfs"]},\n'
            f'   "rms_dbfs": {stats["rms_dbfs"]},\n'
            '   "loop": false,\n'
            f'   "visual_twin": "{twin}",\n'
            '   "licence": "original synth, project-owned"\n'
            "  },\n")


def main():
    text = REGISTRY.read_text()
    report = {}
    for name, fn, seed, uid, trigger, twin in CUES:
        x, peak_dbfs = fn()
        stats = write_wav(SFX / f"{name}.wav", x, peak_dbfs)
        write_import(name, uid)
        report[name] = stats
        import re as _re
        text = _re.sub(r'  \{\n   "id": "' + name + r'",.*?\n  \},\n',
                       "", text, count=1, flags=_re.S)
        if True:
            anchor = ('  {\n   "id": "sfx_boss_slam",'
                      if "telegraph" in name else
                      '  {\n   "id": "sfx_boss_sweep",')
            assert anchor in text, anchor
            text = text.replace(
                anchor,
                registry_entry(name, seed, trigger, twin, stats) + anchor,
                1)
    REGISTRY.write_text(text)
    json.loads(REGISTRY.read_text())  # registry stays valid JSON
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
