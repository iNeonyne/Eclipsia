# demo-dialogue1 — dialogue UI/trigger scratch candidate

**Candidate only. NOT merged into `game3d`. Independent QC (IQC) gate owed
before any merge/integration. Maker ≠ QC. No characters, no Blender.**

Minimal end-to-end demo of the staged Dialogue Manager trial
(4.3.0, `~/workspace/tools/godot-addons/dialogue_manager/`, MIT, Nathan Hoad)
in a throwaway Blazium 0.9.149 project, exercising the real runtime path —
not the example balloon:

- `project/signpost.dialogue` — `.dialogue` text: cue, condition on
  `GameState.read_sign`, two responses, flag-only mutations
  (`do GameState.visits += 1`, `do GameState.read_sign = true`), `=> END`.
- `project/game_state.gd` — GameState autoload; the only state dialogue
  reads/writes (lane3 research §4.1 pattern).
- `project/dialogue_balloon.gd` — custom balloon (code-built UI):
  `start(resource, cue, extra_game_states)` contract via
  `DialogueManager.show_dialogue_balloon_scene()`, typewriter text
  (55 cps, press to complete), response buttons, E/Space/click advance,
  parchment panel with Cainos outline `#4F2913`.
- `project/main.gd` — signpost prop (boxes), `Area3D` interact trigger
  (r=1.5 m), `[E] Read the signpost` prompt, purple proxy box mover
  (deliberately not a character), WASD/arrows + E interactive mode,
  and the scripted `--proof` harness.

## Run

```sh
./setup.sh   # copies staged addon into project/addons/ (gitignored)
~/workspace/tools/bin/blazium --headless --editor --path project --quit  # import .dialogue
xvfb-run -a ~/workspace/tools/bin/blazium --path project --resolution 640x360 -- --proof="$PWD/proof"
# interactive: drop --proof, WASD/arrows move, E talks
```

## Proof (engine, 640×360, Xvfb + gl_compatibility — NOT POCO)

`proof/run.log`: **PROOF PASS, 15/15 CHECK PASS, exit 0.**
Scripted sequence (temporal evidence in `proof/temporal-contact-sheet.png`,
native frames `proof/01..07-*.png`, each verified 640×360):

1. proxy walks toward signpost → 2. trigger fires, prompt shows →
3. balloon opens, typewriter mid-line → 4. two choices offered →
5. branch line after choice → 6. END closes balloon, HUD shows
`visits=1 read_sign=true` → 7. second talk shows the conditional
"familiar now" line.

Import of `signpost.dialogue` via the addon plugin: PASS
(headless editor reimport, exit 0).

## Honest limits / NOT RUN

- Balloon panel is fixed-height (172 px of 360) — readable but large;
  sizing/portrait/nameplate art is a later UI pass, not this demo.
- Default engine font; no pixel font, no portrait busts (npcdialogue1
  busts are a separate candidate), no voice/blip audio.
- One signpost, one cue; no NPC dialogue, quest flags beyond the two
  demo flags, no save persistence of GameState, no localization IDs yet.
- Touch input NOT RUN (E/Space/click only); POCO/device NOT RUN;
  Android export with addon NOT RUN; performance NOT RUN.
- `ERR_CANT_OPEN` audio warning under Xvfb in run.log (no audio device),
  unrelated to dialogue.
- Merge path if IQC passes: copy addon to `game3d/addons/`, enable plugin,
  add DialogueManager + GameState autoloads, port balloon/trigger —
  none of that done here.
