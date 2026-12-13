# Write for someone who missed the last meeting

The first paragraph should let the reader decide what to do next. Put it immediately below the title. Aim for three to six sentences in the project's language. One clear explanation is enough. Leave room for shorter updates and longer explanations when the subject warrants them.

## Start with the work

Imagine the reader knows the project but has forgotten the milestone codes. Name the concrete problem, who it affects and why the work matters. Use the tense that fits the facts. Describe a proposed approach as a proposal, an observed result as an observation and a remaining question as a question.

- **Index and track.** How do the pieces fit together? Which part is underway? What depends on it?
- **Plan.** What will change, why now, and how will we know it worked? For upkeep, explain the disruption and what should stay unchanged.
- **Paused or finished work.** Replace the forecast with progress and its effect on the larger goal. Name the unresolved issue or the next useful step. Keep the original scope, numbered actions and changes below.
- **Review.** What did the checks establish? What failed, remains untested or still blocks the next task? Distinguish a resolved problem from an open one. When nothing blocks progress, say which task can go ahead. Explain how to resolve any open blocker.
- **Handoff.** What can the next person rely on? What must they verify first? Where should they start? A final handoff can explain when new work would be justified.
- **Decision log and archive.** Explain what these records cover and how they affect current work. Describe the reason for a decision and its practical effect when appending an entry. Keep the historical record intact.

## Carry the explanation into the details

Preserve the template's fields, tables, statuses and reciprocal links. In steps and findings, use a concrete verb and describe the consequence. Keep exact status values short. A reader should never have to decode “M2 dependency outstanding” to discover whose work must wait.

Link the words that tell a reader what they will find. For example, “Use the [review template](../assets/templates/review.md) to record what you checked” gives a reader a reason to follow the link. In a project, link directly to the relevant test, implementation, dataset, source note or decision. Calculate the real relative path from the document being saved. Keep existing references, including anchors, even when moving them to the evidence fields. Use stable headings where possible. Record exact commands, versions, hashes and decision IDs below the opening. Label missing evidence and unavailable files honestly.

## Examples

These cases are fictional. Use real facts and files from the target project.

### Software

**Before**

> API1-02 in review. Edge-case validation incomplete. UI1-01 dependency outstanding.

**Plan**

> Clearing the search box currently displays the whole catalogue. A shopper can mistake those products for matches. We’ll update the search service to return an empty list for blank input, then test empty, space-only and ordinary searches. The interface team can connect the search box once all three behave as expected.

**Review with a blocker**

> Clearing the search box now gives an empty list, but typing a space still displays every product. The ordinary search test passed. The interface team needs both kinds of blank input to behave alike before it can connect the search box. The service owner should trim spaces before checking the query and rerun all three cases.

**Completed plan**

> The search service now treats empty and space-only queries alike. All three tests passed, including the check that ordinary searches still find matching products. This finishes the service change and lets the interface team start connecting the search box.

**Handoff**

> The service now returns an empty list for both forms of blank input. The interface still needs to display that response. Start with the saved blank-query response and check how the results component displays it before connecting the live service.

### Research

**Before**

> Screening complete. Two duplicate cohort flags remain. Synthesis deferred.

**Review**

> We checked all twelve papers against the inclusion criteria. Two papers may report results from the same participants, so combining their findings now could count those people twice. Compare the recruitment dates and study sites in the methods sections before deciding whether to include both estimates. The team can continue drafting the background while that question is open.

**Review without a blocker**

> The two papers recruited people at different sites and in different years. We checked both methods sections and recorded the differences in the study table. That resolves the suspected overlap, so the team can now compare the estimates. We have not yet assessed whether the studies measured the same outcome.

## Final read

Read the title and first paragraph alone. Could a returning reader explain the purpose, current state and next action in their own words? Then check that the details support the summary, that links still work, and that a pass for one stage never implies approval for a later one. Remove repeated verdicts, unexplained shorthand and claims that go beyond the evidence.
