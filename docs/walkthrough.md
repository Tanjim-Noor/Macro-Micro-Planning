# From a blank project to a handoff

[Install](install.md) · [README](../README.md)

## 1. Choose the starting point

For a new project, give the assistant a concrete outcome and a boundary.

> Use macro-micro-planning for a catalogue search feature. One track owns the search API and one owns the interface. Plan both, including how the interface will consume the API response. Stop before writing application code.

For a project already underway:

> Read the existing roadmap, local changes and test notes. Adopt the current work without moving historical files. Record any disagreement between the roadmap and implementation. Show the first unverified step for each track.

The assistant should populate the scaffold from the project. Check the index and acceptance criteria before relying on them. Unclear ownership or conflicting evidence needs resolution.

## 2. Work, pause and resume

> Resume the API track only. Run the agreed fixture checks and record their results. If a check fails, record the exact failing case and the next verification step.

Suppose the empty query returns every item. Keep the plan open. A useful checkpoint says “Re-run the blank-query fixture against the response builder. Expected an empty list, received three records.” A later contributor can reproduce that observation.

> Read the API macro, current plan, latest review, handoff and decisions. Verify the recorded failure against the current files. Continue only the approved correction.

## 3. Close the plan

> Review every acceptance criterion against actual evidence. If all pass, write the matching review and separate handoff, then update the plan, macro and index. Leave UI integration planned.

A handoff should name the exact fixture, its location, the result and the next action for the UI owner. A passing API review says nothing about whether the UI has been tested. See the [review](../skills/macro-micro-planning/assets/templates/review.md) and [handoff](../skills/macro-micro-planning/assets/templates/handoff.md) templates.

## 4. Check the result as a returning reader

Read the first paragraph of each file without looking at its status fields. The plan should now explain what changed. The review should tell you which checks passed, which failed and whether anything still blocks the interface work. The handoff should tell the next contributor where to start.

For example, after a successful correction the review might open like this:

> Blank and space-only searches now return an empty list. The test for an ordinary product name still finds the expected product. All three checks passed, so the interface team can start connecting the search box. We have not yet tested how the page displays an empty result.

Keep the links to the actual tests and the detailed results in the review. If one of these checks was never run, say so and explain the effect on the next task.

## Optional local helpers

Use Python 3.9 or newer. From the **extracted skill folder** or `skills/macro-micro-planning` in a checkout of this repository, replace `../demo` with an existing disposable directory. On Windows you can use `py -3` in place of `python`.

```sh
python scripts/initialize.py "../demo" --track track-a:API:Service --track track-b:UI:Interface
python scripts/initialize.py "../demo" --track track-a:API:Service --track track-b:UI:Interface --apply
python scripts/validate.py "../demo"
python scripts/test_workflow.py
```

The first command previews affected paths. Review existing instructions before applying. The second creates missing files and updates managed sections. It cannot infer a roadmap or reconcile pre-existing plans by itself. If setup flags a conflict, follow the [adoption guide](../skills/macro-micro-planning/references/migration.md).

Validation reads the generated structure and returns a nonzero exit code on detected errors. It checks links, IDs, current pointers and closure records. The final command runs isolated tests in temporary directories. Neither command evaluates the quality of the underlying work.
