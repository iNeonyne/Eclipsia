# Scheduled repo upload

## Read the standing order first

- Re-read the scheduled job brief before each run and take the repository, branch, remote, cadence, included paths, excluded paths and reporting place from it, not from memory of an earlier run.

- Treat a standing upload order as approval for the ordinary eligible upload it names, so do not ask the user to approve the same routine run again.

- Keep the limits in that order attached to the approval, such as no release, no spending, and no publishing beyond the named branch.

- Follow a fresh safety instruction, approval card or access block over the standing order, because a standing order does not override a new block on the current state.

- Carry a fresh go-ahead the user gives for a blocked run into that run with its scope and date, and do not ask again for the same blocked state they just approved.

## Decide whether anything is eligible

- Compare the local branch with the remote branch and classify every local change as eligible or excluded under the job brief before staging anything.

- Close the run as a no-op success when the branches already match and every local change is excluded, and record the excluded paths and the verified remote commit.

- Do not stage, commit, push or ask for permission on a no-op run, because nothing eligible was waiting to upload.

- Count eligible changes separately from excluded changes in every report, so a run with only excluded files never reads as a missed upload.

- Stop and name the conflict when the remote has moved and a merge would touch the same files as local eligible work, instead of resolving taste or content conflicts inside an upload job.

## Stage lean and verify before pushing

- Stage eligible paths explicitly when exclusions exist, rather than staging the whole tree and hoping ignored files cover every exclusion.

- Read the staged path list back and check it against the exclusion list for secrets, keystores, caches, raw licensed assets, candidate binaries and files the current credential cannot push.

- Check large files against the storage route in the brief before pushing, and leave an over-budget binary local instead of forcing it through plain Git or a storage service whose budget is spent.

- Unstage only the excluded path when one slips in, then read the staged list again before committing.

- Commit only the verified staged set, push without force, and read the remote branch back to confirm its commit matches the commit you pushed.

- Check the remote state before retrying an uncertain push, because the first push may have landed even when its result was lost.

## Handle a blocked run once

- Stop the blocked step when a safety check, approval card or credential scope blocks processing, and preserve the local work exactly as it stands.

- Report the block once in plain words with what is waiting, how many eligible paths are held, the last verified remote commit and the exact go-ahead or access change that would unblock it.

- Check for that pending question before later runs report again, and do not send the same permission prompt or failure report while the user answer is still outstanding.

- Update the pending summary quietly when more eligible work accumulates behind the same block, and send a new prompt only when the decision the user must make has materially changed.

- Resume from the classification step after the user answers, because the eligible set may have changed while the run was waiting.

## Report the outcome honestly

- Report a pushed run with the branch, the verified remote commit and the number of eligible paths uploaded.

- Report a no-op run as no eligible changes with the remote commit it matched, in the place the brief names for routine success.

- Name anything you did not run, such as a release, a device test or a large-file upload, instead of letting a successful push imply those steps happened.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking repository access and reading remote commits and files when the local remote cannot answer.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the exclusion list in one place the job brief points to, so the ignore rules and the upload brief cannot drift apart.

- Lower the cadence or upload on milestones when most runs are no-ops, and keep the faster cadence only while work is landing faster than the schedule.

- Split a small documentation mirror from a large asset tree when binaries keep blocking an otherwise routine text upload.
