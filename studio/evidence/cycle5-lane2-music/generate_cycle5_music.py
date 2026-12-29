#!/usr/bin/env python3
"""Eclipsia Cycle5 Lane2 MUSIC/SFX candidates — original synthesis only.

No samples, no presets, no AI/Suno tracks. Every sound is generated here
from sine/noise maths with fixed seeds, so provenance = this script.

Music bible (candidate, user listening verdict owed):
  Elyra leitmotif, key D, degrees 5 - 1 - 3(held) - 2 | 1(held)
  notes A4 - D5 - F#5 - E5 | D5, rhythm .5/.5/2/1 | 2.5 beats.
  Briarford town: D major warm, motif augmented, 72 BPM 4/4, 8 bars.
  Corruption: same tempo/tonic/length, D minor/phrygian colour, motif
  fragmented + inverted (D5 - Bb4 - A4), detuned echo, wind/dread layer.
  Crystal blade: transient tick + whoosh body + ring tail, ring pitched
  to motif degrees (combo climbs D6 -> F#6 -> A6). Shards on attack only.

Loops are exact-bar and seamless by construction: notes/reverb/noise are
added circularly (mod loop length), noise beds are FFT-shaped periodic
signals, gust LFOs use integer cycles per loop. Loop point = 0..L samples.

Run: python3 generate_cycle5_music.py   (writes WAV/OGG/MIDI beside itself)
Loudness: two-pass ffmpeg loudnorm measure -> linear gain (music -18 LUFS,
layers/ambience lower, TP ceiling -1 dBTP). SFX peak-normalised, not loudnorm.
"""
import json, math, pathlib, struct, subprocess
import numpy as np
from scipy.io import wavfile
from scipy import signal

SR = 44100
HERE = pathlib.Path(__file__).resolve().parent
BPM = 72.0
BEAT = 60.0 / BPM                 # 0.8333 s
BAR = 4 * BEAT                    # 3.3333 s
BARS = 8
LOOP_S = BARS * BAR               # 26.6667 s
LOOP_N = int(round(LOOP_S * SR))  # 1_176_000 exact
assert LOOP_N == 1176000

def mf(midi):  # midi -> Hz
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)

def pan_gains(pan):  # -1..1 equal power
    a = (pan + 1) * math.pi / 4
    return math.cos(a), math.sin(a)

def add_circ(buf, start_s, sig, pan=0.0, gain=1.0):
    """Add mono sig into stereo buf circularly (loop-seamless)."""
    n = len(buf); i0 = int(round(start_s * SR)) % n
    gl, gr = pan_gains(pan)
    idx = (i0 + np.arange(len(sig))) % n
    np.add.at(buf[:, 0], idx, sig * gain * gl)
    np.add.at(buf[:, 1], idx, sig * gain * gr)

def add_lin(buf, start_s, sig, pan=0.0, gain=1.0):
    i0 = int(round(start_s * SR)); gl, gr = pan_gains(pan)
    end = min(len(buf), i0 + len(sig)); m = end - i0
    if m > 0:
        buf[i0:end, 0] += sig[:m] * gain * gl
        buf[i0:end, 1] += sig[:m] * gain * gr

# ---------- instruments (all original synthesis) ----------
def piano(midi, dur, vel=1.0):
    f = mf(midi); n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 9):
        fk = k * f * math.sqrt(1 + 0.0002 * k * k)  # slight inharmonicity
        if fk > 12000: break
        x += np.exp(-0.55 * (k - 1)) * np.sin(2 * np.pi * fk * t + 0.3 * k) \
             * np.exp(-t / (1.25 / k ** 0.7))
    x *= (1 - np.exp(-t / 0.003)) * vel * 0.5
    # felt: gentle one-pole lowpass
    x = signal.lfilter([0.55], [1, -0.45], x)
    return x

def pluck(midi, dur=1.2, vel=1.0):
    f = mf(midi); n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 7):
        x += (1.0 / k ** 1.3) * np.sin(2 * np.pi * k * f * t) * np.exp(-t / (0.55 / k ** 0.5))
    return x * (1 - np.exp(-t / 0.002)) * vel * 0.42

def flute(midi, dur, vel=1.0, detune_cents=0.0):
    f = mf(midi) * 2 ** (detune_cents / 1200.0)
    n = int(dur * SR); t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.0 * t) * np.minimum(1, t / 0.4)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    env = np.minimum(1, t / 0.09) * np.exp(-np.maximum(0, t - dur * 0.75) / 0.25)
    return (np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)) * env * vel * 0.34

