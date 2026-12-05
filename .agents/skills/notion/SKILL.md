---
name: notion
description: Retrieve and update Hackallax team knowledge in Notion.
---
# Notion team knowledge

Read [AGENTS.md](../../../AGENTS.md) first. Team home: https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61 . Prefer the built-in Notion connector or app in the current Claude Code or ChatGPT Desktop session. If unavailable or insufficient, use an authorized MCP integration as a fallback; see the manual setup in [SETUP.md](../../../SETUP.md). A connector may itself use MCP. Verify the active connection can read the project home and has the necessary edit access; follow current tool documentation. Authenticate through the harness's secure account or MCP setup; grant access to the team page. Never store tokens in this repository or expose them in output.

Follow the [knowledge organization and documentation standard](../../../docs/knowledge-standard.md) for section routing, search, record formats, and updates. The [Notion copy](https://app.notion.com/p/42d6309905da8183a374cbfb1154ee0b) is linked from the project home. Before work, search the project page and relevant descendants for existing requirements, decisions, research, tasks, and blockers. Read relevant records, check dates and source links, and avoid duplicate research. After meaningful work, update existing records where appropriate; record author, timestamp with timezone, status, evidence, and relevant GitHub file, branch, and commit links. Clearly flag proposals, uncertainty, changes, and blockers. Avoid duplicate pages. Preserve unrelated content and do not change sharing settings.

If inaccessible, use the latest local export and Git history, label its date and omissions, report the missing access, and keep a local note for later reconciliation. Never silently claim the knowledge base is current.
