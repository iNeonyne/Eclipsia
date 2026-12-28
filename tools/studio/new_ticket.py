#!/usr/bin/env python3
"""Scaffold a complete Eclipsia ticket without overwriting existing work."""
import argparse,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("ticket_id"); p.add_argument("title")
 p.add_argument("--owner",default="[role / agent]"); p.add_argument("--reviewer",default="[independent reviewer]")
 p.add_argument("--priority",choices=["P0","P1","P2","P3"],default="P1")
 p.add_argument("--output-dir",type=Path,default=ROOT/"studio/tickets/generated")
 a=p.parse_args()
 if not re.fullmatch(r"[A-Z][A-Z0-9]+-\d{2,4}",a.ticket_id): p.error("ID must look like UI-014 or PERF-120")
 out=a.output_dir/f"{a.ticket_id}-{slug(a.title)}.md"
 if out.exists(): p.error(f"refusing to overwrite {out}")
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(f"""# {a.ticket_id} — {a.title}

- Status: Proposed
- Priority: {a.priority}
- Owner: {a.owner}
- Independent reviewer: {a.reviewer}
- Created: [YYYY-MM-DD]

## Player-visible outcome
{a.title}

## Why it matters
[Player impact and milestone]

## Scope
- [Included work]

## Out of scope
- [Explicit exclusions]

## Dependencies and affected paths
- [Dependencies and paths; confirm one owner per path]

## Canon and constraints
- [Confirmed canon / creative direction]
- [Platform, performance, licence and safety constraints]

## Playbooks, roles and skills
- [Read-first playbooks]
- [Supporting playbooks]
- [Owning role]
- [Relevant skills]

## Acceptance criteria
- [ ] [Observable criterion]
- [ ] [Regression criterion]

## Test-first and verification plan
- [Failing test/reproduction before implementation]
- [Targeted test command]
- [Full relevant suite command]
- [Engine/device/audio/visual checks as applicable]

## Evidence
- [Logs, captures, metrics, build identity]

## Risk and rollback
- [Risk and checkpoint/rollback steps]

## Independent review
- Verdict: NOT RUN
- Notes: [Reviewer findings]

## Final status
- PASS / FAIL / NOT RUN / BLOCKED: NOT RUN
- Reason: [Evidence-backed result]
""",encoding="utf-8")
 print(out.relative_to(ROOT) if out.is_relative_to(ROOT) else out)
if __name__=="__main__": main()