def crystal(midi, dur=1.6, vel=1.0, detune_cents=0.0):
    f = mf(midi) * 2 ** (detune_cents / 1200.0)
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for ratio, amp, tau in [(1, 1.0, 0.55), (2.76, 0.45, 0.30), (5.40, 0.18, 0.16), (8.90, 0.06, 0.08)]:
        x += amp * np.sin(2 * np.pi * f * ratio * t + ratio) * np.exp(-t / tau)
    return x * (1 - np.exp(-t / 0.0015)) * vel * 0.30

def bass_note(midi, dur, vel=1.0):
    f = mf(midi); n = int(dur * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.02) * (0.55 + 0.45 * np.exp(-t / 0.5))
    env *= np.exp(-np.maximum(0, t - dur + 0.25) / 0.12)
    return (np.sin(2*np.pi*f*t) + 0.45*np.sin(4*np.pi*f*t) + 0.18*np.sin(6*np.pi*f*t)) * env * vel * 0.40

def pad_chord(midis, dur, vel=1.0, dark=1.0):
    """Stereo pad, detuned pairs, raised-cosine edges for bar crossfades."""
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros((n, 2))
    edge = int(0.9 * SR)
    env = np.ones(n)
    env[:edge] = 0.5 - 0.5 * np.cos(np.pi * np.arange(edge) / edge)
    env[-edge:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(edge) / edge)
    for mi in midis:
        for ch, cents in enumerate([-7, 7]):
            f = mf(mi) * 2 ** (cents / 1200.0); x = np.zeros(n)
            for k in range(1, 7):
                x += (1.0 / k ** (1.4 * dark)) * np.sin(2 * np.pi * k * f * t + 0.7 * k + ch)
            out[:, ch] += x * env
    return out * vel * 0.055

def add_pad_circ(buf, start_s, stereo_sig, gain=1.0):
    n = len(buf); i0 = int(round(start_s * SR)) % n
    idx = (i0 + np.arange(len(stereo_sig))) % n
    np.add.at(buf, idx, stereo_sig * gain)

def thump(freq=88.0, dur=0.35, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = freq * (0.72 + 0.28 * np.exp(-t / 0.05))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.13) * (1 - np.exp(-t / 0.004)) * vel * 0.5

def shaker(rng, dur=0.14, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.diff(rng.standard_normal(n + 1))
    x = signal.lfilter(*signal.butter(2, 5500, 'high', fs=SR), x)
    return x / (np.max(np.abs(x)) + 1e-9) * np.sin(np.pi * t / dur) ** 1.5 * vel * 0.16

# ---------- periodic noise / reverb (seamless by construction) ----------
def periodic_noise(n, rng, shape_fn):
    """FFT-shaped noise: exactly periodic over n samples -> seamless loop."""
    spec = np.zeros(n // 2 + 1, dtype=complex)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    mag = shape_fn(freqs)
    phase = rng.uniform(0, 2 * np.pi, len(spec))
    spec = mag * np.exp(1j * phase); spec[0] = 0
    x = np.fft.irfft(spec, n)
    return x / (np.std(x) + 1e-9)

def circ_reverb(buf, wet=0.22, decay_s=1.7, seed=7, dark_hz=4200):
    """Circular convolution with synthetic stereo IR: tail wraps into head."""
    rng = np.random.default_rng(seed); n = len(buf)
    ir_n = int(decay_s * SR); t = np.arange(ir_n) / SR
    out = np.zeros_like(buf)
    for ch in range(2):
        ir = rng.standard_normal(ir_n) * np.exp(-t / (decay_s / 3.2))
        ir = signal.lfilter(*signal.butter(2, dark_hz, 'low', fs=SR), ir)
        ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))  # predelay-ish
        ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
        conv = np.fft.irfft(np.fft.rfft(buf[:, ch]) * np.fft.rfft(ir, n), n)
        out[:, ch] = buf[:, ch] + wet * conv
    return out

def circ_echo(buf, delay_beats=0.75, fb=0.42, wet=0.5):
    d = int(round(delay_beats * BEAT * SR)); out = buf.copy(); tap = buf.copy()
    for i in range(4):
        tap = np.roll(tap, d, axis=0) * fb
        out += wet * tap
    return out

