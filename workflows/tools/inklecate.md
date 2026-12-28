# Playbook: inklecate — Ink dialogue compiler gate for Eclipsia

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: inklecate — Ink dialogue compiler gate for Eclipsia. Status (verified 2026-12-28): NOT INSTALLED. Replacement: none installed — dialogue data validation via Python/ripgrep + in-engine checks until a role-12 ticket installs it. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Version / path / licence

| Item | Value |
|---|---|
| inklecate | Historical: **1.2.1** once recorded — **NOT INSTALLED now**, no local verification stands; MIT (inkle) upstream |
| Binary | Historical only: a former `tools/bin/` path was once recorded — **not present now**, do not cite as current |
| Usage line (historical) | `inklecate <options> <ink file>` — no `--help`/`--version` flag was recorded historically; not verified on any current binary |
| Output | compiled story JSON for an Ink runtime (C#/JS ports; Blazium needs a GDScript Ink runtime or a ticketed bridge — see Gotchas) |

## Eclipsia use — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

> **HISTORICAL / NOT RUNNABLE:** inklecate is NOT INSTALLED (BOUNDARIES Tool Status). The compile-gate discipline below is a historical record only — do not run its commands and do not claim a compile gate exists until a role-12 install ticket installs and re-verifies it. Current route: Python/ripgrep + in-engine dialogue checks.

- **Compile gate (historical, NOT RUN):** every `.ink` change was to compile clean with a pinned
  inklecate before commit/import — that gate does not exist locally now.
  Catches syntax errors, bad diverts (`-> knot`), missing INCLUDEs,
  duplicate knots — in seconds, headless, no editor.
- **Stats gate:** `-s` word/knot counts to spot accidental dialogue bloat
  or a truncated file in review.
- **Play smoke:** `-p` console playthrough of a knot for writer/QC checks
  (scripted stdin), proving choices/diverts actually flow.

## When NOT to use

- **Not a writing authorisation.** Do not draft dialogue for chapters/
  scenes Neonyne hasn't authorised just because the compiler exists.
  APPS.md's original note stands: no dialogue drafting until Neonyne says
  (Ch.1 authorised; later chapters not yet).
- Not a story-quality or canon check: compiling ≠ consistent with canon,
  voice cards, or the 12-chapter outline. Continuity review is separate.
- Not the runtime: inklecate output JSON still needs an Ink runtime in
  Blazium. Do not claim "dialogue works in game" from a compile pass.
- Not for localisation, voice (text-only game), or UI layout proof —
  line length/readability on phone is a device/UI check.

## Dialogue authorisation gate (check before writing/compiling new scenes)

1. Is this scene/chapter authorised? (Ch.1 yes; later chapters need a go.)
2. Does it match current canon/outline/voice cards, or is a writer canon
   change being recorded in canon/docs + digest?
3. Only then: write `.ink` → compile gate → continuity/QC review → import.

If (1) is no: stop, report BLOCKED on authorisation. Compiling existing
authorised files for regression checks is always allowed.

## Step workflow — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

1. Author/edit `.ink` (one entry file per chapter/scene, `INCLUDE` shared
   files; keep knots named after scene beats for reviewability).
2. Compile to a scratch JSON; require exit 0 and no `ERROR:` lines.
   Warnings are triaged, not ignored (unused knots may be intentional —
   note why).
3. Stats pass (`-s`) recorded in the ticket (words, knots) for size drift.
4. Optional scripted play (`-p` with piped choices) for branching smoke.
5. Commit `.ink` source; compiled JSON is a build artifact — commit it only
   if the runtime ticket decides the game loads committed JSON (then
   regenerate + diff in the same commit, never hand-edit JSON).
6. Import into Blazium per the runtime ticket; in-engine dialogue proof is
   a separate PASS/FAIL.

## Exact agent commands — HISTORICAL / NOT RUNNABLE (NOT INSTALLED)

> **HISTORICAL / NOT RUNNABLE:** this tool is NOT INSTALLED (BOUNDARIES Tool Status); commands below are a historical record only — do not run them. Use the replacement route in the header.

```text
# HISTORICAL / NOT RUNNABLE — tool NOT INSTALLED (BOUNDARIES Tool Status); do not run.
# HISTORICAL ONLY — inklecate not present; do not run
INK=inklecate  # historical name only, no local binary

# Compile gate (entry file pulls its INCLUDEs)
$INK -o /tmp/ch1.json game/dialogue/ch1/main.ink
echo "exit=$?"        # must be 0; errors print with file:line

# Verbose timings (slow INCLUDE graphs)
$INK -v -o /tmp/ch1.json dialogue/ch1/main.ink

# Count all visits (only if runtime uses TURNS_SINCE/read counts widely)
$INK -c -o /tmp/ch1.json dialogue/ch1/main.ink

# Stats JSON (word count etc.) for the ticket
$INK -s dialogue/ch1/main.ink

# Scripted play smoke: feed choice numbers on stdin, cap output
printf '1\n1\n2\n' | timeout 10 $INK -p dialogue/ch1/main.ink | head -100

# Gate every entry file in a tree (fail fast, collect all)
fail=0
for f in dialogue/*/main.ink; do
  $INK -o "/tmp/$(basename $(dirname $f)).json" "$f" || fail=1
done
[ $fail -eq 0 ] && echo INK_GATE_PASS || echo INK_GATE_FAIL

# JSON sanity of the artifact
python3 -c "import json;d=json.load(open('/tmp/ch1.json'));print(sorted(d)[:5])"
```

Flags (historical, from the former binary's recorded usage): `-o <file>` output, `-c` count all
visits, `-p` play mode, `-j` JSON protocol output (for tools like Inky —
not for game import), `-s` stats JSON, `-v` verbose timings,
`-k` keep playing after end, `-x <dir>` compiler plugins (do not use
without a ticket — plugin code execution).

## Gotchas

- No `--help`: passing it prints "Unsupported argument type" per letter
  then usage, exit 0 — don't script against `--help`/`--version`; pin is
  by path + APPS.md.
- Default output name is `<input>.ink.json` next to the source if `-o` is
  omitted — always pass `-o` to a scratch/artifact path so the tree stays
  clean.
- INCLUDE paths are relative to the including file; compile from the entry
  file, not from fragments (fragments alone fail on missing knots — that's
  expected, not a bug).
- Compiled JSON embeds compiler/runtime version expectations; a runtime
  older than the JSON format fails at load, not compile. Pin runtime to
  ink 1.2.1-compatible when the Blazium runtime ticket lands.
- `-j` output is the Inky tool protocol, not a story file — never ship it.
- Unicode/punctuation: keep `.ink` UTF-8; smart quotes in choice text are
  fine, but invisible characters from copy-paste cause baffling parse
  errors — check with `cat -A` / hexdump on stubborn lines.
- External functions (`EXTERNAL`) compile fine but explode at runtime if
  the Blazium side doesn't bind them; list every EXTERNAL in the ticket.

## QC checklist — NOT RUN (inklecate NOT INSTALLED; every item below is NOT RUN until an install ticket re-verifies it)

- [ ] PASS/FAIL/NOT RUN — authorisation gate checked (chapter/scene allowed)
- [ ] PASS/FAIL/NOT RUN — entry `.ink` compiles exit 0, zero ERROR lines
- [ ] PASS/FAIL/NOT RUN — warnings triaged with reasons
- [ ] PASS/FAIL/NOT RUN — stats (`-s`) recorded; size drift explained
- [ ] PASS/FAIL/NOT RUN — scripted play smoke reaches an ending/divert target
- [ ] PASS/FAIL/NOT RUN — EXTERNAL functions listed for runtime binding
- [ ] PASS/FAIL/NOT RUN — compiled JSON not hand-edited; regenerated if committed
- [ ] PASS/FAIL/NOT RUN — in-engine (Blazium) dialogue run — separate proof, NOT RUN until runtime exists

## Verdict

~~**KEEP — compile gate only.**~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only). No current compile gate, binary, or KEEP verdict stands; authorised-dialogue syntax proof is NOT RUN via inklecate. It grants no writing authorisation and no in-game claim.

## Sources

- Local: BOUNDARIES Tool Status (NOT INSTALLED); historical binary-usage claims are withdrawn as current verification.
- Ink / inklecate: https://github.com/inkle/ink
- Ink writing docs: https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md
