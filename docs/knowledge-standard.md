# Knowledge organization and documentation standard

The [Notion project home](https://app.notion.com/p/42d6309905da813aa0a7e67e5c1fae61) is the living index and current snapshot. Its [documentation standard](https://app.notion.com/p/42d6309905da8183a374cbfb1154ee0b) describes the same workflow. This public file is a usable fallback; check Notion for current project knowledge. Never copy confidential content into this repository.

## Find existing knowledge

Before starting, read the relevant home section and search the home and its descendants for the topic, synonyms, and component names. Read likely matches and linked sources; check dates, status, and uncertainty. Check relevant GitHub paths, recent commits, active branches, and their diffs. Search results may be incomplete: report inaccessible pages, attachments, or other gaps. Extend an existing record when appropriate rather than duplicating research.

## Where to put information

Keep concise current information in the corresponding home section:

- **Objectives and requirements:** rules, constraints, acceptance criteria, and sources.
- **Architecture and decisions:** system overview, decisions, status, rationale, and links.
- **Research and discoveries:** evidence, analysis, test results, and detailed topic links.
- **Tasks and progress:** actionable work, owner, status, next action, and links.
- **Integration and handoffs:** setup, interfaces, and run or test instructions; link to canonical repository files.
- **Blockers and open questions:** issue, impact, owner, next action, and related task or decision.
- **Resources:** primary sources and useful references, with descriptions.

Create a descriptive child page under the home when a topic or experiment no longer fits comfortably in a section, and link it from that section. Examples: `Research — nozzle options`, `Decision — rotor material`, `Test — rotor run 01`. Search first and update existing pages; avoid a new page for every small update.

## Record meaningful updates

Include author, timestamp with timezone, subject, status, evidence or source links, and relevant GitHub paths, branch, and commit when available. Mark unknowns; distinguish measurements, estimates, assumptions, and proposals. Never invent owners, results, requirements, or decisions.

- **Decision:** context, options and tradeoffs, decision, rationale, status (proposed / accepted / superseded), owner, date, and evidence. Preserve superseded rationale and link the replacement.
- **Research or test:** question, source or setup, conditions and units, method, findings, limitations, and next step. Link raw data where accessible.
- **Task:** outcome, owner or unassigned, status (not started / in progress / blocked / done), next action, and links. Update the existing task.
- **Blocker:** issue, impact, owner or unassigned, next action, date, and eventual resolution. Mark resolved or move the resolution to the related record while preserving useful history.

Update the existing record and home summary when knowledge changes. Link related records and use commit-specific links when possible. Separate accepted facts from drafts and stale snapshots. When Notion is unavailable, keep a local note, report the gap, and reconcile it later. Exports remain local unless the user explicitly approves publication.
