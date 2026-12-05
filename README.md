# Hackallax 2026 — agent workspace

Shared workspace for the team's air-powered turbine. The [event](https://events.cerebralvalley.ai/e/parallax-sf-hackathon) describes a 30-second test for peak power, energy output, and engineering. Confirm the detailed rules and limits with event staff.

## Start here
1. Clone `https://github.com/hackallax2026-Solar-Dos/agent_workspace.git` and read [AGENTS.md](AGENTS.md).
2. Open the [living team workspace](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61), check current tasks and decisions, and add your ownership.
3. Fetch recent work and create a descriptive branch. Coordinate changes and use clear commits.
4. Update Notion with significant findings, and report validation and blockers.

## Agent connections
- **Claude Code:** open this repository; `CLAUDE.md` points to `AGENTS.md` and `.claude/skills/` exposes project skills. Connect an authorized Notion MCP server using Claude Code's current MCP configuration flow and grant it access to the team page. Verify access by searching and reading the page; do not put tokens in the repository.
- **ChatGPT/Codex:** connect the Notion app in the product and grant access to the team page. For repository work open this checkout; Codex reads `AGENTS.md` and discovers `.agents/skills/`. ChatGPT environments differ in filesystem and Git access; provide the repository or a local context export if unavailable.
- Anyone without Notion access can ask an agent with access to export context using the export skill. Check its timestamp and omissions before relying on it.

`src/` is for implementation and `docs/` for public-safe technical documentation. `exports/` is local-only and ignored. Do not publish exports without explicit approval.
