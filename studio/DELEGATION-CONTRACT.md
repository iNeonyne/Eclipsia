# Delegation contract — Eclipsia (adopted 2026-12-30)

Source: workflow research 2026-12-30 item 1 (owner adopted).
This file adds only the READ/DECIDE/WRITE tagging and trial measure.
It does **not** replace `studio/WORKFLOW-ADAPTS.md`: stage-brief +
report contract (§1), paid-job receipt rule (§2), routing table
work→owner→how (§3), and Space revision guard (§4) live there and
are referenced, not duplicated. On conflict, `studio/TRUTH.md`
(DRAFT, unfrozen) and the owner's latest word win.

## Principle: parallelise evidence, serialise taste

Evidence work scales sideways; taste work does not. Ten agents can
gather references, run validators, and render proofs in parallel.
One owner decides whether Elyra looks like Elyra. Parallel taste
produces variants nobody chose between, style drift, and rework —
the exact failures in `studio/QC-CALIBRATION.md`.

## The three tags

Every lane, subagent task, and stage brief carries exactly one tag.

| Tag | Meaning | Parallel? | Output |
|---|---|---|---|
| `READ` | Gather evidence: research, audits, inventories, measurements, proofs, QC scoring of someone else's work | Yes, freely — disjoint questions | Facts + sources + PASS/FAIL/NOT RUN; no files changed except its own report/evidence |
| `DECIDE` | A taste/canon/direction call: look, Elyra identity, style freeze, cast pick, scope | **No — single named owner, serial** | One recorded decision (Space Needs-you / delta spec / TRUTH update), with options + evidence attached |
| `WRITE` | Produce or change files/assets/code within an already-decided brief | Yes, only with disjoint file scopes | Named output paths + verification evidence |

Rules:

1. A `WRITE` lane may not silently make a `DECIDE` call. If the work
   hits an undecided taste/canon question, it stops that part,
   records the question with ready-to-judge evidence, and continues
   the rest. Provisional picks by the coordinator to unblock are
   allowed (owner autonomy rule) but must be labelled provisional
   and reversible; they are not locks.
2. A `READ` lane may recommend; it may not decide or write outside
   its evidence folder. Research that ends in "so we built it" has
   skipped a gate.
3. `DECIDE` items are batched into Space Needs-you only when ready
   to judge (complete pics/options/QC, no placeholders). The owner
   is pinged when a ready item pops; routine results stay in Space.
4. Maker ≠ QC: the agent that wrote a thing never scores it. QC is
   a `READ` lane owned by someone else (see routing table in
   WORKFLOW-ADAPTS §3).
5. Anti-sprawl: a lane exists only if it serves the Chapter 1 slice
   or a named pending decision. No lane, no tag, no run. Max ~5
   critical lanes per Muse; quality > tokens, caps are guardrails.

## Single-owner taste list (serialise these)

- Overall look / style freeze (TRUTH stays DRAFT until owner verdict)
- Elyra identity/keyframe, then cast-by-role picks
- Concept-art pick before any character/mob model (model must match)
- Detail-density vs noise/cramped balance in a scene
- Resolution/camera feel at game size (640 provisional)
- Publish, spend, delete, canon/story changes — owner only, always

Everything else — validators, perf measurement, reference gathering,
asset intake, code within a decided spec, docs — is parallelisable.

## Brief header (required, extends WORKFLOW-ADAPTS §1)

Every delegated task starts with this header. It is the §1 stage
brief plus tag and explicit in/out file scope; §1's report contract
still applies to the reply.

```
Tag: READ | DECIDE | WRITE
Objective: <one outcome; slice/decision it serves>
Owner: <Mue1/Mue2/Mue3/subagent> · Budget: <est cap, quality>tokens>
Files in: <paths read, + SHA/version where it matters>
Files out: <exact paths this lane may create/change — nothing else>
Sources: <TRUTH/CURRENT/delta spec/research the brief rests on>
Acceptance: <verifiable checks + evidence required>
Do not: <out of scope, parked, superseded/old-rule work>
```

A brief missing Files out or Acceptance is not ready to delegate;
the coordinator fixes the brief instead of letting the lane guess.
Scope creep found mid-lane is reported, not absorbed.

## Worked micro-examples

- `READ` — "Score candidate pack X against QC-CALIBRATION binary
  checks; output scores + defect list; change no asset files."
- `DECIDE` — "Owner picks Elyra concept 1–4 in Space; evidence:
  concepts at game size + IQC notes. No model work until picked."
- `WRITE` — "Implement delta spec `changes/detail-trim-pass/`;
  files out: `game3d/scenes/…`, proof renders; acceptance: validator
  PASS + 640 proof + draw calls reported."

## One-week trial (measure rework, not activity)

Trial from adoption (2026-12-30) for one week of studio work.
Coordinator logs, per lane, in the batch report (one line/lane):

- tag + objective served (slice/decision name)
- rework: was the output redone, rejected at QC, or overridden by
  owner verdict? (yes/no + one-line cause)
- cause class: brief unclear / taste decided in parallel / old-rule
  work / scope overlap / genuine new information

Keep/adjust rule at trial end: if rework caused by unclear briefs or
parallel taste does not fall versus the pre-trial pattern (owner
catching basic defects, old-rule lanes, unchosen variants), tighten
the header or the taste list — do not add more process elsewhere.
If tagging itself causes idle lanes, loosen `READ` first; `DECIDE`
serialisation is the last thing to relax. Report the verdict in
Space; do not silently keep or drop the contract.
