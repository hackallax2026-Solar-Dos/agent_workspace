# Knowledge organization and documentation standard

## Find information before starting

1. Open the project home and read the relevant section; search the home and its descendants for the topic, synonyms, and component names. Read likely matches and their linked sources. Check dates, status, and uncertainty; search results alone may be incomplete.
2. Check related GitHub paths, recent commits, and active branch diffs. If access or search is incomplete, say what could not be checked. Avoid repeating research or creating duplicate records.

## Where information belongs

The project home is the index and current snapshot. Keep short, current items in its matching section:

- **Objectives and requirements:** competition rules, constraints, acceptance criteria, and source.
- **Architecture and decisions:** current system overview and decisions, with their status and rationale.
- **Research and discoveries:** evidence, analysis, test results, and links to detailed topic pages.
- **Tasks and progress:** actionable work, owner, status, next step, and relevant links.
- **Integration and handoffs:** setup, interfaces, and how to run or test work; link to canonical repository instructions.
- **Blockers and open questions:** unresolved question, impact, owner, next action, and date; link to the associated task or decision.
- **Resources:** primary sources and useful references with a short description.

Create a clearly named child page under the project home when a topic or experiment no longer fits comfortably in the home. Link it from the corresponding home section. Use descriptive titles such as `Research — nozzle options`, `Decision — rotor material`, or `Test — rotor run 01`; search first and extend an existing topic page when appropriate. Do not create a new page for every small update.

## Record format

Every substantive update includes author, date and time with timezone, subject, status, evidence or source links, and relevant GitHub paths, branch, and commit when available. Mark unknowns explicitly; distinguish measured results, estimates, assumptions, and proposals. Do not invent owners, test results, requirements, or decisions.

- **Decision:** context, options and tradeoffs, decision, rationale, status (proposed / accepted / superseded), owner, date, and evidence. When superseded, preserve the old rationale and link to the replacement.
- **Research or test:** question, source or setup, conditions and units, method, findings, limitations, and next step. Link raw data or files where accessible; do not present a calculation as a measurement.
- **Task:** outcome, owner (or unassigned), status (not started / in progress / blocked / done), next action, and links. Update the existing task rather than adding a duplicate.
- **Blocker:** issue, impact, owner (or unassigned), next action, date, and resolution when known. Move resolved items to the related record or mark resolved; preserve useful history.

## Keep it usable

Update the existing record and the home summary when knowledge changes. Link related pages and code; use stable source links and commit-specific links when possible. Keep accepted facts separate from drafts and stale snapshots. If Notion is unavailable, keep a local note, report the gap, and reconcile it later. The public repository must not contain secrets, personal information, or confidential Notion content; exports stay local unless explicitly approved for publication.

Established 2026-12-05 by ChatGPT for the Hackallax team. Repository instructions: [Notion skill](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/main/.agents/skills/notion/SKILL.md).
