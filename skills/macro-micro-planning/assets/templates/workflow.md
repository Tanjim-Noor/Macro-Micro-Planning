# Working from the planning records

These rules work from the project files alone. All paths below start at planning/. Follow the user's scope and applicable project rules. Ordinary questions, inspection and trivial edits need no new plan unless local rules require one.

## Start or resume

1. Read README.md, the selected macro, current plan, latest review and handoff, decisions-log.md, scope documents and the evidence relevant to the next action. For maintenance use maintenance/TEMPLATE.md as the register. Read the requested task and inspect current files and local changes before assuming records are current.
2. Confirm ownership, milestone, dependencies, approval boundaries and exact next action. Compare the index and macro to the actual plan and evidence. Correct clearly stale pointers, preserve history and surface conflicting claims. Ask only when the conflict affects action and evidence cannot resolve it. Pause affected work while continuing independent work.
3. Resume unfinished work at the first unverified step. If no plan covers the request, copy micro-plans/TEMPLATE.md before substantive execution. Fill the scope, exclusions, outputs, prerequisites, acceptance checks, numbered steps and resume point. Link it from its macro and index. Setup alone authorises planning only.

## Structure and ownership

Give each independent track a stable slug such as track-a and a unique uppercase prefix such as FE. Copy macro-plans/TEMPLATE.md to macro-plans/track-a-interface.md. List objectives and acceptance gates for milestones FE1, FE2 and so on. Use micro-plans/track-a/FE1-01-search.md for the first plan of FE1. Increment the sequence within the milestone. Keep the ID and basename stable across micro-plans, reviews and handoffs. Use relative Markdown links from the saved file. Keep template field names, one field per line. Replace double-brace prompts and write explicit none where appropriate.

Each README track row links the macro and shows the milestone, status, current plan, latest review and handoff, dependencies and next action. Use the same links and Next wording in the macro and index. Use none for absent pointers. The macro plan table retains all past links. A completed plan may leave the milestone open. Update the milestone table independently against its acceptance criteria.

Allow one active plan per track. Planned backlog items can coexist. Record a blocked plan's dependency, owner and unblocking action before switching. Keep one current pointer per track. Coordinate a single writer on shared files, reread immediately before editing and stop overlapping changes. Record cross-track deliverables by link and decision ID, then revisit affected gates when inputs change. Separate tracks do not require parallel agents.

## Execute and checkpoint

Use planned, active, blocked, in-review, completed or superseded. Record step status, actual evidence, checks, failures and limitations as work progresses. Include reproducible commands or methods, relevant versions, inputs, outcomes and output locations. Exclude secrets. Distinguish unrun checks from passing checks.

At interruptions update Next with the exact file, step and first verification needed. Synchronise macro and index. Never mark incomplete work completed to end a session. Append consequential decisions to decisions-log.md with a unique D-YYYY-MM-DD-NN ID, source and authority. Record material scope changes. Link superseded records in both directions and preserve open duties in archive/README.md. Keep unrelated maintenance in maintenance/ and leave delivery milestones unchanged.

## Review and handoff

1. Move the plan to in-review. Copy reviews/TEMPLATE.md to reviews/<track>/<same-basename>.md. Compare every planned action and acceptance condition against outputs and checks. Record reviewer, date, self-review or independent, full or phase, discrepancies, missing evidence, corrections and impact. Use self-review unless project rules require another reviewer. Never claim independent approval without evidence.
2. Use pass only when the reviewed scope meets its conditions. Conditional leaves work in-review, blocked names the missing prerequisite and rework returns to active correction. Preserve prior rounds with suffixes such as -r01 or -phase-a and update their links. Phase passes cannot close the whole plan. Retain a canonical full review at the matching basename for closure.
3. After a full pass and required approvals, copy handoffs/TEMPLATE.md to handoffs/<track>/<same-basename>.md. Write a fresh-session briefing with evidence, unresolved obligations, dependencies, successor and one concrete next action. If no successor exists record end of track and reopening conditions. Use existing successor links only when files exist. Each of the three records must link the other two.
4. Verify all steps and acceptance evidence, then mark the plan completed. Update its macro table and latest pointers, clear Current or link the actual new current plan, and synchronise README.md. Use the maintenance register instead for maintenance. Check local links, IDs, statuses, ownership, next actions and completed triples. Correct discrepancies before reporting completion. Continue only within agreed scope.

When a new session begins, treat the handoff as a dated record. Verify current state before applying its instructions.

## Field conventions for automated checks

Use a seven-column index row with the milestone ID and status separated by a space in column three. Keep the macro's Current, Latest review and Latest handoff links identical in destination to the three index pointers. Put the exact Next text in the last column alongside any dependency notes. Match the current plan's Next and Milestone to its macro. Use lowercase status names, including completed for finished step rows. Use full for the closing review Scope and pass for its Verdict.

For maintenance put the plan in maintenance/micro-plans/, review in maintenance/reviews/ and handoff in maintenance/handoffs/. Use the maintenance register in place of the macro. The ID is MNT-YYYYMMDD-NN without the filename slug. Use the same three-way linking and completion checks.