# ---------- arrangement data ----------
# chords per bar: (pad voicing, bass root, arp tones)
TOWN_CHORDS = [
    ([50, 57, 62, 66], 38, [62, 66, 69, 74]),   # D
    ([47, 54, 62, 66], 35, [59, 62, 66, 71]),   # Bm
    ([55, 59, 62, 66], 43, [59, 62, 67, 71]),   # G
    ([52, 57, 61, 64], 45, [61, 64, 69, 73]),   # A
    ([50, 57, 62, 66], 38, [62, 66, 69, 74]),   # D
    ([47, 54, 62, 66], 35, [59, 62, 66, 71]),   # Bm
    ([55, 59, 62, 66], 43, [59, 62, 67, 71]),   # G
    ([52, 57, 61, 64], 45, [61, 64, 69, 73]),   # A -> resolves to D at loop
]
# melody: (bar, beat, midi, dur_beats, vel)  motif bars 0-1 & 4-5
TOWN_MELODY = [
    (0, 0.0, 69, 0.5, 0.9), (0, 0.5, 74, 0.5, 0.95), (0, 1.0, 78, 2.0, 1.0), (0, 3.0, 76, 1.0, 0.85),
    (1, 0.0, 74, 2.5, 0.95),
    (2, 0.0, 71, 0.5, 0.85), (2, 0.5, 74, 0.5, 0.9), (2, 1.0, 79, 1.5, 0.95),
    (2, 2.5, 78, 0.5, 0.8), (2, 3.0, 76, 1.0, 0.85),
    (3, 0.0, 78, 2.0, 0.9), (3, 2.0, 76, 1.0, 0.85), (3, 3.0, 73, 1.0, 0.8),
    (4, 0.0, 69, 0.5, 0.85), (4, 0.5, 74, 0.5, 0.9), (4, 1.0, 78, 2.0, 0.95), (4, 3.0, 76, 1.0, 0.8),
    (5, 0.0, 74, 2.5, 0.9), (5, 3.0, 71, 1.0, 0.75),
    (6, 0.0, 69, 0.5, 0.8), (6, 0.5, 71, 0.5, 0.85), (6, 1.0, 74, 2.0, 0.9), (6, 3.0, 76, 1.0, 0.85),
    (7, 0.0, 78, 1.5, 0.9), (7, 1.5, 76, 0.5, 0.8), (7, 2.0, 74, 2.0, 0.85),
]

def render_town():
    rng = np.random.default_rng(501)
    melody = np.zeros((LOOP_N, 2)); harmony = np.zeros((LOOP_N, 2)); rhythm = np.zeros((LOOP_N, 2))
    for bar, beat, midi, dur_b, vel in TOWN_MELODY:
        t0 = bar * BAR + beat * BEAT
        add_circ(melody, t0, piano(midi, dur_b * BEAT + 1.6, vel), pan=-0.08, gain=0.80)
        if dur_b >= 1.5:  # soft woodwind doubling on held motif notes
            add_circ(melody, t0, flute(midi, dur_b * BEAT, vel * 0.55), pan=0.14, gain=0.8)
    # crystal-bell motif doubling, first statement only (identity, sparing)
    for beat, midi in [(0.0, 81), (0.5, 86), (1.0, 90)]:
        add_circ(melody, beat * BEAT, crystal(midi, 2.2, 0.32), pan=0.25, gain=0.55)
    for bar, (pad, root, arp) in enumerate(TOWN_CHORDS):
        t0 = bar * BAR
        add_pad_circ(harmony, t0 - 0.45, pad_chord(pad, BAR + 0.9, vel=1.0), gain=1.35)
        for beat in (0.0, 2.0):
            add_circ(rhythm, t0 + beat * BEAT, bass_note(root + 12, 1.9 * BEAT, 0.9), gain=0.85)
        add_circ(rhythm, t0 + 3.5 * BEAT, bass_note(root + 19, 0.5 * BEAT, 0.45), gain=0.6)
        pattern = [0, 1, 2, 3, 2, 1, 2, 3]
        for step, idx in enumerate(pattern):
            vel = 0.75 if step % 2 == 0 else 0.5
            note = arp[idx] + (12 if step in (3, 7) else 0)  # octave sparkle, pitch/layer trick
            add_circ(harmony, t0 + step * 0.5 * BEAT, pluck(note, 1.1, vel * (0.8 if step in (3, 7) else 1.0)),
                     pan=-0.35 + 0.1 * idx, gain=0.95)
        # gentle hand percussion: frame drum + offbeat shaker
        add_circ(rhythm, t0, thump(92, 0.35, 0.55), gain=0.8)
        add_circ(rhythm, t0 + 2.5 * BEAT, thump(82, 0.3, 0.38), gain=0.7)
        for step in range(8):
            add_circ(rhythm, t0 + step * 0.5 * BEAT, shaker(rng, 0.13, 0.65 if step % 2 else 0.35),
                     pan=0.3 if step % 2 else -0.3, gain=1.25)
    stems = {"melody": circ_reverb(melody, 0.20, 1.8, seed=11),
             "harmony": circ_reverb(harmony, 0.16, 1.8, seed=12),
             "rhythm": rhythm}
    mix = sum(stems.values())
    return mix, stems

