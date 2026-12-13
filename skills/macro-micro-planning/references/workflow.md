# Setup and verification

From the skill directory use Python 3.9+ with an existing project root. Quote paths with spaces.

    python scripts/initialize.py ROOT --track track-a:FE:Interface --track track-b:BE:Services
    python scripts/initialize.py ROOT --track track-a:FE:Interface --track track-b:BE:Services --apply
    python scripts/validate.py ROOT

Omit track options to reuse existing macros or start track-a with prefix A. Preview the target list, read existing instructions and reconcile conflicts or managed edits before applying. The helper creates missing templates and folders, registers tracks and patches instruction blocks. It does not interpret goals or migrate history. Replace both setup introductions with the actual project goal, current progress and next action as you fill in the milestones. To refresh an existing project use the preview in [Adoption and upgrades](migration.md). If interrupted, inspect partial changes and reconcile before retrying.

Without Python, copy planning-index to planning/README.md, workflow and decisions-log to planning/, archive-index to archive/README.md and maintenance-plan to maintenance/TEMPLATE.md within planning/. Copy macro-plan, micro-plan, review and handoff respectively as TEMPLATE.md under macro-plans, micro-plans, reviews and handoffs. Create per-track subdirectories in the last three and equivalent maintenance subdirectories. Fill a macro per track and add its row above the TRACKS comment. Insert the agent-instructions block with base empty at root or ../ one level down. Follow the portable rules.

Read each opening in isolation. Could someone unfamiliar with the IDs explain what happened and what to do next? Check for matching records, unambiguous ownership, acceptance evidence, accurate statuses, working links and executable next actions. The validator checks the generated format and exits nonzero on errors. It cannot establish semantic correctness, approval authenticity, or external URL availability. For custom layouts document and check equivalent invariants manually.
