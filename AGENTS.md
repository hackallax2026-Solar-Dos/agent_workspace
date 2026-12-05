# Shared agent instructions

This public repository supports the Hackallax 2026 air-powered turbine team. The living team record is [Notion](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61). The event describes a 30-second test of peak power, energy output, and engineering; verify detailed rules with organizers. Design, team roles, constraints, and stack are undecided until documented.

## Workflow
1. Read these instructions and task-relevant files. Retrieve relevant Notion context using `.agents/skills/notion/SKILL.md`, or use a recent local export and disclose its age and gaps.
2. Search existing knowledge before researching again. Run `git status`, `git fetch --all --prune` when available, `git log --all --oneline -15`, and `git branch -a`; inspect relevant branches and avoid overwriting others' work.
3. Coordinate ownership and use a descriptive branch such as `feat/turbine-model`, `fix/test-data-parsing`, `research/nozzle-options`, or `docs/test-procedure`. Do not switch or overwrite uncommitted work without preserving it.
4. Perform the assigned task, distinguish measured facts from assumptions, and validate changes appropriately. Record test conditions and limitations for physical experiments. Follow event staff's safety rules.
5. Commit logical units with descriptive messages, e.g. `feat(model): estimate rotor power` and a body explaining behavior, validation, and limitations when useful. Do not commit others' unrelated changes.
6. Update existing Notion knowledge with meaningful findings, decisions, blockers, author, timestamp, and GitHub file/branch/commit references. If unavailable, report the gap and keep a local note for later reconciliation.
7. Communicate results, validation, and outstanding blockers. Use `.agents/skills/export/SKILL.md` for portable context when requested.

## Public repository security
Never commit credentials, API keys, personal information, or confidential Notion content. Keep exports local and ignored by default. Explicit user approval is required before publishing any export to GitHub; review its complete contents and references for sensitive information first. Do not include secrets in prompts, logs, commits, or examples.