def render_corruption():
    """Dread layer: same length/tempo/tonic as town, crossfade-compatible."""
    rng = np.random.default_rng(502)
    buf = np.zeros((LOOP_N, 2))
    chords = [([50, 53, 57, 62], 38), ([50, 53, 57, 60], 38),   # Dm, Dm7 colour
              ([46, 50, 53, 58], 34), ([51, 55, 58, 62], 39),   # Bb, Eb (phrygian)
              ([50, 53, 57, 62], 38), ([50, 53, 57, 60], 38),
              ([46, 50, 53, 58], 34), ([45, 49, 52, 57], 33)]   # Bb, A (dominant pull)
    for bar, (pad, root) in enumerate(chords):
        t0 = bar * BAR
        add_pad_circ(buf, t0 - 0.45, pad_chord(pad, BAR + 0.9, vel=0.9, dark=1.5), gain=0.80)
        add_circ(buf, t0, bass_note(root + 12, BAR * 0.95, 0.75), gain=0.62)
        # detuned drone fifth, wrongness in the midrange (phone-audible)
        n = int(BAR * SR); t = np.arange(n) / SR
        env = np.sin(np.pi * t / BAR) ** 0.7
        for cents, pan in [(-11, -0.4), (11, 0.4)]:
            f = mf(root + 19) * 2 ** (cents / 1200.0)
            add_circ(buf, t0, np.sin(2 * np.pi * f * t) * env * 0.07, pan=pan, gain=1.0)
    # motif fragmented + inverted: D5 - Bb4 - A4(held), twice, sparse
    frag = np.zeros((LOOP_N, 2))
    for start_bar in (0, 4):
        base = start_bar * BAR
        for beat, midi, dur_b, vel in [(0.0, 74, 0.5, 0.8), (0.5, 70, 0.5, 0.75), (1.0, 69, 2.5, 0.85)]:
            add_circ(frag, base + beat * BEAT, flute(midi, dur_b * BEAT, vel, detune_cents=-9),
                     pan=-0.15, gain=1.30)
            add_circ(frag, base + beat * BEAT, crystal(midi + 12, 2.4, 0.30, detune_cents=-14),
                     pan=0.3, gain=0.85)
    frag = circ_echo(frag, delay_beats=0.75, fb=0.40, wet=0.55)  # echo answers late
    buf += frag
    # wind bed inside the layer: periodic band noise, integer-cycle gusts
    t = np.arange(LOOP_N) / SR
    gust = 0.55 + 0.30 * np.sin(2 * np.pi * 3 * t / LOOP_S + 1.0) \
                 + 0.15 * np.sin(2 * np.pi * 7 * t / LOOP_S)
    for ch in range(2):
        wind = periodic_noise(LOOP_N, rng,
                lambda f: np.exp(-((np.log2(np.maximum(f, 20) / 620.0)) ** 2) / 1.1))
        buf[:, ch] += wind * gust * 0.090
    # slow dread pulse, bars 1/3/5/7 beat 0 (midrange, not sub-only)
    for bar in (0, 2, 4, 6):
        add_circ(buf, bar * BAR, thump(65, 0.6, 0.8), gain=0.9)
    return circ_reverb(buf, 0.30, 2.6, seed=13, dark_hz=3000)

