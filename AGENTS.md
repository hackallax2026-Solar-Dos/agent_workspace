# Shared agent instructions

This public repository supports the Hackallax 2026 air-powered turbine team. The living team record is [Notion](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61). The event describes a 30-second test of peak power, energy output, and engineering; verify detailed rules with organizers. Design, team roles, constraints, and stack are undecided until documented.

## Workflow
1. Read these instructions and task-relevant files. Follow `docs/knowledge-standard.md` and retrieve relevant Notion context using `.agents/skills/notion/SKILL.md`, or use a recent local export and disclose its age and gaps.
2. Search existing knowledge before researching again. Run `git status`, `git fetch --all --prune` when available, `git log --all --oneline --decorate -20`, and `git branch -a`. Review recent history and relevant active branches, including their changes versus main (for example, `git log origin/main..origin/<branch> --oneline` and `git diff origin/main...origin/<branch>`). Coordinate overlapping work and do not overwrite others' changes. If fetching fails, report that branch information may be stale.
3. For each independent task, create your own branch from up-to-date `main`, named `<user-first-name>/<type>/<short-description>`, such as `parthiv/feat/turbine-model` or `parthiv/research/nozzle-options`. Use the first name of the person requesting or owning the work, lowercased; if unknown, ask or use a clearly identified temporary owner and report it. Avoid colliding with an existing branch or switching away from uncommitted work. Reuse an existing task branch only when continuing that task. An explicit instruction to work on main takes precedence; do not merge or push other branches without authorization.
4. Perform the assigned task, distinguish measured facts from assumptions, and validate changes appropriately. Record test conditions and limitations for physical experiments. Follow event staff's safety rules.
5. Commit logical units with descriptive messages, e.g. `feat(model): estimate rotor power` and a body explaining behavior, validation, and limitations when useful. Do not commit others' unrelated changes.
6. Update existing Notion knowledge with meaningful findings, decisions, blockers, author, timestamp, and GitHub file/branch/commit references. If unavailable, report the gap and keep a local note for later reconciliation.
7. Communicate results, validation, and outstanding blockers. Use `.agents/skills/export/SKILL.md` for portable context when requested.

## Public repository security
Never commit credentials, API keys, personal information, or confidential Notion content. Keep exports local and ignored by default. Explicit user approval is required before publishing any export to GitHub; review its complete contents and references for sensitive information first. Do not include secrets in prompts, logs, commits, or examples.
