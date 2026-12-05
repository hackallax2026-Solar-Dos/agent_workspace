# Using agents during Hackallax

## Start a new chat or agent

1. Open the cloned repository in your coding agent. Use the built-in Notion connector in Claude Code or ChatGPT Desktop when available; use manual MCP as a fallback. In ChatGPT, connect Notion and provide repository access if the environment supports it. See [SETUP.md](SETUP.md) for first-time setup.
2. Copy the prompt below, replacing the brackets. Include your first name so the agent can name its branch.

```text
I'm [first name]. My task is: [describe the outcome].

Read AGENTS.md and the relevant skills and knowledge standard. Check the Notion project home for existing context, then fetch and inspect recent commits, active branches, and relevant diffs. Create a task branch using my first name and the project naming convention. Do the work, validate it, document meaningful findings in Notion, and report your changes and blockers. Tell me if you cannot access any of these sources.
```

3. Check the agent's report for access gaps, validation, and blockers. Coordinate with teammates before changing overlapping work.

## If the agent cannot access Notion or the repository

Ask a connected agent for the context needed for your task. Share the resulting local export directly, or review and explicitly approve its public-safe contents for an `export/<name>` branch. Give the external agent the file or branch link and ask it to read the context and `AGENTS.md` before starting. Check the export's timestamp, revision, and omissions; it is a snapshot.

## During and after work

Ask the agent to update the existing Notion record when it finds something important, changes a decision, or encounters a blocker. Ask for a handoff with its branch, commits, tests, and unresolved questions before ending the chat. Never put secrets, personal information, or confidential Notion content in the public repository.
