#!/usr/bin/env python3
"""Scaffold an Eclipsia ticket proposal with all mandatory fields.

Ticket model (binding 2026-12-28): the single legacy file
`studio/tickets/P0-P1-TICKETS.md` is authoritative; per-ticket files are
proposals. This scaffold emits every mandatory label verbatim so a
proposal can be pasted into that file and marked Ready once filled.
Legacy prep tickets lacking the labels are historical/not Ready.
"""
import argparse, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Mandatory labels for new/Ready tickets, verbatim (binding 2026-12-28).
MANDATORY_LABELS = [
    "ID", "Lane", "Title", "Status", "Priority", "Owner", "Reviewer",
    "Outcome", "Why", "Scope IN", "Scope OUT", "Dependencies",
    "Affected paths", "Touch map", "Canon/creative constraints", "Risks",
    "Playbooks/roles/skills", "Acceptance criteria", "Test-first plan",
    "Verification commands", "Evidence", "Budget", "Rollback/checkpoint",
    "Independent review verdict", "Final status",
]
LANES = ["Vibe Spike", "Studio Production"]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def render(ticket_id, title, owner, reviewer, priority, lane, budget):
    return f"""# {ticket_id} — {title}

> Proposal scaffold (per-ticket files are proposals; the authoritative
> ticket list is `studio/tickets/P0-P1-TICKETS.md`). Fill every field,
> then paste into that file. Status stays Proposed until all mandatory
> fields are complete — only then may it be marked Ready.

- **ID:** {ticket_id}
- **Lane:** {lane}
- **Title:** {title}
- **Status:** Proposed
- **Priority:** {priority}
- **Owner:** {owner}
- **Reviewer:** {reviewer}
- **Outcome:** [Player-visible outcome]
- **Why:** [Player impact and milestone]
- **Scope IN:** [Included work]
- **Scope OUT:** [Explicit exclusions]
- **Dependencies:** [Ticket IDs / none]
- **Affected paths:** [Paths; confirm one owner per path]
- **Touch map:** allowed: [paths] | forbidden: [paths] | escalation: [who/what triggers escalation]
- **Canon/creative constraints:** [Confirmed canon / HD-2D direction lock; platform, performance, licence, safety constraints]
- **Risks:** [Risks and mitigations]
- **Playbooks/roles/skills:** [Read-first + supporting playbooks via workflows/find_playbook.py; owning role; relevant skills]
- **Acceptance criteria:** [ ] [Observable criterion]; [ ] [Regression criterion]
- **Budget:** {budget}
- **Evidence:** [Logs, captures, metrics, build identity — attached when run]
- **Rollback/checkpoint:** [Checkpoint and rollback steps]

## Test-first and verification plan

- **Test-first plan:** [Failing test/reproduction before implementation]
- **Verification commands:** [Exact targeted + full-suite commands; engine/device/audio/visual checks as applicable]

## Independent review

- **Independent review verdict:** NOT RUN
- **Final status:** NOT RUN — [evidence-backed PASS / FAIL / NOT RUN / BLOCKED and reason]
"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ticket_id"); p.add_argument("title")
    p.add_argument("--owner", default="[role / agent]")
    p.add_argument("--reviewer", default="[independent reviewer]")
    p.add_argument("--priority", choices=["P0", "P1", "P2", "P3"], default="P1")
    p.add_argument("--lane", choices=LANES, default="Studio Production",
                   help="Vibe Spike or Studio Production (default)")
    p.add_argument("--budget", default="[time/token budget]")
    p.add_argument("--output-dir", type=Path,
                   default=ROOT / "studio/tickets/generated")
    a = p.parse_args()
    if not re.fullmatch(r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{2,4}", a.ticket_id):
        p.error("ID must look like UI-014 or P0-AUD-01")
    out = a.output_dir / f"{a.ticket_id}-{slug(a.title)}.md"
    if out.exists():
        p.error(f"refusing to overwrite {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(a.ticket_id, a.title, a.owner, a.reviewer,
                          a.priority, a.lane, a.budget), encoding="utf-8")
    print(out.relative_to(ROOT) if out.is_relative_to(ROOT) else out)


if __name__ == "__main__":
    main()
