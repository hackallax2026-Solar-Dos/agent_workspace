---
name: export
description: Compact and export project context for an external agent, locally or on an explicitly approved export branch.
---
# Compact and export project context

Use when asked to compact or export project knowledge for another agent, whether the scope is all knowledge, a topic, an implementation task, or changes since a time. Read AGENTS.md, the knowledge standard, and the Notion skill first. Clarify the scope only if essential; otherwise state assumptions. Resolve relative dates using the user's timezone.

1. Search and read relevant Notion pages and descendants, including all pages for a complete export. Paginate results and inspect truncated content and supported attachments. Identify inaccessible pages, attachments, permissions, and omissions. Keep original source links beside claims; distinguish proposals, facts, and stale items.
2. Inspect Git status, recent commits, relevant branches and their diffs, files and symbols. For a since-date request inspect both Notion changes and Git history; state if either source cannot establish complete coverage. Include code excerpts only where useful.
3. Create a self-contained Markdown context package, or a ZIP if multiple files are necessary. Include the requested task and scope; generation timestamp and timezone; repository URL, source branch, full source revision and working-tree status; source coverage and links; requirements, architecture and decisions; relevant code paths, line references and commits; dependencies and integration instructions; progress, blockers, open questions, and suggested next steps. Explicitly list inaccessible or omitted information, any uncommitted changes, and uncertainty. If Notion is unavailable, label the result partial. Do not claim completeness without access to all sources.
4. By default save the package to ignored `exports/` and share its local path. To publish it for an external agent, explicit user approval to publish the specific export contents to this public GitHub repository is required. A request for an export alone does not authorize publication. Never publish secrets, personal information, or confidential Notion content, even if a general publication request is given. If classification or approval is unclear, keep the package local and ask the user to review it.

## Approved public branch handoff

When the user explicitly approves the specific reviewed contents for public GitHub publication:

1. Verify the clean source revision and check existing branches. Create a fresh `export/<name>` branch from up-to-date `main` (for example `export/frontend-context`); choose a unique descriptive name and do not overwrite an existing branch. Use a separate worktree if necessary to preserve other work. This export branch is an exception to the usual first-name branch convention.
2. Put the reviewed package in `handoff/CONTEXT.md` on that branch, or a small `handoff/` directory when attachments are necessary. Do not force-add the ignored `exports/` directory. Include only the approved public-safe context and source references, not unrelated changes. Original Notion links may require permission; include sufficient approved content for an agent without Notion access.
3. Review the entire staged diff for sensitive material and scope; confirm the package's source revision, timestamp, links, and omissions. Make a descriptive commit and push the branch without merging it into main. Never force-push or overwrite an existing branch.
4. Return the branch and a direct link to `handoff/CONTEXT.md`, plus the source revision, timestamp, omissions, and note that anyone can read it because the repository is public. If access, safety review, or pushing fails, report the blocker and retain the local package.