def render_motif_solo():
    dur = 9.0; buf = np.zeros((int(dur * SR), 2))
    notes = [(0.0, 69, 0.5), (0.5, 74, 0.5), (1.0, 78, 2.0), (3.0, 76, 1.0), (4.0, 74, 3.0)]
    for beat, midi, dur_b in notes:
        t0 = 0.3 + beat * BEAT
        add_lin(buf, t0, piano(midi, dur_b * BEAT + 2.0, 1.0), pan=-0.08, gain=1.0)
        if dur_b >= 1.5:
            add_lin(buf, t0, flute(midi, dur_b * BEAT, 0.55), pan=0.14, gain=0.8)
    for beat, midi in [(0.0, 81), (0.5, 86), (1.0, 90), (4.0, 86)]:
        add_lin(buf, 0.3 + beat * BEAT, crystal(midi, 2.6, 0.34), pan=0.25, gain=0.55)
    pad = pad_chord([50, 57, 62, 66], 7.5, vel=0.8)  # warm D pad, one swell
    add_lin(buf, 0.3, pad[:, 0], pan=-1.0, gain=0.9)
    add_lin(buf, 0.3, pad[:, 1], pan=1.0, gain=0.9)
    # linear (non-circular) reverb via FFT convolution, truncated
    rng = np.random.default_rng(14); ir_n = int(2.0 * SR); tt = np.arange(ir_n) / SR
    out = buf.copy()
    for ch in range(2):
        ir = rng.standard_normal(ir_n) * np.exp(-tt / 0.6)
        ir = signal.lfilter(*signal.butter(2, 4200, 'low', fs=SR), ir)
        ir /= np.sqrt(np.sum(ir ** 2))
        out[:, ch] += 0.22 * signal.fftconvolve(buf[:, ch], ir)[:len(buf)]
    fade = int(0.4 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return out

# ---------- ambience beds (separately loopable, coprime lengths) ----------
def bird_chirp(rng, f0):
    dur = rng.uniform(0.35, 0.7); n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n); pos = 0.0
    for _ in range(rng.integers(2, 4)):
        sd = rng.uniform(0.07, 0.13); sn = int(sd * SR); st = np.arange(sn) / SR
        f = f0 * rng.uniform(0.95, 1.1) * (1 + 0.35 * np.sin(np.pi * st / sd))
        ph = 2 * np.pi * np.cumsum(f) / SR
        i0 = int(pos * SR); m = min(sn, n - i0)
        if m > 0:
            x[i0:i0+m] += np.sin(ph[:m]) * np.sin(np.pi * st[:m] / sd) ** 1.5
        pos += sd + rng.uniform(0.05, 0.12)
    return x * 0.10

def render_town_ambience():
    dur_s, n = 30.0, 30 * SR; rng = np.random.default_rng(503)
    buf = np.zeros((n, 2)); t = np.arange(n) / SR
    # bed: soft air, lowpassed periodic noise
    for ch in range(2):
        buf[:, ch] += periodic_noise(n, rng, lambda f: 1.0 / (1 + (f / 420.0) ** 2)) * 0.045
    # texture: leaves, band noise with integer-cycle swells (offset L/R)
    for ch, ph in enumerate([0.0, 2.1]):
        swell = 0.5 + 0.3 * np.sin(2*np.pi*5*t/dur_s + ph) + 0.2 * np.sin(2*np.pi*11*t/dur_s + ph)
        buf[:, ch] += periodic_noise(n, rng,
            lambda f: np.exp(-((np.log2(np.maximum(f, 20) / 2600.0)) ** 2) / 1.4)) * swell * 0.020
    # murmur hint: warm band noise, slow AM, no voices (never fake speech)
    for ch in range(2):
        am = 0.5 + 0.5 * np.sin(2*np.pi*2*t/dur_s + ch) * np.sin(2*np.pi*3*t/dur_s)
        buf[:, ch] += periodic_noise(n, rng,
            lambda f: np.exp(-((np.log2(np.maximum(f, 20) / 520.0)) ** 2) / 0.9)) * am * 0.016
    # events: sparse birds, pitch/pan varied, wrapped into loop
    for t0, f0, pan in [(2.3, 3400, -0.5), (7.8, 2900, 0.45), (13.1, 3800, 0.2),
                        (18.6, 3100, -0.35), (23.4, 3600, 0.55), (27.2, 3000, -0.15)]:
        add_circ(buf, t0, bird_chirp(rng, f0), pan=pan, gain=0.9)
    # signature: distant town bell on motif pitches D5 / A4, twice only
    for t0, midi in [(4.0, 74), (19.0, 69)]:
        add_circ(buf, t0, crystal(midi, 3.5, 0.55), pan=0.1, gain=0.5)
    return buf

