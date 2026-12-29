#!/usr/bin/env python3
"""Eclipsia cycle2 Lane G: original procedural audio candidates.
No samples, no voices, no external assets. Deterministic seeds.
48 kHz 16-bit WAV. SFX mono, loops/music stereo. Candidates only;
listening NOT RUN (maker cannot hear / self-approve)."""
import json, math, os, wave
import numpy as np

SR = 48000
OUT = os.path.expanduser("~/workspace/your_files/cycle2-audio/candidates")
os.makedirs(OUT, exist_ok=True)
rng_master = np.random.default_rng(20261229)

def t(n): return np.arange(n) / SR
def env_exp(n, tau): return np.exp(-t(n) / tau)
def fade(x, ms=5):
    n = min(len(x), int(SR * ms / 1000))
    if n > 1:
        r = np.linspace(0, 1, n); x = x.copy(); x[:n] *= r; x[-n:] *= r[::-1]
    return x
def crystal(freq, dur, tau=0.35, bright=1.0):
    n = int(SR * dur); tt = t(n); y = np.zeros(n)
    for ratio, amp in [(1,1.0),(2.76,0.45*bright),(5.40,0.22*bright),(8.93,0.10*bright)]:
        y += amp * np.sin(2*np.pi*freq*ratio*tt) * np.exp(-tt/(tau/(1+ratio*0.35)))
    return fade(y / 1.6, 3)
def pluck(freq, dur=1.2, tau=0.45):
    n = int(SR*dur); tt = t(n); y = np.zeros(n)
    for h in range(1, 7):
        y += (1/h**1.4) * np.sin(2*np.pi*freq*h*tt) * np.exp(-tt/(tau/h**0.5))
    return fade(y, 3)
def noise(dur, seed, lowpass=0.08):
    r = np.random.default_rng(seed); n = int(SR*dur)
    x = r.standard_normal(n); y = np.zeros(n); a = lowpass
    for i in range(n):  # one-pole; short files only except loops handled below
        y[i] = y[i-1] + a*(x[i]-y[i-1]) if i else x[i]*a
    return y / (np.max(np.abs(y)) + 1e-9)
def noise_fast(dur, seed, cutoff_hz):
    """FFT lowpass noise (fast for loops)."""
    r = np.random.default_rng(seed); n = int(SR*dur)
    x = r.standard_normal(n); X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1/SR); X *= 1/(1+(f/cutoff_hz)**2)
    y = np.fft.irfft(X, n); return y/(np.max(np.abs(y))+1e-9)
def place(buf, sig, at, gain=1.0, wrap=False):
    s = int(at*SR)
    if wrap:
        idx = (s + np.arange(len(sig))) % len(buf); buf[idx] += sig*gain
    else:
        e = min(len(buf), s+len(sig)); buf[s:e] += sig[:e-s]*gain
    return buf
def place_st(buf, sig, at, gain=1.0, pan=0.0, wrap=False):
    l = math.cos((pan+1)*math.pi/4); r = math.sin((pan+1)*math.pi/4)
    place(buf[:,0], sig, at, gain*l*1.414, wrap); place(buf[:,1], sig, at, gain*r*1.414, wrap)
    return buf
def normalise(x, peak_db):
    p = np.max(np.abs(x)) + 1e-12
    return x * (10**(peak_db/20) / p)
def write(name, x, peak_db):
    x = normalise(np.asarray(x, dtype=np.float64), peak_db)
    if x.ndim == 1: x = x[:, None]
    pcm = np.clip(x, -1, 1)
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((pcm*32767).astype("<i2").tobytes())
    rms = float(np.sqrt(np.mean(pcm**2)))
    # spectral centroid (mono mix)
    m = pcm.mean(axis=1); X = np.abs(np.fft.rfft(m*np.hanning(len(m))))
    fr = np.fft.rfftfreq(len(m), 1/SR)
    cent = float((fr*X).sum()/(X.sum()+1e-12))
    seam = float(abs(m[0]-m[-1]))
    return {"file": name, "dur_s": round(len(m)/SR,3), "channels": int(x.shape[1]),
            "peak_dbfs": round(20*math.log10(np.max(np.abs(pcm))+1e-12),2),
            "rms_dbfs": round(20*math.log10(rms+1e-12),2),
            "centroid_hz": int(cent), "seam_absdiff": round(seam,5)}

meta = []

# --- SFX: single crystal blade (canon: shards appear on attack only) ---
buf = np.zeros(int(SR*0.70))
for i, f in enumerate([880, 1108.7, 1318.5, 1568, 1760, 2217.5, 2637]):
    place(buf, crystal(f, 0.55, 0.30), i*0.045, 0.55)
place(buf, noise_fast(0.35, 11, 6000)*np.sin(np.pi*t(int(SR*0.35)))**2, 0.05, 0.18)
meta.append(write("sfx_crystal_blade_assemble.wav", fade(buf,4), -4))

