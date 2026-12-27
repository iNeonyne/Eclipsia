"""Synth the Ch1 audio gaps (integrator ticket C): Caster/Bruiser
enemy takes (5 each), crystal-form morph, boss pool impact.

Original numpy synth, deterministic seeds, no samples/voices -
same method/licence as the existing 111-clip registry. Writes
48 kHz 16-bit mono WAV masters under Assets/Audio/SFX/<set>/,
byte-identical Resources copies, Unity .meta (normalize off,
decompress/PCM one-shot), and appends audio_registry.json rows.
Idempotent: existing registry rows are replaced, files rewritten
byte-identically for the same seeds.

Voice design (distinct per role, telegraphs never colour-only -
each has its own pitch/contour twin):
- Caster: glassy detuned sine chirps (corruption channel),
  rising for telegraph, falling dispersal on defeat.
- Bruiser: low armour thumps + filtered noise clank, slower/
  heavier contour than frontline.
- Morph: white-crystal shard arpeggio sweep, 0.35 s = morph time.
- Boss pool: low bubbling sine + splash noise at pool resolve.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import struct
import uuid
import wave

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = ROOT / "Assets" / "Audio"
RES = ROOT / "Assets" / "Resources" / "Production" / "Audio"
SR = 48000


def env(n, attack=0.005, decay_pow=2.0):
    t = np.arange(n) / SR
    a = np.minimum(1.0, t / max(attack, 1e-4))
    d = np.exp(-decay_pow * 3.0 * t / max(t[-1], 1e-4)) if n > 1 else a
    return a * d


def chirp(dur, f0, f1, seed, harmonics=(1.0, 0.4, 0.15), detune=0.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    freq = f0 * (f1 / f0) ** (t / dur)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    out = np.zeros(n)
    for i, amp in enumerate(harmonics):
        out += amp * np.sin(phase * (i + 1) * (1 + detune * i))
    return out


def noise(dur, seed, lowpass=0.2):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(int(dur * SR))
    # one-pole lowpass, coefficient by brightness
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += lowpass * (v - acc)
        y[i] = acc
    return y


def thump(dur, f0, f1, seed, clank=0.3):
    body = chirp(dur, f0, f1, seed, harmonics=(1.0, 0.5, 0.2))
    return body + clank * noise(dur, seed, lowpass=0.08)


def finish(x, peak_db):
    x = x * env(len(x))
    peak = np.max(np.abs(x)) or 1.0
    x = x / peak * (10 ** (peak_db / 20.0))
    rms = float(np.sqrt(np.mean(x ** 2)))
    return x, round(20 * math.log10(rms), 2) if rms > 0 else -999.0


def morph():
    out = np.zeros(int(0.35 * SR))
    for i, f in enumerate((1046, 1318, 1568, 2093)):
        note = chirp(0.20, f, f * 1.5, 621 + i)
        start = int(i * 0.04 * SR)
        out[start:start + len(note)] += note
    return out


# id, folder, set, dur, peak_db, seed, trigger, visual_twin, synth
CLIPS = [
    ("sfx_enemy_caster_telegraph", "Enemies", "H-06", 0.65, -3.0, 601,
     "caster telegraph (channel rising, distinct contour)",
     "caster telegraph shape + channel pose",
     lambda: chirp(0.65, 620, 1240, 601, detune=0.004)
     + 0.3 * chirp(0.65, 930, 1860, 602, detune=-0.003)),
    ("sfx_enemy_caster_alert", "Enemies", "H-06", 0.30, -8.0, 603,
     "caster alert (once per aggro)", "alert indicator",
     lambda: chirp(0.30, 880, 1320, 603)),
    ("sfx_enemy_caster_attack", "Enemies", "H-06", 0.35, -6.0, 604,
     "caster attack (channel release)",
     "attack pose/telegraph resolve",
     lambda: chirp(0.35, 1560, 520, 604)
     + 0.25 * noise(0.35, 604, lowpass=0.35)),
    ("sfx_enemy_caster_hit", "Enemies", "H-06", 0.22, -8.0, 605,
     "caster hit (glass crack)", "enemy hit flash",
     lambda: chirp(0.22, 1900, 1400, 605)
     + 0.4 * noise(0.22, 605, lowpass=0.5)),
    ("sfx_enemy_caster_defeat", "Enemies", "H-06", 0.80, -7.0, 606,
     "caster defeat (corruption dispersal)", "defeat dispersal",
     lambda: chirp(0.80, 1240, 310, 606, detune=0.006)
     + 0.3 * noise(0.80, 606, lowpass=0.15)),
    ("sfx_enemy_bruiser_telegraph", "Enemies", "H-06", 0.70, -3.0, 611,
     "bruiser telegraph (heavy windup, distinct contour)",
     "bruiser telegraph shape + heavy pose",
     lambda: thump(0.70, 90, 55, 611, clank=0.45)
     + 0.4 * chirp(0.70, 180, 120, 612)),
    ("sfx_enemy_bruiser_alert", "Enemies", "H-06", 0.35, -8.0, 613,
     "bruiser alert (once per aggro)", "alert indicator",
     lambda: thump(0.35, 110, 80, 613, clank=0.3)),
    ("sfx_enemy_bruiser_attack", "Enemies", "H-06", 0.40, -6.0, 614,
     "bruiser attack (heavy slam)", "attack pose/telegraph resolve",
     lambda: thump(0.40, 140, 45, 614, clank=0.6)),
    ("sfx_enemy_bruiser_hit", "Enemies", "H-06", 0.25, -8.0, 615,
     "bruiser hit (armour clank)", "enemy hit flash",
     lambda: thump(0.25, 220, 160, 615, clank=0.7)),
    ("sfx_enemy_bruiser_defeat", "Enemies", "H-06", 0.90, -7.0, 616,
     "bruiser defeat (armour collapse dispersal)",
     "defeat dispersal",
     lambda: thump(0.90, 120, 38, 616, clank=0.5)
     + 0.25 * noise(0.90, 616, lowpass=0.06)),
    ("sfx_crystal_morph", "DualBlades", "H-03", 0.35, -6.0, 621,
     "crystal form morph (0.35 s shard re-form)",
     "white shards orbit/re-form into new weapon",
     lambda: morph()),
    ("sfx_boss_pool", "BossRemnant", "H-07", 0.70, -3.5, 631,
     "boss pool impact (corruption pool resolve)",
     "pool circle eruption + splash",
     lambda: chirp(0.70, 160, 70, 631, harmonics=(1.0, 0.6, 0.3))
     + 0.55 * noise(0.70, 631, lowpass=0.12)
     + 0.3 * chirp(0.70, 420, 210, 632, detune=0.01)),
]

META = """fileFormatVersion: 2
guid: {guid}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 7
  defaultSettings:
    loadType: 0
    sampleRateSetting: 0
    sampleRateOverride: 48000
    compressionFormat: 0
    quality: 0.7
    conversionMode: 0
    preloadAudioData: 1
  platformSettingOverrides: {{}}
  forceToMono: 0
  normalize: 0
  loadInBackground: 0
  ambisonic: 0
  3D: 1
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""