def render_wind_ambience():
    dur_s, n = 37.0, 37 * SR; rng = np.random.default_rng(504)  # coprime vs 30 s town
    buf = np.zeros((n, 2)); t = np.arange(n) / SR
    gust = 0.74 + 0.17 * np.sin(2*np.pi*3*t/dur_s + 0.7) + 0.09 * np.sin(2*np.pi*8*t/dur_s + 2.0)
    for ch in range(2):
        buf[:, ch] += periodic_noise(n, rng,
            lambda f: np.exp(-((np.log2(np.maximum(f, 20) / 540.0)) ** 2) / 1.0)) * gust * 0.085
        buf[:, ch] += periodic_noise(n, rng, lambda f: 1.0 / (1 + (f / 180.0) ** 2)) * gust * 0.05
        # high whistle edge on gusts, midrange identity for phone speaker
        buf[:, ch] += periodic_noise(n, rng,
            lambda f: np.exp(-((np.log2(np.maximum(f, 20) / 1900.0)) ** 2) / 0.35)) \
            * np.maximum(0, gust - 0.75) * 0.05
    # signature: crystal tick answered a beat late, detuned (corruption echo)
    for t0, midi in [(6.0, 86), (17.5, 81), (29.0, 86)]:
        add_circ(buf, t0, crystal(midi, 1.8, 0.35), pan=-0.3, gain=0.55)
        add_circ(buf, t0 + BEAT, crystal(midi, 1.8, 0.35, detune_cents=-32), pan=0.35, gain=0.30)
    return circ_reverb(buf, 0.18, 2.4, seed=15, dark_hz=2800)

