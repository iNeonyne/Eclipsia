# jsfxr Playbook — Deterministic SFX Synth (Node)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Eclipsia: 3D isometric, pixel-texture, **mobile-only Android**,
> Blazium/Godot + GDScript, agents headless. Design authority:
> [../14-audio-music.md](../14-audio-music.md) (§2 crystal identity,
> §4 SFX taxonomy). Siblings: [lmms.md](lmms.md) ·
> [audacity.md](audacity.md) · [sox.md](sox.md) · [ffmpeg.md](ffmpeg.md).
> **Listening verdict = Neonyne gate.** A synth recipe is a proposal
> until Neonyne hears it in game; agents report PASS/FAIL/NOT RUN.
> ⚠️ **Determinism caveat:** presets and noise use unseeded
> `Math.random` — jsfxr is deterministic **only** with fixed params
> JSON/b58 **plus** a seeded RNG (below) or a frozen WAV. Never claim
> "same preset = same sound" without one of those.

## Version / path / licence

| Item | Value (local, `tools/APPS.md (machine-local record, wiped/not in repo)`) |
|---|---|
| Version | **jsfxr 1.4.1** (npm, Node v24 locally); sfxr port by Eric Fredricksen, maintained by Chris McCormick |
| Path | `tools/jsfxr/ (machine-local, wiped)` (`node_modules/jsfxr/`, CLI `node_modules/jsfxr/sfxr-to-wav`) |
| Licence | **Unlicense** (public domain) — generated sounds are ours, no attribution; log recipe in manifest anyway |
| API | `sfxr.generate(preset)`, `sfxr.toWave(sound)` → WAV dataURI, `sfxr.toBuffer`, `b58encode/b58decode`, `Params`/`SoundEffect` classes |
| Presets | `pickupCoin laserShoot explosion powerUp hitHurt jump blipSelect synth tone click random` |

## Eclipsia use

- **Original, licence-clean synth SFX**: crystal shard ticks/pings,
  UI confirm/cancel/focus, dialogue blips, sanctuary chime seeds,
  hit-confirm pings, dash whoosh seeds — families in playbook 14 §4.
- **Fast variation sets**: one params JSON → seeded mutations
  (`params.mutate()`) → sibling variants (3–5 per repeated sound,
  playbook 14 §4) rendered to WAV, cleaned, shipped as WAV mono.
- **Prototypes/placeholders-that-aren't**: audible stand-ins for
  telegraphs/UI while LMMS/CC0 finals are made — labelled candidate,
  never silently final (makers never self-QC).
- Pitch recipes to the current music key where practical (crystal =
  pitched, clean, glassy; corruption = same motif detuned — §2).

## When NOT to use jsfxr

- **Music/ambience beds** — LMMS composes; jsfxr is one-shot synth only.
- **Realistic foley** (wood/cloth/water/footsteps) — CC0/reworked or
  LMMS; raw jsfxr reads 8-bit/retro and breaks dark-fantasy tone if
  shipped unprocessed. `pickupCoin`/`laserShoot` clichés are banned
  as-is (no coin sparkle, no sci-fi zap — playbook 14 §2).
- **Final hero sounds without layering/cleaning** — shard form/ultimate,
  boss telegraphs need LMMS layers + SoX/Audacity clean + in-engine mix.
- **Loops** — jsfxr envelopes are one-shot; looping beds are LMMS/OGG.
- Runtime synthesis in the shipped game — bake WAV at build time;
  Blazium plays files, not a JS synth. No web/sfxr.me dependency in
  pipeline (offline Node only; sfxr.me is a human recipe finder).

## Step workflow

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
5. **Clean route (mandatory)**: SoX/ffmpeg high-pass, trim silence,
   micro-fades, peak headroom; optionally layer 2–3 renders (fundamental
   + octave ping + soft noise) in SoX `-m` mix or LMMS. Raw jsfxr WAV
   never ships directly.
6. **Ship WAV mono** for short/positional SFX (Blazium QOA import);
   long dissolves/ultimates → OGG via ffmpeg. Manifest row + variants
   grouped (`variants_of`), independent QC, Neonyne listening gate.

## Exact headless / agent commands

Seeded, frozen-recipe render (the deterministic route):

```bash
cd tools/jsfxr (machine-local, wiped)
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

```bash
cd tools/jsfxr (machine-local, wiped)
node node_modules/jsfxr/sfxr-to-wav <B58_DEFINITION> out.wav
cat recipe.json | node node_modules/jsfxr/sfxr-to-wav out.wav
# NOTE: CLI defaults sample_size=8, sample_rate=44100, sound_vol=0.25
# unless the definition overrides — prefer the script route above.
```

Clean route (SoX) + verify:

```bash
SOX=tools/bin/sox (machine-local, wiped)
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
  stereo UI/music width comes from LMMS/engine, not jsfxr.
- Recipe JSON field names are jsfxr-internal (`wave_type`, `p_env_*`,
  `p_freq_*`, …); treat JSON as opaque source, edit via preset/mutate
  + re-render proof, don't hand-tune blind.
- `sfxr.play/toAudio` are browser WebAudio — irrelevant headless;
  agents use `toWave/toBuffer` only.

## QC checklist (PASS / FAIL / NOT RUN)

- [ ] Recipe JSON/b58 + seed committed beside WAV; re-render hash matches
- [ ] 16-bit, project rate, mono, duration within family spec
- [ ] Clean route applied (highpass/trim/fades/headroom); raw not shipped
- [ ] Peak ≤ −3 dBFS pre-mix, DC ≈ 0, no click at head/tail (`sox stat`)
- [ ] Variants sound like siblings (same recipe family, seeded mutations)
- [ ] No banned cliché (coin/laser) recognisable in final layer
- [ ] Manifest row: family/bus/variants/polyphony/source=jsfxr+recipe
- [ ] **Listening verdict — NOT RUN, Neonyne gate** (in-game, phone speaker)
- [ ] Independent QC (maker ≠ checker) before "final"

## Verdict

~~**KEEP — synth SFX seed generator.** Free, offline, recipe-as-source,~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
perfect for crystal/UI families and fast variants — **provided** the
seed/freeze discipline and clean route are followed. Raw output is
candidate material, never final audio.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (1.4.1, Unlicense, clean route),
  `tools/jsfxr/node_modules/jsfxr/{package.json,sfxr.js,sfxr-to-wav}`
  (defaults, `Math.random` noise/presets), playbook 14 §§2, 4, 7
- jsfxr repo/API/presets: https://github.com/chr15m/jsfxr
- jsfxr npm package: https://npm.io/package/jsfxr