def write_wav(path: pathlib.Path, samples: np.ndarray):
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(samples, -1.0, 1.0)
    frames = struct.pack(f"<{len(pcm)}h",
                         *(int(v * 32767) for v in pcm))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(frames)


def ensure_meta(path: pathlib.Path):
    meta = pathlib.Path(str(path) + ".meta")
    if not meta.exists():
        # Deterministic GUID from the clip id + location.
        guid = hashlib.md5(
            (path.name + str(path.parent.name)).encode()).hexdigest()
        meta.write_text(META.format(guid=guid))


def main():
    reg_path = AUDIO / "audio_registry.json"
    reg = json.loads(reg_path.read_text())
    by_id = {a["id"]: a for a in reg["assets"]}
    for (cid, folder, sset, dur, peak_db, seed, trigger, twin,
         synth) in CLIPS:
        samples, rms_db = finish(synth(), peak_db)
        master = AUDIO / "SFX" / folder / f"{cid}.wav"
        write_wav(master, samples)
        ensure_meta(master)
        copy = RES / f"{cid}.wav"
        copy.write_bytes(master.read_bytes())
        ensure_meta(copy)
        by_id[cid] = {
            "id": cid, "file": f"{cid}.wav", "set": sset,
            "trigger": trigger, "seed": seed,
            "duration_s": dur, "channels": 1,
            "peak_dbfs": peak_db, "rms_dbfs": rms_db,
            "loop": False, "visual_twin": twin,
            "licence": "original synth, project-owned",
        }
        print(cid, dur, peak_db, rms_db)
    reg["assets"] = list(by_id.values())
    reg_path.write_text(json.dumps(reg, indent=1) + "\n")
    print("registry assets:", len(reg["assets"]))


if __name__ == "__main__":
    main()