# ---------- crystal blade SFX family (mono, shared transient) ----------
def whoosh(rng, dur, f_lo, f_hi, peak_at=0.4, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # time-varying bandpass via STFT-free trick: sum of fixed bands, gains swept
    out = np.zeros(n)
    sweep = np.exp(np.interp(t / dur, [0, peak_at, 1], [math.log(f_lo), math.log(f_hi), math.log(f_lo * 1.6)]))
    for fc in [300, 600, 1200, 2400, 4800, 8000]:
        band = signal.lfilter(*signal.butter(2, [fc * 0.7, fc * 1.45], 'band', fs=SR), x)
        g = np.exp(-((np.log2(sweep / fc)) ** 2) / 0.8)
        out += band * g
    env = np.sin(np.pi * (t / dur) ** 0.85) ** 1.6
    out *= env
    return out / (np.max(np.abs(out)) + 1e-9) * vel

def blade_swing(ring_midi, seed):
    rng = np.random.default_rng(seed); dur = 0.45; n = int(dur * SR)
    x = np.zeros(n)
    w=whoosh(rng, dur - 0.01, 420, 2600, 0.42, 0.85); x[int(0.01*SR):int(0.01*SR)+len(w)] += w
    tick = crystal(ring_midi, 0.42, 0.8); x[int(0.005*SR):int(0.005*SR)+len(tick[:n])] += tick[:n-int(0.005*SR)] * 0.8
    return x

def blade_hit(seed=601):
    rng = np.random.default_rng(seed); dur = 0.60; n = int(dur * SR); x = np.zeros(n)
    w=whoosh(rng, 0.30, 500, 3000, 0.3, 0.7); x[int(0.005*SR):int(0.005*SR)+len(w)] += w
    for i, midi in enumerate([86, 90, 93]):  # shard cluster on attack only
        s = crystal(midi, 0.55, 0.9 - 0.18 * i); i0 = int((0.01 + 0.03 * i) * SR)
        x[i0:i0+len(s[:n-i0])] += s[:n-i0]
    th = thump(175, 0.25, 0.9); x[int(0.01*SR):int(0.01*SR)+len(th)] += th * 0.8
    burst = np.diff(rng.standard_normal(int(0.05*SR)+1))
    burst = signal.lfilter(*signal.butter(2, 2500, 'high', fs=SR), burst)
    x[int(0.01*SR):int(0.01*SR)+len(burst)] += burst / np.max(np.abs(burst)) * 0.35 \
        * np.exp(-np.arange(len(burst)) / (0.012 * SR))
    return x

def blade_block(seed=602):
    rng = np.random.default_rng(seed); dur = 0.50; n = int(dur * SR); x = np.zeros(n)
    w=whoosh(rng, 0.22, 600, 2200, 0.35, 0.45); x[int(0.005*SR):int(0.005*SR)+len(w)] += w
    # denser clang partials than swing ring = sibling, not identical
    t = np.arange(n) / SR; f = mf(81)
    for ratio, amp, tau in [(1, 1.0, 0.30), (1.48, 0.7, 0.22), (2.76, 0.55, 0.18), (4.1, 0.3, 0.10)]:
        x += amp * 0.30 * np.sin(2*np.pi*f*ratio*t + ratio) * np.exp(-t / tau) * (t > 0.01)
    th = thump(140, 0.2, 0.7); x[int(0.01*SR):int(0.01*SR)+len(th)] += th * 0.7
    return x

def blade_shard_hit(seed=603):
    rng = np.random.default_rng(seed); dur = 0.70; n = int(dur * SR); x = np.zeros(n)
    w=whoosh(rng, 0.35, 450, 3400, 0.35, 0.75); x[int(0.005*SR):int(0.005*SR)+len(w)] += w
    for i, midi in enumerate([86, 90, 93, 98]):  # motif-degree shard arpeggio
        s = crystal(midi, 0.6, 0.85 - 0.13 * i); i0 = int((0.01 + 0.045 * i) * SR)
        x[i0:i0+len(s[:n-i0])] += s[:n-i0]
    return x

def finish_sfx(x, peak_db):
    x = x - np.mean(x)
    fade = int(0.006 * SR)
    x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
    peak = np.max(np.abs(x)) + 1e-12
    return x * (10 ** (peak_db / 20) / peak)

# ---------- IO / loudness / MIDI ----------
def write_wav(path, buf):
    x = np.clip(buf, -0.999, 0.999)
    wavfile.write(path, SR, (x * 32767).astype(np.int16))

def measure_loudnorm(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
                        "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr; i = txt.rindex("{"); j = txt.rindex("}") + 1
    return json.loads(txt[i:j])

def apply_gain_db(buf, db):
    return buf * (10 ** (db / 20.0))

def gain_to_target(buf, name, target_lufs, tp_ceiling=-1.0):
    """Two-pass: measure rendered buffer, apply one linear gain (loop-safe)."""
    tmp = HERE / f".tmp_{name}.wav"; write_wav(tmp, buf)
    m = measure_loudnorm(tmp); tmp.unlink()
    gain = target_lufs - float(m["input_i"])
    gain = min(gain, tp_ceiling - float(m["input_tp"]))
    return apply_gain_db(buf, gain), gain, m

def encode_ogg(wav_path):
    ogg = wav_path.with_suffix(".ogg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav_path),
                    "-c:a", "libvorbis", "-q:a", "6", str(ogg)], check=True)
    return ogg

def _vlq(n):
    out = [n & 0x7F]; n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F)); n >>= 7
    return bytes(reversed(out))

def write_midi(path):
    """SMF format-1 town arrangement (melody/pad/bass), 72 BPM, for LMMS import."""
    TPB = 480
    def track(events):  # (tick, bytes)
        events.sort(key=lambda e: e[0]); data = b""; last = 0
        for tick, ev in events:
            data += _vlq(tick - last) + ev; last = tick
        data += _vlq(0) + b"\xFF\x2F\x00"
        return b"MTrk" + struct.pack(">I", len(data)) + data
    def notes_track(notes, chan, prog):
        ev = [(0, bytes([0xC0 | chan, prog]))]
        for tick, midi, dur, vel in notes:
            ev.append((tick, bytes([0x90 | chan, midi, vel])))
            ev.append((tick + dur, bytes([0x80 | chan, midi, 0])))
        return track(ev)
    tempo = int(60_000_000 / BPM)
    meta = track([(0, b"\xFF\x51\x03" + tempo.to_bytes(3, "big")),
                  (0, b"\xFF\x58\x04\x04\x02\x18\x08")])
    mel = [(int((bar * 4 + beat) * TPB), midi, int(dur * TPB), int(vel * 110))
           for bar, beat, midi, dur, vel in TOWN_MELODY]
    pad, bass = [], []
    for bar, (voicing, root, _arp) in enumerate(TOWN_CHORDS):
        for midi in voicing:
            pad.append((bar * 4 * TPB, midi, 4 * TPB, 62))
        for beat in (0, 2):
            bass.append((int((bar * 4 + beat) * TPB), root + 12, int(1.9 * TPB), 84))
    data = b"MThd" + struct.pack(">IHHH", 6, 1, 4, TPB) + meta \
        + notes_track(mel, 0, 0) + notes_track(pad, 1, 48) + notes_track(bass, 2, 33)
    path.write_bytes(data)

