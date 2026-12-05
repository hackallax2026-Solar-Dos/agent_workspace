---
name: export
description: Create a portable project knowledge export for another agent.
---
# Export project context

Use when asked in natural language to export all project knowledge, a topic, implementation context, or changes since a time. Read AGENTS.md and the Notion skill first. Clarify the scope only if essential; otherwise state assumptions. Resolve relative dates with the user's timezone.

1. Search and read relevant Notion pages and descendants, including all pages for a complete export. Paginate results, inspect truncated content and supported attachments; identify inaccessible pages, attachments, permissions, and omitted material. Search existing records before summarizing. Keep source links beside claims and distinguish proposals, facts, and stale items.
2. Inspect relevant working tree status, tracked files, symbols and line numbers, branches, recent commits and repository remote. For a since-date request inspect both Notion changes and Git history; state if either source cannot establish complete coverage. Include code excerpts only where needed.
3. Write a standalone Markdown file in ignored `exports/` (or a ZIP when multiple files are necessary). Include scope, generation timestamp and timezone, repository URL, branch, full HEAD hash and working-tree status, source coverage and links, requirements, decisions, dependencies, integration steps, relevant paths and line references, commits and branches, current progress, blockers, open questions and suggested next steps. Explicitly list unavailable or omitted information and any uncommitted changes. Do not claim completeness without access to all sources.
4. Review the package for secrets, private information and confidential content; keep it local. User approval is required before publishing any export to GitHub. Give the recipient the path and explain freshness and gaps. If Notion is unavailable, generate a partial export from available sources and label it prominently.
