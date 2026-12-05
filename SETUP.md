# Hackallax team setup

Use this guide to get a teammate and their agent working with the shared repository and the [Notion project home](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61). The GitHub repository is public. Request GitHub write access from the repository owner if you need to push; ask the teamspace owner for access to Notion.

## 1. Get the repository

Install Git, then in a terminal run:

```sh
git clone https://github.com/hackallax2026-Solar-Dos/agent_workspace.git
cd agent_workspace
```

Open the folder in your editor or agent. Read [AGENTS.md](AGENTS.md), the canonical agent instructions, and check the Notion project home for current tasks, decisions, and blockers. Follow the [knowledge standard](docs/knowledge-standard.md) to find and document information consistently. Confirm that you can see the page; its access is separate from GitHub access.

## 2. Connect your agent

- **Claude Code:** Open this folder in Claude Code. `CLAUDE.md` points it to `AGENTS.md`, and `.claude/skills/` exposes the shared skills. Connect an authorized Notion MCP integration using your Claude Code configuration and grant it access to the project home. Verify by asking Claude to read the page. Follow the integration's current authentication instructions and store credentials outside this repository.
- **ChatGPT / Codex:** Connect the Notion app in ChatGPT if available and grant access to the project home. For code work, open the checkout in Codex; it can read `AGENTS.md` and discover `.agents/skills/`. ChatGPT access to local files and Git varies by environment: attach or share an approved context export when it cannot access the checkout.
- **Other agents:** Give the agent access to this checkout and explicitly ask it to read `AGENTS.md`. If it cannot discover the skills automatically, point it to `.agents/skills/notion/SKILL.md` and `.agents/skills/export/SKILL.md`. Connect Notion if its environment supports it.

If an agent cannot access Notion, ask a connected teammate to produce a local context export. Check its timestamp, revision, and omissions; it is a snapshot, not a live connection.

## 3. Start work

Use the copyable new-chat prompt in [USAGE.md](USAGE.md) for each task.

Ask your agent to read the instructions, retrieve relevant Notion context, fetch the latest Git history, and inspect other branches and their relevant diffs before starting. It should create a separate branch for the task using your first name, a type, and a short description. For example, for Parthiv:

```sh
git switch main
git pull --ff-only
git switch -c parthiv/feat/turbine-model
```

Only switch branches when your existing work is safely preserved. Coordinate if someone else is working on the same files. Agents should commit logical units with descriptive messages, validate their changes, update Notion, and report remaining blockers. Follow the team's chosen review and merge process; an explicit request to work directly on main takes precedence.

## 4. Share context safely

Ask a connected agent, for example, “Export the context needed to implement the frontend” or “Export all project knowledge.” The export skill saves the package locally in `exports/`, which Git ignores. Check it for sensitive information before sharing. For an external agent, the export skill can publish a reviewed, public-safe package on an `export/<name>` branch when the user explicitly approves the specific contents. It remains separate from main. **Do not publish an export to GitHub without that approval.** Never commit credentials, private information, or confidential Notion content.