buf = np.zeros(int(SR*0.80))
for i, f in enumerate([2637, 1975.5, 1568, 1174.7, 880]):
    place(buf, crystal(f, 0.6, 0.38, 0.7), i*0.09, 0.4)
meta.append(write("sfx_crystal_blade_dissipate.wav", fade(buf,4), -7))

buf = np.zeros(int(SR*0.45)); n = len(buf)
sw = noise_fast(0.45, 12, 9000) * (np.sin(np.pi*t(n))**3)
# rising sheen: amplitude-modulated high sine sweep
tt = t(n); sweep = np.sin(2*np.pi*(1800*tt + 2600*tt**2)) * np.sin(np.pi*tt/0.45)**2
place(buf, sw, 0, 0.8); place(buf, sweep, 0.03, 0.12)
place(buf, crystal(2349.3, 0.3, 0.18), 0.22, 0.25)
meta.append(write("sfx_crystal_blade_swing.wav", fade(buf,4), -4))

# --- RED telegraph (mob, generic): urgent, phone-band 700-1800 Hz ---
buf = np.zeros(int(SR*0.60))
for at, f in [(0.0, 740), (0.18, 988), (0.36, 1318.5)]:
    n = int(SR*0.16); tt = t(n)
    tone = (np.sin(2*np.pi*f*tt) + 0.35*np.sin(2*np.pi*f*2*tt)) * np.sin(np.pi*tt/0.16)**1.5
    place(buf, tone, at, 0.9)
meta.append(write("sfx_telegraph_red_mob.wav", fade(buf,3), -3))

buf = np.zeros(int(SR*0.18)); n = len(buf); tt = t(n)
place(buf, (np.sin(2*np.pi*1568*tt)+0.4*np.sin(2*np.pi*3136*tt))*np.exp(-tt/0.045), 0, 1.0)
meta.append(write("sfx_telegraph_red_lock.wav", fade(buf,2), -3))

# --- UI / quest / pickup (crystal family) ---
buf = np.zeros(int(SR*0.40))
place(buf, crystal(1318.5, 0.35, 0.22), 0, 0.7); place(buf, crystal(1975.5, 0.35, 0.26), 0.07, 0.6)
meta.append(write("sfx_ui_crystal_confirm.wav", fade(buf,3), -8))

buf = np.zeros(int(SR*0.40))
place(buf, crystal(1174.7, 0.3, 0.2, 0.6), 0, 0.6); place(buf, crystal(880, 0.35, 0.24, 0.6), 0.08, 0.55)
meta.append(write("sfx_ui_crystal_cancel.wav", fade(buf,3), -8))

buf = np.zeros(int(SR*1.10))
for i, f in enumerate([587.3, 880, 1174.7, 1480]):  # D5 A5 D6 F#6
    place(buf, pluck(f, 0.9, 0.5), i*0.13, 0.8)
place(buf, crystal(2349.3, 0.7, 0.4), 0.39, 0.3)
meta.append(write("sfx_quest_accept_chime.wav", fade(buf,4), -6))

buf = np.zeros(int(SR*0.55))
for i, f in enumerate([2093, 2637, 3136]):
    place(buf, crystal(f, 0.45, 0.28), i*0.05, 0.5)
meta.append(write("sfx_pickup_crystal_shard.wav", fade(buf,3), -7))

# crater rumble stinger
buf = np.zeros(int(SR*1.60)); n = len(buf); tt = t(n)
place(buf, np.sin(2*np.pi*(72*tt - 14*tt**2))*np.exp(-tt/0.7), 0, 1.0)
place(buf, noise_fast(1.6, 13, 220)*np.exp(-tt/0.55), 0, 0.7)
place(buf, crystal(440, 1.2, 0.6, 0.5), 0.25, 0.18)  # wrong/detuned-ish colour
place(buf, crystal(466.2, 1.2, 0.6, 0.5), 0.25, 0.15)
meta.append(write("sfx_crater_rumble_stinger.wav", fade(buf,6), -3))

# ash/gravel steps x3
for i in range(3):
    dur = 0.22; n = int(SR*dur); tt = t(n)
    y = noise_fast(dur, 20+i, 2600) * np.exp(-tt/0.055)
    y += noise_fast(dur, 30+i, 500) * np.exp(-tt/0.09) * 0.6
    meta.append(write(f"sfx_step_ash_{i+1}.wav", fade(y,3), -11))

