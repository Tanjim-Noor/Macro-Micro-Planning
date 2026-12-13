---
name: macro-micro-planning
license: MIT
metadata:
  author: Tanjim-Noor
  version: '1.1.0'
description: Establish, adopt, resume or audit a persistent Markdown macro and micro planning workflow. Use for project tracks, milestones, plain-language plan summaries, evidence-based reviews, separate handoffs, planning migrations and project agent instructions. Ordinary task breakdowns alone do not need setup.
---

# Macro and micro planning

Use [discovery](references/project-discovery.md) first. Identify the target project root and request. Audit and advice are read-only. A bare invocation in an uninitialised project starts setup. In an adopted project report the current position and resume only requested work.

## Write for the returning reader

Read the [writing guide](references/writing.md) before drafting or updating records. Start every plan, review and handoff with a short paragraph directly below the title, before tracking fields. Explain the problem, why it matters, what will change or has changed, any blocker and what comes next. Keep the rest equally clear. Link relevant project files by what they explain and retain the detailed evidence.

Refresh the opening when work changes, especially at interruption and closure. Honour existing field layouts and local rules even if the project uses older templates. Leave unrelated history alone. For an explicit template upgrade follow the [upgrade procedure](references/migration.md).

## Establish or adopt

1. Inspect existing work and instructions. For running projects use [migration](references/migration.md). Resolve consequential ambiguity with the user. Do not copy example facts into real records.
2. Follow [setup](references/workflow.md) and [instruction integration](references/harness-integration.md). Preview before applying. Populate actual scope, owners, milestones, dependencies and current pointers from evidence. Draft the first scoped micro plan when possible. If scope is unknown record exactly what must be decided. Do not launch implementation just because setup finished.
3. Leave a standalone project workflow using [the portable rules](assets/templates/workflow.md). All templates are under assets/templates. Follow the project copy in subsequent sessions.

## Operate

Read the project workflow and linked records before acting. For parallel work consult [concurrency](references/concurrency.md). For completion use [closure](references/review-and-handoff.md). For examples see [examples](references/worked-examples.md). Keep project-specific policies intact.

Run python scripts/validate.py ROOT from the installed skill directory if available. Review evidence manually even on a clean check. Report affected records, actual validation, limitations and exact next action. Never assume a Git operation, external communication or unrelated implementation was requested.
