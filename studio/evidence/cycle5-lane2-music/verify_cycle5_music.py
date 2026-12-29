#!/usr/bin/env python3
"""Technical verification only. Listening verdict NOT RUN (user ear owed)."""
import json, pathlib, subprocess
import numpy as np
from scipy.io import wavfile

HERE = pathlib.Path(__file__).resolve().parent
SR = 44100

def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_name,sample_rate,channels", "-show_entries",
                        "format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True)
    return json.loads(r.stdout)

def loudnorm(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p),
                        "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    return json.loads(txt[txt.rindex("{"):txt.rindex("}") + 1])

rows = []
for wav in sorted(HERE.glob("*.wav")):
    sr, data = wavfile.read(wav)
    x = data.astype(np.float64) / 32768.0
    if x.ndim == 1: x = x[:, None]
    peak = 20 * np.log10(np.max(np.abs(x)) + 1e-12)
    rms = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    mono = x.mean(axis=1)
    mono_rms = 20 * np.log10(np.sqrt(np.mean(mono ** 2)) + 1e-12)
    # seam: sample-to-sample jump across loop wrap vs typical in-file jump
    seam = float(np.max(np.abs(x[0] - x[-1])))
    jumps = np.abs(np.diff(x, axis=0))
    jump_p999 = float(np.percentile(jumps, 99.9))
    row = {"file": wav.name, "sr": sr, "channels": x.shape[1],
           "samples": len(x), "duration_s": round(len(x) / sr, 4),
           "peak_dbfs": round(float(peak), 2), "rms_dbfs": round(float(rms), 2),
           "mono_rms_dbfs": round(float(mono_rms), 2),
           "seam_jump": round(seam, 5), "jump_p99.9": round(jump_p999, 5),
           "seam_ok": bool(seam <= max(jump_p999 * 2, 0.02))}
    if len(x) > SR:  # loudnorm meaningful only for longer files
        m = loudnorm(wav)
        row["lufs_i"] = float(m["input_i"]); row["true_peak_dbtp"] = float(m["input_tp"])
    rows.append(row)
    print(row)

print("\nOGG durations (Vorbis padding check vs WAV):")
for ogg in sorted(HERE.glob("*.ogg")):
    d = float(probe(ogg)["format"]["duration"])
    sr, data = wavfile.read(ogg.with_suffix(".wav"))
    print(ogg.name, "ogg_s", round(d, 4), "wav_s", round(len(data) / sr, 4),
          "diff_ms", round((d - len(data) / sr) * 1000, 1))

# stem sum vs mix
_, mix = wavfile.read(HERE / "briarford_town_loop.wav")
stems = sum(wavfile.read(HERE / f"briarford_stem_{n}.wav")[1].astype(np.int64)
            for n in ["melody", "harmony", "rhythm"])
diff = np.max(np.abs(mix.astype(np.int64) - stems))
print("\nstem_sum_vs_mix_max_lsb_diff", int(diff), "(<=2 = quantisation only)")

# exact-bar check
print("town/corruption samples", len(mix), "expected 1176000 = 8 bars x 4 beats x 60/72 x 44100")
(HERE / "verify_report.json").write_text(json.dumps(rows, indent=2))
