# Studio Workflow Overhaul — Design and Delivery Record

**Date:** 2026-12-28  
**Branch:** `studio/workflow-overhaul-2026-12`  
**Scope:** repository instructions, workflow hierarchy, playbook/skill/tool routing, lightweight validation, and CI. No game runtime, assets, canon, or production gates are changed.

## Problem
The repository already has a substantial specialist library (120 topic playbooks, 18 roles, 31 tool guides, 120 finder routes), but its entry points and operating instructions are inconsistent. Root instructions mix Eclipsia and unrelated workspace notes; the Muse manual describes automation paths not present in the checkout; there is no executable check that core studio entry points remain available and linked. Existing process docs overlap, but deleting them without an inbound-reference and unique-content audit risks losing useful rules.

## Approaches considered
1. Rewrite/delete the existing library — rejected because of reference and knowledge-loss risk.
2. Add another large playbook/agent framework — rejected because the current specialist library is already comprehensive.
3. Clarify authority/routing, retain detailed owners, add a small validator and CI — selected as lowest risk.

## Delivered
- Rework root `AGENTS.md` as a concise Eclipsia-only contract.
- Add workflow index, architecture, and skills/playbooks/tools policy.
- Replace stale Muse instructions with an accurate local-first guide and explicit approval boundaries.
- Add standard-library validator, unit tests, and GitHub Actions validation.
- Update studio indexes/status/history pointers.
- Preserve playbooks, roles, tool references, historical reports, source assets, and unique evidence. No bulk deletion.

## Acceptance
- [x] One root entry point routes to the authoritative workflow map.
- [x] Lifecycle, roles, tickets, evidence, QA, and stop conditions are described without replacing existing detail.
- [x] Skills, playbooks, and tools are clearly distinguished.
- [x] Validator tests pass locally on synthetic fixtures.
- [ ] Actual-repository CI passes.
- [ ] Independent PR review completed.
- [ ] Merge completed after review/checks.
