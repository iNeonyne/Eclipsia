# Meshy MCP

## Connect first

- Read the Meshy connector doc before any Meshy work and follow its connect details exactly.

- Prove access with the connector's `list-tools` command before the first change in a conversation. It reads only and spends no credits.

- Review each tool schema from that listing before calling the tool. Allowlist read tools first and keep generation tools blocked until their schemas and prices are reviewed.

- Check the account with the read tools for plan, credit balance, per-tool prices and remaining downloads before promising any output, especially on the free plan.

## Price before spending

- State the exact step and its credit cost and get the user's approval before every spend. Generation, texture, remesh, rig, animation, resize and image steps can each cost credits.

- Treat free-plan output as a test until the account proves download eligibility. Below Pro, downloads are limited and the 3D view can be an encrypted preview rather than a file.

- Prefer one well-prepared generation over several cheap retries. Prepare clean reference images first, front view first for multi-image input.

## Generate safely

- Give every create call a fresh random `request_id` for a new generation. Reuse the same `request_id` only to retry that exact call, so a retry never charges twice.

- Keep every returned task ID and poll task status instead of resubmitting. After a timeout or failure, read the current state before any retry.

- Download promptly when a download is approved, because download links expire within two days and each download can count toward a monthly limit.

- Report results honestly as candidates until the user gives a look verdict. A finished Meshy task is not a finished game asset.

## Available connectors

- [Meshy MCP](~/workspace/custom-connectors/custom.meshy/CONNECTOR.md) for the hosted endpoint, OAuth details, client commands and error recovery.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
