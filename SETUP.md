# Hackallax team setup

Use this guide to get a teammate and their agent working with the shared repository and the [Notion project home](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61). The GitHub repository is public. Request GitHub write access from the repository owner if you need to push; ask the teamspace owner for access to Notion.

## 1. Get the repository

Install Git, then in a terminal run:

```sh
git clone https://github.com/hackallax2026-Solar-Dos/agent_workspace.git
cd agent_workspace
```

Open the folder in your editor or agent. Read [AGENTS.md](AGENTS.md), the canonical agent instructions, and check the Notion project home for current tasks, decisions, and blockers. Follow the [knowledge standard](docs/knowledge-standard.md) to find and document information consistently. Confirm that you can see the page; its access is separate from GitHub access.

## 2. Connect your agent to Notion

**Preferred: use the built-in Notion connector or app** in the agent you are using. Connect your own account, select the correct Notion workspace, and authorize access to the project home and its children. Connector availability and write capabilities depend on the product, account, and workspace settings.

- **Claude Code:** Open this folder in Claude Code. `CLAUDE.md` points to `AGENTS.md`, and `.claude/skills/` exposes the shared skills. If the Notion connector or plugin is available in your Claude Code environment, enable it and complete its sign-in and authorization flow. Check that it is available in the actual Claude Code session; a connection in another Claude product does not necessarily carry over. See [Claude's Notion connector](https://claude.com/connectors/notion).
- **ChatGPT Desktop:** In Settings, open Apps or Plugins, find Notion, connect your account, and authorize the project page. Select or invoke the Notion app in your chat if needed. See [Notion app setup in ChatGPT](https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt). For code work, open the checkout in Codex; ChatGPT access to local files and Git varies by environment.
- **Other agents:** Give the agent access to the checkout and ask it to read `AGENTS.md`. If it cannot discover skills automatically, point it to `.agents/skills/notion/SKILL.md` and `.agents/skills/export/SKILL.md`. Use its built-in Notion connector if available.

Verify the connection in the actual session: ask the agent to read the [project home](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61) and identify its current open questions. For updates, confirm that the connected account has edit permission; do not assume reading implies writing. If the page is missing, check the selected workspace, page sharing, and account permissions.

### Fallback: configure Notion MCP manually

Use this only if the built-in connector is unavailable or insufficient. A connector may itself use MCP behind the scenes; the distinction here is built-in setup versus manual configuration. In Claude Code, run:

```sh
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

Open Claude Code, run `/mcp`, choose Notion, and complete the browser sign-in and authorization. Then run `claude mcp list` in a terminal to check status and verify the project home from the session. This default configuration is local to the project and user; each teammate authenticates separately. See [Claude Code MCP setup](https://code.claude.com/docs/en/mcp) and [Notion MCP help](https://www.notion.com/help/notion-mcp) for other clients and current troubleshooting. For another agent, add `https://mcp.notion.com/mcp` as a remote HTTP MCP server using that client's configuration and complete its sign-in flow, if supported. Never put access tokens or credentials in this public repository.

If neither route works, ask a connected teammate for a local context export. Check its timestamp, revision, and omissions; it is a snapshot, not a live connection.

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