def main():
    report = {}
    town, stems = render_town()
    town_g, gain, m = gain_to_target(town, "town", -18.0)
    write_wav(HERE / "briarford_town_loop.wav", town_g)
    report["briarford_town_loop"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    for name, stem in stems.items():  # same gain: stems sum to the mix
        write_wav(HERE / f"briarford_stem_{name}.wav", apply_gain_db(stem, gain))
    corr = render_corruption()
    corr_g, gain, m = gain_to_target(corr, "corr", -20.0)
    write_wav(HERE / "corruption_dread_layer_loop.wav", corr_g)
    report["corruption_dread_layer_loop"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    motif = render_motif_solo()
    motif_g, gain, m = gain_to_target(motif, "motif", -18.0)
    write_wav(HERE / "elyra_leitmotif_solo.wav", motif_g)
    report["elyra_leitmotif_solo"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    amb = render_town_ambience()
    amb_g, gain, m = gain_to_target(amb, "amb", -26.0)
    write_wav(HERE / "ambience_briarford_bed_loop.wav", amb_g)
    report["ambience_briarford_bed_loop"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    wind = render_wind_ambience()
    wind_g, gain, m = gain_to_target(wind, "wind", -24.0)
    write_wav(HERE / "ambience_corruption_wind_loop.wav", wind_g)
    report["ambience_corruption_wind_loop"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    # audition demo (non-loop): town -> corruption crossfade -> town, proves layer sync
    demo_n = LOOP_N + int(20 * SR); demo = np.zeros((demo_n, 2))
    t = np.arange(demo_n) / SR
    corr_mix = np.tile(corr_g, (2, 1))[:demo_n] + np.tile(town_g, (2, 1))[:demo_n] * 0.35
    town_full = np.tile(town_g, (2, 1))[:demo_n]
    w = np.clip((t - 14) / 8, 0, 1); w = w * w * (3 - 2 * w)
    w2 = np.clip((t - 36) / 8, 0, 1); w2 = w2 * w2 * (3 - 2 * w2)
    mixw = w * (1 - w2)
    demo = town_full * (1 - mixw[:, None]) + corr_mix * mixw[:, None]
    fade = int(0.5 * SR); demo[-fade:] *= np.linspace(1, 0, fade)[:, None]
    demo, gain, m = gain_to_target(demo, "demo", -18.0)
    write_wav(HERE / "demo_town_to_corruption_crossfade.wav", demo)
    report["demo_town_to_corruption_crossfade"] = {"gain_db": round(gain, 2), "pre_lufs": m["input_i"], "pre_tp": m["input_tp"]}
    sfx = {
        "sfx_crystal_blade_swing1.wav": finish_sfx(blade_swing(86, 611), -3.0),
        "sfx_crystal_blade_swing2.wav": finish_sfx(blade_swing(90, 612), -3.0),
        "sfx_crystal_blade_swing3.wav": finish_sfx(blade_swing(93, 613), -3.0),
        "sfx_crystal_blade_hit.wav": finish_sfx(blade_hit(), -2.5),
        "sfx_crystal_blade_block.wav": finish_sfx(blade_block(), -3.0),
        "sfx_crystal_blade_shard_hit.wav": finish_sfx(blade_shard_hit(), -2.5),
    }
    for name, x in sfx.items():
        write_wav(HERE / name, x[:, None])
    write_midi(HERE / "briarford_town_arrangement.mid")
    for wav in ["briarford_town_loop.wav", "corruption_dread_layer_loop.wav",
                "elyra_leitmotif_solo.wav", "ambience_briarford_bed_loop.wav",
                "ambience_corruption_wind_loop.wav", "demo_town_to_corruption_crossfade.wav"]:
        encode_ogg(HERE / wav)
    (HERE / "render_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
