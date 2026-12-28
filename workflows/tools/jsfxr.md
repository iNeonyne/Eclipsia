# jsfxr Playbook — Deterministic SFX Synth (Node)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: jsfxr Playbook — Deterministic SFX Synth (Node). Status (verified 2026-12-28): NOT INSTALLED. Replacement: rfxgen 5.0 (installed, `~/workspace/tools/bin/rfxgen`) for retro SFX presets; ffmpeg for processing. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: `../BOUNDARIES.md`.

## Version / path / licence

| Item | Historical value (NOT INSTALLED now; BOUNDARIES Tool Status) |
|---|---|
| Version | Historical: **jsfxr 1.4.1** (npm); sfxr port by Eric Fredricksen, maintained by Chris McCormick — not present locally |
| Path | Historical only: former machine-local `~/workspace/tools/jsfxr/` — **not present now**, do not cite as current |
| Licence | **Unlicense** (public domain) — generated sounds are ours, no attribution; log recipe in manifest anyway |
| API | `sfxr.generate(preset)`, `sfxr.toWave(sound)` → WAV dataURI, `sfxr.toBuffer`, `b58encode/b58decode`, `Params`/`SoundEffect` classes |
| Presets | `pickupCoin laserShoot explosion powerUp hitHurt jump blipSelect synth tone click random` |

## Eclipsia use — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

- **Original, licence-clean synth SFX**: crystal shard ticks/pings,
  UI confirm/cancel/focus, dialogue blips, sanctuary chime seeds,
  hit-confirm pings, dash whoosh seeds — families in playbook 14 §4.
- **Fast variation sets**: one params JSON → seeded mutations
  (`params.mutate()`) → sibling variants (3–5 per repeated sound,
  playbook 14 §4) rendered to WAV, cleaned, shipped as WAV mono.
- **Prototypes/placeholders-that-aren't**: audible stand-ins for
  telegraphs/UI while finals are made (LMMS NOT INSTALLED) — labelled candidate,
  never silently final (makers never self-QC).
- Pitch recipes to the current music key where practical (crystal =
  pitched, clean, glassy; corruption = same motif detuned — §2).

## When NOT to use jsfxr

- **Music/ambience beds** — no installed composer (LMMS NOT INSTALLED); jsfxr is one-shot synth only.
- **Realistic foley** (wood/cloth/water/footsteps) — CC0/reworked or
  a ticketed route (LMMS NOT INSTALLED); raw jsfxr reads 8-bit/retro and breaks dark-fantasy tone if
  shipped unprocessed. `pickupCoin`/`laserShoot` clichés are banned
  as-is (no coin sparkle, no sci-fi zap — playbook 14 §2).
- **Final hero sounds without layering/cleaning** — shard form/ultimate,
  boss telegraphs need layering + ffmpeg clean + in-engine mix (LMMS/SoX/Audacity NOT INSTALLED).
- **Loops** — jsfxr envelopes are one-shot; looping beds are OGG via ffmpeg (LMMS NOT INSTALLED).
- Runtime synthesis in the shipped game — bake WAV at build time;
  Blazium plays files, not a JS synth. No web/sfxr.me dependency in
  pipeline (offline Node only; sfxr.me is a human recipe finder).

## Step workflow — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

1. **Spec the family** (playbook 14 §4): bus, variant count, polyphony
   cap, priority, target duration (UI <0.3 s proposal), pitch/key.
2. **Recipe, not preset roulette**: start from a preset or `Params`,
   then freeze the full params JSON (or b58 string) in the repo next to
   the WAV. The JSON is the source; the WAV is the render.
3. **Seed the RNG** before generating (script below) so re-renders are
   bit-identical; record seed in manifest. Noise-wave sounds especially
   (noise buffer is `Math.random` per render).
4. **Render 16-bit** at project rate (48 kHz proposal; jsfxr default
   44100, CLI default `sample_size=8` — override both, 8-bit is harsh
   on phone speakers and wastes the clean-up stage).
5. **Clean route (mandatory)**: ffmpeg high-pass (SoX NOT INSTALLED), trim silence,
   micro-fades, peak headroom; optionally layer 2–3 renders (fundamental
   + octave ping + soft noise) in ffmpeg. Raw jsfxr WAV
   never ships directly.
6. **Ship WAV mono** for short/positional SFX (Blazium QOA import);
   long dissolves/ultimates → OGG via ffmpeg. Manifest row + variants
   grouped (`variants_of`), independent QC, Neonyne listening gate.

## Exact headless / agent commands — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

> **HISTORICAL / NOT RUNNABLE:** NOT INSTALLED (BOUNDARIES); do not run — use header replacement.