# --- Ambience loops (16 s stereo, wrap tails) ---
def amb_crater():
    dur = 16.0; buf = np.zeros((int(SR*dur), 2)); tt = t(len(buf))
    for ch, seed in [(0,41),(1,42)]:
        wind = noise_fast(dur, seed, 480)
        gust = 0.55 + 0.45*np.sin(2*np.pi*3*tt/dur + ch) * np.sin(2*np.pi*1*tt/dur)
        buf[:,ch] += wind * gust * 0.8
        buf[:,ch] += 0.16*np.sin(2*np.pi*73.4*tt + ch*0.7)  # D2 drone, integer cycles? 73.4*16=1174.4 -> use 73.4375
    # redo drone exactly periodic: subtract approx, add exact
    for ch in range(2):
        buf[:,ch] -= 0.16*np.sin(2*np.pi*73.4*tt + ch*0.7)
        buf[:,ch] += 0.16*np.sin(2*np.pi*73.4375*tt + ch*0.7)
    for at, f, pan in [(2.1,1568,-0.5),(6.7,1174.7,0.4),(11.3,1975.5,-0.2),(14.6,880,0.6)]:
        place_st(buf, crystal(f, 1.4, 0.7, 0.5), at, 0.10, pan, wrap=True)
    return buf  # FFT noise + integer-cycle LFO/drone + wrapped tails = periodic
meta.append(write("amb_crater_wind_ash_loop.wav", amb_crater(), -12))

def amb_briarford_dusk():
    dur = 16.0; buf = np.zeros((int(SR*dur), 2)); tt = t(len(buf))
    for ch, seed in [(0,51),(1,52)]:
        buf[:,ch] += noise_fast(dur, seed, 350) * (0.4+0.2*np.sin(2*np.pi*2*tt/dur+ch)) * 0.5
        # crickets: pulsed 4.2k, integer pulses per loop
        pulse = np.maximum(0, np.sin(2*np.pi*8*tt/dur*8 + ch*2))**6
        buf[:,ch] += 0.05*np.sin(2*np.pi*4200*tt+ch)*pulse*(0.6+0.4*np.sin(2*np.pi*tt/dur+ch))
    # distant bell (D5) once, tail wraps
    place_st(buf, crystal(587.3, 3.0, 1.1, 0.6), 0.5, 0.22, -0.3, wrap=True)
    place_st(buf, crystal(880, 2.0, 0.8, 0.5), 8.5, 0.10, 0.4, wrap=True)
    return buf  # periodic construction, see crater
meta.append(write("amb_briarford_dusk_loop.wav", amb_briarford_dusk(), -12))

# --- Music loops (32 s stereo, wrap tails) ---
def pad_chord(buf, freqs, at, dur, gain):
    n = int(SR*dur); tt = t(n)
    env = np.sin(np.pi*np.clip(tt/dur,0,1))**1.5
    for f in freqs:
        for det in (-0.15, 0.15):
            sig = np.sin(2*np.pi*(f+det)*tt)*env
            place_st(buf, sig, at, gain/len(freqs), pan=det*2, wrap=True)
def music_crater():
    dur = 32.0; buf = np.zeros((int(SR*dur),2))
    chords = [[146.8,220,293.7,349.2],[116.5,174.6,233.1,293.7],
              [130.8,196,261.6,311.1],[110,164.8,220,277.2]]  # Dm Bb Cm? A-ish tension
    for i,c in enumerate(chords): pad_chord(buf, c, i*8, 9.0, 0.55)
    melody = [(1.0,587.3),(3.5,523.3),(6.0,440),(9.0,466.2),(12.5,587.3),
              (17.0,622.3),(20.5,523.3),(25.0,554.4),(28.5,440)]
    for at,f in melody: place_st(buf, pluck(f,2.2,0.8), at, 0.5, pan=-0.15, wrap=True)
    for i in range(8):  # sparse low pulse, restrained
        n=int(SR*0.5); tt=t(n)
        place_st(buf, np.sin(2*np.pi*73.4*tt)*np.exp(-tt/0.18), i*4+0.0, 0.35, 0, wrap=True)
    return buf
meta.append(write("music_crater_explore_loop.wav", np.tanh(music_crater()*1.6), -5))

def music_briarford():
    dur = 32.0; buf = np.zeros((int(SR*dur),2))
    chords = [[146.8,220,293.7,370],[196,293.7,392,493.9],
              [164.8,246.9,329.6,440],[146.8,220,293.7,370]]  # D G Em D warm
    for i,c in enumerate(chords): pad_chord(buf, c, i*8, 9.0, 0.45)
    melody = [(0.5,587.3),(1.5,739.99),(2.5,880),(4.0,739.99),(6.0,587.3),
              (8.5,783.99),(10.0,987.8),(12.0,783.99),(14.0,587.3),
              (16.5,659.3),(18.0,880),(20.0,659.3),(22.0,493.9),
              (24.5,587.3),(26.0,739.99),(28.0,880),(30.0,739.99)]
    for at,f in melody: place_st(buf, pluck(f,1.8,0.6), at, 0.45, pan=0.1, wrap=True)
    for i in range(16):  # soft frame-drum-ish thump on beats 1/3
        n=int(SR*0.3); tt=t(n)
        place_st(buf, np.sin(2*np.pi*98*tt)*np.exp(-tt/0.09), i*2, 0.22, 0, wrap=True)
    return buf
meta.append(write("music_briarford_town_loop.wav", np.tanh(music_briarford()*1.6), -5))

print(json.dumps(meta, indent=1))
with open(os.path.join(OUT, "measurements.json"), "w") as f: json.dump(meta, f, indent=1)