Seeded, frozen-recipe render (the deterministic route):

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
cd ~/workspace/tools/jsfxr  # former dir, removed; historical
cat > /tmp/render_sfx.js <<'JS'
// Seed Math.random (mulberry32) BEFORE requiring/generating
let s = 1234567 >>> 0;
Math.random = () => { s = (s + 0x6D2B79F5) >>> 0;
  let t = Math.imul(s ^ (s >>> 15), 1 | s);
  t ^= t + Math.imul(t ^ (t >>> 7), 61 | t);
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const { sfxr } = require('jsfxr');
const fs = require('fs');
// Frozen recipe: preset as starting point, params saved as source
const sound = sfxr.generate('blipSelect', { sound_vol: 0.25 });
sound.sample_rate = 48000; sound.sample_size = 16;
fs.writeFileSync('ui_confirm_recipe.json', JSON.stringify(sound, null, 2));
const wav = sfxr.toWave(sound);
fs.writeFileSync('ui_confirm_raw.wav',
  Buffer.from(wav.dataURI.split(',')[1], 'base64'));
console.log('b58:', sfxr.b58encode(sound));
JS
node /tmp/render_sfx.js
# Re-render from frozen recipe (same seed => identical WAV):
node -e "const {sfxr}=require('jsfxr');const fs=require('fs');\
const p=JSON.parse(fs.readFileSync('ui_confirm_recipe.json'));\
fs.writeFileSync('ui_confirm_raw2.wav',\
Buffer.from(sfxr.toWave(p).dataURI.split(',')[1],'base64'))"
sha256sum ui_confirm_raw.wav ui_confirm_raw2.wav   # must match for non-noise
```

CLI route (b58 definition from sfxr.me, or JSON on stdin):

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
cd ~/workspace/tools/jsfxr  # former dir, removed; historical
node node_modules/jsfxr/sfxr-to-wav <B58_DEFINITION> out.wav
cat recipe.json | node node_modules/jsfxr/sfxr-to-wav out.wav
# NOTE: CLI defaults sample_size=8, sample_rate=44100, sound_vol=0.25
# unless the definition overrides — prefer the script route above.
```

Clean route (historical SoX; installed route is ffmpeg) + verify:

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
SOX=<former-sox-binary>  # sox NOT INSTALLED; historical
$SOX ui_confirm_raw.wav ui_confirm.wav highpass 120 \
  silence 1 0.01 0.1% reverse silence 1 0.01 0.1% reverse \
  fade 0.002 -0 0.01 norm -6
$SOX ui_confirm.wav -n stat    # duration/peak/RMS/DC into manifest
ffprobe -v error -show_entries stream=sample_rate,channels \
  -show_entries format=duration -of csv=p=0 ui_confirm.wav
```

## Gotchas

- **Unseeded randomness everywhere**: preset generators call `rnd()`
  (`Math.random`), noise buffer refills with `Math.random` — same
  preset twice = different sounds; same noise recipe twice = different
  WAVs. Seed (above) or freeze the WAV + recipe; record which.
- **8-bit/44.1 kHz defaults** in CLI and `Params` (`sound_vol=0.5`
  library, `0.25` CLI/`generate`). Set `sample_size=16`,
  `sample_rate=48000`, explicit `sound_vol` every render.
- **Harsh/retro timbre**: square/saw + bit-crush artefacts fatigue fast
  and clash with dark fantasy. Prefer sine/triangle-leaning recipes,
  lowpass/highpass clean, layering, short durations; A/B on phone
  speaker (no bass <~200 Hz, playbook 14 §1.5).
- **`sound_vol` is exponential** (`gain = exp(vol)-1`): small changes,
  big level jumps. Final level set in clean/mix stage, not by vol alone.
- **No stereo/position**: output is mono — correct for positional SFX;
  stereo UI/music width comes from the engine/mix, not jsfxr (LMMS NOT INSTALLED).
- Recipe JSON field names are jsfxr-internal (`wave_type`, `p_env_*`,
  `p_freq_*`, …); treat JSON as opaque source, edit via preset/mutate
  + re-render proof, don't hand-tune blind.
- `sfxr.play/toAudio` are browser WebAudio — irrelevant headless;
  agents use `toWave/toBuffer` only.

## QC checklist — NOT RUN (jsfxr NOT INSTALLED; every item below is NOT RUN until a role-12 install ticket re-verifies it)

- [ ] Recipe JSON/b58 + seed committed beside WAV; re-render hash matches
- [ ] 16-bit, project rate, mono, duration within family spec
- [ ] Clean route applied (highpass/trim/fades/headroom); raw not shipped
- [ ] Peak ≤ −3 dBFS pre-mix, DC ≈ 0, no click at head/tail (ffmpeg `astats`; sox NOT INSTALLED)
- [ ] Variants sound like siblings (same recipe family, seeded mutations)
- [ ] No banned cliché (coin/laser) recognisable in final layer
- [ ] Manifest row: family/bus/variants/polyphony/source=jsfxr+recipe
- [ ] **Listening verdict — NOT RUN, Neonyne gate** (in-game, phone speaker)
- [ ] Independent QC (maker ≠ checker) before "final"

## Verdict

SUPERSEDED (former verdict withdrawn): NOT INSTALLED 2026-12-28 (historical verdict only; no KEEP verdict stands).
Installed SFX route is rfxgen + ffmpeg; raw synth output is
candidate material, never final audio.

## Sources

- Local: BOUNDARIES Tool Status (NOT INSTALLED); playbook 14 §§2, 4, 7. Historical jsfxr paths/defaults are not a current local record.
- jsfxr repo/API/presets: https://github.com/chr15m/jsfxr
- jsfxr npm package: https://npm.io/package/jsfxr
